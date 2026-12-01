#-------------------------------
# Subscription Config Data
#------------------------------
data "azurerm_subscription" "primary" {
}
#-------------------------------
# Client Config Data
#-------------------------------
data "azurerm_client_config" "client_config" {
}
#-------------------------------
# Resource Group Creation
#-------------------------------
resource "azurerm_resource_group" "rg" {
  name     = "${var.tags.name_app}-rg-${var.tags.environment}"
  location = var.resource_group_location
  tags     = var.tags
}
#---------------------------------------------------------
# Data Resource group - network-busup-ift-rg-prod
#---------------------------------------------------------
data "azurerm_resource_group" "resourceg_network_busup_ift" {
  name = "${var.resourceg_network_busup_ift}-${var.tags.environment}"
}
#---------------------------------------------------------
# Data Vnet Storage Services - vnet-busup-ift-storage-prod
#---------------------------------------------------------
data "azurerm_virtual_network" "vnet_storage_services" {
  name = "${var.vnet_storage_services_name}-${var.tags.environment}"
  resource_group_name  = data.azurerm_resource_group.resourceg_network_busup_ift.name
}
#----------------------------------------------------------------
# Data Subnet Storage Services - snet-ift-exp-prod
#----------------------------------------------------------------
data "azurerm_subnet" "subnet_storage_services" {
  name                 = "${var.subnet_storage_services_name}-${var.tags.environment}"
  virtual_network_name = "${var.vnet_storage_services_name}-${var.tags.environment}"
  resource_group_name  = data.azurerm_resource_group.resourceg_network_busup_ift.name
}

#---------------------------------------------------------
# Key Vault Secret Inquieres
#---------------------------------------------------------
data "azurerm_key_vault" "key_vault" {
  name                = "${var.key_vault_obj.name}-${var.tags.environment}"
  resource_group_name = "${var.key_vault_obj.resource_group_name}-${var.tags.environment}"
}

#------------------------------------------------
# Resource Group Inquieres - Private Link EndPoint
#------------------------------------------------
data "azurerm_resource_group" "resource_group_vnet" {
  name = "${var.subnet_vnet_ift_obj.resource_group_name}-${var.tags.environment}"
}
#--------------------------------------------------
# virtual Network Inquieres - Private Link EndPoint
#--------------------------------------------------
data "azurerm_virtual_network" "virtual_network_vnet" {
  name                = "${var.subnet_vnet_ift_obj.virtual_network_name}-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.resource_group_vnet.name
}
#--------------------------------------------------
# Subnet Inquieres - Private Link EndPoint
#--------------------------------------------------
data "azurerm_subnet" "subnet_vnet" {
  name                 = "${var.subnet_vnet_ift_obj.subnet_name}-${var.tags.environment}"
  virtual_network_name = data.azurerm_virtual_network.virtual_network_vnet.name
  resource_group_name  = data.azurerm_resource_group.resource_group_vnet.name
}
#--------------------------------------------
# Private Link EndPoint to Azure Blob Storage
#--------------------------------------------
resource "azurerm_private_endpoint" "endpoint" {
  name                = "${var.tags.name_app}-endpoint-st-files-${var.tags.environment}"
  location            = data.azurerm_resource_group.resource_group_vnet.location
  resource_group_name = data.azurerm_resource_group.resource_group_vnet.name
  subnet_id           = data.azurerm_subnet.subnet_vnet.id

  private_service_connection {
    name                           = "${var.tags.name_app}-privateserviceconnection-st-files-${var.tags.environment}"
    private_connection_resource_id = module.storage_account_file.storage_account_id
    subresource_names              = ["blob"]
    is_manual_connection           = false
  }
  tags = {
    bdo_environment          = var.tags.environment
    bdo_app                  = var.tags.name_app
    bdo_organizational_units = var.tags.organizational_units
    bdo_business_area        = var.tags.business_area
    bdo_business_domain      = var.tags.business_domain
    bdo_service_domains      = var.tags.service_domain
    bdo_cost                 = var.tags.cost
    bdo_name_service         = "private_endpoint"
    bdo_app_code             = "426"
  }
}