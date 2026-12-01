#---------------------------------------
# App Service Plan Creation - Mareigua
#---------------------------------------
module "app_service_plan_function_mareigua" {
  source                   = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Web-.git//service_plan"
  name                     = "${var.tags.name_app}-plan-functions-${var.tags.environment}"
  location                 = azurerm_resource_group.rg.location
  resource_group_name      = azurerm_resource_group.rg.name
  kind                     = var.service_plan_function_mareigua_obj.kind
  sku                      = var.service_plan_function_mareigua_obj.sku
  tag_environment          = var.tags.environment
  tag_name_app             = var.tags.name_app
  tag_organizational_units = var.tags.organizational_units
  tag_business_area        = var.tags.business_area
  tag_business_domain      = var.tags.business_domain
  tag_service_domain       = var.tags.service_domain
  tag_cost                 = var.tags.cost
  tag_name_service         = "service_plan"
}
#-------------------------------
# Insights Creation - Persisting
#-------------------------------
resource "azurerm_application_insights" "function_insights_persisting" {
  name                = "${var.tags.name_app}-appi-persist-${var.tags.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  application_type    = "web"
  tags                = var.tags
}
#---------------------------------------
# Function Service Creation - Persisting
#---------------------------------------
resource "azurerm_linux_function_app" "function_persisting_app" {
  name                       = "${var.tags.name_app}-func-persist-${var.tags.environment}"
  location                   = azurerm_resource_group.rg.location
  resource_group_name        = azurerm_resource_group.rg.name
  service_plan_id            = module.app_service_plan_function_mareigua.app_service_plan_id
  storage_account_name       = module.storage_account_function_persisting.storage_account_name
  storage_account_access_key = module.storage_account_function_persisting.storage_primary_access_key
  virtual_network_subnet_id  = data.azurerm_subnet.subnet_storage_services.id

  site_config {
    always_on         = true
    use_32_bit_worker = false
    minimum_tls_version = "1.3"
    http2_enabled = true

    application_stack {
      node_version = "22"
    }
  }

  client_certificate_mode = "Required"

  identity {
    type = "SystemAssigned"
  }

  tags = {
    bdo-environment          = var.tags.environment
    bdo-name-app             = var.tags.name_app
    bdo-business-domain      = var.tags.business_domain
    bdo-service-domain       = var.tags.service_domain
    bdo-business-area        = var.tags.business_area
    bdo-organizational-units = var.tags.organizational_units
    bdo-name-service         = "function_app"
    bdo-cost                 = var.tags.cost
  }

  connection_string {
    name  = "CosmosDBConnection"
    type  = "SQLAzure"
    value = module.cosmosdb_account.cosmosdb_connection_strings.primary_sql_connection_string
  }

  app_settings = {
    "APPINSIGHTS_INSTRUMENTATIONKEY"         = azurerm_application_insights.function_insights_persisting.instrumentation_key
    "APPLICATIONINSIGHTS_CONNECTION_STRING"  = azurerm_application_insights.function_insights_persisting.connection_string
    "FUNCTIONS_WORKER_RUNTIME"               = "node"
    "WEBSITE_RUN_FROM_PACKAGE"               = ""
    "cosmosDBDatabaseName"                   = "${var.tags.name_app}-database-${var.tags.environment}"
    "cosmosDBContainerName"                  = "${var.tags.name_app}-container-${var.tags.environment}"
    "tableStorageFlowsTable"                 = var.storage_account_tables_obj.storage_table_entity_list_obj.16.table_name
    "tableStorageFlowsPartitionKey"          = var.storage_account_tables_obj.storage_table_entity_list_obj.16.partition_key
    "tableStorageLogTable"                   = var.storage_account_tables_obj.tables_list.2
    "tableStorageProcessTable"               = var.storage_account_tables_obj.tables_list.3
    "tableStorageHomologationTable"          = var.storage_account_tables_obj.storage_table_entity_list_obj.7.table_name
    "tableStorageHomologationPartitionKey"   = var.storage_account_tables_obj.storage_table_entity_list_obj.7.partition_key
    "tableStorageProcessContentPartitionKey" = "PROCESS-CONTENT-PROVIDER"
    "tableStorageProcessPartitionKey"        = "PROCESS-FILE"
    "tableStorageProcessBlobPartitionKey"    = "PROCESS-FILE-PROVIDER"
    "WEBSITE_CONTENTOVERVNET"                = "1"
    "WEBSITE_VNET_ROUTE_ALL"                 = "1"
    "marstfiles__ServiceUri"                 = "https://iftmarstfilesprod.blob.core.windows.net/"
    "marsttables__tableServiceUri"           = "https://iftmarsttablesprod.table.core.windows.net/"
    "marstfiles__queueServiceUri"            = "https://iftmarstfilesprod.queue.core.windows.net"

  }

   lifecycle {
    ignore_changes = [
      client_certificate_mode
  #    app_settings,
  #    #site_config
    ]
   }

  auth_settings {
    enabled          = true
    issuer           = "https://login.microsoftonline.com/${data.azurerm_client_config.client_config.tenant_id}"
    default_provider = "AzureActiveDirectory"
    active_directory {
      client_id = var.application_id
    }
    unauthenticated_client_action = "RedirectToLoginPage"
  }
}

