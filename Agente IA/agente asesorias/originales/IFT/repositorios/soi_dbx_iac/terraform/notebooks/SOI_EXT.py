# Databricks notebook source Anterior
import ast
from datetime import datetime
import requests
import os

import pandas as pd

from azure.storage.blob import BlobServiceClient
from azure.cosmos import CosmosClient

def get_access_token():
    url = os.environ["ACCESS_TOKEN_OAUTH_URL"]
    headers = {
        "Content-Type": os.environ["ACCESS_TOKEN_CONTENT_TYPE"],
        "Cookie": os.environ["ACCESS_TOKEN_COOKIE"]
    }
    data = {
        "grant_type": "client_credentials",
        "client_id": os.environ["ACCESS_TOKEN_CLIENT_ID"],
        "scope": os.environ["ACCESS_TOKEN_SCOPE"],
        "client_secret": os.environ["API_CLIENT_ACCESS_TOKEN"]
    }

    try:
        response = requests.post(url, headers=headers, data=data)
        response.raise_for_status()  # Check for any error in the response

        # Assuming the API returns JSON data
        access_token = response.json().get('access_token')
        print(access_token)
        return access_token
    except requests.exceptions.RequestException as e:
        print(f"Error occurred: {e}")
        return None


def data_blob():
    # Conexión al contenedor de blobs
    storage_service_client = BlobServiceClient.from_connection_string(os.environ["STORAGE_CLIENT"])

    # Nombre del archivo y ruta en el contenedor
    container_name_provider_send = os.environ["CONTAINER_NAME"]
    data = os.environ["CONTAINER_DATA"]

    # Obtener una referencia al blob
    blob_client = storage_service_client.get_blob_client(container=container_name_provider_send, blob=data)

    # Descargar el contenido del blob
    infor = blob_client.download_blob().readall()
    infor = infor.decode('UTF-8')

    infor = infor.replace("\n",",")
    split_data = infor.split(",")

    return split_data

data_blob = data_blob()

print (data_blob)


def call_api (Num_doc, Doc_type, access_token):

    # Url y Path a consumir  
    url = data_blob[0]
    access_token = str ('Bearer '+access_token)
    
    headers = { 'X-Channel': 'TC Digital', 'X-CompanyId': '0023','X-GovIssueIdentType': 'CC',
    'X-IdentSerialNum': '1','X-RqUID': '20210715155700','Content-Type': 'application/json', 'Authorization' : access_token}
    
    # Body de la petición
    payload = {"BankInfo": {"BankId": "0023"},"Channel": "TC Digital",
    "ClientDt": "2023-05-05T20:21:34.3257864Z","IPAddr": "",
    "RqUID": os.environ["API_RQUID"],"UserId": {"CustIdNum": Num_doc,"CustIdType": Doc_type }}
    
    # llamada a la API
    response = requests.post(url, headers=headers, json=payload)

    #print (response.json())
    
    if response.status_code == 200:
        data = response.json()
        if data['serverStatusCode'] == 200:
            return data
    else:
        print("Error:", response.status_code)


# Conexión al contenedor de blobs
storage_service_client = BlobServiceClient.from_connection_string(os.environ["STORAGE_CLIENT"])

# Nombre del archivo y ruta en el contenedor
Container_name = os.environ["CONTAINER_NAME"]
data = data_blob[2] 

# Obtener una referencia al blob
blob_client = storage_service_client.get_blob_client(container=Container_name, blob=data)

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
df = df.drop([0],axis=0)

df = df.drop(['FechaMinSegSocial'], axis=1)

ids= df["CEDULA"].value_counts().index
typo = df["TipoId"].value_counts().index

access_token = get_access_token()

for id_num in ids:
    for doc_type in typo:
        person_data = call_api (id_num, doc_type, access_token)
        if person_data is not None:
            person = person_data["person"]
            person_id = person[0]
            id_full = person_id["typeDocument"]+"-"+person_id["numberDocument"]

            #print (person)

            # Envio Información a Cosmos
            try :
                client = CosmosClient(os.environ["COSMOS_DB_ENDPOINT"], credential=os.environ["COSMOS_DB_KEY"])
                database = client.get_database_client(os.environ["COSMOS_DB_NAME"])
                container = database.get_container_client(os.environ["COSMOS_DB_CONTAINER_NAME"])

                # Datetime de ingesta
                iso_date = datetime.now().replace(microsecond=0).isoformat()
                container.upsert_item({'id': id_full, 'expDt':iso_date, 'person' : person})
                print("Se guardan datos:"+id_full)

            except :
                print("Error guardando datos") 
                pass

