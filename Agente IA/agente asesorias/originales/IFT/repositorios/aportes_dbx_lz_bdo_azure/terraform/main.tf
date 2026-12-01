#-------------------------------
# Client Config Data
#-------------------------------
data "azurerm_client_config" "client_config" {
}
#-------------------------------
# Resource Group Data
#-------------------------------
data "azurerm_resource_group" "rg" {
  name = "${var.tags.bdo_name_app}-rg-${var.tags.bdo_environment}"
}
#---------------------------------------------------------
# Key Vault
#---------------------------------------------------------
data "azurerm_key_vault" "default" {
  name                = "${var.key_vault.name}-${var.tags.bdo_environment}"
  resource_group_name = "${var.key_vault.resource_group_name}-${var.tags.bdo_environment}"
}
#---------------------------------------------------------
# Key Vault Secret 
#---------------------------------------------------------
data "azurerm_key_vault_secret" "default" {
  for_each     = var.key_vault.secrets
  name         = "${each.value}-${var.tags.bdo_environment}"
  key_vault_id = data.azurerm_key_vault.default.id
}
#--------------------------------------
# Databricks Creation
#--------------------------------------
module "azure_databricks" {
  source = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Analytics.git//databricks?ref=v0.0.0"
  providers = {    databricks=databricks.providerdbw }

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
        storage = {
          key          = "storage"
          string_value = data.azurerm_key_vault_secret.default["storage"].value
        }
      }
    }
  }
}
  

#   spark_env_vars = merge(
#     var.spark_env_vars,
#     {
#       PUBLIC_KEY      = "{{secrets/azure-connections/publickey}}"
#       STORAGE_CLIENT  = "{{secrets/azure-connections/storage}}"
#     }
#   )
# }

resource "databricks_secret_scope" "azure_keyvault" {
  provider =  databricks.providerdbw
  name                     = "key-vault-secret"
  initial_manage_principal = "users"
  keyvault_metadata {
      resource_id =  data.azurerm_key_vault.default.id
      dns_name    = data.azurerm_key_vault.default.vault_uri
  }
}