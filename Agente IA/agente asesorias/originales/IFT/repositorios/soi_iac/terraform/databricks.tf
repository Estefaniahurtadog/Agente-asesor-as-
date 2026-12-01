#--------------------------------------------
# Databricks Creation
#--------------------------------------------
module "azure_databricks_soi" {
  source = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Analytics.git//databricks/modules/azure-workspace?ref=v0.0.0"

  create                      = var.databricks_create
  name                        = "${var.tags.name_app}-dbw-${var.tags.environment}"
  rg_name                     = azurerm_resource_group.rg.name
  location                    = azurerm_resource_group.rg.location
  sku                         = var.databricks_sku
  managed_resource_group_name = "${var.tags.name_app}-rg-dbw-${var.tags.environment}"

  custom_parameters = merge(
    var.dbw_custom_parameters,
    { public_subnet_name                                   = data.azurerm_subnet.subnet_databricks_pub.name
      private_subnet_name                                  = data.azurerm_subnet.subnet_databricks_priv.name
      virtual_network_id                                   = data.azurerm_virtual_network.vnet_databricks.id
      public_subnet_network_security_group_association_id  = data.azurerm_subnet.subnet_databricks_pub.id
      private_subnet_network_security_group_association_id = data.azurerm_subnet.subnet_databricks_priv.id
    }
  )

  role_assignmens = {
    datafactory_processing = {
      principal_id                     = azurerm_data_factory.data_factory_processing.identity[0].principal_id
      role_definition_name             = "Contributor"
      skip_service_principal_aad_check = true
    }
    datafactory_provider = {
      principal_id                     = azurerm_data_factory.data_factory_provider.identity[0].principal_id
      role_definition_name             = "Contributor"
      skip_service_principal_aad_check = true
    }
  }

  tags = merge(
    var.tags,
    { name_service = "databricks"
    bdo-attached-service = "function" }
  )
}

