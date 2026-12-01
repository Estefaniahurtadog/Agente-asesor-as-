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
#----------------------------------
# App Function Processing Inquieres
#----------------------------------
data "azurerm_linux_function_app" "function_app_processing" {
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
#-------------------------------
# Resource Group Creation
#-------------------------------
data "azurerm_storage_account" "storage_account_tables" {
  name                = replace("${var.tags.name_app}-st-tables-${var.tags.environment}", "-", "")
  resource_group_name = data.azurerm_resource_group.rg.name
}
#--------------------------------------
# Datafactory Creation
#--------------------------------------
resource "azurerm_resource_group_template_deployment" "datafactory" {
  name                = "${var.tags.name_app}-datafact-arm-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.rg.name
  deployment_mode     = "Incremental"
  parameters_content = jsonencode({
    "factoryName" = {
      value = "${var.tags.name_app}-data-factory-${var.tags.environment}"
    }
    "ift_soi_linked_cosmosdb_prod_connectionString" = {
      value = "AccountEndpoint=${data.azurerm_cosmosdb_account.cosmosdb_account.endpoint};AccountKey=${data.azurerm_cosmosdb_account.cosmosdb_account.primary_key};Database=${var.tags.name_app}-database-${var.tags.environment};"
    }     
    "ift_soi_linked_func_process_prod_properties_typeProperties_functionAppUrl" = {
      value = "https://${data.azurerm_linux_function_app.function_app_processing.default_hostname}"
    }
    "ift_soi_linked_func_process_prod_functionKey" = {
      value = data.azurerm_function_app_host_keys.function_app_host_keys_processing.default_function_key
    } 
    "ift-soi-linked-sttables-prod_connectionString" = {
      value = "DefaultEndpointsProtocol=https;AccountName=${data.azurerm_storage_account.storage_account_tables.name};AccountKey=${data.azurerm_storage_account.storage_account_tables.primary_access_key};EndpointSuffix=core.windows.net"
    }
  })
  template_content = file("${path.module}/arm-template/arm_template.json")
}