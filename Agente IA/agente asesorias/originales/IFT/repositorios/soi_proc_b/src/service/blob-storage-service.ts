import { DefaultAzureCredential } from "@azure/identity";
import { BlobServiceClient } from  "@azure/storage-blob";
import { environment } from '../../environments/environment';

/**
    * NameSpace Implements Service consume API Blob Storage
    * @namespace
    */
export namespace BlobStorageService {

  /**
    * create Blob Provider
    * @method createBlobProvider
    * @param {string} pBlobName
    * @param {string} pContent
    */
  /*export async function createBlobProvider(pBlobName: string, pContent: string): Promise<any> {

    return new Promise<any>((resolve, reject) => {

      try {

        let blobService = createBlobService(environment.storageAccountConnectionString);

        const readable = new Readable();

        readable.push(pContent);
        readable.push(null);

        readable.pipe(process.stdout);

        blobService.createBlockBlobFromStream(environment.blobContainerProviderSend, pBlobName, readable, pContent.length, { contentSettings: { contentType: "text/plain" } }, err => {

          if (err) throw err;

          resolve("Correcto");
        });

      } catch (err) {

        reject(err);
      }
    });
  }*/

     /**
  * createBlobContainer
  * @method createBlobContainer
  * @param {string} pBlobName
  */
     export async function createBlobContainer(pContainerName: string, pBlobName: string, pContent: string): Promise<any> {

      try {
        const storageAccount =  environment.storageAccountURI;
      
        const credential = new DefaultAzureCredential();
  
        const blobServiceClient = new BlobServiceClient(
          `${storageAccount}`,
          credential
        );

        const containerClient = blobServiceClient.getContainerClient(pContainerName);
        const blockBlobClient = containerClient.getBlockBlobClient(pBlobName);
    
        await blockBlobClient.upload(pContent, Buffer.byteLength(pContent));


  
      } catch (err) {
  
        return new Promise<any>((reject) => {
          reject(err); });
      }
  
    }


}