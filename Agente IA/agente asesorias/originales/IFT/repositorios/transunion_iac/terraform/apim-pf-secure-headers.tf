/*---------------------------------------------------------------
APIM Fragment Policy - secure_headers validation
---------------------------------------------------------------*/
resource "azapi_resource" "apim_policy_fragment_secure_headers" {
  provider  = azapi.sc-shaser-prod
  type      = "Microsoft.ApiManagement/service/policyFragments@2022-08-01"
  name      = "apim-pf-secure-headers-${var.tags.environment}"
  parent_id = data.azurerm_api_management.apim.id
  body = jsonencode({
    properties = {
      description = "policy fragment para cabeceras de seguridad http"
      format      = "rawxml"
      value = templatefile("${path.module}/policies/apim-pf-secure-headers.xml", {
	  }
      )
    }
  })
}