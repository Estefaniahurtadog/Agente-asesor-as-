'''
Cliente SFTP usando librerias paramiko y azure-storage-blob
desde Azure Data Factory
'''
from azure.storage.blob import BlobServiceClient
import paramiko
import logging
import os
import errno

# Funcion eliminar (ignorar si no existe archivo)
def remove_file(filename):
    try:
        os.remove(filename)
    except OSError as e:
        if e.errno != errno.ENOENT:
            raise 

# Inicializar logger
logger = logging.getLogger()
logger.setLevel(logging.INFO)

#Objeto de salida hacia Azure Data Factory
adf_output_text=''

try:
    # Leer variables desde Azure Data Factory
    sftp_hostname = dbutils.widgets.get("adf_sftp_hostname")
    sftp_port = dbutils.widgets.get("adf_sftp_port")
    sftp_username = dbutils.widgets.get("adf_sftp_username")
    sftp_password = dbutils.widgets.get("adf_sftp_password")
    sftp_operation = dbutils.widgets.get("adf_sftp_operation")
    sftp_folder = dbutils.widgets.get("adf_sftp_folder")
    sftp_operation_file = dbutils.widgets.get("adf_sftp_operation_file")
    blob_container_name = dbutils.widgets.get("adf_sftp_blob_container_name")
    blob_connection_string = dbutils.widgets.get("adf_blob_connection_string")
    
    # Archivo en el filesystem local para entrada o salida
    local_file_path = f"/dbfs/tmp/{sftp_operation_file}"

    # Verificar directorio de salida en filesystem local de Databricks
    local_dir_path = "/dbfs/tmp/"
    os.makedirs(local_dir_path, exist_ok=True)
    
    # Inicializar cliente SSH
    ssh_client = paramiko.SSHClient()
    #Añadir la llave del host Aportes automaticamente (verificar nivel de confianza en Prod)
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    # Conexion al servidor SFTP
    logging.info(f"Intentando conectar al servidor SFTP: {sftp_hostname}:{sftp_port}")
    ssh_client.connect(sftp_hostname, port=sftp_port, username=sftp_username, password=sftp_password)
    logging.info("Conexion SSH creada exitosamente")

    # Crear sesion SFTP
    sftp_client = ssh_client.open_sftp()
    logging.info("Sesion SFTP iniciada exitosamente")

    #Operacion Listar
    if sftp_operation == "list":
        # Listar archivos y directorios en el directorio remoto
        try:
            adf_output_text = sftp_client.listdir(sftp_folder)
            logging.info(f"Listado existoso de directorio SFTP'{sftp_folder}': {adf_output_text}")

        except Exception as e:
            logging.error(f"No se pudo listar directorio en el servidor SFTP: {e}")
            adf_output_text = f"Conexion SFTP fallo al listar directorios: {e}"

    elif sftp_operation == "get":
        try:
            # Descargar un archivo desde el servidor SFTP
            sftp_client.get(sftp_folder + sftp_operation_file, local_file_path)
            logging.info(f"Descarga exitosa de '{sftp_folder + sftp_operation_file}' a '{local_file_path}'")
            
            #Copiar el archivo descargadado al blobstorage Azure
            blob_service_client = BlobServiceClient.from_connection_string(blob_connection_string)

            output_blob_client = blob_service_client.get_blob_client(container=blob_container_name, blob=sftp_operation_file)
            with open(local_file_path, "rb") as data:
                output_blob_client.upload_blob(data, overwrite=True)
            
            #Eliminar el archivo descargado del filesystem local
            remove_file(local_file_path)
            logging.info(f"Archivo '{sftp_operation_file}' copiado exitosamente al blobstorage: {blob_container_name}")

        except Exception as e:
            logging.error(f"Fallo al descargar archivo desde el servidor SFTP: {e}")
    
    elif sftp_operation == "put":
        # Subir un archivo al servidor SFTP
        try:
            #Copia del archivo del blobstorage al filesystem local
            blob_service_client = BlobServiceClient.from_connection_string(blob_connection_string)
            blob_client = blob_service_client.get_blob_client(container=blob_container_name, blob=sftp_operation_file)
            with open(local_file_path, "wb") as download_file:
                download_stream = blob_client.download_blob()
                for chunk in download_stream.chunks():
                    download_file.write(chunk)
            logging.info(f"Archivo '{sftp_operation_file}' copiado exitosamente a ruta local: {local_file_path}")
            
            #Envio de archivo a servidor SFTP
            sftp_client.put(local_file_path, sftp_folder + sftp_operation_file)
            logging.info(f"Subida SFTP exitosa '{local_file_path}' a '{sftp_folder + sftp_operation_file}'")
            
            #Eliminar archivo del filesystem local
            remove_file(local_file_path)

        except Exception as e:
            logging.error(f"Fallo al subir archivo al servidor SFTP: {e}")
    
    elif sftp_operation == "delete":
        try:
            sftp_client.remove(sftp_folder + sftp_operation_file)
            logging.info(f"Archivo '{sftp_operation_file}' borrado exitosamente del servidor SFTP: {sftp_folder}")

        except Exception as e:
            logging.error(f"Fallo al eliminar archivo en el servidor SFTP: {e}")


except paramiko.AuthenticationException:
    logging.error("Error de autenticacion SFTP, verifique credenciales")
    adf_output_text="Error de conexion SFTP: Error de autenticacion"

except paramiko.SSHException as e:
    logging.error(f"Error de conexion SSH: {e}")
    adf_output_text=f"Error de conexion SFTP: Error SSH - {e}"

except Exception as e:
    logging.error(f"Error inesperado: {e}")
    adf_output_text=f"Error inesperado en la conexion SFTP - {e}"
    
finally:
    # Cerrar conexiones SFTP y SSH
    if 'sftp_client' in locals() and sftp_client:
        sftp_client.close()
        logging.info("Cliente SFTP cerrado")
    if 'ssh_client' in locals() and ssh_client:
        ssh_client.close()
        logging.info("Cliente SSH cerrado")
    #Retornar mensaje de lo ejecutado a Azure Data Factory - Elimina la consola anterior al ser una excepcion el "retorno"
    dbutils.notebook.exit(adf_output_text)