#-------------------------------
# Insights Creation - Encrypting
#-------------------------------
resource "azurerm_application_insights" "function_insights_encrypting" {
  name                = "${var.tags.name_app}-appi-encrypt-${var.tags.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  application_type    = "web"
  tags                = var.tags
}
#---------------------------------------
# Function Service Creation - Encrypting
#---------------------------------------
resource "azurerm_linux_function_app" "function_encrypting" {
  name                       = "${var.tags.name_app}-func-encrypt-${var.tags.environment}"
  location                   = azurerm_resource_group.rg.location
  resource_group_name        = azurerm_resource_group.rg.name
  service_plan_id            = module.app_service_plan_function_mareigua.app_service_plan_id
  storage_account_name       = module.storage_account_function_encrypting.storage_account_name
  storage_account_access_key = module.storage_account_function_encrypting.storage_primary_access_key
  virtual_network_subnet_id  = data.azurerm_subnet.subnet_storage_services.id

  site_config {
    always_on         = true
    use_32_bit_worker = false
    minimum_tls_version = "1.3"
    http2_enabled = true

    application_stack {
      node_version = "22"
    }
  }

  identity {
    type = "SystemAssigned"
  }

  client_certificate_mode = "Required"

  tags = {
    bdo-environment          = var.tags.environment
    bdo-name-app             = var.tags.name_app
    bdo-business-domain      = var.tags.business_domain
    bdo-service-domain       = var.tags.service_domain
    bdo-business-area        = var.tags.business_area
    bdo-organizational-units = var.tags.organizational_units
    bdo-name-service         = "function_app"
    bdo-cost                 = var.tags.cost
  }

  app_settings = {
    "APPINSIGHTS_INSTRUMENTATIONKEY"        = azurerm_application_insights.function_insights_encrypting.instrumentation_key
    "APPLICATIONINSIGHTS_CONNECTION_STRING" = azurerm_application_insights.function_insights_encrypting.connection_string
    "FUNCTIONS_WORKER_RUNTIME"              = "node"
    "WEBSITE_RUN_FROM_PACKAGE"              = ""
    "keyVaultUri"                           = data.azurerm_key_vault.key_vault.vault_uri
    "keyVaultSecretPgpPublicKey"            = var.key_vault_obj.key_vault_secret_list_obj.2.name
    "keyVaultSecretPgpPrivateKey"           = var.key_vault_obj.key_vault_secret_list_obj.3.name
    "keyVaultSecretPgpPass"                 = var.key_vault_obj.key_vault_secret_list_obj.4.name
    "keyVaultSecretPgpBecleverPublicKey"    = var.key_vault_obj.key_vault_secret_list_obj.5.name
    "blobContainerDecrypt"                  = var.storage_account_files_obj.containers_list.0.name
    "blobContainerValidating"               = var.storage_account_files_obj.containers_list.1.name
    "blobContainerEncrypt"                  = var.storage_account_files_obj.containers_list.2.name
    "blobContainerBeclever"                 = var.storage_account_files_obj.containers_list.3.name
    "blobContainerProviderReceive"          = var.storage_account_files_obj.containers_list.5.name
    "tableStorageLogTable"                  = var.storage_account_tables_obj.tables_list.2
    "WEBSITE_CONTENTOVERVNET"               = "1"
    "WEBSITE_VNET_ROUTE_ALL"                = "1"
    "marstfiles__ServiceUri"                = "https://iftmarstfilesprod.blob.core.windows.net/"
    "marsttables__tableServiceUri"          = "https://iftmarsttablesprod.table.core.windows.net/"
    "marstfiles__queueServiceUri"           = "https://iftmarstfilesprod.queue.core.windows.net"
  }

   lifecycle {
    ignore_changes = [
      client_certificate_mode
  #    app_settings,
  #    #site_config
    ]
   }

    auth_settings {
    enabled          = true
    issuer           = "https://login.microsoftonline.com/${data.azurerm_client_config.client_config.tenant_id}"
    default_provider = "AzureActiveDirectory"
    active_directory {
      client_id = var.application_id
    }
    unauthenticated_client_action = "RedirectToLoginPage"
  }

}

