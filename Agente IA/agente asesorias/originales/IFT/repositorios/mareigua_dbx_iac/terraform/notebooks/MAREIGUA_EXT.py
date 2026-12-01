# Databricks notebook source
# Databricks notebook source
import ast
from datetime import datetime
import requests
import re
import os

import time
import timeit

from azure.storage.blob import BlobServiceClient
from azure.cosmos import CosmosClient

def get_access_token():
    url = os.environ["OAUTH_URL"]
    headers = {
        "Content-Type": os.environ["OAUTH_CONTENT_TYPE"],
        "Cookie": os.environ["OAUTH_COOKIE"]
    }

    data = {
        "grant_type": "client_credentials",
        "client_id": os.environ["OAUTH_CLIENT_ID"],
        "scope": os.environ["OAUTH_SCOPE"],
        "client_secret": os.environ["API_CLIENT_ACCESS_TOKEN"]
    }
    try:
        response = requests.post(url, headers=headers, data=data)
        response.raise_for_status()  # Check for any error in the response

        # Assuming the API returns JSON data
        access_token = response.json().get('access_token')
        return access_token
    except requests.exceptions.RequestException as e:
        #print(f"Error occurred: {e}")
        return None

###########################################################################################
# Data con URL, Path y demás para extracción de datos 
def data_blob():
    # Conexión al contenedor de blobs
    storage_service_client = BlobServiceClient.from_connection_string(os.environ["STORAGE_CLIENT"])

    # Nombre del archivo y ruta en el contenedor
    Container_name = os.environ["DATA_BLOB_CONTAINER_NAME"] 
    data = os.environ["DATA_BLOB_DATA"]

    # Obtener una referencia al blob
    blob_client = storage_service_client.get_blob_client(container=Container_name, blob=data)

    # Descargar el contenido del blob
    infor = blob_client.download_blob().readall()
    infor = infor.decode('UTF-8')

    infor = infor.replace("\n",",")
    split_data = infor.split(",")

    return split_data


URL = os.environ["COSMOS_DB_ENDPOINT"]
KEY = os.environ["COSMOS_DB_KEY"]
client = CosmosClient(URL, credential=KEY)
DATABASE_NAME = os.environ["COSMOS_DB_NAME"]
database = client.get_database_client(DATABASE_NAME)
CONTAINER_NAME = os.environ["COSMOS_DB_CONTAINER_NAME"]
container = database.get_container_client(CONTAINER_NAME)

data_cons = data_blob()
 
url = data_cons [0]+data_cons [1]
x_name = data_cons [2]
access_token = get_access_token()
access_token = str ('Bearer '+access_token)

# Cabeceras adicionales que deseas enviar
headers = {'X-RqUID': '123456', 'X-AppId': '426','X-Channel': 'TC Digital','X-CompanyId': '0023','X-Name': x_name, 'Authorization' : access_token}


# Realizar la solicitud GET con las cabeceras adicionales
response = requests.get(url,access_token, headers=headers)

data = response.text
#print (data) #############################################################################


# Comprobar el código de estado de la respuesta
if response.status_code == 200:
    # La solicitud fue exitosa
    data = response.text
        
    data = data.replace('\n', '|')
    data = data.replace(';', ',') 
    data = data.replace('Fecha_de_Consulta"', '"Fecha_de_Consulta"')
    data = data.replace('\r"', '')
    pairs = data.split("|")

    ind = pairs[0]
    ind = ind.split(",")

    clean_ind = []

    for palabra in ind:
        palabra_sin_r = palabra.replace('\r', '')
        clean_ind.append(palabra_sin_r)

    dict_clear_2 = []

    for i in range(1, len(pairs)):
        diccio = pairs[i]
        diccio = diccio.split(",")
        
        dict_clear = []
        
        for palabra in diccio:
            palabra_sin_r = palabra.replace('\r', '')
            dict_clear.append(palabra_sin_r)

        if dict_clear != ['']:
            dict_clear_2.append(dict_clear)

    for i in dict_clear_2:
        diccionario = dict(zip(clean_ind, i))

        # Datetime de ingesta
        iso_date = datetime.now().replace(microsecond=0).isoformat()

        # ID Ingesta en Cosmosdb
        id_unico =  diccionario["Tipo_de_Documento"]+"-"+diccionario["Numero_de_Documento"]


