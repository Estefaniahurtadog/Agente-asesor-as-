#-------------------------------
# Client Config Creation
#-------------------------------
data "azurerm_client_config" "client_config" {
}
#-------------------------------
# azurerm_resource_group Inquieres
#-------------------------------
data "azurerm_resource_group" "rg" {
  name = "${var.tags.name_app}-rg-${var.tags.environment}"
}
#-------------------------------
# azurerm_storage_account Inquieres
#-------------------------------
data "azurerm_storage_account" "account_tables" {
  name                = replace("${var.tags.name_app}-st-tables-${var.tags.environment}", "-", "")
  resource_group_name = data.azurerm_resource_group.rg.name
}

data "azurerm_managed_api" "azuretables" {
    name     = "azuretables"
    location = data.azurerm_resource_group.rg.location
}

resource "azapi_resource" "iftapotableconnection" {
    schema_validation_enabled = false
    type = "Microsoft.Web/connections@2018-07-01-preview"
    name = "${var.tags.name_app}-st-connection-${var.tags.environment}"
    location = data.azurerm_resource_group.rg.location
    parent_id = data.azurerm_resource_group.rg.id
    tags = var.tags
    body = jsonencode({
    properties = {
        api = {        
            id = data.azurerm_managed_api.azuretables.id
            name = data.azurerm_managed_api.azuretables.name
        }      
        parameterValueSet = {
            name: "managedIdentityAuth",
            values: {
                token: {}
            }            
        }
        displayName = "${var.tags.name_app}-st-connection-${var.tags.environment}"
    }
    })
}



#--------------------------------------
# Cosmos DB Account Data Source
#--------------------------------------
data "azurerm_cosmosdb_account" "cosmosdb_account" {
  name                = "${var.tags.name_app}-cosmosdb-operator-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.rg.name
}

#--------------------------------------
# Connection API Cosmos Creation
#--------------------------------------
data "azurerm_managed_api" "cosmosdb" {
    name     = "documentdb"
    location = data.azurerm_resource_group.rg.location
}

resource "azapi_resource" "cosmosdb_connection" {
    schema_validation_enabled = false
    type = "Microsoft.Web/connections@2018-07-01-preview"
    name = "${var.tags.name_app}-cosmos-connection-${var.tags.environment}"
    location = data.azurerm_resource_group.rg.location
    parent_id = data.azurerm_resource_group.rg.id
    tags = var.tags
    body = jsonencode({
    properties = {
        api = {        
            id = data.azurerm_managed_api.cosmosdb.id
            name = data.azurerm_managed_api.cosmosdb.name
        }      
        parameterValueSet = {
            name: "managedIdentityAuth",
            values: {
                token: {}
            }
        }            
        displayName = "${var.tags.name_app}-cosmos-connection-${var.tags.environment}"
    }
    })
}

#--------------------------------------
# Logic App Template Creation
#--------------------------------------
resource "azurerm_template_deployment" "logic_app_deployment" {
  name                = "${var.tags.name_app}-logic-app-arm-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.rg.name
  deployment_mode     = "Incremental"
  template_body       = file("${path.module}/arm-templates/ift-apo-logic-template.json")

  parameters = {
    "connections_azuretables_name"          = azapi_resource.iftapotableconnection.name
    "workflows_ift_apo_logic_app_prod_name"  = "${var.tags.name_app}-logic-app-${var.tags.environment}"
    "issuer"                                = "https://sts.windows.net/${data.azurerm_client_config.client_config.tenant_id}/"
    "audience"                              = var.application_id
    "audience_provider"                     = var.provider_application_id
    "environment"                           = var.tags.environment
    "name_app"                              = var.tags.name_app
    "business_domain"                       = var.tags.business_domain
    "service_domain"                        = var.tags.service_domain
    "business_area"                         = var.tags.business_area
    "organizational_units"                  = var.tags.organizational_units
    "name_service"                          = "logic_app"
    "cost"                                  = var.tags.cost
    "ift-table-storage-accounts"            = data.azurerm_storage_account.account_tables.name
    "ift-db-cosmosdb-accounts"              = data.azurerm_cosmosdb_account.cosmosdb_account.name
    "connections_documentdb_name"           = azapi_resource.cosmosdb_connection.name
  }
  

  depends_on = [azapi_resource.iftapotableconnection
  ]
}