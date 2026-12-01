import { app, HttpRequest, HttpResponseInit, InvocationContext  } from "@azure/functions"
import { DefaultAzureCredential,   } from "@azure/identity"
import { odata, TableClient } from "@azure/data-tables"
import { environment } from "../environments/environment"
import { v4 as uuidv4 } from 'uuid'

export async function functionProcessingCleanPost (req: HttpRequest, pContext: InvocationContext): Promise<HttpResponseInit> {
    pContext.log('HTTP trigger function processed a request.');
    pContext.log('processTableEntity ' + process.env["tableStorageProcessTable"]);

    let logEntity: any = {}

    const credentialAAD: DefaultAzureCredential = new DefaultAzureCredential();
    const tableAccount =  environment.tableStorageAccountURI

    //Conexion tabla Logs
    pContext.log('Conexion clientTableLog')
    const clientTableLog = new TableClient(`${tableAccount}`, process.env["tableStorageLogTable"], credentialAAD);
    //Conexion tabla Process
    pContext.log('Conexion processTable')
    const processTable = new TableClient(`${tableAccount}`, process.env["tableStorageProcessTable"], credentialAAD);
    
    const reqBody = await req.json();
    const fileName = reqBody['fileName'];

    try {

        const processEntities = processTable.listEntities({
            queryOptions: { filter: odata`fileName eq '${fileName}'` }
        });

        if (fileName != "") {
            
            for await (const entity of processEntities) {
                processTable.deleteEntity(entity.partitionKey, entity.rowKey);
           }
        }

        return {
            status: 200
          };

    } 
    catch (exceptionCleanPost) {

        pContext.log("httpTrigger-processing-clean \n Error:", fileName,
            "\n exception:", exceptionCleanPost);

        logEntity.partitionKey = "LOGS-SCHEMA-PROCESS-CLEAN"
        logEntity.rowKey = uuidv4()
        logEntity.blob = JSON.stringify(req.params)
        logEntity.detail = exceptionCleanPost
        logEntity.registry = exceptionCleanPost.message

        await clientTableLog.upsertEntity(logEntity,"Merge");
        return {
            status: 500,
            body: exceptionCleanPost.message,
          };
    
    }


}

app.http('function-processing-clean-post', {
    methods: ['POST'],
    authLevel: 'anonymous',
    handler: functionProcessingCleanPost,
  });