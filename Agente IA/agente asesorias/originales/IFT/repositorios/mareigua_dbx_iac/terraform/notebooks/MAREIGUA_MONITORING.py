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


# COMMAND ----------

URL = os.environ["COSMOS_DB_ENDPOINT"]
KEY = os.environ["COSMOS_DB_KEY"]
client = CosmosClient(URL, credential=KEY)
DATABASE_NAME = os.environ["COSMOS_DB_NAME"]
database = client.get_database_client(DATABASE_NAME)
CONTAINER_NAME = os.environ["COSMOS_DB_CONTAINER_NAME"]
container = database.get_container_client(CONTAINER_NAME)

# COMMAND ----------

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

# COMMAND ----------

def remove_empty_values(d):
    #return {k: remove_empty_values(v) if isinstance(v, dict) else v for k, v in d.items() if v or isinstance(v, bool)}
    return {k: remove_empty_values(v) if isinstance(v, dict) else v for k, v in d.items() if isinstance(v, bool) or v is None or isinstance(v, (str, list, dict, tuple, set))}


# COMMAND ----------


def flatten_dict(d, parent_key='', sep='_'):
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        elif isinstance(v, list):
            for i, item in enumerate(v):
                if isinstance(item, dict):
                    items.extend(flatten_dict(item, f"{new_key}{sep}{i}", sep=sep).items())
                else:
                    items.append((f"{new_key}{sep}{i}", item))
        else:
            items.append((new_key, v))
    return dict(items)

# COMMAND ----------

def data_blob():
    # Conexión al contenedor de blobs
    storage_service_client = BlobServiceClient.from_connection_string(os.environ["STORAGE_CLIENT"])

    # Nombre del archivo y ruta en el contenedor
    Container_name = os.environ["DATA_BLOB_CONTAINER_NAME"] 
    data = os.environ["DATA_BLOB_MONITOR"]

    # Obtener una referencia al blob
    blob_client = storage_service_client.get_blob_client(container=Container_name, blob=data)

    # Descargar el contenido del blob
    infor = blob_client.download_blob().readall()
    infor = infor.decode('UTF-8')

    infor = infor.replace("\n",",")
    split_data = infor.split(",")

    return split_data

data = data_blob() 

# COMMAND ----------

def data_blob_entrada(path_entrada):
    
    path_entrada = path_entrada.replace("\r", "")
    
    # Conexión al contenedor de blobs
    storage_service_client = BlobServiceClient.from_connection_string(os.environ["STORAGE_CLIENT"])

    # Nombre del archivo y ruta en el contenedor
    Container_name = os.environ["MAR_INT_CONT_RECEIVE"]
    data = path_entrada

    # Obtener una referencia al blob
    blob_client = storage_service_client.get_blob_client(container=Container_name, blob=data)

    # Descargar el contenido del blob
    infor = blob_client.download_blob().readall()
    infor = infor.decode('UTF-8')

    infor = infor.replace("\n",",")
    infor = infor.replace("\r","")
    
    split_data = infor.split(",")

    return split_data

# COMMAND ----------

entrada = data[0]
print ("data entrada: ", entrada)

salida = data[1]
print ("data salida: ", salida)

# COMMAND ----------

data_entrada = data_blob_entrada(entrada)

listas_formadas = []

for i in data_entrada:
    listas = i.split("|")
    if len(listas) >= 3 and listas[2] != "No Exitoso":
        listas_formadas.append(listas)

# COMMAND ----------

if len(listas_formadas) >= 2:
    # Tomar la primera lista como índices
    indices = listas_formadas[0]

    # Inicializar una lista para almacenar los diccionarios
    diccionarios = []

    # Iterar sobre las listas omitiendo la primera
    for lista in listas_formadas[1:]:
        # Verificar que la lista tiene al menos un elemento
        if len(lista) >= 1:
            # Crear un diccionario combinando índices y valores
            diccionario = {indice: valor for indice, valor in zip(indices, lista)}
            # Agregar el diccionario a la lista de diccionarios
            diccionarios.append(diccionario)
        else:
            print("La lista debe tener al menos un elemento.")

    # Imprimir la lista de diccionarios
    #print(diccionarios)
else:
    print("La lista de listas debe tener al menos dos elementos.")


print(type(diccionarios))
# Reemplazar el non-breaking space con un espacio normal en cada diccionario de la lista


for diccionario in diccionarios:
    for clave, valor in diccionario.items():
        diccionario[clave] = valor.replace("\u00A0", "")

cabe = []
dat = []

