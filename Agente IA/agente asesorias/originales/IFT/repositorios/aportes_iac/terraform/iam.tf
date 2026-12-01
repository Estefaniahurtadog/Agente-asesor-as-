#------------------------------------------------
#Permissions Storage Accounts
#------------------------------------------------
/*------------------------------------------------------------
Role for Blob Storage Account 
------------------------------------------------------------*/
data "azurerm_role_definition" "role_st_blob_data" {
  name = "Storage Blob Data Contributor"
}
/*------------------------------------------------------------
Role for Table Storage Account 
------------------------------------------------------------*/
data "azurerm_role_definition" "role_st_blob_data_owner" {
  name = "Storage Blob Data Owner"
}
/*------------------------------------------------------------
Role for Table Storage Account 
------------------------------------------------------------*/
data "azurerm_role_definition" "role_st_table_data" {
  name = "Storage Table Data Contributor"
}
/*------------------------------------------------------------
Role for Queue Storage Account 
------------------------------------------------------------*/
data "azurerm_role_definition" "role_st_queue_data" {
  name = "Storage Queue Data Contributor"
}

/*-----------------------------------------------
Assign Storage Table Data Contributor - Logicapp
------------------------------------------------*/
resource "azurerm_role_assignment" "assign-table-permissions" {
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
Assigment Storage Table Data Contributor - Function process
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_table_contributor_func_process" {
  scope                = module.storage_account_tables.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_table_data.name
  principal_id         = azurerm_linux_function_app.function_processing.identity[0].principal_id
}

/*--------------
Assigment Storage Table Data Contributor - Datafactory
--------------*/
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
resource "azurerm_role_assignment" "st_queue_contributor_func_encryp" {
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


#--------------------------------------------------------------
#Permissions KeyVault IFT
#---------------------------------------------------------------

/*---------------------------------------------------
Import Role Key Vault Secrets Officer
-----------------------------------------------------*/
data "azurerm_role_definition" "role_kv_secret_officer" {
  name = "Key Vault Secrets Officer"
}

/*-----------------------------------------------------------
Assigment Storage Queue Data Contributor - Function Encrypt
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_func_encrypt" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = azurerm_linux_function_app.function_encrypting.identity[0].principal_id
}

/*-----------------------------------------------------------
Assigment Storage Queue Data Contributor - Function Datafactory
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_datafactory" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = azurerm_data_factory.data_factory_processing.identity[0].principal_id
}

/*-----------------------------------------------------------
Assigment Storage Queue Data Contributor - Function Datafactory
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_df_provider" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = azurerm_data_factory.data_factory_provider.identity[0].principal_id
}

/*-----------------------------------------------------------
Assigment Storage Queue Data Contributor - Function StFiles
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_st_files" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = "6c6be173-4f38-4350-9ee1-56d5099c4b04"
}

/*------------------------------------------------------------
Assigment Role Blob Storage Account - Function encrypt
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_blob_contributor_df-mft" {
  scope                = module.storage_account_file.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_blob_data.name
  principal_id         = var.datafactory_mft_id
}