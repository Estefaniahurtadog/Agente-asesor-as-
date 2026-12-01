import { app, HttpRequest, HttpResponseInit, InvocationContext  } from "@azure/functions"
import { v4 as uuidv4 } from 'uuid';
import { DefaultAzureCredential  } from "@azure/identity";
import { environment } from "../environments/environment";
import { TableClient } from "@azure/data-tables";

export async function functionFlowGet (req: HttpRequest, pContext: InvocationContext): Promise<HttpResponseInit> {
    
    pContext.log('HTTP trigger function processed a request.');
    pContext.log('personTableEntity ' + process.env["tableStorageFlowsTable"]);

    let logEntity: any = {}

    const fileName:string = req.params.fileNameSuffix;

    const credentialAAD = new DefaultAzureCredential()
    const tableAccount =  environment.tableStorageAccountURI

    //Conexion tabla Logs
    const clientTableLog = new TableClient(`${tableAccount}`, process.env["tableStorageLogTable"], credentialAAD);
    //Conexion tabla flowEntity
    const flowTable = new TableClient(`${tableAccount}`, process.env["tableStorageFlowsTable"], credentialAAD);

    pContext.log('filenameVar ' + fileName);

    try { 
        const flowEntities = flowTable.listEntities();
        let flowEntitylength = 0

        for await (const flowEntity of flowEntities) {
            flowEntitylength++
            if (fileName.toLowerCase() === flowEntity.blob_format_suffix.toString().toLowerCase()) {
                pContext.log('Registro encontrado');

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
        }
        
        if (flowEntitylength == 0) {
            logEntity.partitionKey = "LOGS-SCHEMA-PROCESSING"
            logEntity.rowKey = uuidv4()
            logEntity.blob = JSON.stringify(req.params)
            logEntity.registry = "flowEntity not found"
            await clientTableLog.upsertEntity(logEntity,"Merge")
        }
        
        
    } catch (exceptionGet) {
        pContext.log("processGetTrigger-processing \n Error:", req.params,
        "\n exception:", exceptionGet);
        logEntity.partitionKey = "LOGS-SCHEMA-PROCESSING"
        logEntity.rowKey = uuidv4()
        logEntity.blob = JSON.stringify(req.params)
        logEntity.detail = exceptionGet.name
        logEntity.registry = exceptionGet.message

    await clientTableLog.upsertEntity(logEntity,"Merge");
    }

};

app.http('function-flow-get', {
    methods: ['GET'],
    authLevel: 'anonymous',
    handler: functionFlowGet,
    route: "flow/{fileNameSuffix?}"
  });