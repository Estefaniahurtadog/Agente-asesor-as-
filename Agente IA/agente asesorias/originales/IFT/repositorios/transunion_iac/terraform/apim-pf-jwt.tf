/*------------------------------
Import App Registration beclever
------------------------------*/
data "azuread_application" "beclever-apim-transversal" {
  display_name = "beclever-apim-transversal-${var.tags.environment}"
}

/*------------------------------
Import Backend tansversal 
------------------------------*/
data "azuread_application" "apim-transversal-backend" {
  display_name = "apim-transversal-backend-${var.tags.environment}"
}

/*---------------------------------------------------------------
APIM Fragment Policy - jwt validation
---------------------------------------------------------------*/
resource "azapi_resource" "apim_policy_fragment_jwt" {
  provider  = azapi.sc-shaser-prod
  type      = "Microsoft.ApiManagement/service/policyFragments@2022-08-01"
  name      = "${var.tags.cost}-pf-jwt-${var.tags.environment}"
  parent_id = data.azurerm_api_management.apim.id
  body = jsonencode({
    properties = {
      description = "policy fragment para autenticacion de productos en ift"
      format      = "rawxml"
      value = templatefile("${path.module}/policies/apim-pf-jwt-validate.xml", {
        backend_application_id  = data.azuread_application.apim-transversal-backend.client_id,
        tenant_id               = data.azurerm_client_config.client_config.tenant_id,
        beclever_application_id = data.azuread_application.beclever-apim-transversal.client_id
        }
      )
    }
  })
}


