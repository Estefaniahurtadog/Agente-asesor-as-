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
  name                    = "${var.tags.name_app}-intruntime-${var.tags.environment}"
  data_factory_id         = azurerm_data_factory.data_factory_processing.id
  location                = azurerm_resource_group.rg.location
  virtual_network_enabled = true
}

#------------------------------------------------
# Data Factory Back - managed private endpoint Creation 
#------------------------------------------------
resource "azurerm_data_factory_managed_private_endpoint" "df_managed_private_endpoint" {
  name               = "${var.tags.name_app}-mngd_private_endpoint-${var.tags.environment}"
  data_factory_id    = azurerm_data_factory.data_factory_processing.id
  target_resource_id = module.storage_account_file.storage_account_id
  subresource_name   = "blob"
}
#------------------------------------------------------------
# Data Factory Back - linked service azure files storage Creation 
#------------------------------------------------------------
resource "azurerm_data_factory_linked_service_azure_blob_storage" "df_link_service_azure_stfiles" {
  name                     = "${var.tags.name_app}-lnk-serv-stfiles-${var.tags.environment}"
  data_factory_id          = azurerm_data_factory.data_factory_processing.id
  service_endpoint         = "https://iftmarstfiles${var.tags.environment}.blob.core.windows.net/"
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
  name                    = "${var.tags.name_app}-intruntime-prov-${var.tags.environment}"
  data_factory_id         = azurerm_data_factory.data_factory_provider.id
  location                = azurerm_resource_group.rg.location
  virtual_network_enabled = true
}
#------------------------------------------------
# Data Factory Provider - managed endpoint Creation 
#------------------------------------------------
resource "azurerm_data_factory_managed_private_endpoint" "df_provider_managed_private_endpoint" {
  name               = "${var.tags.name_app}-mngd_private_endpoint-prov-${var.tags.environment}"
  data_factory_id    = azurerm_data_factory.data_factory_provider.id
  target_resource_id = module.storage_account_file.storage_account_id
  subresource_name   = "blob"
}
#------------------------------------------------------------
# Data Factory Provider - linked service azure files storage Creation 
#------------------------------------------------------------
resource "azurerm_data_factory_linked_service_azure_blob_storage" "df_provider_link_service_azure_stfiles" {
  name                     = "${var.tags.name_app}-lnk-serv-stfiles-prov-${var.tags.environment}"
  data_factory_id          = azurerm_data_factory.data_factory_provider.id
  service_endpoint         = "https://iftmarsstfiles${var.tags.environment}.blob.core.windows.net/"
  integration_runtime_name = azurerm_data_factory_integration_runtime_azure.df_provider_integration_runtime.name
  use_managed_identity     = true
  storage_kind             = "StorageV2"
}


#------------------------------------------------------------
# Data Factory Provider - linked service azure files storage mftfiles
#------------------------------------------------------------

resource "azurerm_data_factory_linked_service_azure_blob_storage" "df_link_service_st_ift" {
  name                     = "${var.tags.name_app}-link-service-st-mft-${var.tags.environment}"
  data_factory_id          = azurerm_data_factory.data_factory_processing.id
  service_endpoint         = "https://mftstfiles${var.tags.environment}.blob.core.windows.net/"
  integration_runtime_name = azurerm_data_factory_integration_runtime_azure.df_integration_runtime.name
  use_managed_identity     = true
  storage_kind             = "StorageV2"
  }

  resource "azurerm_data_factory_managed_private_endpoint" "df_managed_private_endpoint_ift" {
  name               = "${var.tags.name_app}-managed_priv_endpoint-mft-${var.tags.environment}"
  data_factory_id    = azurerm_data_factory.data_factory_processing.id
  target_resource_id = "/subscriptions/1206542e-b2d5-401f-b9f3-91f4707efa69/resourceGroups/mft-rg-prod/providers/Microsoft.Storage/storageAccounts/mftstfilesprod"
  subresource_name   = "blob"
}

#------------------------------------------------------------
# Data Factory - linked service azure files storage mftfiles
#------------------------------------------------------------

resource "azurerm_data_factory_linked_service_azure_blob_storage" "dfp_link_service_st_ift_mar" {
  name                     = "${var.tags.name_app}-link-service-st-mft-${var.tags.environment}"
  data_factory_id          = azurerm_data_factory.data_factory_provider.id
  service_endpoint         = "https://mftstfiles${var.tags.environment}.blob.core.windows.net/"
  integration_runtime_name = azurerm_data_factory_integration_runtime_azure.df_provider_integration_runtime.name
  use_managed_identity     = true
  storage_kind             = "StorageV2"
  }

  resource "azurerm_data_factory_managed_private_endpoint" "dfp_managed_private_endpoint_ift_mar" {
  name               = "${var.tags.name_app}-managed_priv_endpoint-mft-${var.tags.environment}"
  data_factory_id    = azurerm_data_factory.data_factory_provider.id
  target_resource_id = "/subscriptions/1206542e-b2d5-401f-b9f3-91f4707efa69/resourceGroups/mft-rg-prod/providers/Microsoft.Storage/storageAccounts/mftstfilesprod"
  subresource_name   = "blob"
}
