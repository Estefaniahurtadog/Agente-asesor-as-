# Databricks notebook source Anterior
import json
import ast
import collections
import collections.abc
import os

from pydocumentdb import document_client
import pydocumentdb.errors as errors
import pandas as pd

from azure.storage.blob import BlobServiceClient, BlobClient, ContainerClient

def data_blob_file():
    # Conexión al contenedor de blobs
    storage_service_client = BlobServiceClient.from_connection_string(os.environ["STORAGE_CLIENT"])

    # Nombre del archivo y ruta en el contenedor
    container_name_provider_send = os.environ["SOI_INT_CONT_NAME"]
    data = os.environ["SOI_INT_CONT_DATA"]

    # Obtener una referencia al blob
    blob_client = storage_service_client.get_blob_client(container=container_name_provider_send, blob=data)

    # Descargar el contenido del blob
    infor = blob_client.download_blob().readall()
    infor = infor.decode('UTF-8')

    infor = infor.replace("\n",",")
    split_data = infor.split(",")

    return split_data

def data_blob():
    # Conexión al contenedor de blobs
    storage_service_client = BlobServiceClient.from_connection_string(os.environ["STORAGE_CLIENT"])

    # Nombre del archivo y ruta en el contenedor
    nombre_archivo = data_blob_file()
    data = nombre_archivo[1]
    container_name_provider_send = os.environ["SOI_INT_CONT_NAME_SEND"]

    # Obtener una referencia al blob
    blob_client = storage_service_client.get_blob_client(container=container_name_provider_send, blob=data)

    # Descargar el contenido del blob
    infor = blob_client.download_blob().readall()
    infor = infor.decode('UTF-8')

    infor = infor.replace("\n",",")
    split_data = infor.split(",")

    print (split_data)

def flatten_dict(dictionary):
    index_list = []
    value_list = []

    def flatten(inner_dict, outer_key=''):
        for key, value in inner_dict.items():
            new_key = outer_key + '.' + key if outer_key else key
            if isinstance(value, dict):
                flatten(value, new_key)
            elif isinstance(value, list):
                for i, item in enumerate(value):
                    flatten(item, new_key + f'[{i}]')
            else:
                index_list.append(new_key)
                if isinstance(value, (int, float)):
                    value_list.append(str(value))
                else:
                    value_list.append(value)

    flatten(dictionary)
    return index_list, value_list

def upload_file_to_blob(file_path, connection_string, container_name, blob_name):
    # Crear un cliente de servicio de blobs
    blob_service_client = BlobServiceClient.from_connection_string(connection_string)

    # Obtener una referencia al contenedor de blobs
    container_client = blob_service_client.get_container_client(container_name)

    # Crear un cliente de blob para el archivo
    blob_client = container_client.get_blob_client(blob_name)

    # Cargar el archivo al blob
    with open(file_path, "rb") as data:
        blob_client.upload_blob(data)


nombre_archivo = data_blob_file()
data = nombre_archivo[1]

# Conexión al contenedor de blobs
storage_service_client = BlobServiceClient.from_connection_string(os.environ["STORAGE_CLIENT"])

# Nombre del archivo y ruta en el contenedor
container_name_provider_send = os.environ["SOI_INT_CONT_NAME_SEND"]

# Obtener una referencia al blob
blob_client = storage_service_client.get_blob_client(container=container_name_provider_send, blob=data)

# Descargar el contenido del blob
infor = blob_client.download_blob().readall()
infor = infor.decode('UTF-8')

data_limpia = " ".join(infor.split())
data_limpia = data_limpia.replace("|", ",")
pairs = data_limpia.split(' ')

lista_df = []

for i in pairs:
    split_data = i.split(",")
    lista_df.append(split_data)

df = pd.DataFrame(lista_df, columns = lista_df[0])
df = df.drop(['FechaMinSegSocial'], axis=1)
df = df.drop([0],axis=0)

ids= df["CEDULA"].value_counts().index
typo = df["TipoId"].value_counts().index

HOST = os.environ["COSMOS_DB_ENDPOINT"]
MASTER_KEY = os.environ["COSMOS_DB_KEY"]
DATABASE_ID = os.environ["COSMOS_DB_NAME"]
COLLECTION_ID = os.environ["COSMOS_DB_CONTAINER_NAME"]
client = document_client.DocumentClient(HOST, {'masterKey': MASTER_KEY})

datos = []