for i in diccionarios: 
    if "Id Consulta" in i and "Tipo de Documento" in i:
        # Crear un nuevo diccionario con la estructura modificada
        id_unico =  i["Tipo de Documento"]+"-"+i["Número de Documento"]
        fecha_consulta = i["Fecha de Consulta"]

        #Fecha en formato d/m/aaaa hh:mm:ss AM/PM - convertir a ISO
        if 'm' in fecha_consulta.lower():
            fecha1 = datetime.strptime(fecha_consulta, "%d/%m/%Y %I:%M:%S %p")
            fecha_consulta = fecha1.isoformat()

        #Fecha en formato ISO - convertir a ISO
        elif 't' in fecha_consulta.lower():
            fecha1 = datetime.fromisoformat(fecha_consulta)
            fecha_consulta = fecha1.isoformat()
        #Fecha en formato d/m/aaaa HH:MM:SS (24h) - convertir a ISO
        else:
            fecha1 = datetime.strptime(fecha_consulta, "%d/%m/%Y %H:%M:%S")
            fecha_consulta = fecha1.isoformat()
            
        diccionario_salida = {
            "id": id_unico,
            "expDt": fecha_consulta,
            "person": 
                {
                    "queryId": i.get("Id Consulta"),
                    "response" : i.get("Respuesta"),
                    "typeDocument":i.get("Tipo de Documento"),
                    "numberDocument":i.get("Número de Documento"),
                    "firstName": i.get("Primer Nombre"),
                    "middleName":i.get("Segundo Nombre"),
                    "lastName": i.get("Primer Apellido"),
                    "secondLastName": i.get("Segundo Apellido"),
                    "EPSName": i.get("EPS"),
                    "AFPName": i.get("AFP"),
                    "generalSummary": {"averageCurAmt":i.get("Promedio Ingresos del cotizante"),
                                        "mediamCurAmt":i.get("Mediana Ingresos del cotizante"),
                                        "standardDeviation":i.get("Desviacion estándar"),
                                        "min":i.get("Ingreso minimo del cotizante"),
                                        "max":i.get("Ingreso maximo del cotizante"),
                                        "slope":i.get("Pendiente de ingresos"),
                                        "tendency":i.get("Tendencia de ingresos"),
                                        "monthCount":i.get("Meses continuidad"),
                                        "contributorsCount":i.get("Cantidad fuentes de ingreso"),
                                        "overallPercentile":i.get("Percentil general")
                    },
                    "contributions": 
                        [
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 1"),
                                "numberDocument": i.get ("Número de documento del empleador 1"),
                                "fullName": i.get("Razón Social del empleador 1"),
                                "businessType": i.get("Actividad econ empleador 1"),
                                "businessDesc": i.get ("Descripción actividad empleador 1",""),
                                "contributingClass": i.get("Clase aportante 1"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 1"),
                                "socialProteccion": i.get("Piso Proteccion Social 1"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 1"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 1"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 1"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 1"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 1"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 1"),
                                "riskLevel":i.get("Nivel Riesgo empleador 1"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 1"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 1"),
                                "min": i.get("Ingreso minimo del empleador 1"),
                                "max": i.get("Ingreso maximo del empleador 1"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_1"),
                                            "expYear": i.get("Anio Pago 1_1"),
                                            "expMonth": i.get("Mes Pago 1_1"),
                                            "paymentInd":i.get("Pago Realizado 1_1")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_1"),
                                            "expYear": i.get("Anio Pago 2_1"),
                                            "expMonth": i.get("Mes Pago 2_1"),
                                            "paymentInd":i.get("Pago Realizado 2_1")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_1"),
                                            "expYear": i.get("Anio Pago 3_1"),
                                            "expMonth": i.get("Mes Pago 3_1"),
                                            "paymentInd":i.get("Pago Realizado 3_1")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_1"),
                                            "expYear": i.get("Anio Pago 4_1"),
                                            "expMonth": i.get("Mes Pago 4_1"),
                                            "paymentInd":i.get("Pago Realizado 4_1")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_1"),
                                            "expYear": i.get("Anio Pago 5_1"),
                                            "expMonth": i.get("Mes Pago 5_1"),
                                            "paymentInd":i.get("Pago Realizado 5_1")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_1"),
                                            "expYear": i.get("Anio Pago 6_1"),
                                            "expMonth": i.get("Mes Pago 6_1"),
                                            "paymentInd":i.get("Pago Realizado 6_1")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_1"),
                                            "expYear": i.get("Anio Pago 7_1"),
                                            "expMonth": i.get("Mes Pago 7_1"),
                                            "paymentInd":i.get("Pago Realizado 7_1")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_1"),
                                            "expYear": i.get("Anio Pago 8_1"),
                                            "expMonth": i.get("Mes Pago 8_1"),
                                            "paymentInd":i.get("Pago Realizado 8_1")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_1"),
                                            "expYear": i.get("Anio Pago 9_1"),
                                            "expMonth": i.get("Mes Pago 9_1"),
                                            "paymentInd":i.get("Pago Realizado 9_1")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_1"),
                                            "expYear": i.get("Anio Pago 10_1"),
                                            "expMonth": i.get("Mes Pago 10_1"),
                                            "paymentInd":i.get("Pago Realizado 10_1")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_1"),
                                            "expYear": i.get("Anio Pago 11_1"),
                                            "expMonth": i.get("Mes Pago 11_1"),
                                            "paymentInd":i.get("Pago Realizado 11_1")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_1"),
                                            "expYear": i.get("Anio Pago 12_1"),
                                            "expMonth": i.get("Mes Pago 12_1"),
                                            "paymentInd":i.get("Pago Realizado 12_1")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 2"),
                                "numberDocument": i.get ("Número de documento del empleador 2"),
                                "fullName": i.get("Razón Social del empleador 2"),
                                "businessType": i.get("Actividad econ empleador 2"),
                                "businessDesc": i.get ("Descripción actividad empleador 2",""),
                                "contributingClass": i.get("Clase aportante 2"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 2"),
                                "socialProteccion": i.get("Piso Proteccion Social 2"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 2"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 2"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 2"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 2"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 2"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 2"),
                                "riskLevel":i.get("Nivel Riesgo empleador 2"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 2"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 2"),
                                "min": i.get("Ingreso minimo del empleador 2"),
                                "max": i.get("Ingreso maximo del empleador 2"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_2"),
                                            "expYear": i.get("Anio Pago 1_2"),
                                            "expMonth": i.get("Mes Pago 1_2"),
                                            "paymentInd":i.get("Pago Realizado 1_2")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_2"),
                                            "expYear": i.get("Anio Pago 2_2"),
                                            "expMonth": i.get("Mes Pago 2_2"),
                                            "paymentInd":i.get("Pago Realizado 2_2")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_2"),
                                            "expYear": i.get("Anio Pago 3_2"),
                                            "expMonth": i.get("Mes Pago 3_2"),
                                            "paymentInd":i.get("Pago Realizado 3_2")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_2"),
                                            "expYear": i.get("Anio Pago 4_2"),
                                            "expMonth": i.get("Mes Pago 4_2"),
                                            "paymentInd":i.get("Pago Realizado 4_2")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_2"),
                                            "expYear": i.get("Anio Pago 5_2"),
                                            "expMonth": i.get("Mes Pago 5_2"),
                                            "paymentInd":i.get("Pago Realizado 5_2")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_2"),
                                            "expYear": i.get("Anio Pago 6_2"),
                                            "expMonth": i.get("Mes Pago 6_2"),
                                            "paymentInd":i.get("Pago Realizado 6_2")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_2"),
                                            "expYear": i.get("Anio Pago 7_2"),
                                            "expMonth": i.get("Mes Pago 7_2"),
                                            "paymentInd":i.get("Pago Realizado 7_2")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_2"),
                                            "expYear": i.get("Anio Pago 8_2"),
                                            "expMonth": i.get("Mes Pago 8_2"),
                                            "paymentInd":i.get("Pago Realizado 8_2")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_2"),
                                            "expYear": i.get("Anio Pago 9_2"),
                                            "expMonth": i.get("Mes Pago 9_2"),
                                            "paymentInd":i.get("Pago Realizado 9_2")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_2"),
                                            "expYear": i.get("Anio Pago 10_2"),
                                            "expMonth": i.get("Mes Pago 10_2"),
                                            "paymentInd":i.get("Pago Realizado 10_2")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_2"),
                                            "expYear": i.get("Anio Pago 11_2"),
                                            "expMonth": i.get("Mes Pago 11_2"),
                                            "paymentInd":i.get("Pago Realizado 11_2")

                                        },
                                                                    {
                                            "curAmt": i.get("Ingresos Pago 12_2"),
                                            "expYear": i.get("Anio Pago 12_2"),
                                            "expMonth": i.get("Mes Pago 12_2"),
                                            "paymentInd":i.get("Pago Realizado 12_2")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 3"),
                                "numberDocument": i.get ("Número de documento del empleador 3"),
                                "fullName": i.get("Razón Social del empleador 3"),
                                "businessType": i.get("Actividad econ empleador 3"),
                                "businessDesc": i.get ("Descripción actividad empleador 3",""),
                                "contributingClass": i.get("Clase aportante 3"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 3"),
                                "socialProteccion": i.get("Piso Proteccion Social 3"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 3"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 3"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 3"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 3"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 3"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 3"),
                                "riskLevel":i.get("Nivel Riesgo empleador 3"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 3"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 3"),
                                "min": i.get("Ingreso minimo del empleador 3"),
                                "max": i.get("Ingreso maximo del empleador 3"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_3"),
                                            "expYear": i.get("Anio Pago 1_3"),
                                            "expMonth": i.get("Mes Pago 1_3"),
                                            "paymentInd":i.get("Pago Realizado 1_3")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_3"),
                                            "expYear": i.get("Anio Pago 2_3"),
                                            "expMonth": i.get("Mes Pago 2_3"),
                                            "paymentInd":i.get("Pago Realizado 2_3")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_3"),
                                            "expYear": i.get("Anio Pago 3_3"),
                                            "expMonth": i.get("Mes Pago 3_3"),
                                            "paymentInd":i.get("Pago Realizado 3_3")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_3"),
                                            "expYear": i.get("Anio Pago 4_3"),
                                            "expMonth": i.get("Mes Pago 4_3"),
                                            "paymentInd":i.get("Pago Realizado 4_3")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_3"),
                                            "expYear": i.get("Anio Pago 5_3"),
                                            "expMonth": i.get("Mes Pago 5_3"),
                                            "paymentInd":i.get("Pago Realizado 5_3")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_3"),
                                            "expYear": i.get("Anio Pago 6_3"),
                                            "expMonth": i.get("Mes Pago 6_3"),
                                            "paymentInd":i.get("Pago Realizado 6_3")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_3"),
                                            "expYear": i.get("Anio Pago 7_3"),
                                            "expMonth": i.get("Mes Pago 7_3"),
                                            "paymentInd":i.get("Pago Realizado 7_3")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_3"),
                                            "expYear": i.get("Anio Pago 8_3"),
                                            "expMonth": i.get("Mes Pago 8_3"),
                                            "paymentInd":i.get("Pago Realizado 8_3")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_3"),
                                            "expYear": i.get("Anio Pago 9_3"),
                                            "expMonth": i.get("Mes Pago 9_3"),
                                            "paymentInd":i.get("Pago Realizado 9_3")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_3"),
                                            "expYear": i.get("Anio Pago 10_3"),
                                            "expMonth": i.get("Mes Pago 10_3"),
                                            "paymentInd":i.get("Pago Realizado 10_3")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_3"),
                                            "expYear": i.get("Anio Pago 11_3"),
                                            "expMonth": i.get("Mes Pago 11_3"),
                                            "paymentInd":i.get("Pago Realizado 11_3")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_3"),
                                            "expYear": i.get("Anio Pago 12_3"),
                                            "expMonth": i.get("Mes Pago 12_3"),
                                            "paymentInd":i.get("Pago Realizado 12_3")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 4"),
                                "numberDocument": i.get ("Número de documento del empleador 4"),
                                "fullName": i.get("Razón Social del empleador 4"),
                                "businessType": i.get("Actividad econ empleador 4"),
                                "businessDesc": i.get ("Descripción actividad empleador 4",""),
                                "contributingClass": i.get("Clase aportante 4"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 4"),
                                "socialProteccion": i.get("Piso Proteccion Social 4"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 4"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 4"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 4"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 4"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 4"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 4"),
                                "riskLevel":i.get("Nivel Riesgo empleador 4"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 4"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 4"),
                                "min": i.get("Ingreso minimo del empleador 4"),
                                "max": i.get("Ingreso maximo del empleador 4"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_4"),
                                            "expYear": i.get("Anio Pago 1_4"),
                                            "expMonth": i.get("Mes Pago 1_4"),
                                            "paymentInd":i.get("Pago Realizado 1_4")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_4"),
                                            "expYear": i.get("Anio Pago 2_4"),
                                            "expMonth": i.get("Mes Pago 2_4"),
                                            "paymentInd":i.get("Pago Realizado 2_4")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_4"),
                                            "expYear": i.get("Anio Pago 3_4"),
                                            "expMonth": i.get("Mes Pago 3_4"),
                                            "paymentInd":i.get("Pago Realizado 3_4")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_4"),
                                            "expYear": i.get("Anio Pago 4_4"),
                                            "expMonth": i.get("Mes Pago 4_4"),
                                            "paymentInd":i.get("Pago Realizado 4_4")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_4"),
                                            "expYear": i.get("Anio Pago 5_4"),
                                            "expMonth": i.get("Mes Pago 5_4"),
                                            "paymentInd":i.get("Pago Realizado 5_4")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_4"),
                                            "expYear": i.get("Anio Pago 6_4"),
                                            "expMonth": i.get("Mes Pago 6_4"),
                                            "paymentInd":i.get("Pago Realizado 6_4")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_4"),
                                            "expYear": i.get("Anio Pago 7_4"),
                                            "expMonth": i.get("Mes Pago 7_4"),
                                            "paymentInd":i.get("Pago Realizado 7_4")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_4"),
                                            "expYear": i.get("Anio Pago 8_4"),
                                            "expMonth": i.get("Mes Pago 8_4"),
                                            "paymentInd":i.get("Pago Realizado 8_4")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_4"),
                                            "expYear": i.get("Anio Pago 9_4"),
                                            "expMonth": i.get("Mes Pago 9_4"),
                                            "paymentInd":i.get("Pago Realizado 9_4")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_4"),
                                            "expYear": i.get("Anio Pago 10_4"),
                                            "expMonth": i.get("Mes Pago 10_4"),
                                            "paymentInd":i.get("Pago Realizado 10_4")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_4"),
                                            "expYear": i.get("Anio Pago 11_4"),
                                            "expMonth": i.get("Mes Pago 11_4"),
                                            "paymentInd":i.get("Pago Realizado 11_4")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_4"),
                                            "expYear": i.get("Anio Pago 12_4"),
                                            "expMonth": i.get("Mes Pago 12_4"),
                                            "paymentInd":i.get("Pago Realizado 12_4")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 5"),
                                "numberDocument": i.get ("Número de documento del empleador 5"),
                                "fullName": i.get("Razón Social del empleador 5"),
                                "businessType": i.get("Actividad econ empleador 5"),
                                "businessDesc": i.get ("Descripción actividad empleador 5",""),
                                "contributingClass": i.get("Clase aportante 5"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 5"),
                                "socialProteccion": i.get("Piso Proteccion Social 5"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 5"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 5"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 5"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 5"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 5"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 5"),
                                "riskLevel":i.get("Nivel Riesgo empleador 5"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 5"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 5"),
                                "min": i.get("Ingreso minimo del empleador 5"),
                                "max": i.get("Ingreso maximo del empleador 5"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_5"),
                                            "expYear": i.get("Anio Pago 1_5"),
                                            "expMonth": i.get("Mes Pago 1_5"),
                                            "paymentInd":i.get("Pago Realizado 1_5")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_5"),
                                            "expYear": i.get("Anio Pago 2_5"),
                                            "expMonth": i.get("Mes Pago 2_5"),
                                            "paymentInd":i.get("Pago Realizado 2_5")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_5"),
                                            "expYear": i.get("Anio Pago 3_5"),
                                            "expMonth": i.get("Mes Pago 3_5"),
                                            "paymentInd":i.get("Pago Realizado 3_5")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_5"),
                                            "expYear": i.get("Anio Pago 4_5"),
                                            "expMonth": i.get("Mes Pago 4_5"),
                                            "paymentInd":i.get("Pago Realizado 4_5")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_5"),
                                            "expYear": i.get("Anio Pago 5_5"),
                                            "expMonth": i.get("Mes Pago 5_5"),
                                            "paymentInd":i.get("Pago Realizado 5_5")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_5"),
                                            "expYear": i.get("Anio Pago 6_5"),
                                            "expMonth": i.get("Mes Pago 6_5"),
                                            "paymentInd":i.get("Pago Realizado 6_5")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_5"),
                                            "expYear": i.get("Anio Pago 7_5"),
                                            "expMonth": i.get("Mes Pago 7_5"),
                                            "paymentInd":i.get("Pago Realizado 7_5")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_5"),
                                            "expYear": i.get("Anio Pago 8_5"),
                                            "expMonth": i.get("Mes Pago 8_5"),
                                            "paymentInd":i.get("Pago Realizado 8_5")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_5"),
                                            "expYear": i.get("Anio Pago 9_5"),
                                            "expMonth": i.get("Mes Pago 9_5"),
                                            "paymentInd":i.get("Pago Realizado 9_5")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_5"),
                                            "expYear": i.get("Anio Pago 10_5"),
                                            "expMonth": i.get("Mes Pago 10_5"),
                                            "paymentInd":i.get("Pago Realizado 10_5")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_5"),
                                            "expYear": i.get("Anio Pago 11_5"),
                                            "expMonth": i.get("Mes Pago 11_5"),
                                            "paymentInd":i.get("Pago Realizado 11_5")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_5"),
                                            "expYear": i.get("Anio Pago 12_5"),
                                            "expMonth": i.get("Mes Pago 12_5"),
                                            "paymentInd":i.get("Pago Realizado 12_5")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 6"),
                                "numberDocument": i.get ("Número de documento del empleador 6"),
                                "fullName": i.get("Razón Social del empleador 6"),
                                "businessType": i.get("Actividad econ empleador 6"),
                                "businessDesc": i.get ("Descripción actividad empleador 6",""),
                                "contributingClass": i.get("Clase aportante 6"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 6"),
                                "socialProteccion": i.get("Piso Proteccion Social 6"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 6"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 6"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 6"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 6"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 6"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 6"),
                                "riskLevel":i.get("Nivel Riesgo empleador 6"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 6"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 6"),
                                "min": i.get("Ingreso minimo del empleador 6"),
                                "max": i.get("Ingreso maximo del empleador 6"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_6"),
                                            "expYear": i.get("Anio Pago 1_6"),
                                            "expMonth": i.get("Mes Pago 1_6"),
                                            "paymentInd":i.get("Pago Realizado 1_6")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_6"),
                                            "expYear": i.get("Anio Pago 2_6"),
                                            "expMonth": i.get("Mes Pago 2_6"),
                                            "paymentInd":i.get("Pago Realizado 2_6")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_6"),
                                            "expYear": i.get("Anio Pago 3_6"),
                                            "expMonth": i.get("Mes Pago 3_6"),
                                            "paymentInd":i.get("Pago Realizado 3_6")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_6"),
                                            "expYear": i.get("Anio Pago 4_6"),
                                            "expMonth": i.get("Mes Pago 4_6"),
                                            "paymentInd":i.get("Pago Realizado 4_6")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_6"),
                                            "expYear": i.get("Anio Pago 5_6"),
                                            "expMonth": i.get("Mes Pago 5_6"),
                                            "paymentInd":i.get("Pago Realizado 5_6")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_6"),
                                            "expYear": i.get("Anio Pago 6_6"),
                                            "expMonth": i.get("Mes Pago 6_6"),
                                            "paymentInd":i.get("Pago Realizado 6_6")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_6"),
                                            "expYear": i.get("Anio Pago 7_6"),
                                            "expMonth": i.get("Mes Pago 7_6"),
                                            "paymentInd":i.get("Pago Realizado 7_6")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_6"),
                                            "expYear": i.get("Anio Pago 8_6"),
                                            "expMonth": i.get("Mes Pago 8_6"),
                                            "paymentInd":i.get("Pago Realizado 8_6")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_6"),
                                            "expYear": i.get("Anio Pago 9_6"),
                                            "expMonth": i.get("Mes Pago 9_6"),
                                            "paymentInd":i.get("Pago Realizado 9_6")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_6"),
                                            "expYear": i.get("Anio Pago 10_6"),
                                            "expMonth": i.get("Mes Pago 10_6"),
                                            "paymentInd":i.get("Pago Realizado 10_6")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_6"),
                                            "expYear": i.get("Anio Pago 11_6"),
                                            "expMonth": i.get("Mes Pago 11_6"),
                                            "paymentInd":i.get("Pago Realizado 11_6")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_6"),
                                            "expYear": i.get("Anio Pago 12_6"),
                                            "expMonth": i.get("Mes Pago 12_6"),
                                            "paymentInd":i.get("Pago Realizado 12_6")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 7"),
                                "numberDocument": i.get ("Número de documento del empleador 7"),
                                "fullName": i.get("Razón Social del empleador 7"),
                                "businessType": i.get("Actividad econ empleador 7"),
                                "businessDesc": i.get ("Descripción actividad empleador 7",""),
                                "contributingClass": i.get("Clase aportante 7"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 7"),
                                "socialProteccion": i.get("Piso Proteccion Social 7"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 7"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 7"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 7"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 7"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 7"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 7"),
                                "riskLevel":i.get("Nivel Riesgo empleador 7"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 7"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 7"),
                                "min": i.get("Ingreso minimo del empleador 7"),
                                "max": i.get("Ingreso maximo del empleador 7"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_7"),
                                            "expYear": i.get("Anio Pago 1_7"),
                                            "expMonth": i.get("Mes Pago 1_7"),
                                            "paymentInd":i.get("Pago Realizado 1_7")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_7"),
                                            "expYear": i.get("Anio Pago 2_7"),
                                            "expMonth": i.get("Mes Pago 2_7"),
                                            "paymentInd":i.get("Pago Realizado 2_7")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_7"),
                                            "expYear": i.get("Anio Pago 3_7"),
                                            "expMonth": i.get("Mes Pago 3_7"),
                                            "paymentInd":i.get("Pago Realizado 3_7")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_7"),
                                            "expYear": i.get("Anio Pago 4_7"),
                                            "expMonth": i.get("Mes Pago 4_7"),
                                            "paymentInd":i.get("Pago Realizado 4_7")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_7"),
                                            "expYear": i.get("Anio Pago 5_7"),
                                            "expMonth": i.get("Mes Pago 5_7"),
                                            "paymentInd":i.get("Pago Realizado 5_7")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_7"),
                                            "expYear": i.get("Anio Pago 6_7"),
                                            "expMonth": i.get("Mes Pago 6_7"),
                                            "paymentInd":i.get("Pago Realizado 6_7")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_7"),
                                            "expYear": i.get("Anio Pago 7_7"),
                                            "expMonth": i.get("Mes Pago 7_7"),
                                            "paymentInd":i.get("Pago Realizado 7_7")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_7"),
                                            "expYear": i.get("Anio Pago 8_7"),
                                            "expMonth": i.get("Mes Pago 8_7"),
                                            "paymentInd":i.get("Pago Realizado 8_7")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_7"),
                                            "expYear": i.get("Anio Pago 9_7"),
                                            "expMonth": i.get("Mes Pago 9_7"),
                                            "paymentInd":i.get("Pago Realizado 9_7")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_7"),
                                            "expYear": i.get("Anio Pago 10_7"),
                                            "expMonth": i.get("Mes Pago 10_7"),
                                            "paymentInd":i.get("Pago Realizado 10_7")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_7"),
                                            "expYear": i.get("Anio Pago 11_7"),
                                            "expMonth": i.get("Mes Pago 11_7"),
                                            "paymentInd":i.get("Pago Realizado 11_7")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_7"),
                                            "expYear": i.get("Anio Pago 12_7"),
                                            "expMonth": i.get("Mes Pago 12_7"),
                                            "paymentInd":i.get("Pago Realizado 12_7")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 8"),
                                "numberDocument": i.get ("Número de documento del empleador 8"),
                                "fullName": i.get("Razón Social del empleador 8"),
                                "businessType": i.get("Actividad econ empleador 8"),
                                "businessDesc": i.get ("Descripción actividad empleador 8",""),
                                "contributingClass": i.get("Clase aportante 8"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 8"),
                                "socialProteccion": i.get("Piso Proteccion Social 8"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 8"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 8"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 8"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 8"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 8"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 8"),
                                "riskLevel":i.get("Nivel Riesgo empleador 8"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 8"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 8"),
                                "min": i.get("Ingreso minimo del empleador 8"),
                                "max": i.get("Ingreso maximo del empleador 8"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_8"),
                                            "expYear": i.get("Anio Pago 1_8"),
                                            "expMonth": i.get("Mes Pago 1_8"),
                                            "paymentInd":i.get("Pago Realizado 1_8")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_8"),
                                            "expYear": i.get("Anio Pago 2_8"),
                                            "expMonth": i.get("Mes Pago 2_8"),
                                            "paymentInd":i.get("Pago Realizado 2_8")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_8"),
                                            "expYear": i.get("Anio Pago 3_8"),
                                            "expMonth": i.get("Mes Pago 3_8"),
                                            "paymentInd":i.get("Pago Realizado 3_8")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_8"),
                                            "expYear": i.get("Anio Pago 4_8"),
                                            "expMonth": i.get("Mes Pago 4_8"),
                                            "paymentInd":i.get("Pago Realizado 4_8")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_8"),
                                            "expYear": i.get("Anio Pago 5_8"),
                                            "expMonth": i.get("Mes Pago 5_8"),
                                            "paymentInd":i.get("Pago Realizado 5_8")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_8"),
                                            "expYear": i.get("Anio Pago 6_8"),
                                            "expMonth": i.get("Mes Pago 6_8"),
                                            "paymentInd":i.get("Pago Realizado 6_8")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_8"),
                                            "expYear": i.get("Anio Pago 7_8"),
                                            "expMonth": i.get("Mes Pago 7_8"),
                                            "paymentInd":i.get("Pago Realizado 7_8")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_8"),
                                            "expYear": i.get("Anio Pago 8_8"),
                                            "expMonth": i.get("Mes Pago 8_8"),
                                            "paymentInd":i.get("Pago Realizado 8_8")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_8"),
                                            "expYear": i.get("Anio Pago 9_8"),
                                            "expMonth": i.get("Mes Pago 9_8"),
                                            "paymentInd":i.get("Pago Realizado 9_8")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_8"),
                                            "expYear": i.get("Anio Pago 10_8"),
                                            "expMonth": i.get("Mes Pago 10_8"),
                                            "paymentInd":i.get("Pago Realizado 10_8")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_8"),
                                            "expYear": i.get("Anio Pago 11_8"),
                                            "expMonth": i.get("Mes Pago 11_8"),
                                            "paymentInd":i.get("Pago Realizado 11_8")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_8"),
                                            "expYear": i.get("Anio Pago 12_8"),
                                            "expMonth": i.get("Mes Pago 12_8"),
                                            "paymentInd":i.get("Pago Realizado 12_8")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 9"),
                                "numberDocument": i.get ("Número de documento del empleador 9"),
                                "fullName": i.get("Razón Social del empleador 9"),
                                "businessType": i.get("Actividad econ empleador 9"),
                                "businessDesc": i.get ("Descripción actividad empleador 9",""),
                                "contributingClass": i.get("Clase aportante 9"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 9"),
                                "socialProteccion": i.get("Piso Proteccion Social 9"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 9"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 9"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 9"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 9"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 9"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 9"),
                                "riskLevel":i.get("Nivel Riesgo empleador 9"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 9"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 9"),
                                "min": i.get("Ingreso minimo del empleador 9"),
                                "max": i.get("Ingreso maximo del empleador 9"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_9"),
                                            "expYear": i.get("Anio Pago 1_9"),
                                            "expMonth": i.get("Mes Pago 1_9"),
                                            "paymentInd":i.get("Pago Realizado 1_9")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_9"),
                                            "expYear": i.get("Anio Pago 2_9"),
                                            "expMonth": i.get("Mes Pago 2_9"),
                                            "paymentInd":i.get("Pago Realizado 2_9")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_9"),
                                            "expYear": i.get("Anio Pago 3_9"),
                                            "expMonth": i.get("Mes Pago 3_9"),
                                            "paymentInd":i.get("Pago Realizado 3_9")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_9"),
                                            "expYear": i.get("Anio Pago 4_9"),
                                            "expMonth": i.get("Mes Pago 4_9"),
                                            "paymentInd":i.get("Pago Realizado 4_9")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_9"),
                                            "expYear": i.get("Anio Pago 5_9"),
                                            "expMonth": i.get("Mes Pago 5_9"),
                                            "paymentInd":i.get("Pago Realizado 5_9")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_9"),
                                            "expYear": i.get("Anio Pago 6_9"),
                                            "expMonth": i.get("Mes Pago 6_9"),
                                            "paymentInd":i.get("Pago Realizado 6_9")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_9"),
                                            "expYear": i.get("Anio Pago 7_9"),
                                            "expMonth": i.get("Mes Pago 7_9"),
                                            "paymentInd":i.get("Pago Realizado 7_9")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_9"),
                                            "expYear": i.get("Anio Pago 8_9"),
                                            "expMonth": i.get("Mes Pago 8_9"),
                                            "paymentInd":i.get("Pago Realizado 8_9")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_9"),
                                            "expYear": i.get("Anio Pago 9_9"),
                                            "expMonth": i.get("Mes Pago 9_9"),
                                            "paymentInd":i.get("Pago Realizado 9_9")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_9"),
                                            "expYear": i.get("Anio Pago 10_9"),
                                            "expMonth": i.get("Mes Pago 10_9"),
                                            "paymentInd":i.get("Pago Realizado 10_9")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_9"),
                                            "expYear": i.get("Anio Pago 11_9"),
                                            "expMonth": i.get("Mes Pago 11_9"),
                                            "paymentInd":i.get("Pago Realizado 11_9")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_9"),
                                            "expYear": i.get("Anio Pago 12_9"),
                                            "expMonth": i.get("Mes Pago 12_9"),
                                            "paymentInd":i.get("Pago Realizado 12_9")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 10"),
                                "numberDocument": i.get ("Número de documento del empleador 10"),
                                "fullName": i.get("Razón Social del empleador 10"),
                                "businessType": i.get("Actividad econ empleador 10"),
                                "businessDesc": i.get ("Descripción actividad empleador 10",""),
                                "contributingClass": i.get("Clase aportante 10"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 10"),
                                "socialProteccion": i.get("Piso Proteccion Social 10"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 10"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 10"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 10"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 10"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 10"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 10"),
                                "riskLevel":i.get("Nivel Riesgo empleador 10"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 10"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 10"),
                                "min": i.get("Ingreso minimo del empleador 10"),
                                "max": i.get("Ingreso maximo del empleador 10"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_10"),
                                            "expYear": i.get("Anio Pago 1_10"),
                                            "expMonth": i.get("Mes Pago 1_10"),
                                            "paymentInd":i.get("Pago Realizado 1_10")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_10"),
                                            "expYear": i.get("Anio Pago 2_10"),
                                            "expMonth": i.get("Mes Pago 2_10"),
                                            "paymentInd":i.get("Pago Realizado 2_10")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_10"),
                                            "expYear": i.get("Anio Pago 3_10"),
                                            "expMonth": i.get("Mes Pago 3_10"),
                                            "paymentInd":i.get("Pago Realizado 3_10")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_10"),
                                            "expYear": i.get("Anio Pago 4_10"),
                                            "expMonth": i.get("Mes Pago 4_10"),
                                            "paymentInd":i.get("Pago Realizado 4_10")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_10"),
                                            "expYear": i.get("Anio Pago 5_10"),
                                            "expMonth": i.get("Mes Pago 5_10"),
                                            "paymentInd":i.get("Pago Realizado 5_10")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_10"),
                                            "expYear": i.get("Anio Pago 6_10"),
                                            "expMonth": i.get("Mes Pago 6_10"),
                                            "paymentInd":i.get("Pago Realizado 6_10")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_10"),
                                            "expYear": i.get("Anio Pago 7_10"),
                                            "expMonth": i.get("Mes Pago 7_10"),
                                            "paymentInd":i.get("Pago Realizado 7_10")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_10"),
                                            "expYear": i.get("Anio Pago 8_10"),
                                            "expMonth": i.get("Mes Pago 8_10"),
                                            "paymentInd":i.get("Pago Realizado 8_10")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_10"),
                                            "expYear": i.get("Anio Pago 9_10"),
                                            "expMonth": i.get("Mes Pago 9_10"),
                                            "paymentInd":i.get("Pago Realizado 9_10")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_10"),
                                            "expYear": i.get("Anio Pago 10_10"),
                                            "expMonth": i.get("Mes Pago 10_10"),
                                            "paymentInd":i.get("Pago Realizado 10_10")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_10"),
                                            "expYear": i.get("Anio Pago 11_10"),
                                            "expMonth": i.get("Mes Pago 11_10"),
                                            "paymentInd":i.get("Pago Realizado 11_10")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_10"),
                                            "expYear": i.get("Anio Pago 12_10"),
                                            "expMonth": i.get("Mes Pago 12_10"),
                                            "paymentInd":i.get("Pago Realizado 12_10")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 11"),
                                "numberDocument": i.get ("Número de documento del empleador 11"),
                                "fullName": i.get("Razón Social del empleador 11"),
                                "businessType": i.get("Actividad econ empleador 11"),
                                "businessDesc": i.get ("Descripción actividad empleador 11",""),
                                "contributingClass": i.get("Clase aportante 11"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 11"),
                                "socialProteccion": i.get("Piso Proteccion Social 11"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 11"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 11"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 11"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 11"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 11"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 11"),
                                "riskLevel":i.get("Nivel Riesgo empleador 11"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 11"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 11"),
                                "min": i.get("Ingreso minimo del empleador 11"),
                                "max": i.get("Ingreso maximo del empleador 11"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_11"),
                                            "expYear": i.get("Anio Pago 1_11"),
                                            "expMonth": i.get("Mes Pago 1_11"),
                                            "paymentInd":i.get("Pago Realizado 1_11")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_11"),
                                            "expYear": i.get("Anio Pago 2_11"),
                                            "expMonth": i.get("Mes Pago 2_11"),
                                            "paymentInd":i.get("Pago Realizado 2_11")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_11"),
                                            "expYear": i.get("Anio Pago 3_11"),
                                            "expMonth": i.get("Mes Pago 3_11"),
                                            "paymentInd":i.get("Pago Realizado 3_11")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_11"),
                                            "expYear": i.get("Anio Pago 4_11"),
                                            "expMonth": i.get("Mes Pago 4_11"),
                                            "paymentInd":i.get("Pago Realizado 4_11")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_11"),
                                            "expYear": i.get("Anio Pago 5_11"),
                                            "expMonth": i.get("Mes Pago 5_11"),
                                            "paymentInd":i.get("Pago Realizado 5_11")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_11"),
                                            "expYear": i.get("Anio Pago 6_11"),
                                            "expMonth": i.get("Mes Pago 6_11"),
                                            "paymentInd":i.get("Pago Realizado 6_11")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_11"),
                                            "expYear": i.get("Anio Pago 7_11"),
                                            "expMonth": i.get("Mes Pago 7_11"),
                                            "paymentInd":i.get("Pago Realizado 7_11")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_11"),
                                            "expYear": i.get("Anio Pago 8_11"),
                                            "expMonth": i.get("Mes Pago 8_11"),
                                            "paymentInd":i.get("Pago Realizado 8_11")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_11"),
                                            "expYear": i.get("Anio Pago 9_11"),
                                            "expMonth": i.get("Mes Pago 9_11"),
                                            "paymentInd":i.get("Pago Realizado 9_11")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_11"),
                                            "expYear": i.get("Anio Pago 10_11"),
                                            "expMonth": i.get("Mes Pago 10_11"),
                                            "paymentInd":i.get("Pago Realizado 10_11")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_11"),
                                            "expYear": i.get("Anio Pago 11_11"),
                                            "expMonth": i.get("Mes Pago 11_11"),
                                            "paymentInd":i.get("Pago Realizado 11_11")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_11"),
                                            "expYear": i.get("Anio Pago 12_11"),
                                            "expMonth": i.get("Mes Pago 12_11"),
                                            "paymentInd":i.get("Pago Realizado 12_11")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 12"),
                                "numberDocument": i.get ("Número de documento del empleador 12"),
                                "fullName": i.get("Razón Social del empleador 12"),
                                "businessType": i.get("Actividad econ empleador 12"),
                                "businessDesc": i.get ("Descripción actividad empleador 12",""),
                                "contributingClass": i.get("Clase aportante 12"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 12"),
                                "socialProteccion": i.get("Piso Proteccion Social 12"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 12"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 12"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 12"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 12"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 12"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 12"),
                                "riskLevel":i.get("Nivel Riesgo empleador 12"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 12"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 12"),
                                "min": i.get("Ingreso minimo del empleador 12"),
                                "max": i.get("Ingreso maximo del empleador 12"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_12"),
                                            "expYear": i.get("Anio Pago 1_12"),
                                            "expMonth": i.get("Mes Pago 1_12"),
                                            "paymentInd":i.get("Pago Realizado 1_12")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_12"),
                                            "expYear": i.get("Anio Pago 2_12"),
                                            "expMonth": i.get("Mes Pago 2_12"),
                                            "paymentInd":i.get("Pago Realizado 2_12")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_12"),
                                            "expYear": i.get("Anio Pago 3_12"),
                                            "expMonth": i.get("Mes Pago 3_12"),
                                            "paymentInd":i.get("Pago Realizado 3_12")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_12"),
                                            "expYear": i.get("Anio Pago 4_12"),
                                            "expMonth": i.get("Mes Pago 4_12"),
                                            "paymentInd":i.get("Pago Realizado 4_12")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_12"),
                                            "expYear": i.get("Anio Pago 5_12"),
                                            "expMonth": i.get("Mes Pago 5_12"),
                                            "paymentInd":i.get("Pago Realizado 5_12")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_12"),
                                            "expYear": i.get("Anio Pago 6_12"),
                                            "expMonth": i.get("Mes Pago 6_12"),
                                            "paymentInd":i.get("Pago Realizado 6_12")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_12"),
                                            "expYear": i.get("Anio Pago 7_12"),
                                            "expMonth": i.get("Mes Pago 7_12"),
                                            "paymentInd":i.get("Pago Realizado 7_12")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_12"),
                                            "expYear": i.get("Anio Pago 8_12"),
                                            "expMonth": i.get("Mes Pago 8_12"),
                                            "paymentInd":i.get("Pago Realizado 8_12")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_12"),
                                            "expYear": i.get("Anio Pago 9_12"),
                                            "expMonth": i.get("Mes Pago 9_12"),
                                            "paymentInd":i.get("Pago Realizado 9_12")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_12"),
                                            "expYear": i.get("Anio Pago 10_12"),
                                            "expMonth": i.get("Mes Pago 10_12"),
                                            "paymentInd":i.get("Pago Realizado 10_12")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_12"),
                                            "expYear": i.get("Anio Pago 11_12"),
                                            "expMonth": i.get("Mes Pago 11_12"),
                                            "paymentInd":i.get("Pago Realizado 11_12")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_12"),
                                            "expYear": i.get("Anio Pago 12_12"),
                                            "expMonth": i.get("Mes Pago 12_12"),
                                            "paymentInd":i.get("Pago Realizado 12_12")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 13"),
                                "numberDocument": i.get ("Número de documento del empleador 13"),
                                "fullName": i.get("Razón Social del empleador 13"),
                                "businessType": i.get("Actividad econ empleador 13"),
                                "businessDesc": i.get ("Descripción actividad empleador 13",""),
                                "contributingClass": i.get("Clase aportante 13"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 13"),
                                "socialProteccion": i.get("Piso Proteccion Social 13"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 13"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 13"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 13"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 13"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 13"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 13"),
                                "riskLevel":i.get("Nivel Riesgo empleador 13"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 13"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 13"),
                                "min": i.get("Ingreso minimo del empleador 13"),
                                "max": i.get("Ingreso maximo del empleador 13"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_13"),
                                            "expYear": i.get("Anio Pago 1_13"),
                                            "expMonth": i.get("Mes Pago 1_13"),
                                            "paymentInd":i.get("Pago Realizado 1_13")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_13"),
                                            "expYear": i.get("Anio Pago 2_13"),
                                            "expMonth": i.get("Mes Pago 2_13"),
                                            "paymentInd":i.get("Pago Realizado 2_13")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_13"),
                                            "expYear": i.get("Anio Pago 3_13"),
                                            "expMonth": i.get("Mes Pago 3_13"),
                                            "paymentInd":i.get("Pago Realizado 3_13")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_13"),
                                            "expYear": i.get("Anio Pago 4_13"),
                                            "expMonth": i.get("Mes Pago 4_13"),
                                            "paymentInd":i.get("Pago Realizado 4_13")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_13"),
                                            "expYear": i.get("Anio Pago 5_13"),
                                            "expMonth": i.get("Mes Pago 5_13"),
                                            "paymentInd":i.get("Pago Realizado 5_13")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_13"),
                                            "expYear": i.get("Anio Pago 6_13"),
                                            "expMonth": i.get("Mes Pago 6_13"),
                                            "paymentInd":i.get("Pago Realizado 6_13")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_13"),
                                            "expYear": i.get("Anio Pago 7_13"),
                                            "expMonth": i.get("Mes Pago 7_13"),
                                            "paymentInd":i.get("Pago Realizado 7_13")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_13"),
                                            "expYear": i.get("Anio Pago 8_13"),
                                            "expMonth": i.get("Mes Pago 8_13"),
                                            "paymentInd":i.get("Pago Realizado 8_13")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_13"),
                                            "expYear": i.get("Anio Pago 9_13"),
                                            "expMonth": i.get("Mes Pago 9_13"),
                                            "paymentInd":i.get("Pago Realizado 9_13")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_13"),
                                            "expYear": i.get("Anio Pago 10_13"),
                                            "expMonth": i.get("Mes Pago 10_13"),
                                            "paymentInd":i.get("Pago Realizado 10_13")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_13"),
                                            "expYear": i.get("Anio Pago 11_13"),
                                            "expMonth": i.get("Mes Pago 11_13"),
                                            "paymentInd":i.get("Pago Realizado 11_13")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_13"),
                                            "expYear": i.get("Anio Pago 12_13"),
                                            "expMonth": i.get("Mes Pago 12_13"),
                                            "paymentInd":i.get("Pago Realizado 12_13")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 14"),
                                "numberDocument": i.get ("Número de documento del empleador 14"),
                                "fullName": i.get("Razón Social del empleador 14"),
                                "businessType": i.get("Actividad econ empleador 14"),
                                "businessDesc": i.get ("Descripción actividad empleador 14",""),
                                "contributingClass": i.get("Clase aportante 14"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 14"),
                                "socialProteccion": i.get("Piso Proteccion Social 14"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 14"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 14"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 14"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 14"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 14"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 14"),
                                "riskLevel":i.get("Nivel Riesgo empleador 14"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 14"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 14"),
                                "min": i.get("Ingreso minimo del empleador 14"),
                                "max": i.get("Ingreso maximo del empleador 14"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_14"),
                                            "expYear": i.get("Anio Pago 1_14"),
                                            "expMonth": i.get("Mes Pago 1_14"),
                                            "paymentInd":i.get("Pago Realizado 1_14")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_14"),
                                            "expYear": i.get("Anio Pago 2_14"),
                                            "expMonth": i.get("Mes Pago 2_14"),
                                            "paymentInd":i.get("Pago Realizado 2_14")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_14"),
                                            "expYear": i.get("Anio Pago 3_14"),
                                            "expMonth": i.get("Mes Pago 3_14"),
                                            "paymentInd":i.get("Pago Realizado 3_14")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_14"),
                                            "expYear": i.get("Anio Pago 4_14"),
                                            "expMonth": i.get("Mes Pago 4_14"),
                                            "paymentInd":i.get("Pago Realizado 4_14")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_14"),
                                            "expYear": i.get("Anio Pago 5_14"),
                                            "expMonth": i.get("Mes Pago 5_14"),
                                            "paymentInd":i.get("Pago Realizado 5_14")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_14"),
                                            "expYear": i.get("Anio Pago 6_14"),
                                            "expMonth": i.get("Mes Pago 6_14"),
                                            "paymentInd":i.get("Pago Realizado 6_14")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_14"),
                                            "expYear": i.get("Anio Pago 7_14"),
                                            "expMonth": i.get("Mes Pago 7_14"),
                                            "paymentInd":i.get("Pago Realizado 7_14")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_14"),
                                            "expYear": i.get("Anio Pago 8_14"),
                                            "expMonth": i.get("Mes Pago 8_14"),
                                            "paymentInd":i.get("Pago Realizado 8_14")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_14"),
                                            "expYear": i.get("Anio Pago 9_14"),
                                            "expMonth": i.get("Mes Pago 9_14"),
                                            "paymentInd":i.get("Pago Realizado 9_14")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_14"),
                                            "expYear": i.get("Anio Pago 10_14"),
                                            "expMonth": i.get("Mes Pago 10_14"),
                                            "paymentInd":i.get("Pago Realizado 10_14")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_14"),
                                            "expYear": i.get("Anio Pago 11_14"),
                                            "expMonth": i.get("Mes Pago 11_14"),
                                            "paymentInd":i.get("Pago Realizado 11_14")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_14"),
                                            "expYear": i.get("Anio Pago 12_14"),
                                            "expMonth": i.get("Mes Pago 12_14"),
                                            "paymentInd":i.get("Pago Realizado 12_14")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 15"),
                                "numberDocument": i.get ("Número de documento del empleador 15"),
                                "fullName": i.get("Razón Social del empleador 15"),
                                "businessType": i.get("Actividad econ empleador 15"),
                                "businessDesc": i.get ("Descripción actividad empleador 15",""),
                                "contributingClass": i.get("Clase aportante 15"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 15"),
                                "socialProteccion": i.get("Piso Proteccion Social 15"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 15"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 15"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 15"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 15"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 15"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 15"),
                                "riskLevel":i.get("Nivel Riesgo empleador 15"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 15"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 15"),
                                "min": i.get("Ingreso minimo del empleador 15"),
                                "max": i.get("Ingreso maximo del empleador 15"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_15"),
                                            "expYear": i.get("Anio Pago 1_15"),
                                            "expMonth": i.get("Mes Pago 1_15"),
                                            "paymentInd":i.get("Pago Realizado 1_15")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_15"),
                                            "expYear": i.get("Anio Pago 2_15"),
                                            "expMonth": i.get("Mes Pago 2_15"),
                                            "paymentInd":i.get("Pago Realizado 2_15")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_15"),
                                            "expYear": i.get("Anio Pago 3_15"),
                                            "expMonth": i.get("Mes Pago 3_15"),
                                            "paymentInd":i.get("Pago Realizado 3_15")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_15"),
                                            "expYear": i.get("Anio Pago 4_15"),
                                            "expMonth": i.get("Mes Pago 4_15"),
                                            "paymentInd":i.get("Pago Realizado 4_15")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_15"),
                                            "expYear": i.get("Anio Pago 5_15"),
                                            "expMonth": i.get("Mes Pago 5_15"),
                                            "paymentInd":i.get("Pago Realizado 5_15")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_15"),
                                            "expYear": i.get("Anio Pago 6_15"),
                                            "expMonth": i.get("Mes Pago 6_15"),
                                            "paymentInd":i.get("Pago Realizado 6_15")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_15"),
                                            "expYear": i.get("Anio Pago 7_15"),
                                            "expMonth": i.get("Mes Pago 7_15"),
                                            "paymentInd":i.get("Pago Realizado 7_15")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_15"),
                                            "expYear": i.get("Anio Pago 8_15"),
                                            "expMonth": i.get("Mes Pago 8_15"),
                                            "paymentInd":i.get("Pago Realizado 8_15")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_15"),
                                            "expYear": i.get("Anio Pago 9_15"),
                                            "expMonth": i.get("Mes Pago 9_15"),
                                            "paymentInd":i.get("Pago Realizado 9_15")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_15"),
                                            "expYear": i.get("Anio Pago 10_15"),
                                            "expMonth": i.get("Mes Pago 10_15"),
                                            "paymentInd":i.get("Pago Realizado 10_15")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_15"),
                                            "expYear": i.get("Anio Pago 11_15"),
                                            "expMonth": i.get("Mes Pago 11_15"),
                                            "paymentInd":i.get("Pago Realizado 11_15")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_15"),
                                            "expYear": i.get("Anio Pago 12_15"),
                                            "expMonth": i.get("Mes Pago 12_15"),
                                            "paymentInd":i.get("Pago Realizado 12_15")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 16"),
                                "numberDocument": i.get ("Número de documento del empleador 16"),
                                "fullName": i.get("Razón Social del empleador 16"),
                                "businessType": i.get("Actividad econ empleador 16"),
                                "businessDesc": i.get ("Descripción actividad empleador 16",""),
                                "contributingClass": i.get("Clase aportante 16"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 16"),
                                "socialProteccion": i.get("Piso Proteccion Social 16"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 16"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 16"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 16"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 16"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 16"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 16"),
                                "riskLevel":i.get("Nivel Riesgo empleador 16"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 16"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 16"),
                                "min": i.get("Ingreso minimo del empleador 16"),
                                "max": i.get("Ingreso maximo del empleador 16"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_16"),
                                            "expYear": i.get("Anio Pago 1_16"),
                                            "expMonth": i.get("Mes Pago 1_16"),
                                            "paymentInd":i.get("Pago Realizado 1_16")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_16"),
                                            "expYear": i.get("Anio Pago 2_16"),
                                            "expMonth": i.get("Mes Pago 2_16"),
                                            "paymentInd":i.get("Pago Realizado 2_16")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_16"),
                                            "expYear": i.get("Anio Pago 3_16"),
                                            "expMonth": i.get("Mes Pago 3_16"),
                                            "paymentInd":i.get("Pago Realizado 3_16")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_16"),
                                            "expYear": i.get("Anio Pago 4_16"),
                                            "expMonth": i.get("Mes Pago 4_16"),
                                            "paymentInd":i.get("Pago Realizado 4_16")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_16"),
                                            "expYear": i.get("Anio Pago 5_16"),
                                            "expMonth": i.get("Mes Pago 5_16"),
                                            "paymentInd":i.get("Pago Realizado 5_16")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_16"),
                                            "expYear": i.get("Anio Pago 6_16"),
                                            "expMonth": i.get("Mes Pago 6_16"),
                                            "paymentInd":i.get("Pago Realizado 6_16")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_16"),
                                            "expYear": i.get("Anio Pago 7_16"),
                                            "expMonth": i.get("Mes Pago 7_16"),
                                            "paymentInd":i.get("Pago Realizado 7_16")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_16"),
                                            "expYear": i.get("Anio Pago 8_16"),
                                            "expMonth": i.get("Mes Pago 8_16"),
                                            "paymentInd":i.get("Pago Realizado 8_16")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_16"),
                                            "expYear": i.get("Anio Pago 9_16"),
                                            "expMonth": i.get("Mes Pago 9_16"),
                                            "paymentInd":i.get("Pago Realizado 9_16")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_16"),
                                            "expYear": i.get("Anio Pago 10_16"),
                                            "expMonth": i.get("Mes Pago 10_16"),
                                            "paymentInd":i.get("Pago Realizado 10_16")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_16"),
                                            "expYear": i.get("Anio Pago 11_16"),
                                            "expMonth": i.get("Mes Pago 11_16"),
                                            "paymentInd":i.get("Pago Realizado 11_16")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_16"),
                                            "expYear": i.get("Anio Pago 12_16"),
                                            "expMonth": i.get("Mes Pago 12_16"),
                                            "paymentInd":i.get("Pago Realizado 12_16")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 17"),
                                "numberDocument": i.get ("Número de documento del empleador 17"),
                                "fullName": i.get("Razón Social del empleador 17"),
                                "businessType": i.get("Actividad econ empleador 17"),
                                "businessDesc": i.get ("Descripción actividad empleador 17",""),
                                "contributingClass": i.get("Clase aportante 17"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 17"),
                                "socialProteccion": i.get("Piso Proteccion Social 17"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 17"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 17"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 17"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 17"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 17"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 17"),
                                "riskLevel":i.get("Nivel Riesgo empleador 17"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 17"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 17"),
                                "min": i.get("Ingreso minimo del empleador 17"),
                                "max": i.get("Ingreso maximo del empleador 17"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_17"),
                                            "expYear": i.get("Anio Pago 1_17"),
                                            "expMonth": i.get("Mes Pago 1_17"),
                                            "paymentInd":i.get("Pago Realizado 1_17")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_17"),
                                            "expYear": i.get("Anio Pago 2_17"),
                                            "expMonth": i.get("Mes Pago 2_17"),
                                            "paymentInd":i.get("Pago Realizado 2_17")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_17"),
                                            "expYear": i.get("Anio Pago 3_17"),
                                            "expMonth": i.get("Mes Pago 3_17"),
                                            "paymentInd":i.get("Pago Realizado 3_17")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_17"),
                                            "expYear": i.get("Anio Pago 4_17"),
                                            "expMonth": i.get("Mes Pago 4_17"),
                                            "paymentInd":i.get("Pago Realizado 4_17")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_17"),
                                            "expYear": i.get("Anio Pago 5_17"),
                                            "expMonth": i.get("Mes Pago 5_17"),
                                            "paymentInd":i.get("Pago Realizado 5_17")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_17"),
                                            "expYear": i.get("Anio Pago 6_17"),
                                            "expMonth": i.get("Mes Pago 6_17"),
                                            "paymentInd":i.get("Pago Realizado 6_17")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_17"),
                                            "expYear": i.get("Anio Pago 7_17"),
                                            "expMonth": i.get("Mes Pago 7_17"),
                                            "paymentInd":i.get("Pago Realizado 7_17")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_17"),
                                            "expYear": i.get("Anio Pago 8_17"),
                                            "expMonth": i.get("Mes Pago 8_17"),
                                            "paymentInd":i.get("Pago Realizado 8_17")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_17"),
                                            "expYear": i.get("Anio Pago 9_17"),
                                            "expMonth": i.get("Mes Pago 9_17"),
                                            "paymentInd":i.get("Pago Realizado 9_17")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_17"),
                                            "expYear": i.get("Anio Pago 10_17"),
                                            "expMonth": i.get("Mes Pago 10_17"),
                                            "paymentInd":i.get("Pago Realizado 10_17")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_17"),
                                            "expYear": i.get("Anio Pago 11_17"),
                                            "expMonth": i.get("Mes Pago 11_17"),
                                            "paymentInd":i.get("Pago Realizado 11_17")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_17"),
                                            "expYear": i.get("Anio Pago 12_17"),
                                            "expMonth": i.get("Mes Pago 12_17"),
                                            "paymentInd":i.get("Pago Realizado 12_17")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 18"),
                                "numberDocument": i.get ("Número de documento del empleador 18"),
                                "fullName": i.get("Razón Social del empleador 18"),
                                "businessType": i.get("Actividad econ empleador 18"),
                                "businessDesc": i.get ("Descripción actividad empleador 18",""),
                                "contributingClass": i.get("Clase aportante 18"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 18"),
                                "socialProteccion": i.get("Piso Proteccion Social 18"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 18"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 18"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 18"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 18"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 18"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 18"),
                                "riskLevel":i.get("Nivel Riesgo empleador 18"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 18"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 18"),
                                "min": i.get("Ingreso minimo del empleador 18"),
                                "max": i.get("Ingreso maximo del empleador 18"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_18"),
                                            "expYear": i.get("Anio Pago 1_18"),
                                            "expMonth": i.get("Mes Pago 1_18"),
                                            "paymentInd":i.get("Pago Realizado 1_18")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_18"),
                                            "expYear": i.get("Anio Pago 2_18"),
                                            "expMonth": i.get("Mes Pago 2_18"),
                                            "paymentInd":i.get("Pago Realizado 2_18")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_18"),
                                            "expYear": i.get("Anio Pago 3_18"),
                                            "expMonth": i.get("Mes Pago 3_18"),
                                            "paymentInd":i.get("Pago Realizado 3_18")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_18"),
                                            "expYear": i.get("Anio Pago 4_18"),
                                            "expMonth": i.get("Mes Pago 4_18"),
                                            "paymentInd":i.get("Pago Realizado 4_18")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_18"),
                                            "expYear": i.get("Anio Pago 5_18"),
                                            "expMonth": i.get("Mes Pago 5_18"),
                                            "paymentInd":i.get("Pago Realizado 5_18")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_18"),
                                            "expYear": i.get("Anio Pago 6_18"),
                                            "expMonth": i.get("Mes Pago 6_18"),
                                            "paymentInd":i.get("Pago Realizado 6_18")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_18"),
                                            "expYear": i.get("Anio Pago 7_18"),
                                            "expMonth": i.get("Mes Pago 7_18"),
                                            "paymentInd":i.get("Pago Realizado 7_18")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_18"),
                                            "expYear": i.get("Anio Pago 8_18"),
                                            "expMonth": i.get("Mes Pago 8_18"),
                                            "paymentInd":i.get("Pago Realizado 8_18")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_18"),
                                            "expYear": i.get("Anio Pago 9_18"),
                                            "expMonth": i.get("Mes Pago 9_18"),
                                            "paymentInd":i.get("Pago Realizado 9_18")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_18"),
                                            "expYear": i.get("Anio Pago 10_18"),
                                            "expMonth": i.get("Mes Pago 10_18"),
                                            "paymentInd":i.get("Pago Realizado 10_18")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_18"),
                                            "expYear": i.get("Anio Pago 11_18"),
                                            "expMonth": i.get("Mes Pago 11_18"),
                                            "paymentInd":i.get("Pago Realizado 11_18")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_18"),
                                            "expYear": i.get("Anio Pago 12_18"),
                                            "expMonth": i.get("Mes Pago 12_18"),
                                            "paymentInd":i.get("Pago Realizado 12_18")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 19"),
                                "numberDocument": i.get ("Número de documento del empleador 19"),
                                "fullName": i.get("Razón Social del empleador 19"),
                                "businessType": i.get("Actividad econ empleador 19"),
                                "businessDesc": i.get ("Descripción actividad empleador 19",""),
                                "contributingClass": i.get("Clase aportante 19"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 19"),
                                "socialProteccion": i.get("Piso Proteccion Social 19"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 19"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 19"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 19"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 19"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 19"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 19"),
                                "riskLevel":i.get("Nivel Riesgo empleador 19"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 19"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 19"),
                                "min": i.get("Ingreso minimo del empleador 19"),
                                "max": i.get("Ingreso maximo del empleador 19"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_19"),
                                            "expYear": i.get("Anio Pago 1_19"),
                                            "expMonth": i.get("Mes Pago 1_19"),
                                            "paymentInd":i.get("Pago Realizado 1_19")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_19"),
                                            "expYear": i.get("Anio Pago 2_19"),
                                            "expMonth": i.get("Mes Pago 2_19"),
                                            "paymentInd":i.get("Pago Realizado 2_19")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_19"),
                                            "expYear": i.get("Anio Pago 3_19"),
                                            "expMonth": i.get("Mes Pago 3_19"),
                                            "paymentInd":i.get("Pago Realizado 3_19")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_19"),
                                            "expYear": i.get("Anio Pago 4_19"),
                                            "expMonth": i.get("Mes Pago 4_19"),
                                            "paymentInd":i.get("Pago Realizado 4_19")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_19"),
                                            "expYear": i.get("Anio Pago 5_19"),
                                            "expMonth": i.get("Mes Pago 5_19"),
                                            "paymentInd":i.get("Pago Realizado 5_19")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_19"),
                                            "expYear": i.get("Anio Pago 6_19"),
                                            "expMonth": i.get("Mes Pago 6_19"),
                                            "paymentInd":i.get("Pago Realizado 6_19")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_19"),
                                            "expYear": i.get("Anio Pago 7_19"),
                                            "expMonth": i.get("Mes Pago 7_19"),
                                            "paymentInd":i.get("Pago Realizado 7_19")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_19"),
                                            "expYear": i.get("Anio Pago 8_19"),
                                            "expMonth": i.get("Mes Pago 8_19"),
                                            "paymentInd":i.get("Pago Realizado 8_19")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_19"),
                                            "expYear": i.get("Anio Pago 9_19"),
                                            "expMonth": i.get("Mes Pago 9_19"),
                                            "paymentInd":i.get("Pago Realizado 9_19")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_19"),
                                            "expYear": i.get("Anio Pago 10_19"),
                                            "expMonth": i.get("Mes Pago 10_19"),
                                            "paymentInd":i.get("Pago Realizado 10_19")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_19"),
                                            "expYear": i.get("Anio Pago 11_19"),
                                            "expMonth": i.get("Mes Pago 11_19"),
                                            "paymentInd":i.get("Pago Realizado 11_19")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_19"),
                                            "expYear": i.get("Anio Pago 12_19"),
                                            "expMonth": i.get("Mes Pago 12_19"),
                                            "paymentInd":i.get("Pago Realizado 12_19")

                                        }
                                    ]
                            },
                            {
                                "typeDocument": i.get("Tipo de documento del empleador 20"),
                                "numberDocument": i.get ("Número de documento del empleador 20"),
                                "fullName": i.get("Razón Social del empleador 20"),
                                "businessType": i.get("Actividad econ empleador 20"),
                                "businessDesc": i.get ("Descripción actividad empleador 20",""),
                                "contributingClass": i.get("Clase aportante 20"),
                                "typeContribution":i.get("Tipo de Cotizante empleador 20"),
                                "socialProteccion": i.get("Piso Proteccion Social 20"),
                                "integralSalary":i.get ("Tiene Salario Integral Actualmente empleador 20"),
                                "newEntryFlag":i.get("Tiene Novedad Ingreso Actualmente empleador 20"),
                                "retirementEntryFlag":i.get("Tiene Novedad Retiro Actualmente empleado 20"),
                                "temporarySalaryVariationFlag":i.get("Tiene Variacion Temporal Actualmente empleador 20"),
                                "permanentSalaryVariationFlag":i.get("Tiene Variacion Permantente Actualmente empleador 20"),
                                "unpaidLeaveFlag": i.get("Tiene Licencia No Remunerada Actualmente empleador 20"),
                                "riskLevel":i.get("Nivel Riesgo empleador 20"),
                                "averageCurAmt":i.get("Promedio Ingresos del empleador 20"),
                                "mediamCurAmt":i.get("Mediana Ingresos del empleador 20"),
                                "min": i.get("Ingreso minimo del empleador 20"),
                                "max": i.get("Ingreso maximo del empleador 20"),
                                "contributionPeriods":
                                    [
                                        {
                                            "curAmt": i.get("Ingresos Pago 1_20"),
                                            "expYear": i.get("Anio Pago 1_20"),
                                            "expMonth": i.get("Mes Pago 1_20"),
                                            "paymentInd":i.get("Pago Realizado 1_20")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 2_20"),
                                            "expYear": i.get("Anio Pago 2_20"),
                                            "expMonth": i.get("Mes Pago 2_20"),
                                            "paymentInd":i.get("Pago Realizado 2_20")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 3_20"),
                                            "expYear": i.get("Anio Pago 3_20"),
                                            "expMonth": i.get("Mes Pago 3_20"),
                                            "paymentInd":i.get("Pago Realizado 3_20")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 4_20"),
                                            "expYear": i.get("Anio Pago 4_20"),
                                            "expMonth": i.get("Mes Pago 4_20"),
                                            "paymentInd":i.get("Pago Realizado 4_20")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 5_20"),
                                            "expYear": i.get("Anio Pago 5_20"),
                                            "expMonth": i.get("Mes Pago 5_20"),
                                            "paymentInd":i.get("Pago Realizado 5_20")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 6_20"),
                                            "expYear": i.get("Anio Pago 6_20"),
                                            "expMonth": i.get("Mes Pago 6_20"),
                                            "paymentInd":i.get("Pago Realizado 6_20")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 7_20"),
                                            "expYear": i.get("Anio Pago 7_20"),
                                            "expMonth": i.get("Mes Pago 7_20"),
                                            "paymentInd":i.get("Pago Realizado 7_20")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 8_20"),
                                            "expYear": i.get("Anio Pago 8_20"),
                                            "expMonth": i.get("Mes Pago 8_20"),
                                            "paymentInd":i.get("Pago Realizado 8_20")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 9_20"),
                                            "expYear": i.get("Anio Pago 9_20"),
                                            "expMonth": i.get("Mes Pago 9_20"),
                                            "paymentInd":i.get("Pago Realizado 9_20")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 10_20"),
                                            "expYear": i.get("Anio Pago 10_20"),
                                            "expMonth": i.get("Mes Pago 10_20"),
                                            "paymentInd":i.get("Pago Realizado 10_20")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 11_20"),
                                            "expYear": i.get("Anio Pago 11_20"),
                                            "expMonth": i.get("Mes Pago 11_20"),
                                            "paymentInd":i.get("Pago Realizado 11_20")

                                        },
                                        {
                                            "curAmt": i.get("Ingresos Pago 12_20"),
                                            "expYear": i.get("Anio Pago 12_20"),
                                            "expMonth": i.get("Mes Pago 12_20"),
                                            "paymentInd":i.get("Pago Realizado 12_20")

                                        }
                                    ]
                            },                                                                                                                                                                                                                                
                        ]
                }
        }
        
        data_dict = diccionario_salida

        flattened_dict = flatten_dict(data_dict)

        # Desanidar los elementos de la lista 'contributions'
        contributions = flattened_dict.get('datos_person_contributions', [])
        desanidated_contributions = []
        
        for contribution in contributions:
            desanidated_contribution = flatten_dict(contribution)
            desanidated_contributions.append(desanidated_contribution)

        
        # Reemplazar la lista original con la lista desanidada en el diccionario
        flattened_dict['datos_person_contributions'] = desanidated_contributions

        # Remover los valores vacíos y los diccionarios vacíos del diccionario
        clean_dict = remove_empty_values(flattened_dict)

        #clean_dict = flattened_dict
        header = ' | '.join(clean_dict.keys())
        lista_cab = header.split(" | ")
        cabe.append(lista_cab)

        # Imprimir los valores
        values = ' | '.join(str(value) for value in clean_dict.values())
        lista_datos = values.split(" | ")
        
        dat.append(lista_datos)
        
        try:
            container.upsert_item({'id': diccionario_salida["id"], 'expDt':diccionario_salida["expDt"], 'person' : diccionario_salida["person"]})
        except Exception as e: 
            print("no se pudo cargar el registro por error:",e )    

#diccionario_salida
len(dat)
dat1=dat
dat=[]
for diccionario in dat1:
   
    dat.append(['' if elemento == 'None' else elemento for elemento in diccionario])


lista_mas_larga = ["Fecha de Consulta","Id Consulta","Respuesta","Tipo de Documento","Número de Documento","Primer Nombre","Segundo Nombre","Primer Apellido","Segundo Apellido","EPS","AFP","Promedio Ingresos del cotizante","Mediana Ingresos del cotizante","Desviacion estándar","Ingreso minimo del cotizante","Ingreso maximo del cotizante","Pendiente de ingresos","Tendencia de ingresos","Meses continuidad","Cantidad fuentes de ingreso","Percentil general","Tipo de documento del empleador 1","Número de documento del empleador 1","Razón Social del empleador 1","Actividad Econ Empleador 1","Descripcion actividad empleador 1","Clase Aportante 1","Tipo de Cotizante empleador 1","Piso Proteccion Social 1","Tiene Salario Integral Actualmente empleador 1","Tiene Novedad Ingreso Actualmente empleador 1","Tiene Novedad Retiro Actualmente empleado 1","Tiene Variacion Temporal Actualmente empleador 1","Tiene Variacion Permantente Actualmente empleador 1","Tiene Licencia No Remunerada Actualmente empleador 1","Nivel Riesgo empleador 1","Promedio Ingresos del empleador 1","Mediana Ingresos del empleador 1","Ingreso minimo del empleador1","Ingreso maximo del empleador1","Ingresos Pago 1_1","Año Pago 1_1","Mes Pago 1_1","Pago Realizado 1_1","Ingresos Pago 2_1","Año Pago 2_1","Mes Pago 2_1","Pago Realizado 2_1","Ingresos Pago 3_1","Año Pago 3_1","Mes Pago 3_1","Pago Realizado 3_1","Ingresos Pago 4_1","Año Pago 4_1","Mes Pago 4_1","Pago Realizado 4_1","Ingresos Pago 5_1","Año Pago 5_1","Mes Pago 5_1","Pago Realizado 5_1","Ingresos Pago 6_1","Año Pago 6_1","Mes Pago 6_1","Pago Realizado 6_1","Ingresos Pago 7_1","Año Pago 7_1","Mes Pago 7_1","Pago Realizado 7_1","Ingresos Pago 8_1","Año Pago 8_1","Mes Pago 8_1","Pago Realizado 8_1","Ingresos Pago 9_1","Año Pago 9_1","Mes Pago 9_1","Pago Realizado 9_1","Ingresos Pago 10_1","Año Pago 10_1","Mes Pago 10_1","Pago Realizado 10_1","Ingresos Pago 11_1","Año Pago 11_1","Mes Pago 11_1","Pago Realizado 11_1","Ingresos Pago 12_1","Año Pago 12_1","Mes Pago 12_1","Pago Realizado 12_1","Tipo de documento del empleador 2","Número de documento del empleador 2","Razón Social del empleador 2","Actividad Econ Empleador 2","Descripcion actividad empleador 2","Clase Aportante 2","Tipo de Cotizante empleador 2","Piso Proteccion Social 2","Tiene Salario Integral Actualmente empleador 2","Tiene Novedad Ingreso Actualmente empleador 2","Tiene Novedad Retiro Actualmente empleado 2","Tiene Variacion Temporal Actualmente empleador 2","Tiene Variacion Permantente Actualmente empleador 2","Tiene Licencia No Remunerada Actualmente empleador 2","Nivel Riesgo empleador 2","Promedio Ingresos del empleador 2","Mediana Ingresos del empleador 2","Ingreso minimo del empleador2","Ingreso maximo del empleador2","Ingresos Pago 1_2","Año Pago 1_2","Mes Pago 1_2","Pago Realizado 1_2","Ingresos Pago 2_2","Año Pago 2_2","Mes Pago 2_2","Pago Realizado 2_2","Ingresos Pago 3_2","Año Pago 3_2","Mes Pago 3_2","Pago Realizado 3_2","Ingresos Pago 4_2","Año Pago 4_2","Mes Pago 4_2","Pago Realizado 4_2","Ingresos Pago 5_2","Año Pago 5_2","Mes Pago 5_2","Pago Realizado 5_2","Ingresos Pago 6_2","Año Pago 6_2","Mes Pago 6_2","Pago Realizado 6_2","Ingresos Pago 7_2","Año Pago 7_2","Mes Pago 7_2","Pago Realizado 7_2","Ingresos Pago 8_2","Año Pago 8_2","Mes Pago 8_2","Pago Realizado 8_2","Ingresos Pago 9_2","Año Pago 9_2","Mes Pago 9_2","Pago Realizado 9_2","Ingresos Pago 10_2","Año Pago 10_2","Mes Pago 10_2","Pago Realizado 10_2","Ingresos Pago 11_2","Año Pago 11_2","Mes Pago 11_2","Pago Realizado 11_2","Ingresos Pago 12_2","Año Pago 12_2","Mes Pago 12_2","Pago Realizado 12_2","Tipo de documento del empleador 3","Número de documento del empleador 3","Razón Social del empleador 3","Actividad Econ Empleador 3","Descripcion actividad empleador 3","Clase Aportante 3","Tipo de Cotizante empleador 3","Piso Proteccion Social 3","Tiene Salario Integral Actualmente empleador 3","Tiene Novedad Ingreso Actualmente empleador 3","Tiene Novedad Retiro Actualmente empleado 3","Tiene Variacion Temporal Actualmente empleador 3","Tiene Variacion Permantente Actualmente empleador 3","Tiene Licencia No Remunerada Actualmente empleador 3","Nivel Riesgo empleador 3","Promedio Ingresos del empleador 3","Mediana Ingresos del empleador 3","Ingreso minimo del empleador3","Ingreso maximo del empleador3","Ingresos Pago 1_3","Año Pago 1_3","Mes Pago 1_3","Pago Realizado 1_3","Ingresos Pago 2_3","Año Pago 2_3","Mes Pago 2_3","Pago Realizado 2_3","Ingresos Pago 3_3","Año Pago 3_3","Mes Pago 3_3","Pago Realizado 3_3","Ingresos Pago 4_3","Año Pago 4_3","Mes Pago 4_3","Pago Realizado 4_3","Ingresos Pago 5_3","Año Pago 5_3","Mes Pago 5_3","Pago Realizado 5_3","Ingresos Pago 6_3","Año Pago 6_3","Mes Pago 6_3","Pago Realizado 6_3","Ingresos Pago 7_3","Año Pago 7_3","Mes Pago 7_3","Pago Realizado 7_3","Ingresos Pago 8_3","Año Pago 8_3","Mes Pago 8_3","Pago Realizado 8_3","Ingresos Pago 9_3","Año Pago 9_3","Mes Pago 9_3","Pago Realizado 9_3","Ingresos Pago 10_3","Año Pago 10_3","Mes Pago 10_3","Pago Realizado 10_3","Ingresos Pago 11_3","Año Pago 11_3","Mes Pago 11_3","Pago Realizado 11_3","Ingresos Pago 12_3","Año Pago 12_3","Mes Pago 12_3","Pago Realizado 12_3","Tipo de documento del empleador 4","Número de documento del empleador 4","Razón Social del empleador 4","Actividad Econ Empleador 4","Descripcion actividad empleador 4","Clase Aportante 4","Tipo de Cotizante empleador 4","Piso Proteccion Social 4","Tiene Salario Integral Actualmente empleador 4","Tiene Novedad Ingreso Actualmente empleador 4","Tiene Novedad Retiro Actualmente empleado 4","Tiene Variacion Temporal Actualmente empleador 4","Tiene Variacion Permantente Actualmente empleador 4","Tiene Licencia No Remunerada Actualmente empleador 4","Nivel Riesgo empleador 4","Promedio Ingresos del empleador 4","Mediana Ingresos del empleador 4","Ingreso minimo del empleador4","Ingreso maximo del empleador4","Ingresos Pago 1_4","Año Pago 1_4","Mes Pago 1_4","Pago Realizado 1_4","Ingresos Pago 2_4","Año Pago 2_4","Mes Pago 2_4","Pago Realizado 2_4","Ingresos Pago 3_4","Año Pago 3_4","Mes Pago 3_4","Pago Realizado 3_4","Ingresos Pago 4_4","Año Pago 4_4","Mes Pago 4_4","Pago Realizado 4_4","Ingresos Pago 5_4","Año Pago 5_4","Mes Pago 5_4","Pago Realizado 5_4","Ingresos Pago 6_4","Año Pago 6_4","Mes Pago 6_4","Pago Realizado 6_4","Ingresos Pago 7_4","Año Pago 7_4","Mes Pago 7_4","Pago Realizado 7_4","Ingresos Pago 8_4","Año Pago 8_4","Mes Pago 8_4","Pago Realizado 8_4","Ingresos Pago 9_4","Año Pago 9_4","Mes Pago 9_4","Pago Realizado 9_4","Ingresos Pago 10_4","Año Pago 10_4","Mes Pago 10_4","Pago Realizado 10_4","Ingresos Pago 11_4","Año Pago 11_4","Mes Pago 11_4","Pago Realizado 11_4","Ingresos Pago 12_4","Año Pago 12_4","Mes Pago 12_4","Pago Realizado 12_4","Tipo de documento del empleador 5","Número de documento del empleador 5","Razón Social del empleador 5","Actividad Econ Empleador 5","Descripcion actividad empleador 5","Clase Aportante 5","Tipo de Cotizante empleador 5","Piso Proteccion Social 5","Tiene Salario Integral Actualmente empleador 5","Tiene Novedad Ingreso Actualmente empleador 5","Tiene Novedad Retiro Actualmente empleado 5","Tiene Variacion Temporal Actualmente empleador 5","Tiene Variacion Permantente Actualmente empleador 5","Tiene Licencia No Remunerada Actualmente empleador 5","Nivel Riesgo empleador 5","Promedio Ingresos del empleador 5","Mediana Ingresos del empleador 5","Ingreso minimo del empleador5","Ingreso maximo del empleador5","Ingresos Pago 1_5","Año Pago 1_5","Mes Pago 1_5","Pago Realizado 1_5","Ingresos Pago 2_5","Año Pago 2_5","Mes Pago 2_5","Pago Realizado 2_5","Ingresos Pago 3_5","Año Pago 3_5","Mes Pago 3_5","Pago Realizado 3_5","Ingresos Pago 4_5","Año Pago 4_5","Mes Pago 4_5","Pago Realizado 4_5","Ingresos Pago 5_5","Año Pago 5_5","Mes Pago 5_5","Pago Realizado 5_5","Ingresos Pago 6_5","Año Pago 6_5","Mes Pago 6_5","Pago Realizado 6_5","Ingresos Pago 7_5","Año Pago 7_5","Mes Pago 7_5","Pago Realizado 7_5","Ingresos Pago 8_5","Año Pago 8_5","Mes Pago 8_5","Pago Realizado 8_5","Ingresos Pago 9_5","Año Pago 9_5","Mes Pago 9_5","Pago Realizado 9_5","Ingresos Pago 10_5","Año Pago 10_5","Mes Pago 10_5","Pago Realizado 10_5","Ingresos Pago 11_5","Año Pago 11_5","Mes Pago 11_5","Pago Realizado 11_5","Ingresos Pago 12_5","Año Pago 12_5","Mes Pago 12_5","Pago Realizado 12_5","Tipo de documento del empleador 6","Número de documento del empleador 6","Razón Social del empleador 6","Actividad Econ Empleador 6","Descripcion actividad empleador 6","Clase Aportante 6","Tipo de Cotizante empleador 6","Piso Proteccion Social 6","Tiene Salario Integral Actualmente empleador 6","Tiene Novedad Ingreso Actualmente empleador 6","Tiene Novedad Retiro Actualmente empleado 6","Tiene Variacion Temporal Actualmente empleador 6","Tiene Variacion Permantente Actualmente empleador 6","Tiene Licencia No Remunerada Actualmente empleador 6","Nivel Riesgo empleador 6","Promedio Ingresos del empleador 6","Mediana Ingresos del empleador 6","Ingreso minimo del empleador6","Ingreso maximo del empleador6","Ingresos Pago 1_6","Año Pago 1_6","Mes Pago 1_6","Pago Realizado 1_6","Ingresos Pago 2_6","Año Pago 2_6","Mes Pago 2_6","Pago Realizado 2_6","Ingresos Pago 3_6","Año Pago 3_6","Mes Pago 3_6","Pago Realizado 3_6","Ingresos Pago 4_6","Año Pago 4_6","Mes Pago 4_6","Pago Realizado 4_6","Ingresos Pago 5_6","Año Pago 5_6","Mes Pago 5_6","Pago Realizado 5_6","Ingresos Pago 6_6","Año Pago 6_6","Mes Pago 6_6","Pago Realizado 6_6","Ingresos Pago 7_6","Año Pago 7_6","Mes Pago 7_6","Pago Realizado 7_6","Ingresos Pago 8_6","Año Pago 8_6","Mes Pago 8_6","Pago Realizado 8_6","Ingresos Pago 9_6","Año Pago 9_6","Mes Pago 9_6","Pago Realizado 9_6","Ingresos Pago 10_6","Año Pago 10_6","Mes Pago 10_6","Pago Realizado 10_6","Ingresos Pago 11_6","Año Pago 11_6","Mes Pago 11_6","Pago Realizado 11_6","Ingresos Pago 12_6","Año Pago 12_6","Mes Pago 12_6","Pago Realizado 12_6","Tipo de documento del empleador 7","Número de documento del empleador 7","Razón Social del empleador 7","Actividad Econ Empleador 7","Descripcion actividad empleador 7","Clase Aportante 7","Tipo de Cotizante empleador 7","Piso Proteccion Social 7","Tiene Salario Integral Actualmente empleador 7","Tiene Novedad Ingreso Actualmente empleador 7","Tiene Novedad Retiro Actualmente empleado 7","Tiene Variacion Temporal Actualmente empleador 7","Tiene Variacion Permantente Actualmente empleador 7","Tiene Licencia No Remunerada Actualmente empleador 7","Nivel Riesgo empleador 7","Promedio Ingresos del empleador 7","Mediana Ingresos del empleador 7","Ingreso minimo del empleador7","Ingreso maximo del empleador7","Ingresos Pago 1_7","Año Pago 1_7","Mes Pago 1_7","Pago Realizado 1_7","Ingresos Pago 2_7","Año Pago 2_7","Mes Pago 2_7","Pago Realizado 2_7","Ingresos Pago 3_7","Año Pago 3_7","Mes Pago 3_7","Pago Realizado 3_7","Ingresos Pago 4_7","Año Pago 4_7","Mes Pago 4_7","Pago Realizado 4_7","Ingresos Pago 5_7","Año Pago 5_7","Mes Pago 5_7","Pago Realizado 5_7","Ingresos Pago 6_7","Año Pago 6_7","Mes Pago 6_7","Pago Realizado 6_7","Ingresos Pago 7_7","Año Pago 7_7","Mes Pago 7_7","Pago Realizado 7_7","Ingresos Pago 8_7","Año Pago 8_7","Mes Pago 8_7","Pago Realizado 8_7","Ingresos Pago 9_7","Año Pago 9_7","Mes Pago 9_7","Pago Realizado 9_7","Ingresos Pago 10_7","Año Pago 10_7","Mes Pago 10_7","Pago Realizado 10_7","Ingresos Pago 11_7","Año Pago 11_7","Mes Pago 11_7","Pago Realizado 11_7","Ingresos Pago 12_7","Año Pago 12_7","Mes Pago 12_7","Pago Realizado 12_7","Tipo de documento del empleador 8","Número de documento del empleador 8","Razón Social del empleador 8","Actividad Econ Empleador 8","Descripcion actividad empleador 8","Clase Aportante 8","Tipo de Cotizante empleador 8","Piso Proteccion Social 8","Tiene Salario Integral Actualmente empleador 8","Tiene Novedad Ingreso Actualmente empleador 8","Tiene Novedad Retiro Actualmente empleado 8","Tiene Variacion Temporal Actualmente empleador 8","Tiene Variacion Permantente Actualmente empleador 8","Tiene Licencia No Remunerada Actualmente empleador 8","Nivel Riesgo empleador 8","Promedio Ingresos del empleador 8","Mediana Ingresos del empleador 8","Ingreso minimo del empleador8","Ingreso maximo del empleador8","Ingresos Pago 1_8","Año Pago 1_8","Mes Pago 1_8","Pago Realizado 1_8","Ingresos Pago 2_8","Año Pago 2_8","Mes Pago 2_8","Pago Realizado 2_8","Ingresos Pago 3_8","Año Pago 3_8","Mes Pago 3_8","Pago Realizado 3_8","Ingresos Pago 4_8","Año Pago 4_8","Mes Pago 4_8","Pago Realizado 4_8","Ingresos Pago 5_8","Año Pago 5_8","Mes Pago 5_8","Pago Realizado 5_8","Ingresos Pago 6_8","Año Pago 6_8","Mes Pago 6_8","Pago Realizado 6_8","Ingresos Pago 7_8","Año Pago 7_8","Mes Pago 7_8","Pago Realizado 7_8","Ingresos Pago 8_8","Año Pago 8_8","Mes Pago 8_8","Pago Realizado 8_8","Ingresos Pago 9_8","Año Pago 9_8","Mes Pago 9_8","Pago Realizado 9_8","Ingresos Pago 10_8","Año Pago 10_8","Mes Pago 10_8","Pago Realizado 10_8","Ingresos Pago 11_8","Año Pago 11_8","Mes Pago 11_8","Pago Realizado 11_8","Ingresos Pago 12_8","Año Pago 12_8","Mes Pago 12_8","Pago Realizado 12_8","Tipo de documento del empleador 9","Número de documento del empleador 9","Razón Social del empleador 9","Actividad Econ Empleador 9","Descripcion actividad empleador 9","Clase Aportante 9","Tipo de Cotizante empleador 9","Piso Proteccion Social 9","Tiene Salario Integral Actualmente empleador 9","Tiene Novedad Ingreso Actualmente empleador 9","Tiene Novedad Retiro Actualmente empleado 9","Tiene Variacion Temporal Actualmente empleador 9","Tiene Variacion Permantente Actualmente empleador 9","Tiene Licencia No Remunerada Actualmente empleador 9","Nivel Riesgo empleador 9","Promedio Ingresos del empleador 9","Mediana Ingresos del empleador 9","Ingreso minimo del empleador9","Ingreso maximo del empleador9","Ingresos Pago 1_9","Año Pago 1_9","Mes Pago 1_9","Pago Realizado 1_9","Ingresos Pago 2_9","Año Pago 2_9","Mes Pago 2_9","Pago Realizado 2_9","Ingresos Pago 3_9","Año Pago 3_9","Mes Pago 3_9","Pago Realizado 3_9","Ingresos Pago 4_9","Año Pago 4_9","Mes Pago 4_9","Pago Realizado 4_9","Ingresos Pago 5_9","Año Pago 5_9","Mes Pago 5_9","Pago Realizado 5_9","Ingresos Pago 6_9","Año Pago 6_9","Mes Pago 6_9","Pago Realizado 6_9","Ingresos Pago 7_9","Año Pago 7_9","Mes Pago 7_9","Pago Realizado 7_9","Ingresos Pago 8_9","Año Pago 8_9","Mes Pago 8_9","Pago Realizado 8_9","Ingresos Pago 9_9","Año Pago 9_9","Mes Pago 9_9","Pago Realizado 9_9","Ingresos Pago 10_9","Año Pago 10_9","Mes Pago 10_9","Pago Realizado 10_9","Ingresos Pago 11_9","Año Pago 11_9","Mes Pago 11_9","Pago Realizado 11_9","Ingresos Pago 12_9","Año Pago 12_9","Mes Pago 12_9","Pago Realizado 12_9","Tipo de documento del empleador 10","Número de documento del empleador 10","Razón Social del empleador 10","Actividad Econ Empleador 10","Descripcion actividad empleador 10","Clase Aportante 10","Tipo de Cotizante empleador 10","Piso Proteccion Social 10","Tiene Salario Integral Actualmente empleador 10","Tiene Novedad Ingreso Actualmente empleador 10","Tiene Novedad Retiro Actualmente empleado 10","Tiene Variacion Temporal Actualmente empleador 10","Tiene Variacion Permantente Actualmente empleador 10","Tiene Licencia No Remunerada Actualmente empleador 10","Nivel Riesgo empleador 10","Promedio Ingresos del empleador 10","Mediana Ingresos del empleador 10","Ingreso minimo del empleador10","Ingreso maximo del empleador10","Ingresos Pago 1_10","Año Pago 1_10","Mes Pago 1_10","Pago Realizado 1_10","Ingresos Pago 2_10","Año Pago 2_10","Mes Pago 2_10","Pago Realizado 2_10","Ingresos Pago 3_10","Año Pago 3_10","Mes Pago 3_10","Pago Realizado 3_10","Ingresos Pago 4_10","Año Pago 4_10","Mes Pago 4_10","Pago Realizado 4_10","Ingresos Pago 5_10","Año Pago 5_10","Mes Pago 5_10","Pago Realizado 5_10","Ingresos Pago 6_10","Año Pago 6_10","Mes Pago 6_10","Pago Realizado 6_10","Ingresos Pago 7_10","Año Pago 7_10","Mes Pago 7_10","Pago Realizado 7_10","Ingresos Pago 8_10","Año Pago 8_10","Mes Pago 8_10","Pago Realizado 8_10","Ingresos Pago 9_10","Año Pago 9_10","Mes Pago 9_10","Pago Realizado 9_10","Ingresos Pago 10_10","Año Pago 10_10","Mes Pago 10_10","Pago Realizado 10_10","Ingresos Pago 11_10","Año Pago 11_10","Mes Pago 11_10","Pago Realizado 11_10","Ingresos Pago 12_10","Año Pago 12_10","Mes Pago 12_10","Pago Realizado 12_10","Tipo de documento del empleador 11","Número de documento del empleador 11","Razón Social del empleador 11","Actividad Econ Empleador 11","Descripcion actividad empleador 11","Clase Aportante 11","Tipo de Cotizante empleador 11","Piso Proteccion Social 11","Tiene Salario Integral Actualmente empleador 11","Tiene Novedad Ingreso Actualmente empleador 11","Tiene Novedad Retiro Actualmente empleado 11","Tiene Variacion Temporal Actualmente empleador 11","Tiene Variacion Permantente Actualmente empleador 11","Tiene Licencia No Remunerada Actualmente empleador 11","Nivel Riesgo empleador 11","Promedio Ingresos del empleador 11","Mediana Ingresos del empleador 11","Ingreso minimo del empleador11","Ingreso maximo del empleador11","Ingresos Pago 1_11","Año Pago 1_11","Mes Pago 1_11","Pago Realizado 1_11","Ingresos Pago 2_11","Año Pago 2_11","Mes Pago 2_11","Pago Realizado 2_11","Ingresos Pago 3_11","Año Pago 3_11","Mes Pago 3_11","Pago Realizado 3_11","Ingresos Pago 4_11","Año Pago 4_11","Mes Pago 4_11","Pago Realizado 4_11","Ingresos Pago 5_11","Año Pago 5_11","Mes Pago 5_11","Pago Realizado 5_11","Ingresos Pago 6_11","Año Pago 6_11","Mes Pago 6_11","Pago Realizado 6_11","Ingresos Pago 7_11","Año Pago 7_11","Mes Pago 7_11","Pago Realizado 7_11","Ingresos Pago 8_11","Año Pago 8_11","Mes Pago 8_11","Pago Realizado 8_11","Ingresos Pago 9_11","Año Pago 9_11","Mes Pago 9_11","Pago Realizado 9_11","Ingresos Pago 10_11","Año Pago 10_11","Mes Pago 10_11","Pago Realizado 10_11","Ingresos Pago 11_11","Año Pago 11_11","Mes Pago 11_11","Pago Realizado 11_11","Ingresos Pago 12_11","Año Pago 12_11","Mes Pago 12_11","Pago Realizado 12_11","Tipo de documento del empleador 12","Número de documento del empleador 12","Razón Social del empleador 12","Actividad Econ Empleador 12","Descripcion actividad empleador 12","Clase Aportante 12","Tipo de Cotizante empleador 12","Piso Proteccion Social 12","Tiene Salario Integral Actualmente empleador 12","Tiene Novedad Ingreso Actualmente empleador 12","Tiene Novedad Retiro Actualmente empleado 12","Tiene Variacion Temporal Actualmente empleador 12","Tiene Variacion Permantente Actualmente empleador 12","Tiene Licencia No Remunerada Actualmente empleador 12","Nivel Riesgo empleador 12","Promedio Ingresos del empleador 12","Mediana Ingresos del empleador 12","Ingreso minimo del empleador12","Ingreso maximo del empleador12","Ingresos Pago 1_12","Año Pago 1_12","Mes Pago 1_12","Pago Realizado 1_12","Ingresos Pago 2_12","Año Pago 2_12","Mes Pago 2_12","Pago Realizado 2_12","Ingresos Pago 3_12","Año Pago 3_12","Mes Pago 3_12","Pago Realizado 3_12","Ingresos Pago 4_12","Año Pago 4_12","Mes Pago 4_12","Pago Realizado 4_12","Ingresos Pago 5_12","Año Pago 5_12","Mes Pago 5_12","Pago Realizado 5_12","Ingresos Pago 6_12","Año Pago 6_12","Mes Pago 6_12","Pago Realizado 6_12","Ingresos Pago 7_12","Año Pago 7_12","Mes Pago 7_12","Pago Realizado 7_12","Ingresos Pago 8_12","Año Pago 8_12","Mes Pago 8_12","Pago Realizado 8_12","Ingresos Pago 9_12","Año Pago 9_12","Mes Pago 9_12","Pago Realizado 9_12","Ingresos Pago 10_12","Año Pago 10_12","Mes Pago 10_12","Pago Realizado 10_12","Ingresos Pago 11_12","Año Pago 11_12","Mes Pago 11_12","Pago Realizado 11_12","Ingresos Pago 12_12","Año Pago 12_12","Mes Pago 12_12","Pago Realizado 12_12","Tipo de documento del empleador 13","Número de documento del empleador 13","Razón Social del empleador 13","Actividad Econ Empleador 13","Descripcion actividad empleador 13","Clase Aportante 13","Tipo de Cotizante empleador 13","Piso Proteccion Social 13","Tiene Salario Integral Actualmente empleador 13","Tiene Novedad Ingreso Actualmente empleador 13","Tiene Novedad Retiro Actualmente empleado 13","Tiene Variacion Temporal Actualmente empleador 13","Tiene Variacion Permantente Actualmente empleador 13","Tiene Licencia No Remunerada Actualmente empleador 13","Nivel Riesgo empleador 13","Promedio Ingresos del empleador 13","Mediana Ingresos del empleador 13","Ingreso minimo del empleador13","Ingreso maximo del empleador13","Ingresos Pago 1_13","Año Pago 1_13","Mes Pago 1_13","Pago Realizado 1_13","Ingresos Pago 2_13","Año Pago 2_13","Mes Pago 2_13","Pago Realizado 2_13","Ingresos Pago 3_13","Año Pago 3_13","Mes Pago 3_13","Pago Realizado 3_13","Ingresos Pago 4_13","Año Pago 4_13","Mes Pago 4_13","Pago Realizado 4_13","Ingresos Pago 5_13","Año Pago 5_13","Mes Pago 5_13","Pago Realizado 5_13","Ingresos Pago 6_13","Año Pago 6_13","Mes Pago 6_13","Pago Realizado 6_13","Ingresos Pago 7_13","Año Pago 7_13","Mes Pago 7_13","Pago Realizado 7_13","Ingresos Pago 8_13","Año Pago 8_13","Mes Pago 8_13","Pago Realizado 8_13","Ingresos Pago 9_13","Año Pago 9_13","Mes Pago 9_13","Pago Realizado 9_13","Ingresos Pago 10_13","Año Pago 10_13","Mes Pago 10_13","Pago Realizado 10_13","Ingresos Pago 11_13","Año Pago 11_13","Mes Pago 11_13","Pago Realizado 11_13","Ingresos Pago 12_13","Año Pago 12_13","Mes Pago 12_13","Pago Realizado 12_13","Tipo de documento del empleador 14","Número de documento del empleador 14","Razón Social del empleador 14","Actividad Econ Empleador 14","Descripcion actividad empleador 14","Clase Aportante 14","Tipo de Cotizante empleador 14","Piso Proteccion Social 14","Tiene Salario Integral Actualmente empleador 14","Tiene Novedad Ingreso Actualmente empleador 14","Tiene Novedad Retiro Actualmente empleado 14","Tiene Variacion Temporal Actualmente empleador 14","Tiene Variacion Permantente Actualmente empleador 14","Tiene Licencia No Remunerada Actualmente empleador 14","Nivel Riesgo empleador 14","Promedio Ingresos del empleador 14","Mediana Ingresos del empleador 14","Ingreso minimo del empleador14","Ingreso maximo del empleador14","Ingresos Pago 1_14","Año Pago 1_14","Mes Pago 1_14","Pago Realizado 1_14","Ingresos Pago 2_14","Año Pago 2_14","Mes Pago 2_14","Pago Realizado 2_14","Ingresos Pago 3_14","Año Pago 3_14","Mes Pago 3_14","Pago Realizado 3_14","Ingresos Pago 4_14","Año Pago 4_14","Mes Pago 4_14","Pago Realizado 4_14","Ingresos Pago 5_14","Año Pago 5_14","Mes Pago 5_14","Pago Realizado 5_14","Ingresos Pago 6_14","Año Pago 6_14","Mes Pago 6_14","Pago Realizado 6_14","Ingresos Pago 7_14","Año Pago 7_14","Mes Pago 7_14","Pago Realizado 7_14","Ingresos Pago 8_14","Año Pago 8_14","Mes Pago 8_14","Pago Realizado 8_14","Ingresos Pago 9_14","Año Pago 9_14","Mes Pago 9_14","Pago Realizado 9_14","Ingresos Pago 10_14","Año Pago 10_14","Mes Pago 10_14","Pago Realizado 10_14","Ingresos Pago 11_14","Año Pago 11_14","Mes Pago 11_14","Pago Realizado 11_14","Ingresos Pago 12_14","Año Pago 12_14","Mes Pago 12_14","Pago Realizado 12_14","Tipo de documento del empleador 15","Número de documento del empleador 15","Razón Social del empleador 15","Actividad Econ Empleador 15","Descripcion actividad empleador 15","Clase Aportante 15","Tipo de Cotizante empleador 15","Piso Proteccion Social 15","Tiene Salario Integral Actualmente empleador 15","Tiene Novedad Ingreso Actualmente empleador 15","Tiene Novedad Retiro Actualmente empleado 15","Tiene Variacion Temporal Actualmente empleador 15","Tiene Variacion Permantente Actualmente empleador 15","Tiene Licencia No Remunerada Actualmente empleador 15","Nivel Riesgo empleador 15","Promedio Ingresos del empleador 15","Mediana Ingresos del empleador 15","Ingreso minimo del empleador15","Ingreso maximo del empleador15","Ingresos Pago 1_15","Año Pago 1_15","Mes Pago 1_15","Pago Realizado 1_15","Ingresos Pago 2_15","Año Pago 2_15","Mes Pago 2_15","Pago Realizado 2_15","Ingresos Pago 3_15","Año Pago 3_15","Mes Pago 3_15","Pago Realizado 3_15","Ingresos Pago 4_15","Año Pago 4_15","Mes Pago 4_15","Pago Realizado 4_15","Ingresos Pago 5_15","Año Pago 5_15","Mes Pago 5_15","Pago Realizado 5_15","Ingresos Pago 6_15","Año Pago 6_15","Mes Pago 6_15","Pago Realizado 6_15","Ingresos Pago 7_15","Año Pago 7_15","Mes Pago 7_15","Pago Realizado 7_15","Ingresos Pago 8_15","Año Pago 8_15","Mes Pago 8_15","Pago Realizado 8_15","Ingresos Pago 9_15","Año Pago 9_15","Mes Pago 9_15","Pago Realizado 9_15","Ingresos Pago 10_15","Año Pago 10_15","Mes Pago 10_15","Pago Realizado 10_15","Ingresos Pago 11_15","Año Pago 11_15","Mes Pago 11_15","Pago Realizado 11_15","Ingresos Pago 12_15","Año Pago 12_15","Mes Pago 12_15","Pago Realizado 12_15","Tipo de documento del empleador 16","Número de documento del empleador 16","Razón Social del empleador 16","Actividad Econ Empleador 16","Descripcion actividad empleador 16","Clase Aportante 16","Tipo de Cotizante empleador 16","Piso Proteccion Social 16","Tiene Salario Integral Actualmente empleador 16","Tiene Novedad Ingreso Actualmente empleador 16","Tiene Novedad Retiro Actualmente empleado 16","Tiene Variacion Temporal Actualmente empleador 16","Tiene Variacion Permantente Actualmente empleador 16","Tiene Licencia No Remunerada Actualmente empleador 16","Nivel Riesgo empleador 16","Promedio Ingresos del empleador 16","Mediana Ingresos del empleador 16","Ingreso minimo del empleador16","Ingreso maximo del empleador16","Ingresos Pago 1_16","Año Pago 1_16","Mes Pago 1_16","Pago Realizado 1_16","Ingresos Pago 2_16","Año Pago 2_16","Mes Pago 2_16","Pago Realizado 2_16","Ingresos Pago 3_16","Año Pago 3_16","Mes Pago 3_16","Pago Realizado 3_16","Ingresos Pago 4_16","Año Pago 4_16","Mes Pago 4_16","Pago Realizado 4_16","Ingresos Pago 5_16","Año Pago 5_16","Mes Pago 5_16","Pago Realizado 5_16","Ingresos Pago 6_16","Año Pago 6_16","Mes Pago 6_16","Pago Realizado 6_16","Ingresos Pago 7_16","Año Pago 7_16","Mes Pago 7_16","Pago Realizado 7_16","Ingresos Pago 8_16","Año Pago 8_16","Mes Pago 8_16","Pago Realizado 8_16","Ingresos Pago 9_16","Año Pago 9_16","Mes Pago 9_16","Pago Realizado 9_16","Ingresos Pago 10_16","Año Pago 10_16","Mes Pago 10_16","Pago Realizado 10_16","Ingresos Pago 11_16","Año Pago 11_16","Mes Pago 11_16","Pago Realizado 11_16","Ingresos Pago 12_16","Año Pago 12_16","Mes Pago 12_16","Pago Realizado 12_16","Tipo de documento del empleador 17","Número de documento del empleador 17","Razón Social del empleador 17","Actividad Econ Empleador 17","Descripcion actividad empleador 17","Clase Aportante 17","Tipo de Cotizante empleador 17","Piso Proteccion Social 17","Tiene Salario Integral Actualmente empleador 17","Tiene Novedad Ingreso Actualmente empleador 17","Tiene Novedad Retiro Actualmente empleado 17","Tiene Variacion Temporal Actualmente empleador 17","Tiene Variacion Permantente Actualmente empleador 17","Tiene Licencia No Remunerada Actualmente empleador 17","Nivel Riesgo empleador 17","Promedio Ingresos del empleador 17","Mediana Ingresos del empleador 17","Ingreso minimo del empleador17","Ingreso maximo del empleador17","Ingresos Pago 1_17","Año Pago 1_17","Mes Pago 1_17","Pago Realizado 1_17","Ingresos Pago 2_17","Año Pago 2_17","Mes Pago 2_17","Pago Realizado 2_17","Ingresos Pago 3_17","Año Pago 3_17","Mes Pago 3_17","Pago Realizado 3_17","Ingresos Pago 4_17","Año Pago 4_17","Mes Pago 4_17","Pago Realizado 4_17","Ingresos Pago 5_17","Año Pago 5_17","Mes Pago 5_17","Pago Realizado 5_17","Ingresos Pago 6_17","Año Pago 6_17","Mes Pago 6_17","Pago Realizado 6_17","Ingresos Pago 7_17","Año Pago 7_17","Mes Pago 7_17","Pago Realizado 7_17","Ingresos Pago 8_17","Año Pago 8_17","Mes Pago 8_17","Pago Realizado 8_17","Ingresos Pago 9_17","Año Pago 9_17","Mes Pago 9_17","Pago Realizado 9_17","Ingresos Pago 10_17","Año Pago 10_17","Mes Pago 10_17","Pago Realizado 10_17","Ingresos Pago 11_17","Año Pago 11_17","Mes Pago 11_17","Pago Realizado 11_17","Ingresos Pago 12_17","Año Pago 12_17","Mes Pago 12_17","Pago Realizado 12_17","Tipo de documento del empleador 18","Número de documento del empleador 18","Razón Social del empleador 18","Actividad Econ Empleador 18","Descripcion actividad empleador 18","Clase Aportante 18","Tipo de Cotizante empleador 18","Piso Proteccion Social 18","Tiene Salario Integral Actualmente empleador 18","Tiene Novedad Ingreso Actualmente empleador 18","Tiene Novedad Retiro Actualmente empleado 18","Tiene Variacion Temporal Actualmente empleador 18","Tiene Variacion Permantente Actualmente empleador 18","Tiene Licencia No Remunerada Actualmente empleador 18","Nivel Riesgo empleador 18","Promedio Ingresos del empleador 18","Mediana Ingresos del empleador 18","Ingreso minimo del empleador18","Ingreso maximo del empleador18","Ingresos Pago 1_18","Año Pago 1_18","Mes Pago 1_18","Pago Realizado 1_18","Ingresos Pago 2_18","Año Pago 2_18","Mes Pago 2_18","Pago Realizado 2_18","Ingresos Pago 3_18","Año Pago 3_18","Mes Pago 3_18","Pago Realizado 3_18","Ingresos Pago 4_18","Año Pago 4_18","Mes Pago 4_18","Pago Realizado 4_18","Ingresos Pago 5_18","Año Pago 5_18","Mes Pago 5_18","Pago Realizado 5_18","Ingresos Pago 6_18","Año Pago 6_18","Mes Pago 6_18","Pago Realizado 6_18","Ingresos Pago 7_18","Año Pago 7_18","Mes Pago 7_18","Pago Realizado 7_18","Ingresos Pago 8_18","Año Pago 8_18","Mes Pago 8_18","Pago Realizado 8_18","Ingresos Pago 9_18","Año Pago 9_18","Mes Pago 9_18","Pago Realizado 9_18","Ingresos Pago 10_18","Año Pago 10_18","Mes Pago 10_18","Pago Realizado 10_18","Ingresos Pago 11_18","Año Pago 11_18","Mes Pago 11_18","Pago Realizado 11_18","Ingresos Pago 12_18","Año Pago 12_18","Mes Pago 12_18","Pago Realizado 12_18","Tipo de documento del empleador 19","Número de documento del empleador 19","Razón Social del empleador 19","Actividad Econ Empleador 19","Descripcion actividad empleador 19","Clase Aportante 19","Tipo de Cotizante empleador 19","Piso Proteccion Social 19","Tiene Salario Integral Actualmente empleador 19","Tiene Novedad Ingreso Actualmente empleador 19","Tiene Novedad Retiro Actualmente empleado 19","Tiene Variacion Temporal Actualmente empleador 19","Tiene Variacion Permantente Actualmente empleador 19","Tiene Licencia No Remunerada Actualmente empleador 19","Nivel Riesgo empleador 19","Promedio Ingresos del empleador 19","Mediana Ingresos del empleador 19","Ingreso minimo del empleador19","Ingreso maximo del empleador19","Ingresos Pago 1_19","Año Pago 1_19","Mes Pago 1_19","Pago Realizado 1_19","Ingresos Pago 2_19","Año Pago 2_19","Mes Pago 2_19","Pago Realizado 2_19","Ingresos Pago 3_19","Año Pago 3_19","Mes Pago 3_19","Pago Realizado 3_19","Ingresos Pago 4_19","Año Pago 4_19","Mes Pago 4_19","Pago Realizado 4_19","Ingresos Pago 5_19","Año Pago 5_19","Mes Pago 5_19","Pago Realizado 5_19","Ingresos Pago 6_19","Año Pago 6_19","Mes Pago 6_19","Pago Realizado 6_19","Ingresos Pago 7_19","Año Pago 7_19","Mes Pago 7_19","Pago Realizado 7_19","Ingresos Pago 8_19","Año Pago 8_19","Mes Pago 8_19","Pago Realizado 8_19","Ingresos Pago 9_19","Año Pago 9_19","Mes Pago 9_19","Pago Realizado 9_19","Ingresos Pago 10_19","Año Pago 10_19","Mes Pago 10_19","Pago Realizado 10_19","Ingresos Pago 11_19","Año Pago 11_19","Mes Pago 11_19","Pago Realizado 11_19","Ingresos Pago 12_19","Año Pago 12_19","Mes Pago 12_19","Pago Realizado 12_19","Tipo de documento del empleador 20","Número de documento del empleador 20","Razón Social del empleador 20","Actividad Econ Empleador 20","Descripcion actividad empleador 20","Clase Aportante 20","Tipo de Cotizante empleador 20","Piso Proteccion Social 20","Tiene Salario Integral Actualmente empleador 20","Tiene Novedad Ingreso Actualmente empleador 20","Tiene Novedad Retiro Actualmente empleado 20","Tiene Variacion Temporal Actualmente empleador 20","Tiene Variacion Permantente Actualmente empleador 20","Tiene Licencia No Remunerada Actualmente empleador 20","Nivel Riesgo empleador 20","Promedio Ingresos del empleador 20","Mediana Ingresos del empleador 20","Ingreso minimo del empleador20","Ingreso maximo del empleador20","Ingresos Pago 1_20","Año Pago 1_20","Mes Pago 1_20","Pago Realizado 1_20","Ingresos Pago 2_20","Año Pago 2_20","Mes Pago 2_20","Pago Realizado 2_20","Ingresos Pago 3_20","Año Pago 3_20","Mes Pago 3_20","Pago Realizado 3_20","Ingresos Pago 4_20","Año Pago 4_20","Mes Pago 4_20","Pago Realizado 4_20","Ingresos Pago 5_20","Año Pago 5_20","Mes Pago 5_20","Pago Realizado 5_20","Ingresos Pago 6_20","Año Pago 6_20","Mes Pago 6_20","Pago Realizado 6_20","Ingresos Pago 7_20","Año Pago 7_20","Mes Pago 7_20","Pago Realizado 7_20","Ingresos Pago 8_20","Año Pago 8_20","Mes Pago 8_20","Pago Realizado 8_20","Ingresos Pago 9_20","Año Pago 9_20","Mes Pago 9_20","Pago Realizado 9_20","Ingresos Pago 10_20","Año Pago 10_20","Mes Pago 10_20","Pago Realizado 10_20","Ingresos Pago 11_20","Año Pago 11_20","Mes Pago 11_20","Pago Realizado 11_20","Ingresos Pago 12_20","Año Pago 12_20","Mes Pago 12_20","Pago Realizado 12_20"]

"""
lista_mas_larga = max(cabe, key=len)
lista_mas_larga.pop(0)
lista_mas_larga.pop(-1)
lista_mas_larga.pop(-1)
lista_mas_larga.pop(-1)
lista_mas_larga.pop(-1)
lista_mas_larga.pop(-1)
"""

for i in dat:
    i.pop(0)
    i.pop(-1)

###proceso de escritura del archivo
#encabezado
if len(dat) > 0:
    encabezado = lista_mas_larga
else:
    encabezado = lista_mas_larga[0:88]

with open(salida, 'w') as archivo:
    # Une todos los elementos de la lista en una sola cadena separada por "|"
    linea = '|'.join(encabezado)
    # Escribe la línea en el archivo
    archivo.write(linea + '\r' + '\n')
#cuerpo del archivo

#Cantidad de campos del archivo salida
longitud_obligatoria_csv = 1361

with open(salida, 'a') as archivo:
    # Itera sobre cada lista en la lista de listas
    for sublista in dat:
        # Convertir fecha nuevamente a d/m/aaaa para el archivo de salida
        fechaDMA = datetime.fromisoformat(sublista[0])
        sublista[0] = fechaDMA.strftime("%d/%m/%Y")
        # Une los elementos de la sublista en una sola cadena separada por "|"
        sublista += [''] * (longitud_obligatoria_csv - len(sublista))
        linea = '|'.join(sublista)
        # Escribe la línea en el archivo
        archivo.write(linea + '\r' + '\n')
    archivo.close()    

# Definir los detalles de conexión y los nombres de contenedor y blob
connection_string = (os.getenv("STORAGE_CLIENT"))
container_name = (os.getenv("MAR_INT_EXIT_CONT_NAME"))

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

# Verifica si el archivo existe antes de intentar eliminarlo
if os.path.exists(salida):
    os.remove(salida)
else:
    pass
