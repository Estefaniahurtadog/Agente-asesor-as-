#------------------------------------------------
#Permissions Storage Accounts
#------------------------------------------------
/*------------------------------------------------------------
Role for Blob Storage Account 
------------------------------------------------------------*/
data "azurerm_role_definition" "role_st_blob_data" {
  name = var.role_definition.storage_blob_data_contributor
}
/*------------------------------------------------------------
Role for Table Storage Account 
------------------------------------------------------------*/
data "azurerm_role_definition" "role_st_table_data" {
  name = var.role_definition.storage_table_data_contributor
}
/*------------------------------------------------------------
Role for Queue Storage Account 
------------------------------------------------------------*/
data "azurerm_role_definition" "role_st_queue_data" {
  name = var.role_definition.storage_queue_data_contributor
}

/*-----------------------------------------------
Assign Storage Table Data Contributor - Logicapp
------------------------------------------------*/
resource "azurerm_role_assignment" "role_st_table_contributor-logiccap" {
  scope                = module.storage_account_tables.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_table_data.name
  principal_id         = azurerm_logic_app_workflow.logic_app_workflow.identity[0].principal_id
}
/*------------------------------------------------------------
Assigment Storage Table Data Contributor - Function encrypt
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_table_contributor_func_encryp" {
  scope                = module.storage_account_tables.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_table_data.name
  principal_id         = azurerm_linux_function_app.function_encrypting.identity[0].principal_id
}

/*------------------------------------------------------------
Assigment Storage Table Data Contributor - Function proces
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_table_contributor_func_process" {
  scope                = module.storage_account_tables.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_table_data.name
  principal_id         = azurerm_linux_function_app.function_processing.identity[0].principal_id
}
/*-----------------------------------------------------
Assigment Storage Table Data Contributor - Datafactory
-----------------------------------------------------*/
resource "azurerm_role_assignment" "df-stfiles-permissions" {
  scope                = module.storage_account_file.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_table_data.name
  principal_id         = azurerm_data_factory.data_factory_processing.identity[0].principal_id
}

/*------------------------------------------------------------
Assigment Role Blob Storage Account - Datafactory
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_blob_contributor_datafactory" {
  scope                = module.storage_account_file.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_blob_data.name
  principal_id         = azurerm_data_factory.data_factory_processing.identity[0].principal_id
}
/*------------------------------------------------------------
Assigment Role Blob Storage Account - Datafactory Provider
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_blob_contributor_dfprovider" {
  scope                = module.storage_account_file.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_blob_data.name
  principal_id         = azurerm_data_factory.data_factory_provider.identity[0].principal_id
}
/*------------------------------------------------------------
Assigment Role Blob Storage Account - Function encrypt
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_blob_contributor_func_encryp" {
  scope                = module.storage_account_file.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_blob_data.name
  principal_id         = azurerm_linux_function_app.function_encrypting.identity[0].principal_id
}
/*------------------------------------------------------------
Assigment Role Blob Storage Account - Function process
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_blob_contributor_func_process" {
  scope                = module.storage_account_file.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_blob_data.name
  principal_id         = azurerm_linux_function_app.function_processing.identity[0].principal_id
}

/*------------------------------------------------------------
Assigment Storage Queue Data Contributor - Function encrypt
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_file_queue_contributor_func_encryp" {
  scope                = module.storage_account_file.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_queue_data.name
  principal_id         = azurerm_linux_function_app.function_encrypting.identity[0].principal_id
}

/*------------------------------------------------------------
Assigment Storage Queue Data Contributor - Function process
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_queue_contributor_func_process" {
  scope                = module.storage_account_file.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_queue_data.name
  principal_id         = azurerm_linux_function_app.function_processing.identity[0].principal_id
}
/*------------------------------------------------------------
Assigment Storage Queue Data Contributor - Function encrypt
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_encrypt_queue_contributor_func_encryp" {
  scope                = module.storage_account_function_encrypting.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_queue_data.name
  principal_id         = azurerm_linux_function_app.function_encrypting.identity[0].principal_id
}

/*------------------------------------------------------------
Assigment Storage Blob Data Contributor - Function encrypt
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_encrypt_blob_contributor_func_encryp" {
  scope                = module.storage_account_function_encrypting.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_blob_data.name
  principal_id         = azurerm_linux_function_app.function_encrypting.identity[0].principal_id
}

/*------------------------------------------------------------
Assigment Storage Queue Data Contributor - Function persisting
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_persist_queue_contributor_func_persist" {
  scope                = module.storage_account_function_persisting.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_queue_data.name
  principal_id         = azurerm_linux_function_app.function_persisting_app.identity[0].principal_id
}

/*------------------------------------------------------------
Assigment Storage Blob Data Contributor - Function persisting
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_persist_blob_contributor_func_persist" {
  scope                = module.storage_account_function_persisting.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_blob_data.name
  principal_id         = azurerm_linux_function_app.function_persisting_app.identity[0].principal_id
}

#--------------------------------------------------------------
#Permissions KeyVault IFT
#---------------------------------------------------------------

/*---------------------------------------------------
Import Role Key Vault Secrets Officer
-----------------------------------------------------*/
data "azurerm_role_definition" "role_kv_secret_officer" {
  name = var.role_definition.role_kv_secret_officer
}
/*----------------------------------------------------
Assignment Role Key Vault Secrets Officer - Logicapp
----------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_logicapp" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = azurerm_logic_app_workflow.logic_app_workflow.identity[0].principal_id
}
/*--------------------------------------------------------------
Assigment Role Key Vault Secrets Officer - Function Datafactory
--------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_datafactory" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = azurerm_data_factory.data_factory_processing.identity[0].principal_id
}

/*--------------------------------------------------------------
Assigment Role Key Vault Secrets Officer - Function Datafactory
---------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_df_provider" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = azurerm_data_factory.data_factory_provider.identity[0].principal_id
}
/*-----------------------------------------------------------
Assigment Role Key Vault Secrets Officer - Function Encrypt
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_func_encrypt" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = azurerm_linux_function_app.function_encrypting.identity[0].principal_id
}
/*-----------------------------------------------------------
Assigment Role Key Vault Secrets Officer - Function Encrypt
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_func_process" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = azurerm_linux_function_app.function_processing.identity[0].principal_id
}

