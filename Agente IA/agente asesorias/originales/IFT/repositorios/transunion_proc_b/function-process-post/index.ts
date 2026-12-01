import { app, HttpRequest, HttpResponseInit, InvocationContext  } from "@azure/functions"
import { v4 as uuidv4 } from 'uuid';
import moment = require("moment");
import { environment } from "../environments/environment";
import {  ManagedIdentityCredential  } from "@azure/identity";
import {  TableClient } from "@azure/data-tables";

export async function functionProcessPost (req: HttpRequest, pContext: InvocationContext): Promise<HttpResponseInit> {
    
    pContext.log('HTTP trigger function processed a request.');
    pContext.log('flowEntity: ', process.env["tableStorageFlowsTable"])

    const credentialAAD: ManagedIdentityCredential = new ManagedIdentityCredential();
    const tableAccount =  environment.tableStorageAccountURI

    //Conexion tabla Logs
    pContext.log('Conexion clientTableLog')
    const clientTableLog = new TableClient(`${tableAccount}`, process.env["tableStorageLogTable"], credentialAAD);
    //Conexion tabla Process
    pContext.log('Conexion processTable')
    const processTable = new TableClient(`${tableAccount}`, process.env["tableStorageProcessTable"], credentialAAD);
    //Conexion tabla flowEntity
    pContext.log('Conexion flowTable')
    const flowTable = new TableClient(`${tableAccount}`, process.env["tableStorageFlowsTable"], credentialAAD);

    const flowEntities = flowTable.listEntities();
    const flowEntitiesIter = flowTable.listEntities();

    let logEntity: any = {}
    let processEntity: any = {}
    let res: any = {}

    try {
        
        let flowEntitylength = 0
        for await (const entity of flowEntities) {
            flowEntitylength++
        }

        //const fileName = req.body.fileName;
        //const fileNameReceive = req.body.fileNameReceive;
        const reqBody = await req.json()
        const fileName = reqBody['fileName']
        const fileNameReceive = reqBody['fileNameReceive']
        
        let expirationDay: number = 0;

        if (typeof fileName !== "undefined" && fileName !== null && fileName !== "") {

            if (flowEntitylength > 0) {
                pContext.log('flowEntitylength: ', flowEntitylength)

              for await (const flowEntityIter of flowEntitiesIter) {
                pContext.log('iterando ')

                if (fileName.toString().toLowerCase().includes(flowEntityIter.blob_format_suffix.toString().toLowerCase())) {
                    /*pContext.res = Output.ok({
                        flowEntity: flowEntityIter
                    });*/
                    res = {
                        "success": true,
                        "data":{
                            "flowEntity":flowEntityIter
                        },
                        "errorCode": 0,
                        "dateTime" : new Date().toISOString()
                    };
                }
                else if (fileNameReceive.toString().toLowerCase().includes(flowEntityIter.blob_format_suffix.toString().toLowerCase())) {
                    expirationDay = Number(flowEntityIter.provider_expiration_day);
                };
                }
                if (fileNameReceive !== "undefined" && fileNameReceive !== null && fileNameReceive !== ""){

                    pContext.log('guardando ')

                    let fileNameStr:String = fileName.toString();
                    let fileNameReceiveStr:String = environment.blobFormatReceive + fileNameReceive.toString();
                    let expDt = moment(new Date()).add(expirationDay, 'days').format()
                    let expDtStr = expDt.toString()
                    
                    processEntity.partitionKey = "PROCESS-FILE"
                    processEntity.rowKey = uuidv4()
                    processEntity.fileName = fileNameStr
                    processEntity.status = "Generado"
                    processEntity.fileNameReceive = fileNameReceiveStr
                    processEntity.expDt = expDtStr
    
                    await processTable.upsertEntity(processEntity,"Merge");

                };
                return {
                    headers: { 'content-type': 'application/json' },
                    status: 200,  
                    jsonBody: res
                };

            } else {

                logEntity.partitionKey = "LOGS-SCHEMA-PROCESSING"
                logEntity.rowKey = uuidv4()
                logEntity.blob = JSON.stringify(req.params)
                logEntity.registry = "flowEntity not found"

                await clientTableLog.upsertEntity(logEntity,"Merge");


            }
        } else {

            //pContext.res = Output.errorValidation(processTable, false);
            return {
                status: 204
            };
        }
        
    } 
    catch (exceptionProcessPost) {

        pContext.log("processGetTrigger-processing \n Error:", req.params,
            "\n exception:", exceptionProcessPost);

        logEntity.partitionKey = "LOGS-SCHEMA-PROCESSING"
        logEntity.rowKey = uuidv4()
        logEntity.blob = JSON.stringify(req.params)
        logEntity.detail = exceptionProcessPost
        logEntity.registry = exceptionProcessPost.message
        await clientTableLog.upsertEntity(logEntity,"Merge")

        return {
            status: 500,
            body: exceptionProcessPost.message,
          };
    }

}

app.http('function-process-post', {
    methods: ['POST'],
    authLevel: 'anonymous',
    handler: functionProcessPost
  });
