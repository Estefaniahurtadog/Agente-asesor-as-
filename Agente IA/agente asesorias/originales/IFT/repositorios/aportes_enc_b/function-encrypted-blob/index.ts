import { app, InvocationContext, output } from '@azure/functions';
import { DefaultAzureCredential, ManagedIdentityCredential } from "@azure/identity";
import * as openpgp from 'openpgp';
import { SecretClient } from "@azure/keyvault-secrets";
import { environment } from "../environments/environment";
import { v4 as uuidv4 } from 'uuid';
import { BlobStorageService } from "../src/service/blob-storage-service";
import { TableClient } from "@azure/data-tables";

const blobOutput = output.storageBlob({
    path: '%blobContainerBeclever%/{name}.txt.pgp',
    connection: 'apostfiles',
});

export async function functionEncryptedBlob  (myBlob: Buffer, pContext: InvocationContext): Promise<unknown> {

    pContext.log("blobTrigger-encrypted \n Name:", pContext.triggerMetadata.name);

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

        const keyVaultSecretPgpPublicKey = await secretClient.getSecret(environment.keyVaultSecretPgpBecleverPublicKey);

        const publicKeyArmored = keyVaultSecretPgpPublicKey.value;

        const publicKey = await openpgp.readKey({ armoredKey: publicKeyArmored });

        const encrypted = await openpgp.encrypt({
            message: await openpgp.createMessage({ text: myBlob.toString() }),
            encryptionKeys: publicKey,
        });

        //Borrado archivo en claro
        let processBlobContainerEncrypt = await BlobStorageService.deleteBlobContainer(environment.blobContainerEncrypt, pContext.triggerMetadata.name.toString()+".txt");
        pContext.log('blobTrigger-encrypted-clean \n processBlobContainerEncrypt', processBlobContainerEncrypt, ' blobname:', pContext.triggerMetadata.name);

        return encrypted

    } catch (exceptionEncrypt) {

        pContext.log("blobTrigger-encrypted \n Error:", pContext.triggerMetadata.name, "\n exceptionEncrypt:", exceptionEncrypt);

        logEntity.partitionKey =  "LOGS-SCHEMA-ENCRYPTING"
        logEntity.rowKey = uuidv4()
        logEntity.blob = pContext.triggerMetadata.name
        logEntity.registry = exceptionEncrypt.message

        await clientWithAAD.upsertEntity(logEntity,"Merge");

    }

};

app.storageBlob('function-encrypted-blob', {
    path: '%blobContainerEncrypt%/{name}.txt',
    connection: 'apostfiles',
    return: blobOutput,
    handler: functionEncryptedBlob,
});
