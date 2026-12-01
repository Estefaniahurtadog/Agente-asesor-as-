/*---------------------------------------------------
Import Role Key Vault Secrets Officer
-----------------------------------------------------*/
data "azurerm_role_definition" "role_kv_secret_officer" {
  name = "Key Vault Secrets Officer"
}

/*-----------------------------------------------------------
Assigment Key Vault Secrets Officer Role - Apim apimg 
------------------------------------------------------------*/
resource "azurerm_role_assignment" "kv_secrets_officer_apim_apimg" {
  scope                = module.key_vault.key_vault_id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = data.azurerm_api_management.api_management.identity[0].principal_id
}

resource "azurerm_role_assignment" "kv_secret_officer_jenkins" {
  scope                = module.key_vault.key_vault_id
  role_definition_name = data.azurerm_role_definition.role_kv_secret_officer.name
  principal_id         = data.azurerm_client_config.current.object_id
}
