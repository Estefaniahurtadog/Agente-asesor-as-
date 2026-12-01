#---------------------------------------------------------------
# Secret KeyVault pass - key-vault Inquieres
#---------------------------------------------------------------
data "azurerm_key_vault_secret" "key_vault_secret_transu_pass" {
  name         = "${var.tags.name_app}-secret-pass-snpw-cifin-${var.tags.environment}"
  key_vault_id = data.azurerm_key_vault.key_vault.id
}

#----------------------------------------------------------
#  Synapse - Reporte Centrales de Riesgo
#----------------------------------------------------------
module "synapse_rcr" {
  source                               = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Synapse.git//synapse?ref=v1.0.1"
  name_function                        = var.firewall_rules_list_obj.name_function
  resource_group_name                  = azurerm_resource_group.rg.name
  location                             = azurerm_resource_group.rg.location
  storage_data_lake_gen2_filesystem_id = azurerm_storage_data_lake_gen2_filesystem.st_data_lake_fs_synapse.id
  sql_administrator_login              = var.firewall_rules_list_obj.syn_sql_administrator_login
  sql_administrator_login_password     = data.azurerm_key_vault_secret.key_vault_secret_transu_pass.value
  managed_virtual_network_enabled      = true

  identity = var.synapse_obj.identity

  firewall_rules_list_obj     = var.firewall_rules_list_obj.synapse_firewall_list

  github_repo = {
      account_name    = var.github_repo.account_name   
      branch_name     = var.github_repo.branch_name    
      repository_name = var.github_repo.repository_name
      root_folder     = var.github_repo.root_folder    
      git_url         = var.github_repo.git_url        
    }

  tags = var.tags
}

#--------------------------------------------
#Synapse - Integration Runtime Creation 
#--------------------------------------------
resource "azurerm_synapse_integration_runtime_azure" "synapse_integration_runtime" {
  name                    = "${var.tags.name_app}-ir-synapse-${var.tags.environment}"
  synapse_workspace_id    = module.synapse_rcr.synapse_id
  location                = azurerm_resource_group.rg.location
}

#------------------------------------------------
#Synapse - managed private endpoint Storage Acc 
#------------------------------------------------
resource "azurerm_synapse_managed_private_endpoint" "synapse_managed_private_endpoint" {
  name                 = "${var.tags.name_app}-pl-storage-${var.tags.environment}"
  synapse_workspace_id = module.synapse_rcr.synapse_id
  target_resource_id   = module.storage_account_snpw_rcr.storage_account_id
  subresource_name     = "blob"
}

#------------------------------------------------
#Synapse - Linked Service - Storage account 
#------------------------------------------------
resource "azurerm_synapse_linked_service" "linked_service_synpase_st" {
  name                 = "${var.tags.name_app}-linked-synapse-st-${var.tags.environment}"
  synapse_workspace_id = module.synapse_rcr.synapse_id
  type                 = "AzureBlobStorage"
  type_properties_json = <<JSON
{
  "serviceEndpoint": "${module.storage_account_snpw_rcr.primary_blob_endpoint}",
  "accountKind"    : "StorageV2",
  "database"       : "Prod2"
}
JSON

  integration_runtime {
    name = azurerm_synapse_integration_runtime_azure.synapse_integration_runtime.name
  }

}

#------------------------------------------------
#Synapse - Private Endpoint - Synapse
#------------------------------------------------
resource "azurerm_private_dns_zone" "private_dns_zone_synapse" {
  name                = "privatelink.sql.azuresynapse.net"
  resource_group_name = azurerm_resource_group.rg.name
}
resource "azurerm_private_endpoint" "private_endpoint_synapse" {
  name                = "${var.tags.name_app}-pl-synapse-${var.tags.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  subnet_id           = data.azurerm_subnet.subnet_busup_ift.id

  private_service_connection {
    name                           = "${var.tags.name_app}-pl-synapse-${var.tags.environment}"
    private_connection_resource_id = module.synapse_rcr.synapse_id
    is_manual_connection           = false
    subresource_names              = ["SqlOnDemand"]
  }
  private_dns_zone_group {
    name                 = "sql-azuresynapse-net"
    private_dns_zone_ids = [azurerm_private_dns_zone.private_dns_zone_synapse.id]
  }
}