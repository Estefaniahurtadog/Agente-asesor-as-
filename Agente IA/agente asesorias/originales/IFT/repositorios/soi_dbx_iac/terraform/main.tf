#-------------------------------
# Client Config Data
#-------------------------------
data "azurerm_client_config" "client_config" {
}
#-------------------------------
# Resource Group Data
#-------------------------------
data "azurerm_resource_group" "rg" {
  name = "${var.tags.name_app}-rg-${var.tags.environment}"
}
#---------------------------------------------------------
# Key Vault
#---------------------------------------------------------
data "azurerm_key_vault" "default" {
  name                = "${var.key_vault.name}-${var.tags.environment}"
  resource_group_name = "${var.key_vault.resource_group_name}-${var.tags.environment}"
}
#---------------------------------------------------------
# Key Vault Secret 
#---------------------------------------------------------
data "azurerm_key_vault_secret" "default" {
  for_each     = var.key_vault.secrets
  name         = "${each.value}-${var.tags.environment}"
  key_vault_id = data.azurerm_key_vault.default.id
}
#---------------------------------------------------------
# Apim Key Vault 
#---------------------------------------------------------
data "azurerm_key_vault" "apim" {
  provider            = azurerm.sc-apim
  name                = "${var.key_vault_apim.name}-${var.tags.environment}"
  resource_group_name = "${var.key_vault_apim.resource_group_name}-${var.tags.environment}"
}
#---------------------------------------------------------
# Apim Key Vault Secret 
#---------------------------------------------------------
data "azurerm_key_vault_secret" "apim" {
  provider     = azurerm.sc-apim
  for_each     = var.key_vault_apim.secrets
  name         = "${each.value}-${var.tags.environment}"
  key_vault_id = data.azurerm_key_vault.apim.id
}
#--------------------------------------
# Databricks Creation
#--------------------------------------
module "azure_databricks" {
  source = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Analytics.git//databricks?ref=v0.0.0"

  create                      = var.create
  cluster_name                = var.cluster_name
  is_pinned                   = var.is_pinned
  spark_version               = var.spark_version
  node_type_id                = var.node_type_id
  policy_name                 = var.policy_name
  apply_policy_default_values = var.apply_policy_default_values
  data_security_mode          = var.data_security_mode
  autotermination_minutes     = var.autotermination_minutes
  spark_conf                  = var.spark_conf
  custom_tags                 = var.custom_tags
  user_scope                  = var.user_scope
  notebooks                   = var.notebooks
  init_scripts                = var.init_scripts
  secrets_databricks = {
    azure_connections = {
      scope_name = "azure-connections"
      secrets = {
        beclever = {
          key          = "beclever"
          string_value = data.azurerm_key_vault_secret.apim["beclever"].value
        }
        blob-storage = {
          key          = "blob-storage"
          string_value = data.azurerm_key_vault_secret.default["blob-storage"].value
        }
        cosmosdb = {
          key          = "cosmosdb"
          string_value = data.azurerm_key_vault_secret.default["cosmosdb"].value
        }
      }
    }
  }
  spark_env_vars = merge(
    var.spark_env_vars,
    {
      API_CLIENT_ACCESS_TOKEN = "{{secrets/azure-connections/beclever}}"
      STORAGE_CLIENT          = "{{secrets/azure-connections/blob-storage}}"
      COSMOS_DB_KEY           = "{{secrets/azure-connections/cosmosdb}}"
    }
  )
}