for id in ids:
    for ty in typo:
        # Consulta todos los documentos en una colección
        id= ("'"+ty+"-"+id+"'")
        query = f'SELECT * FROM c where c.id={id}'
        
        options = {'enableCrossPartitionQuery': True}
        try: 
            result = client.QueryDocuments(
                f"dbs/{DATABASE_ID}/colls/{COLLECTION_ID}", query, options)
            
            
            for i in result:

                valores_person = []
                
                # for item in i['person']:
                #     valores = [i['expDt']]
                #     for value in item.values():               
                #         if isinstance(value, dict):
                #             valores.extend(list(value.values()))
                #             print('aqui3')
                #             print(valores)
                #         else:
                #             valores.append(value)
                #             print('aqui4')
                #             print(valores)
                #     datos.append(valores)

                for item in i['person']:
                    valores = [i['expDt']]
                    for value in item.values():
                         valores = [item['contributor']['fullName'],item['contributor']['typeDocument'],item['contributor']['numberDocument'],item['contributor']['businessType'],item['contributor']['businessActivity'],item['contributor']['codeClass']
                                   ,item['contributor']['class'],item['contributor']['codeType'],item['contributor']['type'],item['typeDocument'],item['numberDocument'],item['firstName'],item['middleName'],item['lastName'],item['secondLastName']
                                   ,item['contributor']['establishDt'],item['contributor']['codeType'],item['contributor']['typeContributing'],item['contributor']['codeTypeTemplate'],item['contributor']['typeTemplate'],item['contributor']['income']
                                   ,item['contributor']['curAmt'],item['contributor']['amt'],item['contributor']['basePensionContribution'],item['contributor']['baseHealthContribution'],item['contributor']['baseSubsidyContribution']]
                    datos.append(valores)


        except Exception as e :
            print (str(e))


salida = nombre_archivo[2]

cabeceras = ['Razón social Aportante','Tipo de documento Aportante','Número de documento Aportante','Código actividad económica Aportante','Descripción actividad económica Aportante','Código clase Aportante','Descripción clase Aportante','Código tipo Aportante','Descripción tipo Aportante','Tipo de documento Cotizante','Número de documento Cotizante','Primer nombre Cotizante','Segundo nombre Cotizante','Primer apellido Cotizante','Segundo apellido Cotizante','Periodo de cotización Cotizante','Código tipo Cotizante','Descripción tipo Cotizante','Código tipo planilla Cotizante','Descripción tipo planilla Cotizante','Novedades','Salario básico / Mesada pensional Cotizante','Salario integral cotizante','Ingreso base cotización pensión Cotizante','Ingreso base cotización salud cotizante','Ingreso base cotización caja de compensación Cotizante']


with open(salida, 'w') as archivo:
        # Une todos los elementos de la lista en una sola cadena separada por "|"
        linea = '|'.join(cabeceras)
        # Escribe la línea en el archivo
        archivo.write(linea + '\n')


# Cargar las contenido al archivo
with open(salida, 'a') as archivo:
    # Itera sobre cada lista en la lista de listas
    for sublista in datos:
        sublista = [str(elemento) for elemento in sublista]
        
        # Une los elementos de la sublista en una sola cadena separada por "|"
        linea = '|'.join(sublista)
        # Escribe la línea en el archivo
        archivo.write(linea + '\n')
    archivo.close()

# Definir los detalles de conexión y los nombres de contenedor y blob
connection_string = os.environ["STORAGE_CLIENT"]
container_name = os.environ["SOI_INT_ENCRYPT"]

#Limpieza de Archivos Insumo
delete_blob_container_validating  = os.environ["SOI_INT_CONT_NAME_SEND"]
delete_blob_container_provider_send  = os.environ["SOI_INT_CONT_NAME"]

# Crear una instancia del cliente de servicio Blob
cliente_blob = BlobServiceClient.from_connection_string(connection_string)
# Obtener una referencia al contenedor send
contenedor_send = cliente_blob.get_container_client(delete_blob_container_provider_send)
# Obtener una referencia al contenedor validating
contenedor_validating = cliente_blob.get_container_client(delete_blob_container_validating)

# Eliminar el archivo del contenedor send (insumo de SOI_EXT)
contenedor_send.delete_blob(salida)
# Eliminar el archivo del contenedor validating (insumo de SOI_INT)
contenedor_validating.delete_blob(data)

try: 
    upload_file_to_blob(salida, connection_string, container_name, salida)
except:
    # Crear una instancia del cliente de servicio Blob
    cliente_blob = BlobServiceClient.from_connection_string(connection_string)

    # Obtener una referencia al contenedor
    contenedor = cliente_blob.get_container_client(container_name)

    # Eliminar el archivo del contenedor
    contenedor.delete_blob(salida)

    # Cargar archivo despues de eliminarlo
    upload_file_to_blob(salida, connection_string, container_name, salida)
    
