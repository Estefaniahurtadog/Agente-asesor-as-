'''
APIs de conexion masiva a SOI ACH, envio de archivos CSV y descarga de respuesta ZIP Octubre 2025
'''
import json
import base64
import tempfile
import requests
from azure.storage.blob import BlobServiceClient
import os
from cryptography.hazmat.primitives.serialization import pkcs12, Encoding, PrivateFormat, NoEncryption
import contextlib
import logging
import errno

# Inicializar logger
logger = logging.getLogger()
logger.setLevel(logging.INFO)

#Objeto de salida hacia Azure Data Factory
adf_output_text=''

@contextlib.contextmanager
#Conversion del certificado PFX a PEM, envio a archivo tremporal para uso de response
def cert_pfx_to_pem_file(pfx_base64):

    #Decodificar de base64
    pfx_data = base64.b64decode(pfx_base64.replace('\n', '').replace(' ', ''))
    
    # Cargar el PFX
    logging.info(f"Certificado PFX cargado")
    p12 = pkcs12.load_key_and_certificates(pfx_data, None)

    #Codificar PEM
    logging.info(f"Certificado y llave codificado en PEM")
    cert = p12[1].public_bytes(Encoding.PEM)
    key = p12[0].private_bytes(Encoding.PEM, PrivateFormat.TraditionalOpenSSL, NoEncryption())

    # Guardar temporalmente
    with tempfile.NamedTemporaryFile(delete=False) as cert_file, tempfile.NamedTemporaryFile(delete=False) as key_file:
        cert_file.write(cert)
        cert_file.flush()
        key_file.write(key)
        key_file.flush()
        yield cert_file.name, key_file.name

# Eliminar archivos (ignorar si no existe archivo)
def remove_file(filename):
    try:
        os.remove(filename)
    except OSError as e:
        if e.errno != errno.ENOENT:
            raise

#DEFs ############################################
#Obtener TOKEN
def  getToken(cert, headers, body, baseUrl):
    url = f"{baseUrl}administracion/auth/token"
    response = requests.post(url, headers=headers, json=body, cert=cert)
    if response.status_code != 200:
        logging.error(f"Error de Token: {response.status_code} - {response.text}")
        raise Exception(f"Error: {response.status_code} - {response.text}")
    else:
        logging.info(f"Token obtenido: {response.headers['Set-Cookie']}")
        return response.headers['Set-Cookie']

#Enviar Consulta POST Persona Natural Extendida
def consultaPersonaNaturalExtendida(files, headers, cert, historico, baseUrl, token):
    headers["Cookie"] = token
    url = f"{baseUrl}consultas/masivas/extendida/natural"
    data = {'nombreConsulta': 'Consulta Extendida Personas Naturales','historico': historico}
    response = requests.post(url, files=files, data=data, headers=headers,cert=cert)
    if response.status_code != 200:
        logging.error(f"Error: API request fallo con codigo {response.status_code}")
        adf_output_text = f"Error: {response.status_code} - {response.text}"
        raise Exception(f"Error: {response.status_code} - {response.text}")
    else:
        return response

#Obtener Respuesta GET Persona Natural Extendida
def respuestaPersonaNaturalExtendida(headers, cert, queryId, baseUrl, token, outputBlob):
    headers["Cookie"] = token
    headers["queryId"] = queryId
    headers["Content-Type"] = "application/zip"
    
    url = f"{baseUrl}consultas/masivas/extendida/natural/{queryId}"
    response = requests.get(url, headers=headers,cert=cert)
    chunk_size=65536

    if response.status_code == 200:
        outputFilePath = f"/dbfs/tmp/{outputBlob}.zip" 
       
        with open(outputFilePath, "wb") as f:
            for chunk in response.iter_content(chunk_size=chunk_size):
                if chunk: 
                    f.write(chunk)
        #Cargar archivo descargado local a storage Azure
        blob_service_client = BlobServiceClient.from_connection_string(blob_connection_string )
        output_blob_client = blob_service_client.get_blob_client(container=output_container_name, blob=f"{outputBlob}.zip")
        local_output_file_path = outputFilePath
        
        with open(local_output_file_path, "rb") as data:
            output_blob_client.upload_blob(data, overwrite=True)
        
        logging.info(f"Archivo descargado OK: {outputFilePath}")
        remove_file(outputFilePath)
        
        return response
    else:
        logging.error(f"Error: API request fallo con codigo {response.status_code}")
        raise Exception(f"Error: {response.status_code}")
    return response
