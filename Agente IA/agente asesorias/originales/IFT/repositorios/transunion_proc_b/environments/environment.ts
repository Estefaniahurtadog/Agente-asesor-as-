// The file contents for the current environment will overwrite these during build.
// The build system defaults to the dev environment which uses `environment.ts`, but if you do
// `ng build --env=prod` then `environment.prod.ts` will be used instead.
// The list of which env maps to which file can be found in `.angular-cli.json`.

export const environment = {
  storageAccountTableConnectionString: process.env["storageAccountTableConnectionString"],
  tableStorageProcessTable: process.env["tableStorageProcessTable"],
  tableStorageProcessBlobPartitionKey: process.env["tableStorageProcessBlobPartitionKey"],
  storageAccountQueueConnectionString: process.env["storageAccountQueueConnectionString"],
  queueStorageValidatingQueue: process.env["queueStorageValidatingQueue"],
  storageAccountConnectionString: process.env["storageAccountConnectionString"],
  blobContainerEncrypt: process.env["blobContainerEncrypt"],
  blobContainerBeclever: process.env["blobContainerBeclever"],
  blobContainerProvider: process.env["blobContainerProviderSend"],
  cosmosdbEndpoint: process.env["cosmosDBEndpoint"],
  cosmosdbPrimaryKey: process.env["cosmosDBPrimaryKey"],
  databaseCosmosdb: process.env["cosmosDBDatabaseName"],
  containerScoreCosmosdb: process.env["cosmosDBScoreContainerName"],
  containerCreditCosmosdb: process.env["cosmosDBCreditContainerName"],
  itemQueryFindAllByRowKey: "SELECT c.expDt, c.person FROM c WHERE c.person.numberDocument IN(@pIdentSerialNumList)",
  itemQueryFindDateByRowKey: "SELECT c.expDt FROM c WHERE c.person.numberDocument IN(@pIdentSerialNumList)",
  query: [{ "suffix": "INT", "name": "Interna", "method": "Vigente" }, { "suffix": "EXT", "name": "Externa", "method": "General" }],
  provider: "Transunion",
  bindingDataScoreBasePerson: "scorePersonEntity",
  bindingDataCreditBasePerson: "creditPersonEntity",
  bindingDataStatisticBasePerson: "statisticPersonEntity",
  blobFormatReceive: "RE_",
  blobTransunionReceive: "sal_resultados.txt",
  blobFormatError: "ER",
  isCorrect: "Correcto",
  isNotCorrect: "No Correcto",
  isNotExists: "No Existe",
  failureStatus: "Fallido",
  blobContainerValidating: process.env["blobContainerValidating"],
  blobContainerDecrypt: process.env["blobContainerDecrypt"],
  blobContainerProviderSend: process.env["blobContainerProviderSend"],
  blobContainerProviderReceive: process.env["blobContainerProviderReceive"],
  blobFormatReceivePgp: ".pgp",
  blobContainerCleanProcess: process.env["blobContainerCleanProcess"],
  tableStorageAccountURI: process.env["trasttables__tableServiceUri"]
};