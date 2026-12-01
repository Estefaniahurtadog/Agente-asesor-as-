import { app, HttpRequest, HttpResponseInit, InvocationContext  } from "@azure/functions"
import { v4 as uuidv4 } from 'uuid';
import moment = require("moment");
import { DefaultAzureCredential  } from "@azure/identity";
import { environment } from "../environments/environment";
import { odata, TableClient } from "@azure/data-tables";

export async function functionProcessGet (req: HttpRequest, pContext: InvocationContext): Promise<HttpResponseInit> {
    
    pContext.log('HTTP trigger function processed a request.');
    pContext.log('personTableEntity ' + process.env["tableStorageProcessTable"]);

    let logEntity: any = {}

    const credentialAAD = new DefaultAzureCredential()
    const tableAccount =  environment.tableStorageAccountURI

    //Conexion tabla Logs
    const clientTableLog = new TableClient(`${tableAccount}`, process.env["tableStorageLogTable"], credentialAAD);
    //Conexion tabla Process / Person
    const processTable = new TableClient(`${tableAccount}`, process.env["tableStorageProcessTable"], credentialAAD);
    //Conexion tabla flowEntity
    const flowTable = new TableClient(`${tableAccount}`, process.env["tableStorageFlowsTable"], credentialAAD);

    const fileName:string = req.params.fileNameReceive;
    
    const today = moment();
    let resTimeOut:boolean = false;

    pContext.log('filenameVar ' + fileName);

    try { 

        let personTableEntitylength = 0
        let flowEntitylength = 0
        let personTableEntityfileName = ""

        const personEntities = processTable.listEntities({
            queryOptions: { filter: odata`fileNameReceive eq '${fileName}'` }
          });
        const flowEntities = flowTable.listEntities();
        const processEntities = processTable.listEntities();

        for await (const entity of personEntities) {
            personTableEntityfileName = `${entity.fileName}`
            personTableEntitylength++
        }
        pContext.log('personTableEntityfileName: ',personTableEntityfileName);
        pContext.log('personTableEntitylength: ',personTableEntitylength);
        
        if (personTableEntitylength > 0) {

            for await (const flowEntity of flowEntities) {

                flowEntitylength++

                if (personTableEntityfileName.toString().toLowerCase().includes(flowEntity.blob_format_suffix.toString().toLowerCase())) {

                    pContext.log('Registro encontrado');

                    let res = {
                        "success": true,
                        "data":{
                            "fileName": personTableEntityfileName,
                            "flowEntity":flowEntity,
                        },
                        "errorCode": 0,
                        "dateTime" : new Date().toISOString()
                    };
                    return {
                        headers: { 'content-type': 'application/json' },
                        status: 200,  
                        jsonBody: res
                    };
                }
            }

            if (flowEntitylength == 0) {

                logEntity.partitionKey = "LOGS-SCHEMA-PROCESSING"
                logEntity.rowKey = uuidv4()
                logEntity.blob = JSON.stringify(req.params)
                logEntity.registry = "flowEntity not found"
                await clientTableLog.upsertEntity(logEntity,"Merge")
            }
    
        } else {
            
            //Manejo de Archivos de monitoreo
            if (!fileName.toUpperCase().includes('FILE_TIMEOUT')) {
                
                
                for await (const flowEntity of flowEntities) {

                    if (fileName.toLowerCase().includes(flowEntity.blob_format_suffix.toString().toLowerCase())) {
        
                        let res = {
                            "success": true,
                            "data":{
                                "fileName": fileName,
                                "flowEntity":flowEntity,
                            },
                            "errorCode": 0,
                            "dateTime" : new Date().toISOString()
                        };
                        return {
                            headers: { 'content-type': 'application/json' },
                            status: 200,  
                            jsonBody: res
                        };
                    }
                    else{
                        pContext.log('Archivo' + fileName+' no se encuentra parametrizado en flows');
                    }
                }
            
            } 
             //Manejo de archivos en timeout
            else if (fileName.toUpperCase().includes('FILE_TIMEOUT')) {
               
                for await (const processEntity of processEntities) {    
                    pContext.log('Hoy: '+today+', Fecha a analizar: '+ processEntity.expDt +', Fecha moment:'+ moment(processEntity.expDt));
                    
                    if (moment(processEntity.expDt) < today){
                        pContext.log('Registro timeout encontrado');
                        resTimeOut = true;
                        
                        let res = {
                            "success": true,
                            "data":{
                                "Entity":processEntity,
                            },
                            "errorCode": 0,
                            "dateTime" : new Date().toISOString()
                        };
                        return {
                            headers: { 'content-type': 'application/json' },
                            status: 200,  
                            jsonBody: res
                          };
                    }
                } 

                if(!resTimeOut){
                    pContext.log('No hay registros timeout');
                    let res = {
                        "success": true,
                        "data":{
                            "Entity":{"fileNameReceive": "NO_DATA_FOUND","fileName": "NO_DATA_FOUND"}
                        },
                        "errorCode": 0,
                        "dateTime" : new Date().toISOString()
                    };
                    return {
                        headers: { 'content-type': 'application/json' },
                        status: 200,  
                        jsonBody: res
                      };
                    
                }
            }
            else {
                //return Output.errorValidation(personEntities, false);
                return {
                    status: 204
                };

            }
        } 

    } catch (exceptionGet) {
        pContext.log("processGetTrigger-processing \n Error:", req.params,
            "\n exception:", exceptionGet);

        logEntity.partitionKey = "LOGS-SCHEMA-PROCESSING"
        logEntity.rowKey = uuidv4()
        logEntity.blob = JSON.stringify(req.params)
        logEntity.detail = exceptionGet
        logEntity.registry = exceptionGet.message

        await clientTableLog.upsertEntity(logEntity,"Merge");
    }

};

app.http('function-process-get', {
    methods: ['GET'],
    authLevel: 'anonymous',
    handler: functionProcessGet,
    route: "process/{fileNameReceive?}"
  });