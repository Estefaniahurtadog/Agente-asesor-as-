data "azurerm_client_config" "current" {
}
#-------------------------------
# Resource Group Creation
#-------------------------------
resource "azurerm_resource_group" "rg" {
  name     = "${var.tags.name_app}-rg-${var.tags.environment}"
  location = var.resource_group_location
  tags     = var.tags
}
#-------------------------------
# API Management Relation
#-------------------------------
data "azurerm_api_management" "api_management" {
  provider            = "azurerm.sc-shaser-prod"
  name                = "${var.api_management_named_value_obj.api_management_name}-${var.tags.environment}"
  resource_group_name = "${var.api_management_named_value_obj.resource_group_name}-${var.tags.environment}"
}
#-------------------------------
# Key Vault Creation
#-------------------------------
module "key_vault" {
  source                      = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Security.git//key_vault?ref=v1.1.1"
  name                        = "${var.tags.name_app}-keyvault-${var.tags.environment}"
  resource_group_name         = azurerm_resource_group.rg.name
  resource_group_location     = azurerm_resource_group.rg.location
  sku_name                    = var.key_vault_obj.sku_name
  tenant_id                   = data.azurerm_client_config.current.tenant_id
  enabled_for_disk_encryption = var.key_vault_obj.enabled_for_disk_encryption
  enable_rbac_authorization   = var.key_vault_obj.enable_rbac_authorization
  network_acls                = var.key_vault_obj.network_acls
  purge_protection_enabled    = var.key_vault_obj.purge_protection_enabled
  soft_delete_retention_days  = var.key_vault_obj.soft_delete_retention_days
  tags                        = var.tags

  access_policy_list = []

  key_vault_secret_list = var.key_vault_secret_list

  key_vault_certificate_list = []

  key_vault_key_list = []

  
}
