#--------------------------------------------
# Data Factory Creation - back
#--------------------------------------------
resource "azurerm_data_factory" "data_factory_processing" {
	name                = "${var.tags.name_app}-data-factory-${var.tags.environment}"
	location            = azurerm_resource_group.rg.location
	resource_group_name = azurerm_resource_group.rg.name
	managed_virtual_network_enabled = true
	tags                = var.tags

	identity {
		type = "SystemAssigned"
	}

	lifecycle {
    ignore_changes = [
      github_configuration,
      global_parameter
    ]
  }
}
#--------------------------------------------
# Data Factory Back - Integration Runtime Creation 
#--------------------------------------------
resource "azurerm_data_factory_integration_runtime_azure" "df_integration_runtime" {
  name                    = "${var.tags.name_app}-integrationruntime-${var.tags.environment}"
  data_factory_id         = azurerm_data_factory.data_factory_processing.id
  location                = azurerm_resource_group.rg.location
  virtual_network_enabled = true
}
#------------------------------------------------
# Data Factory Back - managed private endpoint Creation 
#------------------------------------------------
resource "azurerm_data_factory_managed_private_endpoint" "df_managed_private_endpoint" {
  name               = "${var.tags.name_app}-managed_private_endpoint-${var.tags.environment}"
  data_factory_id    = azurerm_data_factory.data_factory_processing.id
  target_resource_id = module.storage_account_file.storage_account_id
  subresource_name   = "blob"
}
#------------------------------------------------------------
# Data Factory Back - linked service azure files storage Creation 
#------------------------------------------------------------
resource "azurerm_data_factory_linked_service_azure_blob_storage" "df_link_service_azure_stfiles" {
  name                     = "${var.tags.name_app}-link-service-stfiles-${var.tags.environment}"
  data_factory_id          = azurerm_data_factory.data_factory_processing.id
  service_endpoint         = "https://iftsoistfiles${var.tags.environment}.blob.core.windows.net/"
  integration_runtime_name = azurerm_data_factory_integration_runtime_azure.df_integration_runtime.name
  use_managed_identity     = true
  storage_kind             = "StorageV2"
}

#--------------------------------------------
# Data Factory Creation - provider
#--------------------------------------------
resource "azurerm_data_factory" "data_factory_provider" {
	name                = "${var.tags.name_app}-data-factory-provider-${var.tags.environment}"
	location            = azurerm_resource_group.rg.location
	resource_group_name = azurerm_resource_group.rg.name
	managed_virtual_network_enabled = true
	tags                = var.tags

	identity {
		type = "SystemAssigned"
	}

	lifecycle {
    ignore_changes = [
      github_configuration,
      global_parameter
    ]
  }
}
#--------------------------------------------
# Data Factory Provider - Integration Runtime Creation 
#--------------------------------------------
resource "azurerm_data_factory_integration_runtime_azure" "df_provider_integration_runtime" {
  name                    = "${var.tags.name_app}-integrationruntime-prov-${var.tags.environment}"
  data_factory_id         = azurerm_data_factory.data_factory_provider.id
  location                = azurerm_resource_group.rg.location
  virtual_network_enabled = true
}
#------------------------------------------------
# Data Factory Provider - managed endpoint Creation 
#------------------------------------------------
resource "azurerm_data_factory_managed_private_endpoint" "df_provider_managed_private_endpoint" {
  name               = "${var.tags.name_app}-managed_private_endpoint-prov-${var.tags.environment}"
  data_factory_id    = azurerm_data_factory.data_factory_provider.id
  target_resource_id = module.storage_account_file.storage_account_id
  subresource_name   = "blob"
}
#------------------------------------------------------------
# Data Factory Provider - linked service azure files storage Creation 
#------------------------------------------------------------
resource "azurerm_data_factory_linked_service_azure_blob_storage" "df_provider_link_service_azure_stfiles" {
  name                     = "${var.tags.name_app}-linked-stfiles-prov-${var.tags.environment}"
  data_factory_id          = azurerm_data_factory.data_factory_provider.id
  service_endpoint         = "https://iftsoistfiles${var.tags.environment}.blob.core.windows.net/"
  integration_runtime_name = azurerm_data_factory_integration_runtime_azure.df_provider_integration_runtime.name
  use_managed_identity     = true
  storage_kind             = "StorageV2"
}
#------------------------------------------------
# Data Factory Provider - managed endpoint Creation table storage
#------------------------------------------------
resource "azurerm_data_factory_managed_private_endpoint" "df_provider_managed_private_endpoint_table" {
  name               = "${var.tags.name_app}-managed_private_endpoint-prov-table-${var.tags.environment}"
  data_factory_id    = azurerm_data_factory.data_factory_provider.id
  target_resource_id = module.storage_account_tables.storage_account_id
  subresource_name   = "table"
}
#------------------------------------------------------------
# Data Factory Provider - linked service azure table storage Creation 
#------------------------------------------------------------
resource "azurerm_data_factory_linked_service_azure_table_storage" "df_provider_link_service_azure_table" {
  name                     = "${var.tags.name_app}-linked-sttables-prov-${var.tags.environment}"
  data_factory_id          = azurerm_data_factory.data_factory_provider.id
  connection_string        = "DefaultEndpointsProtocol=https;AccountName=iftsoisttables${var.tags.environment};AccountKey=${module.storage_account_tables.storage_primary_access_key};EndpointSuffix=core.windows.net"
  integration_runtime_name = azurerm_data_factory_integration_runtime_azure.df_provider_integration_runtime.name
}

#------------------------------------------------
# Data Factory - managed endpoint Creation table storage
#------------------------------------------------
resource "azurerm_data_factory_managed_private_endpoint" "df_managed_private_endpoint_table" {
  name               = "${var.tags.name_app}-managed_private_endpoint-table-${var.tags.environment}"
  data_factory_id    = azurerm_data_factory.data_factory_processing.id
  target_resource_id = module.storage_account_tables.storage_account_id
  subresource_name   = "table"
}
#------------------------------------------------------------
# Data Factory - linked service azure table storage Creation 
#------------------------------------------------------------
resource "azurerm_data_factory_linked_service_azure_table_storage" "df_link_service_azure_table" {
  name                     = "${var.tags.name_app}-linked-sttables-${var.tags.environment}"
  data_factory_id          = azurerm_data_factory.data_factory_processing.id
  connection_string        = "DefaultEndpointsProtocol=https;AccountName=iftsoisttables${var.tags.environment};AccountKey=${module.storage_account_tables.storage_primary_access_key};EndpointSuffix=core.windows.net"
  integration_runtime_name = azurerm_data_factory_integration_runtime_azure.df_integration_runtime.name
}