#-------------------------------
# Insights Creation - processing
#-------------------------------
resource "azurerm_application_insights" "function_insights_processing" {
  name                = "${var.tags.name_app}-appi-process-${var.tags.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  application_type    = "web"
  tags                = var.tags
}
#---------------------------------------
# Function Service Creation - processing
#---------------------------------------
resource "azurerm_linux_function_app" "function_processing" {
  name                       = "${var.tags.name_app}-func-process-${var.tags.environment}"
  location                   = azurerm_resource_group.rg.location
  resource_group_name        = azurerm_resource_group.rg.name
  service_plan_id            = module.app_service_plan_function_mareigua.app_service_plan_id
  storage_account_name       = module.storage_account_function_processing.storage_account_name
  storage_account_access_key = module.storage_account_function_processing.storage_primary_access_key
  virtual_network_subnet_id  = data.azurerm_subnet.subnet_storage_services.id

  site_config {
    always_on         = true
    use_32_bit_worker = false
    minimum_tls_version = "1.3"
    http2_enabled = true

    application_stack {
      node_version = "22"
    }
  }

  identity {
    type = "SystemAssigned"
  }

  client_certificate_mode = "Required"

  tags = {
    bdo-environment          = var.tags.environment
    bdo-name-app             = var.tags.name_app
    bdo-business-domain      = var.tags.business_domain
    bdo-service-domain       = var.tags.service_domain
    bdo-business-area        = var.tags.business_area
    bdo-organizational-units = var.tags.organizational_units
    bdo-name-service         = "function_app"
    bdo-cost                 = var.tags.cost
  }

  connection_string {
    name  = "CosmosDBConnection"
    type  = "SQLAzure"
    value = module.cosmosdb_account.cosmosdb_connection_strings.primary_sql_connection_string
  }

  app_settings = {
    "APPINSIGHTS_INSTRUMENTATIONKEY"         = azurerm_application_insights.function_insights_processing.instrumentation_key
    "APPLICATIONINSIGHTS_CONNECTION_STRING"  = azurerm_application_insights.function_insights_processing.connection_string
    "FUNCTIONS_WORKER_RUNTIME"               = "node"
    "WEBSITE_RUN_FROM_PACKAGE"               = ""
    "tableStorageFlowsTable"                 = var.storage_account_tables_obj.storage_table_entity_list_obj.16.table_name
    "tableStorageFlowsPartitionKey"          = var.storage_account_tables_obj.storage_table_entity_list_obj.16.partition_key
    "tableStorageLogTable"                   = var.storage_account_tables_obj.tables_list.2
    "tableStorageProcessTable"               = var.storage_account_tables_obj.tables_list.3
    "tableStorageParameterTable"             = var.storage_account_tables_obj.tables_list.0
    "tableStorageProcessPartitionKey"        = "PROCESS-FILE"
    "tableStorageProcessContentPartitionKey" = "PROCESS-CONTENT-PROVIDER"
    "tableStorageProcessBlobPartitionKey"    = "PROCESS-FILE-PROVIDER"
    "tableStorageServicePartitionKey"        = "PARAMETER-SERVICE"
    "tableStorageDefinitionTable"            = var.storage_account_tables_obj.storage_table_entity_list_obj.0.table_name
    "tableStorageDefinitionPartitionKey"     = var.storage_account_tables_obj.storage_table_entity_list_obj.0.partition_key
    "tableStorageDefinitionRowKey"           = var.storage_account_tables_obj.storage_table_entity_list_obj.0.row_key
    "tableStorageHomologationTable"          = var.storage_account_tables_obj.storage_table_entity_list_obj.7.table_name
    "tableStorageHomologationPartitionKey"   = var.storage_account_tables_obj.storage_table_entity_list_obj.7.partition_key
    "cosmosDBEndpoint"                       = module.cosmosdb_account.cosmosdb_endpoint
    "cosmosDBPrimaryKey"                     = module.cosmosdb_account.cosmosdb_account_primary_key
    "cosmosDBDatabaseName"                   = "${var.tags.name_app}-database-${var.tags.environment}"
    "cosmosDBContainerName"                  = "${var.tags.name_app}-container-${var.tags.environment}"
    "blobContainerDecrypt"                   = var.storage_account_files_obj.containers_list.0.name
    "blobContainerValidating"                = var.storage_account_files_obj.containers_list.1.name
    "blobContainerEncrypt"                   = var.storage_account_files_obj.containers_list.2.name
    "blobContainerBeclever"                  = var.storage_account_files_obj.containers_list.3.name
    "blobContainerProviderSend"              = var.storage_account_files_obj.containers_list.4.name
    "blobContainerProviderReceive"           = var.storage_account_files_obj.containers_list.5.name
    "blobContainerCleanProcess"              = false
    "WEBSITE_CONTENTOVERVNET"                = "1"
    "WEBSITE_VNET_ROUTE_ALL"                 = "1"
    "marstfiles__ServiceUri"                 = "https://iftmarstfilesprod.blob.core.windows.net/"
    "marsttables__tableServiceUri"           = "https://iftmarsttablesprod.table.core.windows.net/"
    "marstfiles__queueServiceUri"            = "https://iftmarstfilesprod.queue.core.windows.net"

  }

   lifecycle {
    ignore_changes = [
  #    app_settings,
  #    #site_config
     client_certificate_mode
    ]
   }

    auth_settings {
    enabled          = true
    issuer           = "https://login.microsoftonline.com/${data.azurerm_client_config.client_config.tenant_id}"
    default_provider = "AzureActiveDirectory"
    active_directory {
      client_id = var.application_id
    }
    unauthenticated_client_action = "RedirectToLoginPage"
  }
}