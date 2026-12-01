#-------------------------------
# Cosmos DB Account Creation
#-------------------------------
module "cosmosdb_account" {
  source                  = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Databases.git//cosmos_db?ref=v1.4.1"
  name_function          = var.names_cosmos_obj.name1
  resource_group_name     = azurerm_resource_group.rg.name
  resource_group_location = azurerm_resource_group.rg.location
  tags                    = var.tags
  offer_type              = var.cosmosdb_account_obj.offer_type
  kind                    = var.cosmosdb_account_obj.kind
  ip_range_filter		     =	var.cosmosdb_account_obj.ip_range_filter #selected networks
  consistency_policy      = var.cosmosdb_account_obj.consistency_policy
  geo_location            = var.cosmosdb_account_obj.geo_location
  
  cosmosdb_database_list_obj = [
    {
      name                = "${var.tags.name_app}-database-${var.tags.environment}"
      resource_group_name = azurerm_resource_group.rg.name
      throughput          = var.cosmosdb_database_obj.throughput
    }
  ]
  cosmosdb_container_list_obj = [
    {
      name                  = "${var.tags.name_app}-container-${var.tags.environment}"
      resource_group_name   = azurerm_resource_group.rg.name
      database_name         = "${var.tags.name_app}-database-${var.tags.environment}"
      partition_key_paths    = var.cosmosdb_container_obj.partition_key_paths
      partition_key_version = var.cosmosdb_container_obj.partition_key_version
      autoscale_settings		= [
		{
			max_throughput 	= var.cosmosdb_container_obj.max_throughput
		}
	  ]
    }
  ]

  backup = {
    type                = var.cosmosdb_backups.type
    interval_in_minutes = var.cosmosdb_backups.interval_in_minutes
    retention_in_hours  = var.cosmosdb_backups.retention_in_hours
    storage_redundancy  = var.cosmosdb_backups.storage_redundancy
  }
}