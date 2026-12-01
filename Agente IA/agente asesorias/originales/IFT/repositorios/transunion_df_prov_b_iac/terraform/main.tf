#-------------------------------
# Client Config Creation
#-------------------------------
data "azurerm_client_config" "client_config" {
}
#-------------------------------
# Resource Group Creation
#-------------------------------
data "azurerm_resource_group" "rg" {
  name = "${var.tags.name_app}-rg-${var.tags.environment}"
}
#-------------------------------
# Resource Group Creation
#-------------------------------
data "azurerm_storage_account" "storage_account_files" {
  name                = replace("${var.tags.name_app}-st-files-${var.tags.environment}", "-", "")
  resource_group_name = data.azurerm_resource_group.rg.name
}
#-------------------------------
# Resource Group Creation
#-------------------------------
data "azurerm_cosmosdb_account" "cosmosdb_account" {
  name                = "${var.tags.name_app}-cosmosdb-operator-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.rg.name
}
#---------------------------------------------------------
# Key Vault Secret Creation
#---------------------------------------------------------
data "azurerm_key_vault" "key_vault" {
  name                = "${var.key_vault_obj.name}-${var.tags.environment}"
  resource_group_name = "${var.key_vault_obj.resource_group_name}-${var.tags.environment}"
}
#----------------------------------
# App Function Processing Inquieres
#----------------------------------
data "azurerm_function_app" "function_app_processing" {
  name                = "${var.tags.name_app}-func-process-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.rg.name
}
#------------------------------------------------------
# Datasource Function Service Keys Creation Resource
#------------------------------------------------------
data "azurerm_function_app_host_keys" "function_app_host_keys_processing" {
  name                = "${var.tags.name_app}-func-process-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.rg.name
}
#--------------------------------------
# Logic App Template Creation
#--------------------------------------
resource "azurerm_template_deployment" "template_deployment_datafactory" {
  name                = "${var.tags.name_app}-datafact-provider-arm-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.rg.name
  deployment_mode     = "Incremental"
  template_body       = file("${path.module}/arm-template/arm_template.json")

  parameters = {
    "factoryName"                                                              = "${var.tags.name_app}-data-factory-provider-${var.tags.environment}"
   # "ift_tra_linked_storage_prod_connectionString"                              = data.azurerm_storage_account.storage_account_files.primary_connection_string
    "ift_tra_linked_cosmosdb_prod_connectionString"                             = "AccountEndpoint=${data.azurerm_cosmosdb_account.cosmosdb_account.endpoint};AccountKey=${data.azurerm_cosmosdb_account.cosmosdb_account.primary_key};Database=${var.tags.name_app}-database-${var.tags.environment};"
    "ift_tra_linked_key_vault_prod_properties_typeProperties_baseUrl"           = data.azurerm_key_vault.key_vault.vault_uri
    "ift_tra_linked_func_process_prod_properties_typeProperties_functionAppUrl" = "https://${data.azurerm_function_app.function_app_processing.default_hostname}"
    "ift_tra_linked_func_process_prod_functionKey"                              = data.azurerm_function_app_host_keys.function_app_host_keys_processing.default_function_key
  }
}
