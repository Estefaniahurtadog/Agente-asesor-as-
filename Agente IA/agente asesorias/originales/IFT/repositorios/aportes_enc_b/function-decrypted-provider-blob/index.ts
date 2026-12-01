import { app, InvocationContext } from '@azure/functions';
import { DefaultAzureCredential, ManagedIdentityCredential } from "@azure/identity";
import * as openpgp from 'openpgp';
import { SecretClient } from "@azure/keyvault-secrets";
import { v4 as uuidv4 } from 'uuid';
import { environment } from "../environments/environment";
import { BlobStorageService } from "../src/service/blob-storage-service";
import { TableClient } from "@azure/data-tables";


export async function functionDecryptedProviderBlob  (pBlob: Buffer, pContext: InvocationContext): Promise<void> {

    pContext.log("Blob trigger function processed blob \n Name:", pContext.triggerMetadata.name);
    
    let logEntity: any = {}

    const credentialAAD = new DefaultAzureCredential();
    const tableAccount =  environment.tableStorageAccountURI;
    const tableName = "LOGS";

    const clientWithAAD = new TableClient(
        `${tableAccount}`,
        tableName,
        credentialAAD
    );
    
    try {

        let credentialDecryptProvider: ManagedIdentityCredential = new ManagedIdentityCredential();

        let secretClientDecryptProvider = new SecretClient(environment.keyVaultUri, credentialDecryptProvider);

        const keyVaultSecretPgpPrivateKeyProvider = await secretClientDecryptProvider.getSecret(environment.keyVaultSecretPgpPrivateKey);

        const keyVaultSecretPgpPassProvider = await secretClientDecryptProvider.getSecret(environment.keyVaultSecretPgpPass);

        const privateKeyArmoredProvider = keyVaultSecretPgpPrivateKeyProvider.value;

        const passphrase = keyVaultSecretPgpPassProvider.value;

        const privateKeyProvider = await openpgp.decryptKey({
            privateKey: await openpgp.readPrivateKey({ armoredKey: privateKeyArmoredProvider }),
            passphrase
        });

        const message = await openpgp.readMessage({
            armoredMessage: pBlob.toString()
        });

        const { data: decryptedProvider } = await openpgp.decrypt({
            message,
            decryptionKeys: privateKeyProvider
        });

        //Borrado archivo Encriptado
        await BlobStorageService.deleteBlobContainer(environment.blobContainerDecrypt, pContext.triggerMetadata.name.toString()+".csv.pgp");
        //Creacion archivo en claro
        await BlobStorageService.createBlobContainer(environment.blobContainerProviderReceive, pContext.triggerMetadata.name.toString()+".csv", decryptedProvider.toString());
        
        pContext.log('blobTrigger-decrypted-clean \n processBlobContainerDecrypt blobname:', pContext.triggerMetadata.name);
        pContext.log('blobTrigger-decrypted-clean \n blobContainerProviderReceive blobname:',  pContext.triggerMetadata.name+".csv");


    } catch (exceptionDecryptProvider) {

        pContext.log("blobTrigger-decrypted \n Error:",  pContext.triggerMetadata.name, "\n exceptionDecrypt:", exceptionDecryptProvider);

        logEntity.partitionKey =  "LOGS-SCHEMA-DECRYPTING-PROVIDER"
        logEntity.rowKey = uuidv4()
        logEntity.blob = pContext.triggerMetadata.name
        logEntity.registry = exceptionDecryptProvider.message
              
        await clientWithAAD.upsertEntity(logEntity,"Merge");

    }

};

app.storageBlob('function-decrypted-provider-blob', {
    path: '%blobContainerDecrypt%/{name}.csv.pgp',
    connection: 'apostfiles',
    handler: functionDecryptedProviderBlob,
});
