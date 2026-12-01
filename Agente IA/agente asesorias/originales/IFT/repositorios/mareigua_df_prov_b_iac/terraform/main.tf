#-------------------------------
# Client Config
#-------------------------------
data "azurerm_client_config" "client_config" {
}
#-------------------------------
# Resource Group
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
# Databricks Cluster 
#-------------------------------
data "databricks_cluster" "default" {
  cluster_name = "MAREIGUA_CLUSTER"
}

#--------------------------------------
# Datafactory Creation
#--------------------------------------
resource "azurerm_resource_group_template_deployment" "datafactory" {
  name                = "${var.tags.name_app}-datafact-provider-arm-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.rg.name
  deployment_mode     = "Incremental"
  parameters_content = jsonencode({
    "factoryName" = {
      value = "${var.tags.name_app}-data-factory-provider-${var.tags.environment}"
    }
    "domain" = {
      value = "https://${data.azurerm_databricks_workspace.default.workspace_url}"
    }
    "workspaceResourceId" = {
      value = data.azurerm_databricks_workspace.default.id
    }
    "databricksClusterId" = {
      value = data.databricks_cluster.default.id
    }
    "ift_mar_linked_func_process_prod_properties_typeProperties_functionAppUrl" = {
      value = "https://${data.azurerm_linux_function_app.function_app_processing.default_hostname}"
    }
    "ift_mar_linked_func_process_prod_functionKey" = {
      value = data.azurerm_function_app_host_keys.function_app_host_keys_processing.default_function_key
    }       

  })
  template_content = file("${path.module}/arm_template/ARMTemplateForFactory.json")
}
