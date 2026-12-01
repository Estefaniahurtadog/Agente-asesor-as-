#----------------------------------
# Storage Account Creation - Tables
#----------------------------------
module "storage_account_tables" {
  source                          = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Storage.git//storage_accountv2?ref=v2.0.2"
  name                            = "${var.tags.name_app}-st-tables-${var.tags.environment}"
  location                        = azurerm_resource_group.rg.location
  resource_group_name             = azurerm_resource_group.rg.name
  account_kind                    = var.storage_account_tables_obj.account_kind
  account_tier                    = var.storage_account_tables_obj.account_tier
  access_tier                     = var.storage_account_tables_obj.access_tier
  account_replication_type        = var.storage_account_tables_obj.account_replication_type
  allow_nested_items_to_be_public = var.storage_account_tables_obj.allow_nested_items_to_be_public
  tags                            = var.tags
  storage_table_list              = var.storage_account_tables_obj.tables_list
  storage_table_entity_list_obj   = var.storage_account_tables_obj.storage_table_entity_list_obj

  blob_properties = {
    delete_retention_policy = {
      days = 7
    }

    container_delete_retention_policy = {
      days = 7
    }
  }

  network_rules = {
    default_action             = var.network_rules.default_action
    bypass                     = var.network_rules.bypass
    ip_rules                   = var.network_rules.ip_rules
    virtual_network_subnet_ids = var.network_rules.virtual_network_subnet_ids

    private_link_access = [{
    endpoint_resource_id = azurerm_logic_app_workflow.logic_app_workflow.id }]
  }
}
#-----------------------------------
# Storage Account Creation - Files
#-----------------------------------
module "storage_account_file" {
  source                          = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Storage.git//storage_accountv2?ref=v2.0.2"
  name                            = "${var.tags.name_app}-st-files-${var.tags.environment}"
  location                        = azurerm_resource_group.rg.location
  resource_group_name             = azurerm_resource_group.rg.name
  account_kind                    = var.storage_account_files_obj.account_kind
  account_tier                    = var.storage_account_files_obj.account_tier
  access_tier                     = var.storage_account_files_obj.access_tier
  account_replication_type        = var.storage_account_files_obj.account_replication_type
  allow_nested_items_to_be_public = var.storage_account_files_obj.allow_nested_items_to_be_public
  tags                            = var.tags
  identity                        = var.storage_account_files_obj.identity
  storage_container_list_ojb      = var.storage_account_files_obj.containers_list

  network_rules = {
    default_action             = var.network_rules.default_action
    bypass                     = var.network_rules.bypass
    ip_rules                   = var.network_rules.ip_rules
    virtual_network_subnet_ids = var.network_rules.virtual_network_subnet_ids
  }

}
#--------------------------------------
# Storage Account Creation - Persisting
#--------------------------------------
module "storage_account_function_persisting" {
  source                          = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Storage.git//storage_accountv2?ref=v2.0.2"
  name                            = "${var.tags.name_app}-stfunt-persist-${var.tags.environment}"
  location                        = azurerm_resource_group.rg.location
  resource_group_name             = azurerm_resource_group.rg.name
  account_kind                    = var.storage_account_function_persisting_obj.account_kind
  account_tier                    = var.storage_account_function_persisting_obj.account_tier
  access_tier                     = var.storage_account_function_persisting_obj.access_tier
  account_replication_type        = var.storage_account_function_persisting_obj.account_replication_type
  allow_nested_items_to_be_public = var.storage_account_function_persisting_obj.allow_nested_items_to_be_public
  tags                            = var.tags
  additional_tags                 = { "bdo-attached-service" = var.bdo_attached_service }

  blob_properties = {
    delete_retention_policy = {
      days = 7
    }

    container_delete_retention_policy = {
      days = 7
    }
  }


  network_rules = {
    default_action             = var.network_rules.default_action
    bypass                     = var.network_rules.bypass
    ip_rules                   = var.network_rules.ip_rules
    virtual_network_subnet_ids = var.network_rules.virtual_network_subnet_ids
}
}

#---------------------------------------
# Storage Account Creation - Encrypting
#---------------------------------------
module "storage_account_function_encrypting" {
  source                          = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Storage.git//storage_accountv2?ref=v2.0.2"
  name                            = "${var.tags.name_app}-stfunt-encrypt-${var.tags.environment}"
  location                        = azurerm_resource_group.rg.location
  resource_group_name             = azurerm_resource_group.rg.name
  account_kind                    = var.storage_account_function_encrypting_obj.account_kind
  account_tier                    = var.storage_account_function_encrypting_obj.account_tier
  access_tier                     = var.storage_account_function_encrypting_obj.access_tier
  account_replication_type        = var.storage_account_function_encrypting_obj.account_replication_type
  allow_nested_items_to_be_public = var.storage_account_function_encrypting_obj.allow_nested_items_to_be_public
  tags                            = var.tags
  additional_tags                 = { "bdo-attached-service" = var.bdo_attached_service }

  blob_properties = {
    delete_retention_policy = {
      days = 7
    }

    container_delete_retention_policy = {
      days = 7
    }
  }


  network_rules = {
    default_action             = var.network_rules.default_action
    bypass                     = var.network_rules.bypass
    ip_rules                   = var.network_rules.ip_rules
    virtual_network_subnet_ids = var.network_rules.virtual_network_subnet_ids
  }
}
#---------------------------------------
# Storage Account Creation - processing
#---------------------------------------
module "storage_account_function_processing" {
  source                          = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Storage.git//storage_accountv2?ref=v2.0.2"
  name                            = "${var.tags.name_app}-stfunt-process-${var.tags.environment}"
  location                        = azurerm_resource_group.rg.location
  resource_group_name             = azurerm_resource_group.rg.name
  account_kind                    = var.storage_account_function_processing_obj.account_kind
  account_tier                    = var.storage_account_function_processing_obj.account_tier
  access_tier                     = var.storage_account_function_processing_obj.access_tier
  account_replication_type        = var.storage_account_function_processing_obj.account_replication_type
  allow_nested_items_to_be_public = var.storage_account_function_processing_obj.allow_nested_items_to_be_public
  tags                            = var.tags
  additional_tags                 = { "bdo-attached-service" = var.bdo_attached_service }
  blob_properties = {
    delete_retention_policy = {
      days = 7
    }

    container_delete_retention_policy = {
      days = 7
    }
  }


  network_rules = {
    default_action             = var.network_rules.default_action
    bypass                     = var.network_rules.bypass
    ip_rules                   = var.network_rules.ip_rules
    virtual_network_subnet_ids = var.network_rules.virtual_network_subnet_ids
  }
}