############################################################################
############### REVISAR LOS NOMBRES DE LA ESTRUCTURA FINAL #################
############################################################################

        estructura = {}
        estructura["Fecha_de_Consulta"] = diccionario["Fecha_de_Consulta"]

        
        dict_person = {}
        general_sumary = {}

        contributions_1 = {}
        contributions_2 = {}
        contributions_3 = {}
        contributions_4 = {}
        contributions_5 = {}
        contributions_6 = {}
        contributions_7 = {}
        contributions_8 = {}
        contributions_9 = {}
        contributions_10 = {}
        contributions_11 = {}
        contributions_12 = {}
        contributions_13 = {}
        contributions_14 = {}
        contributions_15 = {}
        contributions_16 = {}
        contributions_17 = {}
        contributions_18 = {}
        contributions_19 = {}
        contributions_20 = {}

        contributionPeriods_1 = {}
        contributionPeriods_2 = {}
        contributionPeriods_3 = {}
        contributionPeriods_4 = {}
        contributionPeriods_5 = {}
        contributionPeriods_6 = {}
        contributionPeriods_7 = {}
        contributionPeriods_8 = {}
        contributionPeriods_9 = {}
        contributionPeriods_10 = {}
        contributionPeriods_11 = {}
        contributionPeriods_12 = {}

        contributionPeriods_1_2 = {}
        contributionPeriods_2_2 = {}
        contributionPeriods_3_2 = {}
        contributionPeriods_4_2 = {}
        contributionPeriods_5_2 = {}
        contributionPeriods_6_2 = {}
        contributionPeriods_7_2 = {}
        contributionPeriods_8_2 = {}
        contributionPeriods_9_2 = {}
        contributionPeriods_10_2 = {}
        contributionPeriods_11_2 = {}
        contributionPeriods_12_2 = {}

        contributionPeriods_1_3 = {}
        contributionPeriods_2_3 = {}
        contributionPeriods_3_3 = {}
        contributionPeriods_4_3 = {}
        contributionPeriods_5_3 = {}
        contributionPeriods_6_3 = {}
        contributionPeriods_7_3 = {}
        contributionPeriods_8_3 = {}
        contributionPeriods_9_3 = {}
        contributionPeriods_10_3 = {}
        contributionPeriods_11_3 = {}
        contributionPeriods_12_3 = {}

        contributionPeriods_1_4 = {}
        contributionPeriods_2_4 = {}
        contributionPeriods_3_4 = {}
        contributionPeriods_4_4 = {}
        contributionPeriods_5_4 = {}
        contributionPeriods_6_4 = {}
        contributionPeriods_7_4 = {}
        contributionPeriods_8_4 = {}
        contributionPeriods_9_4 = {}
        contributionPeriods_10_4 = {}
        contributionPeriods_11_4 = {}
        contributionPeriods_12_4 = {}

        contributionPeriods_1_5 = {}
        contributionPeriods_2_5 = {}
        contributionPeriods_3_5 = {}
        contributionPeriods_4_5 = {}
        contributionPeriods_5_5 = {}
        contributionPeriods_6_5 = {}
        contributionPeriods_7_5 = {}
        contributionPeriods_8_5 = {}
        contributionPeriods_9_5 = {}
        contributionPeriods_10_5 = {}
        contributionPeriods_11_5 = {}
        contributionPeriods_12_5 = {}

        contributionPeriods_1_6 = {}
        contributionPeriods_2_6 = {}
        contributionPeriods_3_6 = {}
        contributionPeriods_4_6 = {}
        contributionPeriods_5_6 = {}
        contributionPeriods_6_6 = {}
        contributionPeriods_7_6 = {}
        contributionPeriods_8_6 = {}
        contributionPeriods_9_6 = {}
        contributionPeriods_10_6 = {}
        contributionPeriods_11_6 = {}
        contributionPeriods_12_6 = {}

        contributionPeriods_1_7 = {}
        contributionPeriods_2_7 = {}
        contributionPeriods_3_7 = {}
        contributionPeriods_4_7 = {}
        contributionPeriods_5_7 = {}
        contributionPeriods_6_7 = {}
        contributionPeriods_7_7 = {}
        contributionPeriods_8_7 = {}
        contributionPeriods_9_7 = {}
        contributionPeriods_10_7 = {}
        contributionPeriods_11_7 = {}
        contributionPeriods_12_7 = {}

        contributionPeriods_1_8 = {}
        contributionPeriods_2_8 = {}
        contributionPeriods_3_8 = {}
        contributionPeriods_4_8 = {}
        contributionPeriods_5_8 = {}
        contributionPeriods_6_8 = {}
        contributionPeriods_7_8 = {}
        contributionPeriods_8_8 = {}
        contributionPeriods_9_8 = {}
        contributionPeriods_10_8 = {}
        contributionPeriods_11_8 = {}
        contributionPeriods_12_8 = {}

        contributionPeriods_1_9 = {}
        contributionPeriods_2_9 = {}
        contributionPeriods_3_9 = {}
        contributionPeriods_4_9 = {}
        contributionPeriods_5_9 = {}
        contributionPeriods_6_9 = {}
        contributionPeriods_7_9 = {}
        contributionPeriods_8_9 = {}
        contributionPeriods_9_9 = {}
        contributionPeriods_10_9 = {}
        contributionPeriods_11_9 = {}
        contributionPeriods_12_9 = {}

        contributionPeriods_1_10 = {}
        contributionPeriods_2_10 = {}
        contributionPeriods_3_10 = {}
        contributionPeriods_4_10 = {}
        contributionPeriods_5_10 = {}
        contributionPeriods_6_10 = {}
        contributionPeriods_7_10 = {}
        contributionPeriods_8_10 = {}
        contributionPeriods_9_10 = {}
        contributionPeriods_10_10 = {}
        contributionPeriods_11_10 = {}
        contributionPeriods_12_10 = {}

        contributionPeriods_1_11 = {}
        contributionPeriods_2_11 = {}
        contributionPeriods_3_11 = {}
        contributionPeriods_4_11 = {}
        contributionPeriods_5_11 = {}
        contributionPeriods_6_11 = {}
        contributionPeriods_7_11 = {}
        contributionPeriods_8_11 = {}
        contributionPeriods_9_11 = {}
        contributionPeriods_10_11 = {}
        contributionPeriods_11_11 = {}
        contributionPeriods_12_11 = {}

        contributionPeriods_1_12 = {}
        contributionPeriods_2_12 = {}
        contributionPeriods_3_12 = {}
        contributionPeriods_4_12 = {}
        contributionPeriods_5_12 = {}
        contributionPeriods_6_12 = {}
        contributionPeriods_7_12 = {}
        contributionPeriods_8_12 = {}
        contributionPeriods_9_12 = {}
        contributionPeriods_10_12 = {}
        contributionPeriods_11_12 = {}
        contributionPeriods_12_12 = {}

        contributionPeriods_1_13 = {}
        contributionPeriods_2_13 = {}
        contributionPeriods_3_13 = {}
        contributionPeriods_4_13 = {}
        contributionPeriods_5_13 = {}
        contributionPeriods_6_13 = {}
        contributionPeriods_7_13 = {}
        contributionPeriods_8_13 = {}
        contributionPeriods_9_13 = {}
        contributionPeriods_10_13 = {}
        contributionPeriods_11_13 = {}
        contributionPeriods_12_13 = {}

        contributionPeriods_1_14 = {}
        contributionPeriods_2_14 = {}
        contributionPeriods_3_14 = {}
        contributionPeriods_4_14 = {}
        contributionPeriods_5_14 = {}
        contributionPeriods_6_14 = {}
        contributionPeriods_7_14 = {}
        contributionPeriods_8_14 = {}
        contributionPeriods_9_14 = {}
        contributionPeriods_10_14 = {}
        contributionPeriods_11_14 = {}
        contributionPeriods_12_14 = {}

        contributionPeriods_1_15 = {}
        contributionPeriods_2_15 = {}
        contributionPeriods_3_15 = {}
        contributionPeriods_4_15 = {}
        contributionPeriods_5_15 = {}
        contributionPeriods_6_15 = {}
        contributionPeriods_7_15 = {}
        contributionPeriods_8_15 = {}
        contributionPeriods_9_15 = {}
        contributionPeriods_10_15 = {}
        contributionPeriods_11_15 = {}
        contributionPeriods_12_15 = {}

        contributionPeriods_1_16 = {}
        contributionPeriods_2_16 = {}
        contributionPeriods_3_16 = {}
        contributionPeriods_4_16 = {}
        contributionPeriods_5_16 = {}
        contributionPeriods_6_16 = {}
        contributionPeriods_7_16 = {}
        contributionPeriods_8_16 = {}
        contributionPeriods_9_16 = {}
        contributionPeriods_10_16 = {}
        contributionPeriods_11_16 = {}
        contributionPeriods_12_16 = {}                

        contributionPeriods_1_17 = {}
        contributionPeriods_2_17 = {}
        contributionPeriods_3_17 = {}
        contributionPeriods_4_17 = {}
        contributionPeriods_5_17 = {}
        contributionPeriods_6_17 = {}
        contributionPeriods_7_17 = {}
        contributionPeriods_8_17 = {}
        contributionPeriods_9_17 = {}
        contributionPeriods_10_17 = {}
        contributionPeriods_11_17 = {}
        contributionPeriods_12_17 = {}

        contributionPeriods_1_18 = {}
        contributionPeriods_2_18 = {}
        contributionPeriods_3_18 = {}
        contributionPeriods_4_18 = {}
        contributionPeriods_5_18 = {}
        contributionPeriods_6_18 = {}
        contributionPeriods_7_18 = {}
        contributionPeriods_8_18 = {}
        contributionPeriods_9_18 = {}
        contributionPeriods_10_18 = {}
        contributionPeriods_11_18 = {}
        contributionPeriods_12_18 = {}

        contributionPeriods_1_19 = {}
        contributionPeriods_2_19 = {}
        contributionPeriods_3_19 = {}
        contributionPeriods_4_19 = {}
        contributionPeriods_5_19 = {}
        contributionPeriods_6_19 = {}
        contributionPeriods_7_19 = {}
        contributionPeriods_8_19 = {}
        contributionPeriods_9_19 = {}
        contributionPeriods_10_19 = {}
        contributionPeriods_11_19 = {}
        contributionPeriods_12_19 = {}        

        contributionPeriods_1_20 = {}
        contributionPeriods_2_20 = {}
        contributionPeriods_3_20 = {}
        contributionPeriods_4_20 = {}
        contributionPeriods_5_20 = {}
        contributionPeriods_6_20 = {}
        contributionPeriods_7_20 = {}
        contributionPeriods_8_20 = {}
        contributionPeriods_9_20 = {}
        contributionPeriods_10_20 = {}
        contributionPeriods_11_20 = {}
        contributionPeriods_12_20 = {}

        contributions = []


        for i in diccionario:
            #estructura de person
            if i == "Id_Consulta":
                dict_person["queryId"] = diccionario[i]
            if i == "Respuesta":
                dict_person["response"] = diccionario[i]
            if i == "Tipo_de_Documento":
                dict_person["typeDocument"] = diccionario[i]
            if i == "Numero_de_Documento":
                dict_person["numberDocument"] = diccionario[i]
            if i == "Primer_Nombre":
                dict_person["firstName"] = diccionario[i]
            if i == "Segundo_Nombre":
                dict_person["middleName"] = diccionario[i]
            if i == "Primer_Apellido":
                dict_person["lastName"] = diccionario[i]
            if i == "Segundo_Apellido":
                dict_person["secondLastName"] = diccionario[i]
            if i == "EPS":
                dict_person["EPSName"] = diccionario[i]
            if i == "AFP":
                dict_person["AFPName"] = diccionario[i]
            
            #estructura de person.general_sumary
            if i == "Promedio_Ingresos_del_cotizante":
                general_sumary["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_cotizante":
                general_sumary["mediamCurAmt"] = diccionario[i]
            if i == "Desviacion_estandar":
                general_sumary["standardDeviation"] = diccionario[i]
            if i == "Ingreso_minimo_del_cotizante":
                general_sumary["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_cotizante":
                general_sumary["max"] = diccionario[i]
            if i == "Pendiente_de_ingresos":
                general_sumary["slope"] = diccionario[i]
            if i == "Tendencia_de_ingresos":
                general_sumary["tendency"] = diccionario[i]
            if i == "Meses_continuidad":
                general_sumary["monthCount"] = diccionario[i]
            if i == "Cantidad_fuentes_de_ingreso":
                general_sumary["contributorsCount"] = diccionario[i]
            if i == "Percentil_general":
                general_sumary["overallPercentile"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 1 #################################################
#######################################################################################################

            #estructura de person.contributions_1
            if i == "Tipo_de_documento_del_empleador_1": #puede estar hasta 20 veces
                contributions_1["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_1":
                contributions_1["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_1":
                contributions_1["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_1":
                contributions_1["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_1":
                contributions_1["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_1":
                contributions_1["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_1":
                contributions_1["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_1":
                contributions_1["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_1":
                contributions_1["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_1":
                contributions_1["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_1":
                contributions_1["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_1":
                contributions_1["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_1":
                contributions_1["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_1":
                contributions_1["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_1":
                contributions_1["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_1":
                contributions_1["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_1":
                contributions_1["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_1":
                contributions_1["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_1":
                contributions_1["max"] = diccionario[i]
            #estructura de person.contributionPeriods_1
            if i == "Ingresos_Pago_1_1":
                contributionPeriods_1["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_1":
                contributionPeriods_1["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_1":
                contributionPeriods_1["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_1":
                contributionPeriods_1["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2
            if i == "Ingresos_Pago_2_1":
                contributionPeriods_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_1":
                contributionPeriods_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_1":
                contributionPeriods_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_1":
                contributionPeriods_2["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3
            if i == "Ingresos_Pago_3_1":
                contributionPeriods_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_1":
                contributionPeriods_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_1":
                contributionPeriods_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_1":
                contributionPeriods_3["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4
            if i == "Ingresos_Pago_4_1":
                contributionPeriods_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_1":
                contributionPeriods_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_1":
                contributionPeriods_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_1":
                contributionPeriods_4["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5
            if i == "Ingresos_Pago_5_1":
                contributionPeriods_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_1":
                contributionPeriods_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_1":
                contributionPeriods_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_1":
                contributionPeriods_5["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6
            if i == "Ingresos_Pago_6_1":
                contributionPeriods_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_1":
                contributionPeriods_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_1":
                contributionPeriods_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_1":
                contributionPeriods_6["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7
            if i == "Ingresos_Pago_7_1":
                contributionPeriods_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_1":
                contributionPeriods_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_1":
                contributionPeriods_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_1":
                contributionPeriods_7["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8
            if i == "Ingresos_Pago_8_1":
                contributionPeriods_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_1":
                contributionPeriods_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_1":
                contributionPeriods_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_1":
                contributionPeriods_8["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9
            if i == "Ingresos_Pago_9_1":
                contributionPeriods_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_1":
                contributionPeriods_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_1":
                contributionPeriods_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_1":
                contributionPeriods_9["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10
            if i == "Ingresos_Pago_10_1":
                contributionPeriods_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_1":
                contributionPeriods_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_1":
                contributionPeriods_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_1":
                contributionPeriods_10["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11
            if i == "Ingresos_Pago_11_1":
                contributionPeriods_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_1":
                contributionPeriods_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_1":
                contributionPeriods_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_1":
                contributionPeriods_11["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_12
            if i == "Ingresos_Pago_12_1":
                contributionPeriods_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_1":
                contributionPeriods_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_1":
                contributionPeriods_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_1":
                contributionPeriods_12["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 2 #################################################
#######################################################################################################


            #estructura de person.contributions_2
            if i == "Tipo_de_documento_del_empleador_2": #puede estar hasta 20 veces
                contributions_2["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_2":
                contributions_2["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_2":
                contributions_2["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_2":
                contributions_2["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_2":
                contributions_2["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_2":
                contributions_2["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_2":
                contributions_2["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_2":
                contributions_2["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_2":
                contributions_2["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_2":
                contributions_2["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_2":
                contributions_2["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_2":
                contributions_2["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_2":
                contributions_2["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_2":
                contributions_2["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_2":
                contributions_2["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_2":
                contributions_2["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_2":
                contributions_2["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_2":
                contributions_2["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_2":
                contributions_2["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_2
            if i == "Ingresos_Pago_1_2":
                contributionPeriods_1_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_2":
                contributionPeriods_1_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_2":
                contributionPeriods_1_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_2":
                contributionPeriods_1_2["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_2
            if i == "Ingresos_Pago_2_2":
                contributionPeriods_2_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_2":
                contributionPeriods_2_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_2":
                contributionPeriods_2_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_2":
                contributionPeriods_2_2["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_2
            if i == "Ingresos_Pago_3_2":
                contributionPeriods_3_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_2":
                contributionPeriods_3_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_2":
                contributionPeriods_3_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_2":
                contributionPeriods_3_2["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_2
            if i == "Ingresos_Pago_4_2":
                contributionPeriods_4_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_2":
                contributionPeriods_4_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_2":
                contributionPeriods_4_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_2":
                contributionPeriods_4_2["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_2
            if i == "Ingresos_Pago_5_2":
                contributionPeriods_5_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_2":
                contributionPeriods_5_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_2":
                contributionPeriods_5_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_2":
                contributionPeriods_5_2["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_2
            if i == "Ingresos_Pago_6_2":
                contributionPeriods_6_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_2":
                contributionPeriods_6_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_2":
                contributionPeriods_6_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_2":
                contributionPeriods_6_2["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_2
            if i == "Ingresos_Pago_7_2":
                contributionPeriods_7_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_2":
                contributionPeriods_7_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_2":
                contributionPeriods_7_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_2":
                contributionPeriods_7_2["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_2
            if i == "Ingresos_Pago_8_2":
                contributionPeriods_8_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_2":
                contributionPeriods_8_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_2":
                contributionPeriods_8_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_2":
                contributionPeriods_8_2["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_2
            if i == "Ingresos_Pago_9_2":
                contributionPeriods_9_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_2":
                contributionPeriods_9_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_2":
                contributionPeriods_9_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_2":
                contributionPeriods_9_2["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_2
            if i == "Ingresos_Pago_10_2":
                contributionPeriods_10_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_2":
                contributionPeriods_10_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_2":
                contributionPeriods_10_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_2":
                contributionPeriods_10_2["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_2
            if i == "Ingresos_Pago_11_2":
                contributionPeriods_11_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_2":
                contributionPeriods_11_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_2":
                contributionPeriods_11_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_2":
                contributionPeriods_11_2["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_12_2
            if i == "Ingresos_Pago_12_2":
                contributionPeriods_12_2["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_2":
                contributionPeriods_12_2["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_2":
                contributionPeriods_12_2["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_2":
                contributionPeriods_12_2["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 3 #################################################
#######################################################################################################

            #estructura de person.contributions_3
            if i == "Tipo_de_documento_del_empleador_3": #puede estar hasta 20 veces
                contributions_3["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_3":
                contributions_3["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_3":
                contributions_3["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_3":
                contributions_3["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_3":
                contributions_3["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_3":
                contributions_3["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_3":
                contributions_3["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_3":
                contributions_3["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_3":
                contributions_3["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_3":
                contributions_3["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_3":
                contributions_3["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_3":
                contributions_3["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_3":
                contributions_3["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_3":
                contributions_3["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_3":
                contributions_3["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_3":
                contributions_3["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_3":
                contributions_3["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_3":
                contributions_3["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_3":
                contributions_3["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_3
            if i == "Ingresos_Pago_1_3":
                contributionPeriods_1_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_3":
                contributionPeriods_1_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_3":
                contributionPeriods_1_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_3":
                contributionPeriods_1_3["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_3
            if i == "Ingresos_Pago_2_3":
                contributionPeriods_2_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_3":
                contributionPeriods_2_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_3":
                contributionPeriods_2_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_3":
                contributionPeriods_2_3["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_3
            if i == "Ingresos_Pago_3_3":
                contributionPeriods_3_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_3":
                contributionPeriods_3_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_3":
                contributionPeriods_3_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_3":
                contributionPeriods_3_3["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_3
            if i == "Ingresos_Pago_4_3":
                contributionPeriods_4_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_3":
                contributionPeriods_4_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_3":
                contributionPeriods_4_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_3":
                contributionPeriods_4_3["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_3
            if i == "Ingresos_Pago_5_3":
                contributionPeriods_5_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_3":
                contributionPeriods_5_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_3":
                contributionPeriods_5_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_3":
                contributionPeriods_5_3["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_3
            if i == "Ingresos_Pago_6_3":
                contributionPeriods_6_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_3":
                contributionPeriods_6_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_3":
                contributionPeriods_6_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_3":
                contributionPeriods_6_3["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_3
            if i == "Ingresos_Pago_7_3":
                contributionPeriods_7_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_3":
                contributionPeriods_7_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_3":
                contributionPeriods_7_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_3":
                contributionPeriods_7_3["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_3
            if i == "Ingresos_Pago_8_3":
                contributionPeriods_8_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_3":
                contributionPeriods_8_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_3":
                contributionPeriods_8_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_3":
                contributionPeriods_8_3["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_3
            if i == "Ingresos_Pago_9_3":
                contributionPeriods_9_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_3":
                contributionPeriods_9_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_3":
                contributionPeriods_9_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_3":
                contributionPeriods_9_3["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_3
            if i == "Ingresos_Pago_10_3":
                contributionPeriods_10_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_3":
                contributionPeriods_10_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_3":
                contributionPeriods_10_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_3":
                contributionPeriods_10_3["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_3
            if i == "Ingresos_Pago_11_3":
                contributionPeriods_11_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_3":
                contributionPeriods_11_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_3":
                contributionPeriods_11_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_3":
                contributionPeriods_11_3["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_12_3
            if i == "Ingresos_Pago_12_3":
                contributionPeriods_12_3["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_3":
                contributionPeriods_12_3["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_3":
                contributionPeriods_12_3["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_3":
                contributionPeriods_12_3["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 4 #################################################
#######################################################################################################

            #estructura de person.contributions_4
            if i == "Tipo_de_documento_del_empleador_4": #puede estar hasta 20 veces
                contributions_4["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_4":
                contributions_4["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_4":
                contributions_4["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_4":
                contributions_4["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_4":
                contributions_4["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_4":
                contributions_4["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_4":
                contributions_4["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_4":
                contributions_4["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_4":
                contributions_4["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_4":
                contributions_4["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_4":
                contributions_4["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_4":
                contributions_4["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_4":
                contributions_4["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_4":
                contributions_4["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_4":
                contributions_4["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_4":
                contributions_4["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_4":
                contributions_4["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_4":
                contributions_4["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_4":
                contributions_4["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_4
            if i == "Ingresos_Pago_1_4":
                contributionPeriods_1_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_4":
                contributionPeriods_1_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_4":
                contributionPeriods_1_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_4":
                contributionPeriods_1_4["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_4
            if i == "Ingresos_Pago_2_4":
                contributionPeriods_2_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_4":
                contributionPeriods_2_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_4":
                contributionPeriods_2_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_4":
                contributionPeriods_2_4["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_4
            if i == "Ingresos_Pago_3_4":
                contributionPeriods_3_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_4":
                contributionPeriods_3_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_4":
                contributionPeriods_3_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_4":
                contributionPeriods_3_4["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_4
            if i == "Ingresos_Pago_4_4":
                contributionPeriods_4_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_4":
                contributionPeriods_4_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_4":
                contributionPeriods_4_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_4":
                contributionPeriods_4_4["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_4
            if i == "Ingresos_Pago_5_4":
                contributionPeriods_5_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_4":
                contributionPeriods_5_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_4":
                contributionPeriods_5_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_4":
                contributionPeriods_5_4["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_4
            if i == "Ingresos_Pago_6_4":
                contributionPeriods_6_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_4":
                contributionPeriods_6_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_4":
                contributionPeriods_6_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_4":
                contributionPeriods_6_4["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_4
            if i == "Ingresos_Pago_7_4":
                contributionPeriods_7_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_4":
                contributionPeriods_7_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_4":
                contributionPeriods_7_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_4":
                contributionPeriods_7_4["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_4
            if i == "Ingresos_Pago_8_4":
                contributionPeriods_8_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_4":
                contributionPeriods_8_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_4":
                contributionPeriods_8_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_4":
                contributionPeriods_8_4["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_4
            if i == "Ingresos_Pago_9_4":
                contributionPeriods_9_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_4":
                contributionPeriods_9_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_4":
                contributionPeriods_9_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_4":
                contributionPeriods_9_4["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_4
            if i == "Ingresos_Pago_10_4":
                contributionPeriods_10_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_4":
                contributionPeriods_10_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_4":
                contributionPeriods_10_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_4":
                contributionPeriods_10_4["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_4
            if i == "Ingresos_Pago_11_4":
                contributionPeriods_11_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_4":
                contributionPeriods_11_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_4":
                contributionPeriods_11_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_4":
                contributionPeriods_11_4["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_4
            if i == "Ingresos_Pago_12_4":
                contributionPeriods_12_4["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_4":
                contributionPeriods_12_4["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_4":
                contributionPeriods_12_4["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_4":
                contributionPeriods_12_4["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 5 #################################################
#######################################################################################################


            #estructura de person.contributions_5
            if i == "Tipo_de_documento_del_empleador_5": #puede estar hasta 20 veces
                contributions_5["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_5":
                contributions_5["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_5":
                contributions_5["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_5":
                contributions_5["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_5":
                contributions_5["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_5":
                contributions_5["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_5":
                contributions_5["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_5":
                contributions_5["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_5":
                contributions_5["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_5":
                contributions_5["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_5":
                contributions_5["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_5":
                contributions_5["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_5":
                contributions_5["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_5":
                contributions_5["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_5":
                contributions_5["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_5":
                contributions_5["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_5":
                contributions_5["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_5":
                contributions_5["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_5":
                contributions_5["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_5
            if i == "Ingresos_Pago_1_5":
                contributionPeriods_1_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_5":
                contributionPeriods_1_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_5":
                contributionPeriods_1_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_5":
                contributionPeriods_1_5["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_5
            if i == "Ingresos_Pago_2_5":
                contributionPeriods_2_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_5":
                contributionPeriods_2_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_5":
                contributionPeriods_2_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_5":
                contributionPeriods_2_5["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_5
            if i == "Ingresos_Pago_3_5":
                contributionPeriods_3_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_5":
                contributionPeriods_3_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_5":
                contributionPeriods_3_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_5":
                contributionPeriods_3_5["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_5
            if i == "Ingresos_Pago_4_5":
                contributionPeriods_4_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_5":
                contributionPeriods_4_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_5":
                contributionPeriods_4_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_5":
                contributionPeriods_4_5["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_5
            if i == "Ingresos_Pago_5_5":
                contributionPeriods_5_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_5":
                contributionPeriods_5_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_5":
                contributionPeriods_5_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_5":
                contributionPeriods_5_5["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_5
            if i == "Ingresos_Pago_6_5":
                contributionPeriods_6_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_5":
                contributionPeriods_6_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_5":
                contributionPeriods_6_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_5":
                contributionPeriods_6_5["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_5
            if i == "Ingresos_Pago_7_5":
                contributionPeriods_7_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_5":
                contributionPeriods_7_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_5":
                contributionPeriods_7_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_5":
                contributionPeriods_7_5["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_5
            if i == "Ingresos_Pago_8_5":
                contributionPeriods_8_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_5":
                contributionPeriods_8_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_5":
                contributionPeriods_8_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_5":
                contributionPeriods_8_5["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_5
            if i == "Ingresos_Pago_9_5":
                contributionPeriods_9_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_5":
                contributionPeriods_9_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_5":
                contributionPeriods_9_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_5":
                contributionPeriods_9_5["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_5
            if i == "Ingresos_Pago_10_5":
                contributionPeriods_10_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_5":
                contributionPeriods_10_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_5":
                contributionPeriods_10_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_5":
                contributionPeriods_10_5["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_5
            if i == "Ingresos_Pago_11_5":
                contributionPeriods_11_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_5":
                contributionPeriods_11_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_5":
                contributionPeriods_11_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_5":
                contributionPeriods_11_5["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_5
            if i == "Ingresos_Pago_12_5":
                contributionPeriods_12_5["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_5":
                contributionPeriods_12_5["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_5":
                contributionPeriods_12_5["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_5":
                contributionPeriods_12_5["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 6 #################################################
#######################################################################################################


            #estructura de person.contributions_6
            if i == "Tipo_de_documento_del_empleador_6": #puede estar hasta 20 veces
                contributions_6["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_6":
                contributions_6["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_6":
                contributions_6["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_6":
                contributions_6["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_6":
                contributions_6["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_6":
                contributions_6["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_6":
                contributions_6["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_6":
                contributions_6["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_6":
                contributions_6["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_6":
                contributions_6["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_6":
                contributions_6["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_6":
                contributions_6["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_6":
                contributions_6["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_6":
                contributions_6["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_6":
                contributions_6["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_6":
                contributions_6["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_6":
                contributions_6["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_6":
                contributions_6["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_6":
                contributions_6["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_6
            if i == "Ingresos_Pago_1_6":
                contributionPeriods_1_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_6":
                contributionPeriods_1_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_6":
                contributionPeriods_1_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_6":
                contributionPeriods_1_6["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_6
            if i == "Ingresos_Pago_2_6":
                contributionPeriods_2_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_6":
                contributionPeriods_2_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_6":
                contributionPeriods_2_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_6":
                contributionPeriods_2_6["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_6
            if i == "Ingresos_Pago_3_6":
                contributionPeriods_3_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_6":
                contributionPeriods_3_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_6":
                contributionPeriods_3_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_6":
                contributionPeriods_3_6["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_6
            if i == "Ingresos_Pago_4_6":
                contributionPeriods_4_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_6":
                contributionPeriods_4_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_6":
                contributionPeriods_4_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_6":
                contributionPeriods_4_6["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_6
            if i == "Ingresos_Pago_5_6":
                contributionPeriods_5_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_6":
                contributionPeriods_5_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_6":
                contributionPeriods_5_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_6":
                contributionPeriods_5_6["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_6
            if i == "Ingresos_Pago_6_6":
                contributionPeriods_6_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_6":
                contributionPeriods_6_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_6":
                contributionPeriods_6_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_6":
                contributionPeriods_6_6["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_6
            if i == "Ingresos_Pago_7_6":
                contributionPeriods_7_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_6":
                contributionPeriods_7_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_6":
                contributionPeriods_7_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_6":
                contributionPeriods_7_6["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_6
            if i == "Ingresos_Pago_8_6":
                contributionPeriods_8_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_6":
                contributionPeriods_8_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_6":
                contributionPeriods_8_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_6":
                contributionPeriods_8_6["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_6
            if i == "Ingresos_Pago_9_6":
                contributionPeriods_9_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_6":
                contributionPeriods_9_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_6":
                contributionPeriods_9_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_6":
                contributionPeriods_9_6["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_6
            if i == "Ingresos_Pago_10_6":
                contributionPeriods_10_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_6":
                contributionPeriods_10_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_6":
                contributionPeriods_10_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_6":
                contributionPeriods_10_6["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_6
            if i == "Ingresos_Pago_11_6":
                contributionPeriods_11_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_6":
                contributionPeriods_11_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_6":
                contributionPeriods_11_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_6":
                contributionPeriods_11_6["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_6
            if i == "Ingresos_Pago_12_6":
                contributionPeriods_12_6["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_6":
                contributionPeriods_12_6["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_6":
                contributionPeriods_12_6["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_6":
                contributionPeriods_12_6["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 7 #################################################
#######################################################################################################


            #estructura de person.contributions_7
            if i == "Tipo_de_documento_del_empleador_7": #puede estar hasta 20 veces
                contributions_7["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_7":
                contributions_7["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_7":
                contributions_7["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_7":
                contributions_7["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_7":
                contributions_7["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_7":
                contributions_7["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_7":
                contributions_7["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_7":
                contributions_7["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_7":
                contributions_7["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_7":
                contributions_7["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_7":
                contributions_7["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_7":
                contributions_7["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_7":
                contributions_7["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_7":
                contributions_7["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_7":
                contributions_7["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_7":
                contributions_7["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_7":
                contributions_7["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_7":
                contributions_7["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_7":
                contributions_7["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_7
            if i == "Ingresos_Pago_1_7":
                contributionPeriods_1_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_7":
                contributionPeriods_1_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_7":
                contributionPeriods_1_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_7":
                contributionPeriods_1_7["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_7
            if i == "Ingresos_Pago_2_7":
                contributionPeriods_2_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_7":
                contributionPeriods_2_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_7":
                contributionPeriods_2_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_7":
                contributionPeriods_2_7["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_7
            if i == "Ingresos_Pago_3_7":
                contributionPeriods_3_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_7":
                contributionPeriods_3_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_7":
                contributionPeriods_3_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_7":
                contributionPeriods_3_7["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_7
            if i == "Ingresos_Pago_4_7":
                contributionPeriods_4_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_7":
                contributionPeriods_4_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_7":
                contributionPeriods_4_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_7":
                contributionPeriods_4_7["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_7
            if i == "Ingresos_Pago_5_7":
                contributionPeriods_5_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_7":
                contributionPeriods_5_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_7":
                contributionPeriods_5_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_7":
                contributionPeriods_5_7["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_7
            if i == "Ingresos_Pago_6_7":
                contributionPeriods_6_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_7":
                contributionPeriods_6_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_7":
                contributionPeriods_6_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_7":
                contributionPeriods_6_7["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_7
            if i == "Ingresos_Pago_7_7":
                contributionPeriods_7_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_7":
                contributionPeriods_7_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_7":
                contributionPeriods_7_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_7":
                contributionPeriods_7_7["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_7
            if i == "Ingresos_Pago_8_7":
                contributionPeriods_8_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_7":
                contributionPeriods_8_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_7":
                contributionPeriods_8_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_7":
                contributionPeriods_8_7["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_7
            if i == "Ingresos_Pago_9_7":
                contributionPeriods_9_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_7":
                contributionPeriods_9_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_7":
                contributionPeriods_9_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_7":
                contributionPeriods_9_7["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_7
            if i == "Ingresos_Pago_10_7":
                contributionPeriods_10_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_7":
                contributionPeriods_10_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_7":
                contributionPeriods_10_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_7":
                contributionPeriods_10_7["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_7
            if i == "Ingresos_Pago_11_7":
                contributionPeriods_11_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_7":
                contributionPeriods_11_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_7":
                contributionPeriods_11_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_7":
                contributionPeriods_11_7["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_7
            if i == "Ingresos_Pago_12_7":
                contributionPeriods_12_7["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_7":
                contributionPeriods_12_7["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_7":
                contributionPeriods_12_7["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_7":
                contributionPeriods_12_7["paymentInd"] = diccionario[i]


#######################################################################################################
######################################### EMPLEADOR 8 #################################################
#######################################################################################################


            #estructura de person.contributions_8
            if i == "Tipo_de_documento_del_empleador_8": #puede estar hasta 20 veces
                contributions_8["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_8":
                contributions_8["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_8":
                contributions_8["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_8":
                contributions_8["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_8":
                contributions_8["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_8":
                contributions_8["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_8":
                contributions_8["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_8":
                contributions_8["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_8":
                contributions_8["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_8":
                contributions_8["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_8":
                contributions_8["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_8":
                contributions_8["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_8":
                contributions_8["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_8":
                contributions_8["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_8":
                contributions_8["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_8":
                contributions_8["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_8":
                contributions_8["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_8":
                contributions_8["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_8":
                contributions_8["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_8
            if i == "Ingresos_Pago_1_8":
                contributionPeriods_1_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_8":
                contributionPeriods_1_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_8":
                contributionPeriods_1_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_8":
                contributionPeriods_1_8["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_8
            if i == "Ingresos_Pago_2_8":
                contributionPeriods_2_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_8":
                contributionPeriods_2_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_8":
                contributionPeriods_2_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_8":
                contributionPeriods_2_8["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_8
            if i == "Ingresos_Pago_3_8":
                contributionPeriods_3_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_8":
                contributionPeriods_3_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_8":
                contributionPeriods_3_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_8":
                contributionPeriods_3_8["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_8
            if i == "Ingresos_Pago_4_8":
                contributionPeriods_4_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_8":
                contributionPeriods_4_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_8":
                contributionPeriods_4_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_8":
                contributionPeriods_4_8["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_8
            if i == "Ingresos_Pago_5_8":
                contributionPeriods_5_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_8":
                contributionPeriods_5_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_8":
                contributionPeriods_5_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_8":
                contributionPeriods_5_8["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_8
            if i == "Ingresos_Pago_6_8":
                contributionPeriods_6_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_8":
                contributionPeriods_6_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_8":
                contributionPeriods_6_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_8":
                contributionPeriods_6_8["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_8
            if i == "Ingresos_Pago_7_8":
                contributionPeriods_7_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_8":
                contributionPeriods_7_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_8":
                contributionPeriods_7_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_8":
                contributionPeriods_7_8["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_8
            if i == "Ingresos_Pago_8_8":
                contributionPeriods_8_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_8":
                contributionPeriods_8_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_8":
                contributionPeriods_8_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_8":
                contributionPeriods_8_8["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_8
            if i == "Ingresos_Pago_9_8":
                contributionPeriods_9_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_8":
                contributionPeriods_9_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_8":
                contributionPeriods_9_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_8":
                contributionPeriods_9_8["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_8
            if i == "Ingresos_Pago_10_8":
                contributionPeriods_10_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_8":
                contributionPeriods_10_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_8":
                contributionPeriods_10_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_8":
                contributionPeriods_10_8["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_8
            if i == "Ingresos_Pago_11_8":
                contributionPeriods_11_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_8":
                contributionPeriods_11_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_8":
                contributionPeriods_11_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_8":
                contributionPeriods_11_8["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_8
            if i == "Ingresos_Pago_12_8":
                contributionPeriods_12_8["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_8":
                contributionPeriods_12_8["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_8":
                contributionPeriods_12_8["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_8":
                contributionPeriods_12_8["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 9 #################################################
#######################################################################################################


            #estructura de person.contributions_9
            if i == "Tipo_de_documento_del_empleador_9": #puede estar hasta 20 veces
                contributions_9["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_9":
                contributions_9["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_9":
                contributions_9["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_9":
                contributions_9["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_9":
                contributions_9["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_9":
                contributions_9["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_9":
                contributions_9["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_9":
                contributions_9["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_9":
                contributions_9["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_9":
                contributions_9["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_9":
                contributions_9["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_9":
                contributions_9["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_9":
                contributions_9["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_9":
                contributions_9["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_9":
                contributions_9["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_9":
                contributions_9["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_9":
                contributions_9["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_9":
                contributions_9["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_9":
                contributions_9["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_9
            if i == "Ingresos_Pago_1_9":
                contributionPeriods_1_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_9":
                contributionPeriods_1_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_9":
                contributionPeriods_1_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_9":
                contributionPeriods_1_9["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_9
            if i == "Ingresos_Pago_2_9":
                contributionPeriods_2_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_9":
                contributionPeriods_2_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_9":
                contributionPeriods_2_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_9":
                contributionPeriods_2_9["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_9
            if i == "Ingresos_Pago_3_9":
                contributionPeriods_3_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_9":
                contributionPeriods_3_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_9":
                contributionPeriods_3_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_9":
                contributionPeriods_3_9["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_9
            if i == "Ingresos_Pago_4_9":
                contributionPeriods_4_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_9":
                contributionPeriods_4_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_9":
                contributionPeriods_4_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_9":
                contributionPeriods_4_9["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_9
            if i == "Ingresos_Pago_5_9":
                contributionPeriods_5_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_9":
                contributionPeriods_5_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_9":
                contributionPeriods_5_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_9":
                contributionPeriods_5_9["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_9
            if i == "Ingresos_Pago_6_9":
                contributionPeriods_6_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_9":
                contributionPeriods_6_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_9":
                contributionPeriods_6_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_9":
                contributionPeriods_6_9["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_9
            if i == "Ingresos_Pago_7_9":
                contributionPeriods_7_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_9":
                contributionPeriods_7_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_9":
                contributionPeriods_7_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_9":
                contributionPeriods_7_9["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_9
            if i == "Ingresos_Pago_8_9":
                contributionPeriods_8_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_9":
                contributionPeriods_8_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_9":
                contributionPeriods_8_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_9":
                contributionPeriods_8_9["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_9
            if i == "Ingresos_Pago_9_9":
                contributionPeriods_9_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_9":
                contributionPeriods_9_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_9":
                contributionPeriods_9_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_9":
                contributionPeriods_9_9["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_9
            if i == "Ingresos_Pago_10_9":
                contributionPeriods_10_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_9":
                contributionPeriods_10_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_9":
                contributionPeriods_10_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_9":
                contributionPeriods_10_9["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_9
            if i == "Ingresos_Pago_11_9":
                contributionPeriods_11_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_9":
                contributionPeriods_11_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_9":
                contributionPeriods_11_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_9":
                contributionPeriods_11_9["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_9
            if i == "Ingresos_Pago_12_9":
                contributionPeriods_12_9["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_9":
                contributionPeriods_12_9["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_9":
                contributionPeriods_12_9["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_9":
                contributionPeriods_12_9["paymentInd"] = diccionario[i]
        
#######################################################################################################
######################################### EMPLEADOR 10 #################################################
#######################################################################################################


            #estructura de person.contributions_10
            if i == "Tipo_de_documento_del_empleador_10": #puede estar hasta 20 veces
                contributions_10["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_10":
                contributions_10["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_10":
                contributions_10["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_10":
                contributions_10["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_10":
                contributions_10["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_10":
                contributions_10["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_10":
                contributions_10["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_10":
                contributions_10["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_10":
                contributions_10["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_10":
                contributions_10["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_10":
                contributions_10["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_10":
                contributions_10["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_10":
                contributions_10["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_10":
                contributions_10["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_10":
                contributions_10["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_10":
                contributions_10["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_10":
                contributions_10["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_10":
                contributions_10["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_10":
                contributions_10["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_10
            if i == "Ingresos_Pago_1_10":
                contributionPeriods_1_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_10":
                contributionPeriods_1_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_10":
                contributionPeriods_1_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_10":
                contributionPeriods_1_10["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_10
            if i == "Ingresos_Pago_2_10":
                contributionPeriods_2_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_10":
                contributionPeriods_2_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_10":
                contributionPeriods_2_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_10":
                contributionPeriods_2_10["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_10
            if i == "Ingresos_Pago_3_10":
                contributionPeriods_3_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_10":
                contributionPeriods_3_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_10":
                contributionPeriods_3_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_10":
                contributionPeriods_3_10["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_10
            if i == "Ingresos_Pago_4_10":
                contributionPeriods_4_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_10":
                contributionPeriods_4_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_10":
                contributionPeriods_4_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_10":
                contributionPeriods_4_10["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_10
            if i == "Ingresos_Pago_5_10":
                contributionPeriods_5_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_10":
                contributionPeriods_5_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_10":
                contributionPeriods_5_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_10":
                contributionPeriods_5_10["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_10
            if i == "Ingresos_Pago_6_10":
                contributionPeriods_6_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_10":
                contributionPeriods_6_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_10":
                contributionPeriods_6_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_10":
                contributionPeriods_6_10["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_10
            if i == "Ingresos_Pago_7_10":
                contributionPeriods_7_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_10":
                contributionPeriods_7_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_10":
                contributionPeriods_7_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_10":
                contributionPeriods_7_10["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_10
            if i == "Ingresos_Pago_8_10":
                contributionPeriods_8_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_10":
                contributionPeriods_8_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_10":
                contributionPeriods_8_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_10":
                contributionPeriods_8_10["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_10
            if i == "Ingresos_Pago_9_10":
                contributionPeriods_9_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_10":
                contributionPeriods_9_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_10":
                contributionPeriods_9_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_10":
                contributionPeriods_9_10["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_10
            if i == "Ingresos_Pago_10_10":
                contributionPeriods_10_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_10":
                contributionPeriods_10_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_10":
                contributionPeriods_10_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_10":
                contributionPeriods_10_10["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_10
            if i == "Ingresos_Pago_11_10":
                contributionPeriods_11_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_10":
                contributionPeriods_11_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_10":
                contributionPeriods_11_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_10":
                contributionPeriods_11_10["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_10
            if i == "Ingresos_Pago_12_10":
                contributionPeriods_12_10["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_10":
                contributionPeriods_12_10["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_10":
                contributionPeriods_12_10["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_10":
                contributionPeriods_12_10["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 11 #################################################
#######################################################################################################


            #estructura de person.contributions_11
            if i == "Tipo_de_documento_del_empleador_11": #puede estar hasta 20 veces
                contributions_11["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_11":
                contributions_11["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_11":
                contributions_11["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_11":
                contributions_11["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_11":
                contributions_11["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_11":
                contributions_11["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_11":
                contributions_11["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_11":
                contributions_11["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_11":
                contributions_11["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_11":
                contributions_11["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_11":
                contributions_11["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_11":
                contributions_11["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_11":
                contributions_11["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_11":
                contributions_11["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_11":
                contributions_11["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_11":
                contributions_11["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_11":
                contributions_11["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_11":
                contributions_11["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_11":
                contributions_11["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_11
            if i == "Ingresos_Pago_1_11":
                contributionPeriods_1_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_11":
                contributionPeriods_1_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_11":
                contributionPeriods_1_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_11":
                contributionPeriods_1_11["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_11
            if i == "Ingresos_Pago_2_11":
                contributionPeriods_2_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_11":
                contributionPeriods_2_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_11":
                contributionPeriods_2_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_11":
                contributionPeriods_2_11["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_11
            if i == "Ingresos_Pago_3_11":
                contributionPeriods_3_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_11":
                contributionPeriods_3_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_11":
                contributionPeriods_3_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_11":
                contributionPeriods_3_11["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_11
            if i == "Ingresos_Pago_4_11":
                contributionPeriods_4_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_11":
                contributionPeriods_4_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_11":
                contributionPeriods_4_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_11":
                contributionPeriods_4_11["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_11
            if i == "Ingresos_Pago_5_11":
                contributionPeriods_5_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_11":
                contributionPeriods_5_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_11":
                contributionPeriods_5_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_11":
                contributionPeriods_5_11["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_11
            if i == "Ingresos_Pago_6_11":
                contributionPeriods_6_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_11":
                contributionPeriods_6_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_11":
                contributionPeriods_6_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_11":
                contributionPeriods_6_11["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_11
            if i == "Ingresos_Pago_7_11":
                contributionPeriods_7_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_11":
                contributionPeriods_7_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_11":
                contributionPeriods_7_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_11":
                contributionPeriods_7_11["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_11
            if i == "Ingresos_Pago_8_11":
                contributionPeriods_8_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_11":
                contributionPeriods_8_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_11":
                contributionPeriods_8_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_11":
                contributionPeriods_8_11["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_11
            if i == "Ingresos_Pago_9_11":
                contributionPeriods_9_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_11":
                contributionPeriods_9_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_11":
                contributionPeriods_9_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_11":
                contributionPeriods_9_11["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_11
            if i == "Ingresos_Pago_10_11":
                contributionPeriods_10_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_11":
                contributionPeriods_10_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_11":
                contributionPeriods_10_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_11":
                contributionPeriods_10_11["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_11
            if i == "Ingresos_Pago_11_11":
                contributionPeriods_11_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_11":
                contributionPeriods_11_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_11":
                contributionPeriods_11_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_11":
                contributionPeriods_11_11["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_11
            if i == "Ingresos_Pago_12_11":
                contributionPeriods_12_11["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_11":
                contributionPeriods_12_11["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_11":
                contributionPeriods_12_11["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_11":
                contributionPeriods_12_11["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 12 #################################################
#######################################################################################################


            #estructura de person.contributions_12
            if i == "Tipo_de_documento_del_empleador_12": #puede estar hasta 20 veces
                contributions_12["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_12":
                contributions_12["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_12":
                contributions_12["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_12":
                contributions_12["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_12":
                contributions_12["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_12":
                contributions_12["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_12":
                contributions_12["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_12":
                contributions_12["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_12":
                contributions_12["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_12":
                contributions_12["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_12":
                contributions_12["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_12":
                contributions_12["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_12":
                contributions_12["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_12":
                contributions_12["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_12":
                contributions_12["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_12":
                contributions_12["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_12":
                contributions_12["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_12":
                contributions_12["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_12":
                contributions_12["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_12
            if i == "Ingresos_Pago_1_12":
                contributionPeriods_1_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_12":
                contributionPeriods_1_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_12":
                contributionPeriods_1_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_12":
                contributionPeriods_1_12["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_12
            if i == "Ingresos_Pago_2_12":
                contributionPeriods_2_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_12":
                contributionPeriods_2_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_12":
                contributionPeriods_2_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_12":
                contributionPeriods_2_12["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_12
            if i == "Ingresos_Pago_3_12":
                contributionPeriods_3_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_12":
                contributionPeriods_3_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_12":
                contributionPeriods_3_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_12":
                contributionPeriods_3_12["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_12
            if i == "Ingresos_Pago_4_12":
                contributionPeriods_4_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_12":
                contributionPeriods_4_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_12":
                contributionPeriods_4_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_12":
                contributionPeriods_4_12["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_12
            if i == "Ingresos_Pago_5_12":
                contributionPeriods_5_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_12":
                contributionPeriods_5_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_12":
                contributionPeriods_5_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_12":
                contributionPeriods_5_12["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_12
            if i == "Ingresos_Pago_6_12":
                contributionPeriods_6_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_12":
                contributionPeriods_6_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_12":
                contributionPeriods_6_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_12":
                contributionPeriods_6_12["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_12
            if i == "Ingresos_Pago_7_12":
                contributionPeriods_7_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_12":
                contributionPeriods_7_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_12":
                contributionPeriods_7_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_12":
                contributionPeriods_7_12["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_12
            if i == "Ingresos_Pago_8_12":
                contributionPeriods_8_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_12":
                contributionPeriods_8_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_12":
                contributionPeriods_8_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_12":
                contributionPeriods_8_12["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_12
            if i == "Ingresos_Pago_9_12":
                contributionPeriods_9_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_12":
                contributionPeriods_9_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_12":
                contributionPeriods_9_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_12":
                contributionPeriods_9_12["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_12
            if i == "Ingresos_Pago_10_12":
                contributionPeriods_10_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_12":
                contributionPeriods_10_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_12":
                contributionPeriods_10_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_12":
                contributionPeriods_10_12["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_12
            if i == "Ingresos_Pago_11_12":
                contributionPeriods_11_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_12":
                contributionPeriods_11_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_12":
                contributionPeriods_11_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_12":
                contributionPeriods_11_12["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_12
            if i == "Ingresos_Pago_12_12":
                contributionPeriods_12_12["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_12":
                contributionPeriods_12_12["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_12":
                contributionPeriods_12_12["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_12":
                contributionPeriods_12_12["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 13 ################################################
#######################################################################################################


            #estructura de person.contributions_13
            if i == "Tipo_de_documento_del_empleador_13": #puede estar hasta 20 veces
                contributions_13["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_13":
                contributions_13["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_13":
                contributions_13["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_13":
                contributions_13["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_13":
                contributions_13["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_13":
                contributions_13["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_13":
                contributions_13["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_13":
                contributions_13["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_13":
                contributions_13["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_13":
                contributions_13["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_13":
                contributions_13["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_13":
                contributions_13["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_13":
                contributions_13["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_13":
                contributions_13["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_13":
                contributions_13["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_13":
                contributions_13["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_13":
                contributions_13["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_13":
                contributions_13["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_13":
                contributions_13["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_13
            if i == "Ingresos_Pago_1_13":
                contributionPeriods_1_13["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_13":
                contributionPeriods_1_13["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_13":
                contributionPeriods_1_13["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_13":
                contributionPeriods_1_13["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_13
            if i == "Ingresos_Pago_2_13":
                contributionPeriods_2_13["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_13":
                contributionPeriods_2_13["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_13":
                contributionPeriods_2_13["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_13":
                contributionPeriods_2_13["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_13
            if i == "Ingresos_Pago_3_13":
                contributionPeriods_3_13["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_13":
                contributionPeriods_3_13["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_13":
                contributionPeriods_3_13["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_13":
                contributionPeriods_3_13["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_13
            if i == "Ingresos_Pago_4_13":
                contributionPeriods_4_13["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_13":
                contributionPeriods_4_13["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_13":
                contributionPeriods_4_13["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_13":
                contributionPeriods_4_13["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_13
            if i == "Ingresos_Pago_5_13":
                contributionPeriods_5_13["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_13":
                contributionPeriods_5_13["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_13":
                contributionPeriods_5_13["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_13":
                contributionPeriods_5_13["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_13
            if i == "Ingresos_Pago_6_13":
                contributionPeriods_6_13["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_13":
                contributionPeriods_6_13["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_13":
                contributionPeriods_6_13["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_13":
                contributionPeriods_6_13["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_13
            if i == "Ingresos_Pago_7_13":
                contributionPeriods_7_13["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_13":
                contributionPeriods_7_13["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_13":
                contributionPeriods_7_13["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_13":
                contributionPeriods_7_13["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_13
            if i == "Ingresos_Pago_8_13":
                contributionPeriods_8_13["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_13":
                contributionPeriods_8_13["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_13":
                contributionPeriods_8_13["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_13":
                contributionPeriods_8_13["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_13
            if i == "Ingresos_Pago_9_13":
                contributionPeriods_9_13["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_13":
                contributionPeriods_9_13["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_13":
                contributionPeriods_9_13["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_13":
                contributionPeriods_9_13["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_13
            if i == "Ingresos_Pago_10_13":
                contributionPeriods_10_13["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_13":
                contributionPeriods_10_13["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_13":
                contributionPeriods_10_13["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_13":
                contributionPeriods_10_13["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_13
            if i == "Ingresos_Pago_11_13":
                contributionPeriods_11_13["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_13":
                contributionPeriods_11_13["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_13":
                contributionPeriods_11_13["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_13":
                contributionPeriods_11_13["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_13
            if i == "Ingresos_Pago_12_13":
                contributionPeriods_12_13["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_13":
                contributionPeriods_12_13["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_13":
                contributionPeriods_12_13["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_13":
                contributionPeriods_12_13["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 14 ################################################
#######################################################################################################


            #estructura de person.contributions_14
            if i == "Tipo_de_documento_del_empleador_14": #puede estar hasta 20 veces
                contributions_14["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_14":
                contributions_14["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_14":
                contributions_14["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_14":
                contributions_14["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_14":
                contributions_14["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_14":
                contributions_14["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_14":
                contributions_14["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_14":
                contributions_14["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_14":
                contributions_14["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_14":
                contributions_14["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_14":
                contributions_14["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_14":
                contributions_14["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_14":
                contributions_14["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_14":
                contributions_14["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_14":
                contributions_14["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_14":
                contributions_14["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_14":
                contributions_14["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_14":
                contributions_14["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_14":
                contributions_14["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_14
            if i == "Ingresos_Pago_1_14":
                contributionPeriods_1_14["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_14":
                contributionPeriods_1_14["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_14":
                contributionPeriods_1_14["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_14":
                contributionPeriods_1_14["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_14
            if i == "Ingresos_Pago_2_14":
                contributionPeriods_2_14["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_14":
                contributionPeriods_2_14["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_14":
                contributionPeriods_2_14["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_14":
                contributionPeriods_2_14["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_14
            if i == "Ingresos_Pago_3_14":
                contributionPeriods_3_14["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_14":
                contributionPeriods_3_14["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_14":
                contributionPeriods_3_14["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_14":
                contributionPeriods_3_14["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_14
            if i == "Ingresos_Pago_4_14":
                contributionPeriods_4_14["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_14":
                contributionPeriods_4_14["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_14":
                contributionPeriods_4_14["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_14":
                contributionPeriods_4_14["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_14
            if i == "Ingresos_Pago_5_14":
                contributionPeriods_5_14["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_14":
                contributionPeriods_5_14["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_14":
                contributionPeriods_5_14["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_14":
                contributionPeriods_5_14["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_14
            if i == "Ingresos_Pago_6_14":
                contributionPeriods_6_14["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_14":
                contributionPeriods_6_14["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_14":
                contributionPeriods_6_14["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_14":
                contributionPeriods_6_14["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_14
            if i == "Ingresos_Pago_7_14":
                contributionPeriods_7_14["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_14":
                contributionPeriods_7_14["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_14":
                contributionPeriods_7_14["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_14":
                contributionPeriods_7_14["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_14
            if i == "Ingresos_Pago_8_14":
                contributionPeriods_8_14["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_14":
                contributionPeriods_8_14["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_14":
                contributionPeriods_8_14["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_14":
                contributionPeriods_8_14["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_14
            if i == "Ingresos_Pago_9_14":
                contributionPeriods_9_14["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_14":
                contributionPeriods_9_14["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_14":
                contributionPeriods_9_14["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_14":
                contributionPeriods_9_14["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_14
            if i == "Ingresos_Pago_10_14":
                contributionPeriods_10_14["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_14":
                contributionPeriods_10_14["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_14":
                contributionPeriods_10_14["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_14":
                contributionPeriods_10_14["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_14
            if i == "Ingresos_Pago_11_14":
                contributionPeriods_11_14["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_14":
                contributionPeriods_11_14["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_14":
                contributionPeriods_11_14["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_14":
                contributionPeriods_11_14["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_14
            if i == "Ingresos_Pago_12_14":
                contributionPeriods_12_14["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_14":
                contributionPeriods_12_14["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_14":
                contributionPeriods_12_14["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_14":
                contributionPeriods_12_14["paymentInd"] = diccionario[i]                                

#######################################################################################################
######################################### EMPLEADOR 15 ################################################
#######################################################################################################


            #estructura de person.contributions_15
            if i == "Tipo_de_documento_del_empleador_15": #puede estar hasta 20 veces
                contributions_15["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_15":
                contributions_15["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_15":
                contributions_15["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_15":
                contributions_15["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_15":
                contributions_15["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_15":
                contributions_15["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_15":
                contributions_15["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_15":
                contributions_15["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_15":
                contributions_15["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_15":
                contributions_15["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_15":
                contributions_15["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_15":
                contributions_15["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_15":
                contributions_15["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_15":
                contributions_15["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_15":
                contributions_15["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_15":
                contributions_15["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_15":
                contributions_15["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_15":
                contributions_15["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_15":
                contributions_15["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_15
            if i == "Ingresos_Pago_1_15":
                contributionPeriods_1_15["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_15":
                contributionPeriods_1_15["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_15":
                contributionPeriods_1_15["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_15":
                contributionPeriods_1_15["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_15
            if i == "Ingresos_Pago_2_15":
                contributionPeriods_2_15["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_15":
                contributionPeriods_2_15["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_15":
                contributionPeriods_2_15["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_15":
                contributionPeriods_2_15["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_15
            if i == "Ingresos_Pago_3_15":
                contributionPeriods_3_15["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_15":
                contributionPeriods_3_15["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_15":
                contributionPeriods_3_15["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_15":
                contributionPeriods_3_15["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_15
            if i == "Ingresos_Pago_4_15":
                contributionPeriods_4_15["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_15":
                contributionPeriods_4_15["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_15":
                contributionPeriods_4_15["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_15":
                contributionPeriods_4_15["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_15
            if i == "Ingresos_Pago_5_15":
                contributionPeriods_5_15["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_15":
                contributionPeriods_5_15["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_15":
                contributionPeriods_5_15["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_15":
                contributionPeriods_5_15["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_15
            if i == "Ingresos_Pago_6_15":
                contributionPeriods_6_15["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_15":
                contributionPeriods_6_15["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_15":
                contributionPeriods_6_15["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_15":
                contributionPeriods_6_15["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_15
            if i == "Ingresos_Pago_7_15":
                contributionPeriods_7_15["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_15":
                contributionPeriods_7_15["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_15":
                contributionPeriods_7_15["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_15":
                contributionPeriods_7_15["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_15
            if i == "Ingresos_Pago_8_15":
                contributionPeriods_8_15["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_15":
                contributionPeriods_8_15["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_15":
                contributionPeriods_8_15["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_15":
                contributionPeriods_8_15["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_15
            if i == "Ingresos_Pago_9_15":
                contributionPeriods_9_15["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_15":
                contributionPeriods_9_15["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_15":
                contributionPeriods_9_15["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_15":
                contributionPeriods_9_15["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_15
            if i == "Ingresos_Pago_10_15":
                contributionPeriods_10_15["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_15":
                contributionPeriods_10_15["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_15":
                contributionPeriods_10_15["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_15":
                contributionPeriods_10_15["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_15
            if i == "Ingresos_Pago_11_15":
                contributionPeriods_11_15["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_15":
                contributionPeriods_11_15["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_15":
                contributionPeriods_11_15["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_15":
                contributionPeriods_11_15["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_15
            if i == "Ingresos_Pago_12_15":
                contributionPeriods_12_15["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_15":
                contributionPeriods_12_15["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_15":
                contributionPeriods_12_15["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_15":
                contributionPeriods_12_15["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 16 ################################################
#######################################################################################################


            #estructura de person.contributions_16
            if i == "Tipo_de_documento_del_empleador_16": #puede estar hasta 20 veces
                contributions_16["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_16":
                contributions_16["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_16":
                contributions_16["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_16":
                contributions_16["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_16":
                contributions_16["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_16":
                contributions_16["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_16":
                contributions_16["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_16":
                contributions_16["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_16":
                contributions_16["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_16":
                contributions_16["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_16":
                contributions_16["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_16":
                contributions_16["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_16":
                contributions_16["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_16":
                contributions_16["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_16":
                contributions_16["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_16":
                contributions_16["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_16":
                contributions_16["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_16":
                contributions_16["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_16":
                contributions_16["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_16
            if i == "Ingresos_Pago_1_16":
                contributionPeriods_1_16["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_16":
                contributionPeriods_1_16["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_16":
                contributionPeriods_1_16["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_16":
                contributionPeriods_1_16["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_16
            if i == "Ingresos_Pago_2_16":
                contributionPeriods_2_16["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_16":
                contributionPeriods_2_16["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_16":
                contributionPeriods_2_16["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_16":
                contributionPeriods_2_16["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_16
            if i == "Ingresos_Pago_3_16":
                contributionPeriods_3_16["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_16":
                contributionPeriods_3_16["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_16":
                contributionPeriods_3_16["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_16":
                contributionPeriods_3_16["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_16
            if i == "Ingresos_Pago_4_16":
                contributionPeriods_4_16["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_16":
                contributionPeriods_4_16["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_16":
                contributionPeriods_4_16["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_16":
                contributionPeriods_4_16["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_16
            if i == "Ingresos_Pago_5_16":
                contributionPeriods_5_16["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_16":
                contributionPeriods_5_16["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_16":
                contributionPeriods_5_16["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_16":
                contributionPeriods_5_16["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_16
            if i == "Ingresos_Pago_6_16":
                contributionPeriods_6_16["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_16":
                contributionPeriods_6_16["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_16":
                contributionPeriods_6_16["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_16":
                contributionPeriods_6_16["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_16
            if i == "Ingresos_Pago_7_16":
                contributionPeriods_7_16["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_16":
                contributionPeriods_7_16["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_16":
                contributionPeriods_7_16["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_16":
                contributionPeriods_7_16["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_16
            if i == "Ingresos_Pago_8_16":
                contributionPeriods_8_16["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_16":
                contributionPeriods_8_16["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_16":
                contributionPeriods_8_16["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_16":
                contributionPeriods_8_16["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_16
            if i == "Ingresos_Pago_9_16":
                contributionPeriods_9_16["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_16":
                contributionPeriods_9_16["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_16":
                contributionPeriods_9_16["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_16":
                contributionPeriods_9_16["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_16
            if i == "Ingresos_Pago_10_16":
                contributionPeriods_10_16["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_16":
                contributionPeriods_10_16["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_16":
                contributionPeriods_10_16["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_16":
                contributionPeriods_10_16["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_16
            if i == "Ingresos_Pago_11_16":
                contributionPeriods_11_16["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_16":
                contributionPeriods_11_16["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_16":
                contributionPeriods_11_16["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_16":
                contributionPeriods_11_16["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_16
            if i == "Ingresos_Pago_12_16":
                contributionPeriods_12_16["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_16":
                contributionPeriods_12_16["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_16":
                contributionPeriods_12_16["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_16":
                contributionPeriods_12_16["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 17 ################################################
#######################################################################################################


            #estructura de person.contributions_17
            if i == "Tipo_de_documento_del_empleador_17": #puede estar hasta 20 veces
                contributions_17["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_17":
                contributions_17["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_17":
                contributions_17["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_17":
                contributions_17["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_17":
                contributions_17["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_17":
                contributions_17["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_17":
                contributions_17["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_17":
                contributions_17["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_17":
                contributions_17["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_17":
                contributions_17["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_17":
                contributions_17["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_17":
                contributions_17["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_17":
                contributions_17["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_17":
                contributions_17["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_17":
                contributions_17["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_17":
                contributions_17["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_17":
                contributions_17["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_17":
                contributions_17["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_17":
                contributions_17["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_17
            if i == "Ingresos_Pago_1_17":
                contributionPeriods_1_17["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_17":
                contributionPeriods_1_17["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_17":
                contributionPeriods_1_17["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_17":
                contributionPeriods_1_17["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_17
            if i == "Ingresos_Pago_2_17":
                contributionPeriods_2_17["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_17":
                contributionPeriods_2_17["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_17":
                contributionPeriods_2_17["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_17":
                contributionPeriods_2_17["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_17
            if i == "Ingresos_Pago_3_17":
                contributionPeriods_3_17["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_17":
                contributionPeriods_3_17["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_17":
                contributionPeriods_3_17["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_17":
                contributionPeriods_3_17["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_17
            if i == "Ingresos_Pago_4_17":
                contributionPeriods_4_17["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_17":
                contributionPeriods_4_17["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_17":
                contributionPeriods_4_17["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_17":
                contributionPeriods_4_17["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_17
            if i == "Ingresos_Pago_5_17":
                contributionPeriods_5_17["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_17":
                contributionPeriods_5_17["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_17":
                contributionPeriods_5_17["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_17":
                contributionPeriods_5_17["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_17
            if i == "Ingresos_Pago_6_17":
                contributionPeriods_6_17["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_17":
                contributionPeriods_6_17["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_17":
                contributionPeriods_6_17["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_17":
                contributionPeriods_6_17["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_17
            if i == "Ingresos_Pago_7_17":
                contributionPeriods_7_17["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_17":
                contributionPeriods_7_17["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_17":
                contributionPeriods_7_17["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_17":
                contributionPeriods_7_17["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_17
            if i == "Ingresos_Pago_8_17":
                contributionPeriods_8_17["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_17":
                contributionPeriods_8_17["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_17":
                contributionPeriods_8_17["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_17":
                contributionPeriods_8_17["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_17
            if i == "Ingresos_Pago_9_17":
                contributionPeriods_9_17["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_17":
                contributionPeriods_9_17["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_17":
                contributionPeriods_9_17["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_17":
                contributionPeriods_9_17["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_17
            if i == "Ingresos_Pago_10_17":
                contributionPeriods_10_17["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_17":
                contributionPeriods_10_17["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_17":
                contributionPeriods_10_17["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_17":
                contributionPeriods_10_17["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_17
            if i == "Ingresos_Pago_11_17":
                contributionPeriods_11_17["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_17":
                contributionPeriods_11_17["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_17":
                contributionPeriods_11_17["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_17":
                contributionPeriods_11_17["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_17
            if i == "Ingresos_Pago_12_17":
                contributionPeriods_12_17["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_17":
                contributionPeriods_12_17["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_17":
                contributionPeriods_12_17["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_17":
                contributionPeriods_12_17["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 18 ################################################
#######################################################################################################


            #estructura de person.contributions_18
            if i == "Tipo_de_documento_del_empleador_18": #puede estar hasta 20 veces
                contributions_18["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_18":
                contributions_18["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_18":
                contributions_18["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_18":
                contributions_18["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_18":
                contributions_18["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_18":
                contributions_18["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_18":
                contributions_18["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_18":
                contributions_18["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_18":
                contributions_18["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_18":
                contributions_18["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_18":
                contributions_18["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_18":
                contributions_18["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_18":
                contributions_18["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_18":
                contributions_18["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_18":
                contributions_18["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_18":
                contributions_18["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_18":
                contributions_18["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_18":
                contributions_18["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_18":
                contributions_18["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_18
            if i == "Ingresos_Pago_1_18":
                contributionPeriods_1_18["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_18":
                contributionPeriods_1_18["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_18":
                contributionPeriods_1_18["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_18":
                contributionPeriods_1_18["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_18
            if i == "Ingresos_Pago_2_18":
                contributionPeriods_2_18["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_18":
                contributionPeriods_2_18["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_18":
                contributionPeriods_2_18["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_18":
                contributionPeriods_2_18["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_18
            if i == "Ingresos_Pago_3_18":
                contributionPeriods_3_18["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_18":
                contributionPeriods_3_18["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_18":
                contributionPeriods_3_18["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_18":
                contributionPeriods_3_18["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_18
            if i == "Ingresos_Pago_4_18":
                contributionPeriods_4_18["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_18":
                contributionPeriods_4_18["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_18":
                contributionPeriods_4_18["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_18":
                contributionPeriods_4_18["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_18
            if i == "Ingresos_Pago_5_18":
                contributionPeriods_5_18["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_18":
                contributionPeriods_5_18["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_18":
                contributionPeriods_5_18["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_18":
                contributionPeriods_5_18["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_18
            if i == "Ingresos_Pago_6_18":
                contributionPeriods_6_18["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_18":
                contributionPeriods_6_18["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_18":
                contributionPeriods_6_18["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_18":
                contributionPeriods_6_18["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_18
            if i == "Ingresos_Pago_7_18":
                contributionPeriods_7_18["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_18":
                contributionPeriods_7_18["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_18":
                contributionPeriods_7_18["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_18":
                contributionPeriods_7_18["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_18
            if i == "Ingresos_Pago_8_18":
                contributionPeriods_8_18["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_18":
                contributionPeriods_8_18["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_18":
                contributionPeriods_8_18["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_18":
                contributionPeriods_8_18["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_18
            if i == "Ingresos_Pago_9_18":
                contributionPeriods_9_18["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_18":
                contributionPeriods_9_18["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_18":
                contributionPeriods_9_18["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_18":
                contributionPeriods_9_18["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_18
            if i == "Ingresos_Pago_10_18":
                contributionPeriods_10_18["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_18":
                contributionPeriods_10_18["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_18":
                contributionPeriods_10_18["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_18":
                contributionPeriods_10_18["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_18
            if i == "Ingresos_Pago_11_18":
                contributionPeriods_11_18["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_18":
                contributionPeriods_11_18["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_18":
                contributionPeriods_11_18["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_18":
                contributionPeriods_11_18["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_18
            if i == "Ingresos_Pago_12_18":
                contributionPeriods_12_18["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_18":
                contributionPeriods_12_18["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_18":
                contributionPeriods_12_18["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_18":
                contributionPeriods_12_18["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 19 ################################################
#######################################################################################################


            #estructura de person.contributions_19
            if i == "Tipo_de_documento_del_empleador_19": #puede estar hasta 20 veces
                contributions_19["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_19":
                contributions_19["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_19":
                contributions_19["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_19":
                contributions_19["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_19":
                contributions_19["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_19":
                contributions_19["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_19":
                contributions_19["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_19":
                contributions_19["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_19":
                contributions_19["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_19":
                contributions_19["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_19":
                contributions_19["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_19":
                contributions_19["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_19":
                contributions_19["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_19":
                contributions_19["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_19":
                contributions_19["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_19":
                contributions_19["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_19":
                contributions_19["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_19":
                contributions_19["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_19":
                contributions_19["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_19
            if i == "Ingresos_Pago_1_19":
                contributionPeriods_1_19["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_19":
                contributionPeriods_1_19["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_19":
                contributionPeriods_1_19["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_19":
                contributionPeriods_1_19["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_19
            if i == "Ingresos_Pago_2_19":
                contributionPeriods_2_19["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_19":
                contributionPeriods_2_19["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_19":
                contributionPeriods_2_19["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_19":
                contributionPeriods_2_19["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_19
            if i == "Ingresos_Pago_3_19":
                contributionPeriods_3_19["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_19":
                contributionPeriods_3_19["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_19":
                contributionPeriods_3_19["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_19":
                contributionPeriods_3_19["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_19
            if i == "Ingresos_Pago_4_19":
                contributionPeriods_4_19["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_19":
                contributionPeriods_4_19["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_19":
                contributionPeriods_4_19["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_19":
                contributionPeriods_4_19["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_19
            if i == "Ingresos_Pago_5_19":
                contributionPeriods_5_19["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_19":
                contributionPeriods_5_19["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_19":
                contributionPeriods_5_19["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_19":
                contributionPeriods_5_19["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_19
            if i == "Ingresos_Pago_6_19":
                contributionPeriods_6_19["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_19":
                contributionPeriods_6_19["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_19":
                contributionPeriods_6_19["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_19":
                contributionPeriods_6_19["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_19
            if i == "Ingresos_Pago_7_19":
                contributionPeriods_7_19["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_19":
                contributionPeriods_7_19["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_19":
                contributionPeriods_7_19["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_19":
                contributionPeriods_7_19["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_19
            if i == "Ingresos_Pago_8_19":
                contributionPeriods_8_19["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_19":
                contributionPeriods_8_19["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_19":
                contributionPeriods_8_19["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_19":
                contributionPeriods_8_19["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_19
            if i == "Ingresos_Pago_9_19":
                contributionPeriods_9_19["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_19":
                contributionPeriods_9_19["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_19":
                contributionPeriods_9_19["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_19":
                contributionPeriods_9_19["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_19
            if i == "Ingresos_Pago_10_19":
                contributionPeriods_10_19["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_19":
                contributionPeriods_10_19["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_19":
                contributionPeriods_10_19["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_19":
                contributionPeriods_10_19["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_19
            if i == "Ingresos_Pago_11_19":
                contributionPeriods_11_19["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_19":
                contributionPeriods_11_19["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_19":
                contributionPeriods_11_19["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_19":
                contributionPeriods_11_19["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_19
            if i == "Ingresos_Pago_12_19":
                contributionPeriods_12_19["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_19":
                contributionPeriods_12_19["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_19":
                contributionPeriods_12_19["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_19":
                contributionPeriods_12_19["paymentInd"] = diccionario[i]

#######################################################################################################
######################################### EMPLEADOR 20 ################################################
#######################################################################################################


            #estructura de person.contributions_20
            if i == "Tipo_de_documento_del_empleador_20": #puede estar hasta 20 veces
                contributions_20["typeDocument"] = diccionario[i]
            if i == "Numero_de_documento_del_empleador_20":
                contributions_20["numberDocument"] = diccionario[i]
            if i == "Razon_Social_del_empleador_20":
                contributions_20["fullName"] = diccionario[i]
            if i == "Actividad_econ_empleador_20":
                contributions_20["businessType"] = diccionario[i]
            if i == "Descripcion_actividad_empleador_20":
                contributions_20["businessDesc"] = diccionario[i]
            if i == "Clase_aportante_20":
                contributions_20["contributingClass"] = diccionario[i]
            if i == "Tipo_de_Cotizante_empleador_20":
                contributions_20["typeContribution"] = diccionario[i]
            if i == "Piso_Proteccion_Social_20":
                contributions_20["socialProteccion"] = diccionario[i]
            if i == "Tiene_Salario_Integral_Actualmente_empleador_20":
                contributions_20["integralSalary"] = diccionario[i]
            if i == "Tiene_Novedad_Ingreso_Actualmente_empleador_20":
                contributions_20["newEntryFlag"] = diccionario[i]
            if i == "Tiene_Novedad_Retiro_Actualmente_empleado_20":
                contributions_20["retirementEntryFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Temporal_Actualmente_empleador_20":
                contributions_20["temporarySalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Variacion_Permantente_Actualmente_empleador_20":
                contributions_20["permanentSalaryVariationFlag"] = diccionario[i]
            if i == "Tiene_Licencia_No_Remunerada_Actualmente_empleador_20":
                contributions_20["unpaidLeaveFlag"] = diccionario[i]
            if i == "Nivel_Riesgo_empleador_20":
                contributions_20["riskLevel"] = diccionario[i]
            if i == "Promedio_Ingresos_del_empleador_20":
                contributions_20["averageCurAmt"] = diccionario[i]
            if i == "Mediana_Ingresos_del_empleador_20":
                contributions_20["mediamCurAmt"] = diccionario[i]
            if i == "Ingreso_minimo_del_empleador_20":
                contributions_20["min"] = diccionario[i]
            if i == "Ingreso_maximo_del_empleador_20":
                contributions_20["max"] = diccionario[i]

            #estructura de person.contributionPeriods_1_20
            if i == "Ingresos_Pago_1_20":
                contributionPeriods_1_20["curAmt"] = diccionario[i]
            if i == "Anio_Pago_1_20":
                contributionPeriods_1_20["expYear"] = diccionario[i]
            if i == "Mes_Pago_1_20":
                contributionPeriods_1_20["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_1_20":
                contributionPeriods_1_20["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_2_20
            if i == "Ingresos_Pago_2_20":
                contributionPeriods_2_20["curAmt"] = diccionario[i]
            if i == "Anio_Pago_2_20":
                contributionPeriods_2_20["expYear"] = diccionario[i]
            if i == "Mes_Pago_2_20":
                contributionPeriods_2_20["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_2_20":
                contributionPeriods_2_20["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_3_20
            if i == "Ingresos_Pago_3_20":
                contributionPeriods_3_20["curAmt"] = diccionario[i]
            if i == "Anio_Pago_3_20":
                contributionPeriods_3_20["expYear"] = diccionario[i]
            if i == "Mes_Pago_3_20":
                contributionPeriods_3_20["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_3_20":
                contributionPeriods_3_20["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_4_20
            if i == "Ingresos_Pago_4_20":
                contributionPeriods_4_20["curAmt"] = diccionario[i]
            if i == "Anio_Pago_4_20":
                contributionPeriods_4_20["expYear"] = diccionario[i]
            if i == "Mes_Pago_4_20":
                contributionPeriods_4_20["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_4_20":
                contributionPeriods_4_20["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_5_20
            if i == "Ingresos_Pago_5_20":
                contributionPeriods_5_20["curAmt"] = diccionario[i]
            if i == "Anio_Pago_5_20":
                contributionPeriods_5_20["expYear"] = diccionario[i]
            if i == "Mes_Pago_5_20":
                contributionPeriods_5_20["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_5_20":
                contributionPeriods_5_20["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_6_20
            if i == "Ingresos_Pago_6_20":
                contributionPeriods_6_20["curAmt"] = diccionario[i]
            if i == "Anio_Pago_6_20":
                contributionPeriods_6_20["expYear"] = diccionario[i]
            if i == "Mes_Pago_6_20":
                contributionPeriods_6_20["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_6_20":
                contributionPeriods_6_20["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_7_20
            if i == "Ingresos_Pago_7_20":
                contributionPeriods_7_20["curAmt"] = diccionario[i]
            if i == "Anio_Pago_7_20":
                contributionPeriods_7_20["expYear"] = diccionario[i]
            if i == "Mes_Pago_7_20":
                contributionPeriods_7_20["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_7_20":
                contributionPeriods_7_20["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_8_20
            if i == "Ingresos_Pago_8_20":
                contributionPeriods_8_20["curAmt"] = diccionario[i]
            if i == "Anio_Pago_8_20":
                contributionPeriods_8_20["expYear"] = diccionario[i]
            if i == "Mes_Pago_8_20":
                contributionPeriods_8_20["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_8_20":
                contributionPeriods_8_20["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_9_20
            if i == "Ingresos_Pago_9_20":
                contributionPeriods_9_20["curAmt"] = diccionario[i]
            if i == "Anio_Pago_9_20":
                contributionPeriods_9_20["expYear"] = diccionario[i]
            if i == "Mes_Pago_9_20":
                contributionPeriods_9_20["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_9_20":
                contributionPeriods_9_20["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_10_20
            if i == "Ingresos_Pago_10_20":
                contributionPeriods_10_20["curAmt"] = diccionario[i]
            if i == "Anio_Pago_10_20":
                contributionPeriods_10_20["expYear"] = diccionario[i]
            if i == "Mes_Pago_10_20":
                contributionPeriods_10_20["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_10_20":
                contributionPeriods_10_20["paymentInd"] = diccionario[i]

            #estructura de person.contributionPeriods_11_20
            if i == "Ingresos_Pago_11_20":
                contributionPeriods_11_20["curAmt"] = diccionario[i]
            if i == "Anio_Pago_11_20":
                contributionPeriods_11_20["expYear"] = diccionario[i]
            if i == "Mes_Pago_11_20":
                contributionPeriods_11_20["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_11_20":
                contributionPeriods_11_20["paymentInd"] = diccionario[i]
            
            #estructura de person.contributionPeriods_12_20
            if i == "Ingresos_Pago_12_20":
                contributionPeriods_12_20["curAmt"] = diccionario[i]
            if i == "Anio_Pago_12_20":
                contributionPeriods_12_20["expYear"] = diccionario[i]
            if i == "Mes_Pago_12_20":
                contributionPeriods_12_20["expMonth"] = diccionario[i]
            if i == "Pago_Realizado_12_20":
                contributionPeriods_12_20["paymentInd"] = diccionario[i]                                                                                


#############################################################################################################
####################################### EMPLEADOR 1 #########################################################
#############################################################################################################
        est_contr_1 = {}
        
        contributionPeriods_cont_1 = []

        contributionPeriods_cont_1.append(contributionPeriods_1.copy())
        contributionPeriods_cont_1.append(contributionPeriods_2.copy())
        contributionPeriods_cont_1.append(contributionPeriods_3.copy())
        contributionPeriods_cont_1.append(contributionPeriods_4.copy())
        contributionPeriods_cont_1.append(contributionPeriods_5.copy())
        contributionPeriods_cont_1.append(contributionPeriods_6.copy())
        contributionPeriods_cont_1.append(contributionPeriods_7.copy())
        contributionPeriods_cont_1.append(contributionPeriods_8.copy())
        contributionPeriods_cont_1.append(contributionPeriods_9.copy())
        contributionPeriods_cont_1.append(contributionPeriods_10.copy())
        contributionPeriods_cont_1.append(contributionPeriods_11.copy())
        contributionPeriods_cont_1.append(contributionPeriods_12.copy())
        
        est_contr_1 ["contributions"] = contributions_1
        est_contr_1 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_1

        contr_1 = est_contr_1["contributions"]
        
        #print (contr_1)

#############################################################################################################
####################################### EMPLEADOR 2 #########################################################
#############################################################################################################

        est_contr_2 = {}
        
        contributionPeriods_cont_2 = []

        contributionPeriods_cont_2.append(contributionPeriods_1_2.copy())
        contributionPeriods_cont_2.append(contributionPeriods_2_2.copy())
        contributionPeriods_cont_2.append(contributionPeriods_3_2.copy())
        contributionPeriods_cont_2.append(contributionPeriods_4_2.copy())
        contributionPeriods_cont_2.append(contributionPeriods_5_2.copy())
        contributionPeriods_cont_2.append(contributionPeriods_6_2.copy())
        contributionPeriods_cont_2.append(contributionPeriods_7_2.copy())
        contributionPeriods_cont_2.append(contributionPeriods_8_2.copy())
        contributionPeriods_cont_2.append(contributionPeriods_9_2.copy())
        contributionPeriods_cont_2.append(contributionPeriods_10_2.copy())
        contributionPeriods_cont_2.append(contributionPeriods_11_2.copy())
        contributionPeriods_cont_2.append(contributionPeriods_12_2.copy())

        est_contr_2 ["contributions"] = contributions_2
        est_contr_2 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_2

        contr_2 = est_contr_2["contributions"]

#############################################################################################################
####################################### EMPLEADOR 3 #########################################################
#############################################################################################################
        est_contr_3 = {}
        
        contributionPeriods_cont_3 = []

        contributionPeriods_cont_3.append(contributionPeriods_1_3.copy())
        contributionPeriods_cont_3.append(contributionPeriods_2_3.copy())
        contributionPeriods_cont_3.append(contributionPeriods_3_3.copy())
        contributionPeriods_cont_3.append(contributionPeriods_4_3.copy())
        contributionPeriods_cont_3.append(contributionPeriods_5_3.copy())
        contributionPeriods_cont_3.append(contributionPeriods_6_3.copy())
        contributionPeriods_cont_3.append(contributionPeriods_7_3.copy())
        contributionPeriods_cont_3.append(contributionPeriods_8_3.copy())
        contributionPeriods_cont_3.append(contributionPeriods_9_3.copy())
        contributionPeriods_cont_3.append(contributionPeriods_10_3.copy())
        contributionPeriods_cont_3.append(contributionPeriods_11_3.copy())
        contributionPeriods_cont_3.append(contributionPeriods_12_3.copy())

        est_contr_3 ["contributions"] = contributions_3
        est_contr_3 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_3

        contr_3 = est_contr_3["contributions"]

#############################################################################################################
####################################### EMPLEADOR 4 #########################################################
#############################################################################################################
        est_contr_4 = {}
        
        contributionPeriods_cont_4 = []

        contributionPeriods_cont_4.append(contributionPeriods_1_4.copy())
        contributionPeriods_cont_4.append(contributionPeriods_2_4.copy())
        contributionPeriods_cont_4.append(contributionPeriods_3_4.copy())
        contributionPeriods_cont_4.append(contributionPeriods_4_4.copy())
        contributionPeriods_cont_4.append(contributionPeriods_5_4.copy())
        contributionPeriods_cont_4.append(contributionPeriods_6_4.copy())
        contributionPeriods_cont_4.append(contributionPeriods_7_4.copy())
        contributionPeriods_cont_4.append(contributionPeriods_8_4.copy())
        contributionPeriods_cont_4.append(contributionPeriods_9_4.copy())
        contributionPeriods_cont_4.append(contributionPeriods_10_4.copy())
        contributionPeriods_cont_4.append(contributionPeriods_11_4.copy())
        contributionPeriods_cont_4.append(contributionPeriods_12_4.copy())

        est_contr_4 ["contributions"] = contributions_4
        est_contr_4 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_4

        contr_4 = est_contr_4["contributions"]

#############################################################################################################
####################################### EMPLEADOR 5 #########################################################
#############################################################################################################
        est_contr_5 = {}
        
        contributionPeriods_cont_5 = []

        contributionPeriods_cont_5.append(contributionPeriods_1_5.copy())
        contributionPeriods_cont_5.append(contributionPeriods_2_5.copy())
        contributionPeriods_cont_5.append(contributionPeriods_3_5.copy())
        contributionPeriods_cont_5.append(contributionPeriods_4_5.copy())
        contributionPeriods_cont_5.append(contributionPeriods_5_5.copy())
        contributionPeriods_cont_5.append(contributionPeriods_6_5.copy())
        contributionPeriods_cont_5.append(contributionPeriods_7_5.copy())
        contributionPeriods_cont_5.append(contributionPeriods_8_5.copy())
        contributionPeriods_cont_5.append(contributionPeriods_9_5.copy())
        contributionPeriods_cont_5.append(contributionPeriods_10_5.copy())
        contributionPeriods_cont_5.append(contributionPeriods_11_5.copy())
        contributionPeriods_cont_5.append(contributionPeriods_12_5.copy())

        est_contr_5 ["contributions"] = contributions_5
        est_contr_5 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_5

        contr_5 = est_contr_5["contributions"]

#############################################################################################################
####################################### EMPLEADOR 6 #########################################################
#############################################################################################################
        est_contr_6 = {}
        
        contributionPeriods_cont_6 = []

        contributionPeriods_cont_6.append(contributionPeriods_1_6.copy())
        contributionPeriods_cont_6.append(contributionPeriods_2_6.copy())
        contributionPeriods_cont_6.append(contributionPeriods_3_6.copy())
        contributionPeriods_cont_6.append(contributionPeriods_4_6.copy())
        contributionPeriods_cont_6.append(contributionPeriods_5_6.copy())
        contributionPeriods_cont_6.append(contributionPeriods_6_6.copy())
        contributionPeriods_cont_6.append(contributionPeriods_7_6.copy())
        contributionPeriods_cont_6.append(contributionPeriods_8_6.copy())
        contributionPeriods_cont_6.append(contributionPeriods_9_6.copy())
        contributionPeriods_cont_6.append(contributionPeriods_10_6.copy())
        contributionPeriods_cont_6.append(contributionPeriods_11_6.copy())
        contributionPeriods_cont_6.append(contributionPeriods_12_6.copy())

        est_contr_6 ["contributions"] = contributions_6
        est_contr_6 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_6

        contr_6 = est_contr_6["contributions"]

#############################################################################################################
####################################### EMPLEADOR 7 #########################################################
#############################################################################################################
        est_contr_7 = {}
        
        contributionPeriods_cont_7 = []

        contributionPeriods_cont_7.append(contributionPeriods_1_7.copy())
        contributionPeriods_cont_7.append(contributionPeriods_2_7.copy())
        contributionPeriods_cont_7.append(contributionPeriods_3_7.copy())
        contributionPeriods_cont_7.append(contributionPeriods_4_7.copy())
        contributionPeriods_cont_7.append(contributionPeriods_5_7.copy())
        contributionPeriods_cont_7.append(contributionPeriods_6_7.copy())
        contributionPeriods_cont_7.append(contributionPeriods_7_7.copy())
        contributionPeriods_cont_7.append(contributionPeriods_8_7.copy())
        contributionPeriods_cont_7.append(contributionPeriods_9_7.copy())
        contributionPeriods_cont_7.append(contributionPeriods_10_7.copy())
        contributionPeriods_cont_7.append(contributionPeriods_11_7.copy())
        contributionPeriods_cont_7.append(contributionPeriods_12_7.copy())

        est_contr_7 ["contributions"] = contributions_7
        est_contr_7 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_7

        contr_7 = est_contr_7["contributions"]

#############################################################################################################
####################################### EMPLEADOR 8 #########################################################
#############################################################################################################
        est_contr_8 = {}
        
        contributionPeriods_cont_8 = []

        contributionPeriods_cont_8.append(contributionPeriods_1_8.copy())
        contributionPeriods_cont_8.append(contributionPeriods_2_8.copy())
        contributionPeriods_cont_8.append(contributionPeriods_3_8.copy())
        contributionPeriods_cont_8.append(contributionPeriods_4_8.copy())
        contributionPeriods_cont_8.append(contributionPeriods_5_8.copy())
        contributionPeriods_cont_8.append(contributionPeriods_6_8.copy())
        contributionPeriods_cont_8.append(contributionPeriods_7_8.copy())
        contributionPeriods_cont_8.append(contributionPeriods_8_8.copy())
        contributionPeriods_cont_8.append(contributionPeriods_9_8.copy())
        contributionPeriods_cont_8.append(contributionPeriods_10_8.copy())
        contributionPeriods_cont_8.append(contributionPeriods_11_8.copy())
        contributionPeriods_cont_8.append(contributionPeriods_12_8.copy())

        est_contr_8 ["contributions"] = contributions_8
        est_contr_8 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_8

        contr_8 = est_contr_8["contributions"]

#############################################################################################################
####################################### EMPLEADOR 9 #########################################################
#############################################################################################################
        est_contr_9 = {}
        
        contributionPeriods_cont_9 = []

        contributionPeriods_cont_9.append(contributionPeriods_1_9.copy())
        contributionPeriods_cont_9.append(contributionPeriods_2_9.copy())
        contributionPeriods_cont_9.append(contributionPeriods_3_9.copy())
        contributionPeriods_cont_9.append(contributionPeriods_4_9.copy())
        contributionPeriods_cont_9.append(contributionPeriods_5_9.copy())
        contributionPeriods_cont_9.append(contributionPeriods_6_9.copy())
        contributionPeriods_cont_9.append(contributionPeriods_7_9.copy())
        contributionPeriods_cont_9.append(contributionPeriods_8_9.copy())
        contributionPeriods_cont_9.append(contributionPeriods_9_9.copy())
        contributionPeriods_cont_9.append(contributionPeriods_10_9.copy())
        contributionPeriods_cont_9.append(contributionPeriods_11_9.copy())
        contributionPeriods_cont_9.append(contributionPeriods_12_9.copy())

        est_contr_9 ["contributions"] = contributions_9
        est_contr_9 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_9

        contr_9 = est_contr_9["contributions"]

#############################################################################################################
####################################### EMPLEADOR 10 #########################################################
#############################################################################################################
        est_contr_10 = {}
        
        contributionPeriods_cont_10 = []

        contributionPeriods_cont_10.append(contributionPeriods_1_10.copy())
        contributionPeriods_cont_10.append(contributionPeriods_2_10.copy())
        contributionPeriods_cont_10.append(contributionPeriods_3_10.copy())
        contributionPeriods_cont_10.append(contributionPeriods_4_10.copy())
        contributionPeriods_cont_10.append(contributionPeriods_5_10.copy())
        contributionPeriods_cont_10.append(contributionPeriods_6_10.copy())
        contributionPeriods_cont_10.append(contributionPeriods_7_10.copy())
        contributionPeriods_cont_10.append(contributionPeriods_8_10.copy())
        contributionPeriods_cont_10.append(contributionPeriods_9_10.copy())
        contributionPeriods_cont_10.append(contributionPeriods_10_10.copy())
        contributionPeriods_cont_10.append(contributionPeriods_11_10.copy())
        contributionPeriods_cont_10.append(contributionPeriods_12_10.copy())

        est_contr_10 ["contributions"] = contributions_10
        est_contr_10 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_10

        contr_10 = est_contr_10["contributions"]

#############################################################################################################
####################################### EMPLEADOR 11 #########################################################
#############################################################################################################
        est_contr_11 = {}
        
        contributionPeriods_cont_11 = []

        contributionPeriods_cont_11.append(contributionPeriods_1_11.copy())
        contributionPeriods_cont_11.append(contributionPeriods_2_11.copy())
        contributionPeriods_cont_11.append(contributionPeriods_3_11.copy())
        contributionPeriods_cont_11.append(contributionPeriods_4_11.copy())
        contributionPeriods_cont_11.append(contributionPeriods_5_11.copy())
        contributionPeriods_cont_11.append(contributionPeriods_6_11.copy())
        contributionPeriods_cont_11.append(contributionPeriods_7_11.copy())
        contributionPeriods_cont_11.append(contributionPeriods_8_11.copy())
        contributionPeriods_cont_11.append(contributionPeriods_9_11.copy())
        contributionPeriods_cont_11.append(contributionPeriods_10_11.copy())
        contributionPeriods_cont_11.append(contributionPeriods_11_11.copy())
        contributionPeriods_cont_11.append(contributionPeriods_12_11.copy())

        est_contr_11 ["contributions"] = contributions_11
        est_contr_11 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_11

        contr_11 = est_contr_11["contributions"]

#############################################################################################################
####################################### EMPLEADOR 12 #########################################################
#############################################################################################################
        est_contr_12 = {}
        
        contributionPeriods_cont_12 = []

        contributionPeriods_cont_12.append(contributionPeriods_1_12.copy())
        contributionPeriods_cont_12.append(contributionPeriods_2_12.copy())
        contributionPeriods_cont_12.append(contributionPeriods_3_12.copy())
        contributionPeriods_cont_12.append(contributionPeriods_4_12.copy())
        contributionPeriods_cont_12.append(contributionPeriods_5_12.copy())
        contributionPeriods_cont_12.append(contributionPeriods_6_12.copy())
        contributionPeriods_cont_12.append(contributionPeriods_7_12.copy())
        contributionPeriods_cont_12.append(contributionPeriods_8_12.copy())
        contributionPeriods_cont_12.append(contributionPeriods_9_12.copy())
        contributionPeriods_cont_12.append(contributionPeriods_10_12.copy())
        contributionPeriods_cont_12.append(contributionPeriods_11_12.copy())
        contributionPeriods_cont_12.append(contributionPeriods_12_12.copy())

        est_contr_12 ["contributions"] = contributions_12
        est_contr_12 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_12

        contr_12 = est_contr_12["contributions"]

#############################################################################################################
####################################### EMPLEADOR 13 ########################################################
#############################################################################################################
        est_contr_13 = {}
        
        contributionPeriods_cont_13 = []

        contributionPeriods_cont_13.append(contributionPeriods_1_13.copy())
        contributionPeriods_cont_13.append(contributionPeriods_2_13.copy())
        contributionPeriods_cont_13.append(contributionPeriods_3_13.copy())
        contributionPeriods_cont_13.append(contributionPeriods_4_13.copy())
        contributionPeriods_cont_13.append(contributionPeriods_5_13.copy())
        contributionPeriods_cont_13.append(contributionPeriods_6_13.copy())
        contributionPeriods_cont_13.append(contributionPeriods_7_13.copy())
        contributionPeriods_cont_13.append(contributionPeriods_8_13.copy())
        contributionPeriods_cont_13.append(contributionPeriods_9_13.copy())
        contributionPeriods_cont_13.append(contributionPeriods_10_13.copy())
        contributionPeriods_cont_13.append(contributionPeriods_11_13.copy())
        contributionPeriods_cont_13.append(contributionPeriods_12_13.copy())

        est_contr_13 ["contributions"] = contributions_13
        est_contr_13 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_13

        contr_13 = est_contr_13["contributions"]

#############################################################################################################
####################################### EMPLEADOR 14 ########################################################
#############################################################################################################
        est_contr_14 = {}
        
        contributionPeriods_cont_14 = []

        contributionPeriods_cont_14.append(contributionPeriods_1_14.copy())
        contributionPeriods_cont_14.append(contributionPeriods_2_14.copy())
        contributionPeriods_cont_14.append(contributionPeriods_3_14.copy())
        contributionPeriods_cont_14.append(contributionPeriods_4_14.copy())
        contributionPeriods_cont_14.append(contributionPeriods_5_14.copy())
        contributionPeriods_cont_14.append(contributionPeriods_6_14.copy())
        contributionPeriods_cont_14.append(contributionPeriods_7_14.copy())
        contributionPeriods_cont_14.append(contributionPeriods_8_14.copy())
        contributionPeriods_cont_14.append(contributionPeriods_9_14.copy())
        contributionPeriods_cont_14.append(contributionPeriods_10_14.copy())
        contributionPeriods_cont_14.append(contributionPeriods_11_14.copy())
        contributionPeriods_cont_14.append(contributionPeriods_12_14.copy())

        est_contr_14 ["contributions"] = contributions_14
        est_contr_14 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_14

        contr_14 = est_contr_14["contributions"]

#############################################################################################################
####################################### EMPLEADOR 15 ########################################################
#############################################################################################################
        est_contr_15 = {}
        
        contributionPeriods_cont_15 = []

        contributionPeriods_cont_15.append(contributionPeriods_1_15.copy())
        contributionPeriods_cont_15.append(contributionPeriods_2_15.copy())
        contributionPeriods_cont_15.append(contributionPeriods_3_15.copy())
        contributionPeriods_cont_15.append(contributionPeriods_4_15.copy())
        contributionPeriods_cont_15.append(contributionPeriods_5_15.copy())
        contributionPeriods_cont_15.append(contributionPeriods_6_15.copy())
        contributionPeriods_cont_15.append(contributionPeriods_7_15.copy())
        contributionPeriods_cont_15.append(contributionPeriods_8_15.copy())
        contributionPeriods_cont_15.append(contributionPeriods_9_15.copy())
        contributionPeriods_cont_15.append(contributionPeriods_10_15.copy())
        contributionPeriods_cont_15.append(contributionPeriods_11_15.copy())
        contributionPeriods_cont_15.append(contributionPeriods_12_15.copy())

        est_contr_15 ["contributions"] = contributions_15
        est_contr_15 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_15

        contr_15 = est_contr_15["contributions"]

#############################################################################################################
####################################### EMPLEADOR 16 ########################################################
#############################################################################################################
        est_contr_16 = {}
        
        contributionPeriods_cont_16 = []

        contributionPeriods_cont_16.append(contributionPeriods_1_16.copy())
        contributionPeriods_cont_16.append(contributionPeriods_2_16.copy())
        contributionPeriods_cont_16.append(contributionPeriods_3_16.copy())
        contributionPeriods_cont_16.append(contributionPeriods_4_16.copy())
        contributionPeriods_cont_16.append(contributionPeriods_5_16.copy())
        contributionPeriods_cont_16.append(contributionPeriods_6_16.copy())
        contributionPeriods_cont_16.append(contributionPeriods_7_16.copy())
        contributionPeriods_cont_16.append(contributionPeriods_8_16.copy())
        contributionPeriods_cont_16.append(contributionPeriods_9_16.copy())
        contributionPeriods_cont_16.append(contributionPeriods_10_16.copy())
        contributionPeriods_cont_16.append(contributionPeriods_11_16.copy())
        contributionPeriods_cont_16.append(contributionPeriods_12_16.copy())

        est_contr_16 ["contributions"] = contributions_16
        est_contr_16 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_16

        contr_16 = est_contr_16["contributions"]

#############################################################################################################
####################################### EMPLEADOR 17 ########################################################
#############################################################################################################
        est_contr_17 = {}
        
        contributionPeriods_cont_17 = []

        contributionPeriods_cont_17.append(contributionPeriods_1_17.copy())
        contributionPeriods_cont_17.append(contributionPeriods_2_17.copy())
        contributionPeriods_cont_17.append(contributionPeriods_3_17.copy())
        contributionPeriods_cont_17.append(contributionPeriods_4_17.copy())
        contributionPeriods_cont_17.append(contributionPeriods_5_17.copy())
        contributionPeriods_cont_17.append(contributionPeriods_6_17.copy())
        contributionPeriods_cont_17.append(contributionPeriods_7_17.copy())
        contributionPeriods_cont_17.append(contributionPeriods_8_17.copy())
        contributionPeriods_cont_17.append(contributionPeriods_9_17.copy())
        contributionPeriods_cont_17.append(contributionPeriods_10_17.copy())
        contributionPeriods_cont_17.append(contributionPeriods_11_17.copy())
        contributionPeriods_cont_17.append(contributionPeriods_12_17.copy())

        est_contr_17 ["contributions"] = contributions_17
        est_contr_17 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_17

        contr_17 = est_contr_17["contributions"]

#############################################################################################################
####################################### EMPLEADOR 18 ########################################################
#############################################################################################################
        est_contr_18 = {}
        
        contributionPeriods_cont_18 = []

        contributionPeriods_cont_18.append(contributionPeriods_1_18.copy())
        contributionPeriods_cont_18.append(contributionPeriods_2_18.copy())
        contributionPeriods_cont_18.append(contributionPeriods_3_18.copy())
        contributionPeriods_cont_18.append(contributionPeriods_4_18.copy())
        contributionPeriods_cont_18.append(contributionPeriods_5_18.copy())
        contributionPeriods_cont_18.append(contributionPeriods_6_18.copy())
        contributionPeriods_cont_18.append(contributionPeriods_7_18.copy())
        contributionPeriods_cont_18.append(contributionPeriods_8_18.copy())
        contributionPeriods_cont_18.append(contributionPeriods_9_18.copy())
        contributionPeriods_cont_18.append(contributionPeriods_10_18.copy())
        contributionPeriods_cont_18.append(contributionPeriods_11_18.copy())
        contributionPeriods_cont_18.append(contributionPeriods_12_18.copy())

        est_contr_18 ["contributions"] = contributions_18
        est_contr_18 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_18

        contr_18 = est_contr_18["contributions"]

#############################################################################################################
####################################### EMPLEADOR 19 ########################################################
#############################################################################################################
        est_contr_19 = {}
        
        contributionPeriods_cont_19 = []

        contributionPeriods_cont_19.append(contributionPeriods_1_19.copy())
        contributionPeriods_cont_19.append(contributionPeriods_2_19.copy())
        contributionPeriods_cont_19.append(contributionPeriods_3_19.copy())
        contributionPeriods_cont_19.append(contributionPeriods_4_19.copy())
        contributionPeriods_cont_19.append(contributionPeriods_5_19.copy())
        contributionPeriods_cont_19.append(contributionPeriods_6_19.copy())
        contributionPeriods_cont_19.append(contributionPeriods_7_19.copy())
        contributionPeriods_cont_19.append(contributionPeriods_8_19.copy())
        contributionPeriods_cont_19.append(contributionPeriods_9_19.copy())
        contributionPeriods_cont_19.append(contributionPeriods_10_19.copy())
        contributionPeriods_cont_19.append(contributionPeriods_11_19.copy())
        contributionPeriods_cont_19.append(contributionPeriods_12_19.copy())

        est_contr_19 ["contributions"] = contributions_19
        est_contr_19 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_19

        contr_19 = est_contr_19["contributions"]

#############################################################################################################
####################################### EMPLEADOR 20 ########################################################
#############################################################################################################
        est_contr_20 = {}
        
        contributionPeriods_cont_20 = []

        contributionPeriods_cont_20.append(contributionPeriods_1_20.copy())
        contributionPeriods_cont_20.append(contributionPeriods_2_20.copy())
        contributionPeriods_cont_20.append(contributionPeriods_3_20.copy())
        contributionPeriods_cont_20.append(contributionPeriods_4_20.copy())
        contributionPeriods_cont_20.append(contributionPeriods_5_20.copy())
        contributionPeriods_cont_20.append(contributionPeriods_6_20.copy())
        contributionPeriods_cont_20.append(contributionPeriods_7_20.copy())
        contributionPeriods_cont_20.append(contributionPeriods_8_20.copy())
        contributionPeriods_cont_20.append(contributionPeriods_9_20.copy())
        contributionPeriods_cont_20.append(contributionPeriods_10_20.copy())
        contributionPeriods_cont_20.append(contributionPeriods_11_20.copy())
        contributionPeriods_cont_20.append(contributionPeriods_12_20.copy())

        est_contr_20 ["contributions"] = contributions_20
        est_contr_20 ["contributions"]["contributionPeriods"] = contributionPeriods_cont_20

        contr_20 = est_contr_20["contributions"]                                                                

#############################################################################################################
######################## UNIR LOS CONTRIBUTION PERIODS EN UNA LISTA #########################################
#############################################################################################################

        all_contribution_Periods = []
        
        #all_contribution_Periods.append(general_sumary)
        all_contribution_Periods.append(contr_1)
        all_contribution_Periods.append(contr_2)
        all_contribution_Periods.append(contr_3)
        all_contribution_Periods.append(contr_4)
        all_contribution_Periods.append(contr_5)
        all_contribution_Periods.append(contr_6)
        all_contribution_Periods.append(contr_7)
        all_contribution_Periods.append(contr_8)
        all_contribution_Periods.append(contr_9)
        all_contribution_Periods.append(contr_10)
        all_contribution_Periods.append(contr_11)
        all_contribution_Periods.append(contr_12)
        all_contribution_Periods.append(contr_13)
        all_contribution_Periods.append(contr_14)
        all_contribution_Periods.append(contr_15)
        all_contribution_Periods.append(contr_16)
        all_contribution_Periods.append(contr_17)
        all_contribution_Periods.append(contr_18)
        all_contribution_Periods.append(contr_19)
        all_contribution_Periods.append(contr_20)

        estructura["person"] = dict_person
        estructura["person"]["generalSummary"] = general_sumary
        estructura ["person"]["contributions"] = all_contribution_Periods

        person = estructura
        expDt = estructura["Fecha_de_Consulta"]
        expDt = datetime.strptime(expDt, '%d/%m/%Y %H:%M:%S %p')
        expDt = expDt.isoformat() 
        container.upsert_item({'id': id_unico, 'expDt':expDt, 'person' :estructura["person"] })
        print("Esta es la estructura")
        print(estructura) 

else:
    # La solicitud no fue exitosa
    print("Error al realizar la solicitud:", response.status_code)
