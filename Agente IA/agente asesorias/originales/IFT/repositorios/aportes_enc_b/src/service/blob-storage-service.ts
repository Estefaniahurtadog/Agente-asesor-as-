import { DefaultAzureCredential } from "@azure/identity";
import { BlobServiceClient } from  "@azure/storage-blob";
import { environment } from '../../environments/environment';

/**
    * NameSpace Implements Service consume API Blob Storage
    * @namespace
    */
export namespace BlobStorageService {
  /**
  * delete Blob Provider Send
  * @method deleteBlobProviderSend
  * @param {string} pBlobName
  */
  export async function deleteBlobContainer(pContainerName: string, pBlobName: string): Promise<any> {

    try {
      const storageAccount =  environment.storageAccountURI;
    
      const credential = new DefaultAzureCredential();

      const blobServiceClient = new BlobServiceClient(
        `${storageAccount}`,
        credential
      );
    
      const containerClient = blobServiceClient.getContainerClient(pContainerName);
      const blobClient = containerClient.getBlobClient(pBlobName);
      await blobClient.deleteIfExists();

    } catch (err) {

      return new Promise<any>((reject) => {
        reject(err); });
    }

  }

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
        //const blobClient = containerClient.getBlobClient(pBlobName);






        const blockBlobClient = containerClient.getBlockBlobClient(pBlobName);
    
        await blockBlobClient.upload(pContent, Buffer.byteLength(pContent));


  
      } catch (err) {
  
        return new Promise<any>((reject) => {
          reject(err); });
      }
  
    }
  

}

