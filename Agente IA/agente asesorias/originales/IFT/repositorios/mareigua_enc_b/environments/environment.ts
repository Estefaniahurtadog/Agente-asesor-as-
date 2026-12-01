// The file contents for the current environment will overwrite these during build.
// The build system defaults to the dev environment which uses `environment.ts`, but if you do
// `ng build --env=prod` then `environment.prod.ts` will be used instead.
// The list of which env maps to which file can be found in `.angular-cli.json`.

export const environment = {
  keyVaultUri: process.env["keyVaultUri"],
  keyVaultKeyName: process.env["keyVaultKeyName"],
  keyVaultSecretPgpPrivateKey: process.env["keyVaultSecretPgpPrivateKey"],
  keyVaultSecretPgpPublicKey: process.env["keyVaultSecretPgpPublicKey"],
  keyVaultSecretPgpPass: process.env["keyVaultSecretPgpPass"],
  keyVaultSecretPgpBecleverPublicKey: process.env["keyVaultSecretPgpBecleverPublicKey"],
  storageAccountConnectionString: process.env["storageAccountConnectionString"],
  blobContainerBeclever: process.env["blobContainerBeclever"],
  blobContainerEncrypt: process.env["blobContainerEncrypt"],
  blobContainerDecrypt: process.env["blobContainerDecrypt"],
  blobContainerValidating: process.env["blobContainerValidating"],
  blobContainerProviderReceive: process.env["blobContainerProviderReceive"],
  messageReceive: "Archivo Recibido ",
  isReceive: "Recibido",
  blobFormatReceive: "RES-",
  blobFormatReceivePgp: ".pgp",
  tableStorageAccountURI: process.env["marsttables__tableServiceUri"],
  storageAccountURI: process.env["marstfiles__ServiceUri"]
};