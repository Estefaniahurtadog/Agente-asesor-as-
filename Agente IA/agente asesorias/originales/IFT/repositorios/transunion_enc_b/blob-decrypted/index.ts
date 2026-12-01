import { app, InvocationContext } from '@azure/functions';
import { DefaultAzureCredential, ManagedIdentityCredential } from "@azure/identity";
import * as openpgp from 'openpgp';
import { SecretClient } from "@azure/keyvault-secrets";
import { environment } from "../environments/environment";
import { v4 as uuidv4 } from 'uuid';
import { BlobStorageService } from "../src/service/blob-storage-service";
import { TableClient } from "@azure/data-tables";

export async function functionDecryptedBlob (pBlob: Buffer, pContext: InvocationContext): Promise<void> {

    pContext.log("blobTrigger-decrypted \n Name:", pContext.triggerMetadata.name);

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

        let credential: ManagedIdentityCredential = new ManagedIdentityCredential();

        let secretClient = new SecretClient(environment.keyVaultUri, credential);

        const keyVaultSecretPgpPrivateKey = await secretClient.getSecret(environment.keyVaultSecretPgpPrivateKey);

        const keyVaultSecretPgpPass = await secretClient.getSecret(environment.keyVaultSecretPgpPass);

        const privateKeyArmored = keyVaultSecretPgpPrivateKey.value;

        const passphrase = keyVaultSecretPgpPass.value;

        const privateKey = await openpgp.decryptKey({
            privateKey: await openpgp.readPrivateKey({ armoredKey: privateKeyArmored }),
            passphrase
        });

        var isString = pBlob.toString();
        
        //Mensaje TEXTO base64
        if (isString.substring(0,27) ==  '-----BEGIN PGP MESSAGE-----') { 
            const message = await openpgp.readMessage({
                armoredMessage: pBlob.toString()
            });

            const { data: decryptedText } = await openpgp.decrypt({
                message,
                decryptionKeys: privateKey,
                format: 'utf8'
            });
        
            await BlobStorageService.createBlobContainer(environment.blobContainerValidating, pContext.triggerMetadata.name.toString()+".txt", decryptedText.toString());
            
        }
        //Mensaje Comprimido
        else {
            const message = await openpgp.readMessage({
            binaryMessage: pBlob
            });

            const { data: decryptedBinary } = await openpgp.decrypt({
                message,
                decryptionKeys: privateKey,
                format: 'binary'
            });

            const decodedText = new TextDecoder().decode(decryptedBinary);
            await BlobStorageService.createBlobContainer(environment.blobContainerValidating, pContext.triggerMetadata.name.toString()+".txt", decodedText);

        };
        
        //Borrado archivo Encriptado txt.{pgpextension}
        await BlobStorageService.deleteBlobContainer(environment.blobContainerDecrypt, pContext.triggerMetadata.name.toString()+".txt."+pContext.triggerMetadata.pgpextension);
            
        pContext.log('blobTrigger-decrypted-clean \n processBlobContainerDecrypt blobname:',  pContext.triggerMetadata.name);
        pContext.log('blobTrigger-decrypted-clean \n processBlobContainerValidating blobname:',  pContext.triggerMetadata.name+".txt");

        logEntity.partitionKey =  "LOGS-SCHEMA-DECRYPTING"
        logEntity.rowKey = uuidv4()
        logEntity.blob = pContext.triggerMetadata.name
        logEntity.registry = "{status: 200}"
              
        await clientWithAAD.upsertEntity(logEntity,"Merge");


    } catch (exceptionDecrypt) {

        pContext.log("blobTrigger-decrypted \n Error:", pContext.triggerMetadata.name, "\n exception:", exceptionDecrypt);

        logEntity.partitionKey =  "LOGS-SCHEMA-DECRYPTING"
        logEntity.rowKey = uuidv4()
        logEntity.blob = pContext.triggerMetadata.name
        logEntity.registry = exceptionDecrypt.message
              
        await clientWithAAD.upsertEntity(logEntity,"Merge");
       
    }

};

app.storageBlob('blob-decrypted', {
    path: '%blobContainerDecrypt%/{name}.txt.{pgpextension}',
    connection: 'trastfiles',
    handler: functionDecryptedBlob,
});