# FIN DEFs #############################################

# Leer variables desde Azure Data Factory
pfx_base64 = dbutils.widgets.get("adf_input_pfx_base_64")
api_tenant = dbutils.widgets.get("adf_tenant")
api_email = dbutils.widgets.get("adf_email")
api_email_password = dbutils.widgets.get("adf_email_password")
api_client_id = dbutils.widgets.get("adf_client_id")
api_client_secret = dbutils.widgets.get("adf_client_secret")
blob_connection_string = dbutils.widgets.get("adf_input_connection_string")
input_container_name = dbutils.widgets.get("adf_input_container_name")
output_container_name = dbutils.widgets.get("adf_output_container_name")
historico = dbutils.widgets.get("adf_consulta_historica")
queryId = dbutils.widgets.get("adf_query_id")
baseUrl = dbutils.widgets.get("adf_base_url")
inputCSVName = dbutils.widgets.get("adf_input_request_blob_name")
outputCSVName = dbutils.widgets.get("adf_output_response_blob_name")

#Construir BODY y HEADER comunes a todas las API expuestas
headers = {
    "Client-Id": api_client_id,
    "Client-Secret": api_client_secret
    }
body = {
    "tenant": api_tenant,
    "email": api_email,
    "password": api_email_password
    }

# Verificar directorio de salida temporal en filesystem local de Databricks
local_dir_path = "/dbfs/tmp/"
os.makedirs(local_dir_path, exist_ok=True)

try:
    #Se recibe un nombre de archivo para enviar a ACH-SOI
    if inputCSVName:
        #Copiar archivo desde blobstorage de Azure a storage local databricks
        localInputCSVPath = f"/dbfs/tmp/{inputCSVName}"
        blob_service_client = BlobServiceClient.from_connection_string(blob_connection_string )
        blob_client = blob_service_client.get_blob_client(container=input_container_name, blob=inputCSVName)

        with open(localInputCSVPath, "wb") as download_file:
            downloadStream = blob_client.download_blob()
            for chunk in downloadStream.chunks():
                download_file.write(chunk)
        
        #Certificado y Consumir la API indicada
        with cert_pfx_to_pem_file(pfx_base64) as cert:
            #Obtener TOKEN con el certificado
            token=getToken(cert, headers, body, baseUrl)

            with open(localInputCSVPath, "rb") as file:
                files = {'Archivo': (inputCSVName, file, "text/csv")}
                response = consultaPersonaNaturalExtendida(files, headers , cert, historico, baseUrl, token)
                obj = json.loads(response.text)
                adf_output_text = obj
        
        remove_file(localInputCSVPath)
            

    #Se recibe un ID de request para obtener archivo desde ACH-SOI
    elif queryId:
        #Certificado y Consumir la API indicada
        with cert_pfx_to_pem_file(pfx_base64) as cert:
            #Obtener TOKEN con el certificado
            token=getToken(cert,headers,body,baseUrl)
            #Peticion GET para obtener el resultado
            response = respuestaPersonaNaturalExtendida(headers, cert, queryId, baseUrl, token, outputCSVName)
            
            response_dict = {"estado": f"{response.status_code}"}
            adf_output_text = json.dumps(response_dict)
            #adf_output_text = response.status_code 

except Exception as e:
    logging.error(f"Error inesperado: {e}")
    error_dict = {"estado": f"Error inesperado: {e}"}
    adf_output_text = json.dumps(error_dict)

finally:
    dbutils.notebook.exit(adf_output_text)
