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
/*-----------------------------------------------------
Assigment Storage Table Data Contributor - Datafactory
------------------------------------------------------*/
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
  name = var.role_definition.role_kv_secret_officer
}

/*-----------------------------------------------------------
Assigment Secrets Officer - Function Encrypt
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_func_encrypt" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = azurerm_linux_function_app.function_encrypting.identity[0].principal_id
}
/*-----------------------------------------------------------
Assigment Secrets Officer - Function Process
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_func_process" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = azurerm_linux_function_app.function_processing.identity[0].principal_id
}

/*-----------------------------------------------------------
Assigment Secrets Officer - Function Datafactory
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_datafactory" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = azurerm_data_factory.data_factory_processing.identity[0].principal_id
}

/*-----------------------------------------------------------
Assigment Secrets Officer - Function Datafactory
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_df_provider" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = azurerm_data_factory.data_factory_provider.identity[0].principal_id
}


#--------------------------------------------------------------
#Permissions CIFIN
#---------------------------------------------------------------

/*------------------------------------------------------------
Assigment Role Blob Storage Account - Function encrypt
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_blob_contributor_func_cifin" {
  scope                = module.storage_account_snpw_rcr.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_blob_data.name
  principal_id         = azurerm_linux_function_app.function_cifin.identity[0].principal_id
}

/*------------------------------------------------------------
Assigment Role Blob Storage Account - Synapse
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_blob_contributor_synapse" {
  scope                = module.storage_account_snpw_rcr.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_blob_data.name
  principal_id         = module.synapse_rcr.synapse_identity
}

/*-----------------------------------------------------------
Assigment Secrets Officer - Synapse
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_synapse" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = module.synapse_rcr.synapse_identity
}

/*-----------------------------------------------------------
Assigment Secrets Officer - Logicapp financial async
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_logicapp_async" {
  scope                = data.azurerm_key_vault.key_vault.id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = module.synapse_rcr.synapse_identity 
}

#--------------------------------------------------------------
#Permissions MFT-Function
#---------------------------------------------------------------

/*------------------------------------------------------------
Assigment Role Blob Storage Account - Function encrypt
------------------------------------------------------------*/
resource "azurerm_role_assignment" "st_blob_contributor_func_trans-mft" {
  scope                = module.storage_account_snpw_rcr.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_blob_data.name
  principal_id         = var.function_mft_id
}

resource "azurerm_role_assignment" "st_table_contributor_func_trans_mft" {
  scope                = module.storage_account_snpw_rcr.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_table_data.name
  principal_id         = var.function_mft_id
}


resource "azurerm_role_assignment" "st_blob_contributor_df-mft" {
  scope                = module.storage_account_file.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_blob_data.name
  principal_id         = var.datafactory_mft_id
}

resource "azurerm_role_assignment" "st_blob_contributor_fuc-cifin" {
  scope                = module.storage_account_function_cifin.storage_account_id
  role_definition_name = data.azurerm_role_definition.role_st_blob_data.name
  principal_id         = var.function_cifin_id
}