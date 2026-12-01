#----------------------------------------
# App Service Plan Creation - TransUnion
#----------------------------------------
module "app_service_plan_function_transunion" {
  source                   = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Web-.git//service_plan"
  name                     = "${var.tags.name_app}-app-serviceplan-func-${var.tags.environment}"
  location                 = azurerm_resource_group.rg.location
  resource_group_name      = azurerm_resource_group.rg.name
  kind                     = var.service_plan_function_transunion_obj.kind
  sku                      = var.service_plan_function_transunion_obj.sku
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
# Insights Creation - Encrypting
#-------------------------------
resource "azurerm_application_insights" "function_insights_encrypting" {
  name                = "${var.tags.name_app}-insi-encrypt-${var.tags.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  application_type    = "web"
  tags                = var.tags
}
#---------------------------------------
# Function Service Creation - Encrypting
#---------------------------------------
resource "azurerm_linux_function_app" "function_encrypting" {
  name                        = "${var.tags.name_app}-func-encrypt-${var.tags.environment}"
  location                    = azurerm_resource_group.rg.location
  resource_group_name         = azurerm_resource_group.rg.name
  service_plan_id             = module.app_service_plan_function_transunion.app_service_plan_id
  storage_account_name        = module.storage_account_function_encrypting.storage_account_name
  storage_account_access_key  = module.storage_account_function_encrypting.storage_primary_access_key
  virtual_network_subnet_id   = data.azurerm_subnet.subnet_storage_services.id
  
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
    bdo_environment          = var.tags.environment
    bdo_name_app             = var.tags.name_app
    bdo_business_domain      = var.tags.business_domain
    bdo_service_domain       = var.tags.service_domain
    bdo_business_area        = var.tags.business_area
    bdo_organizational_units = var.tags.organizational_units
    bdo_name_service         = "function_app"
    bdo_cost                 = var.tags.cost
    bdo_app_code             = "426"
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
    "storageAccountConnectionString"        = module.storage_account_file.storage_primary_blob_connection_string
    "blobContainerDecrypt"                  = var.storage_account_files_obj.containers_list.0.name
    "blobContainerValidating"               = var.storage_account_files_obj.containers_list.1.name
    "blobContainerEncrypt"                  = var.storage_account_files_obj.containers_list.2.name
    "blobContainerBeclever"                 = var.storage_account_files_obj.containers_list.3.name
    "storageAccountTableConnectionString"   = module.storage_account_tables.storage_primary_connection_string
    "tableStorageLogTable"                  = var.storage_account_tables_obj.tables_list.2
    "WEBSITE_CONTENTOVERVNET"               = "1"
    "WEBSITE_VNET_ROUTE_ALL"                = "1"
    "trastfiles__ServiceUri"                = "https://ifttrastfilesprod.blob.core.windows.net/"
    "trasttables__tableServiceUri"          = "https://ifttrasttablesprod.table.core.windows.net/"
    "trastfiles__queueServiceUri"           = "https://ifttrastfilesprod.queue.core.windows.net"
  }

    lifecycle {
      ignore_changes = [
  #     app_settings,
  #     site_config,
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

#-------------------------------
# Insights Creation - processing
#-------------------------------
resource "azurerm_application_insights" "function_insights_processing" {
  name                = "${var.tags.name_app}-insi-process-${var.tags.environment}"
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
  service_plan_id            = module.app_service_plan_function_transunion.app_service_plan_id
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

    client_certificate_mode = "Required"

  identity {
    type = "SystemAssigned"
  }

  tags = {
    bdo_environment          = var.tags.environment
    bdo_name_app             = var.tags.name_app
    bdo_business_domain      = var.tags.business_domain
    bdo_service_domain       = var.tags.service_domain
    bdo_business_area        = var.tags.business_area
    bdo_organizational_units = var.tags.organizational_units
    bdo_name_service         = "function_app"
    bdo_cost                 = var.tags.cost
    bdo_app_code             = "426"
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
    "storageAccountTableConnectionString"    = module.storage_account_tables.storage_primary_connection_string
    "tableStorageFlowsTable"                 = var.storage_account_tables_obj.storage_table_entity_list_obj.16.table_name
    "tableStorageFlowsPartitionKey"          = var.storage_account_tables_obj.storage_table_entity_list_obj.16.partition_key
    "tableStorageLogTable"                   = var.storage_account_tables_obj.tables_list.2
    "tableStorageProcessTable"               = var.storage_account_tables_obj.tables_list.3
    "tableStorageProcessPartitionKey"        = "PROCESS-FILE"
    "tableStorageProcessContentPartitionKey" = "PROCESS-CONTENT-PROVIDER"
    "tableStorageProcessBlobPartitionKey"    = "PROCESS-FILE-PROVIDER"
    "tableStorageDefinitionTable"            = var.storage_account_tables_obj.storage_table_entity_list_obj.0.table_name
    "tableStorageDefinitionPartitionKey"     = var.storage_account_tables_obj.storage_table_entity_list_obj.0.partition_key
    "tableStorageDefinitionRowKey"           = var.storage_account_tables_obj.storage_table_entity_list_obj.0.row_key
    "cosmosDBEndpoint"                       = module.cosmosdb_account.cosmosdb_endpoint
    "cosmosDBPrimaryKey"                     = module.cosmosdb_account.cosmosdb_account_primary_key
    "cosmosDBDatabaseName"                   = "${var.tags.name_app}-database-${var.tags.environment}"
    "cosmosDBScoreContainerName"             = "${var.tags.name_app}-score-container-${var.tags.environment}"
    "cosmosDBCreditContainerName"            = "${var.tags.name_app}-credit-container-${var.tags.environment}"
    "cosmosDBCreditVisionContainerName"      = "${var.tags.name_app}-creditVision-container-${var.tags.environment}"
    "storageAccountConnectionString"         = module.storage_account_file.storage_primary_blob_connection_string
    "blobContainerDecrypt"                   = var.storage_account_files_obj.containers_list.0.name
    "blobContainerValidating"                = var.storage_account_files_obj.containers_list.1.name
    "blobContainerEncrypt"                   = var.storage_account_files_obj.containers_list.2.name
    "blobContainerBeclever"                  = var.storage_account_files_obj.containers_list.3.name
    "blobContainerProviderSend"              = var.storage_account_files_obj.containers_list.4.name
    "blobContainerProviderReceive"           = var.storage_account_files_obj.containers_list.5.name
    "blobContainerCleanProcess"              = false
    "WEBSITE_CONTENTOVERVNET"                = "1"
    "WEBSITE_VNET_ROUTE_ALL"                 = "1"
    "trastfiles__ServiceUri"                 = "https://ifttrastfilesprod.blob.core.windows.net/"
    "trasttables__tableServiceUri"           = "https://ifttrasttablesprod.table.core.windows.net/"
    "trastfiles__queueServiceUri"            = "https://ifttrastfilesprod.queue.core.windows.net"
  }

   lifecycle {
    ignore_changes = [
  #     app_settings,
  #     site_config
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

#-------------------------------
# Insights Creation - Persisting
#-------------------------------
resource "azurerm_application_insights" "function_insights_persisting" {
  name                = "${var.tags.name_app}-insi-persist-${var.tags.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  application_type    = "web"
  tags                = var.tags
}
#---------------------------------------
# Function Service Creation - Persisting
#---------------------------------------
resource "azurerm_linux_function_app" "function_persisting_app" {
  name                        = "${var.tags.name_app}-func-persist-${var.tags.environment}"
  location                    = azurerm_resource_group.rg.location
  resource_group_name         = azurerm_resource_group.rg.name
  service_plan_id             = module.app_service_plan_function_transunion.app_service_plan_id
  storage_account_name        = module.storage_account_function_persisting.storage_account_name
  storage_account_access_key  = module.storage_account_function_persisting.storage_primary_access_key
  virtual_network_subnet_id   = data.azurerm_subnet.subnet_storage_services.id
  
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
    bdo_environment          = var.tags.environment
    bdo_name_app             = var.tags.name_app
    bdo_business_domain      = var.tags.business_domain
    bdo_service_domain       = var.tags.service_domain
    bdo_business_area        = var.tags.business_area
    bdo_organizational_units = var.tags.organizational_units
    bdo_name_service         = "function_app"
    bdo_cost                 = var.tags.cost
    bdo_app_code             = "426"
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
    "cosmosDBScoreContainerName"             = "${var.tags.name_app}-score-container-${var.tags.environment}"
    "cosmosDBCreditContainerName"            = "${var.tags.name_app}-credit-container-${var.tags.environment}"
    "cosmosDBCreditVisionContainerName"      = "${var.tags.name_app}-credit-vision-container-${var.tags.environment}"
    "storageAccountTableConnectionString"    = module.storage_account_tables.storage_primary_connection_string
    "tableStorageFlowsPartitionKey"          = var.storage_account_tables_obj.storage_table_entity_list_obj.16.partition_key
    "tableStorageFlowsTable"                 = var.storage_account_tables_obj.storage_table_entity_list_obj.16.table_name
    "tableStorageLogTable"                   = var.storage_account_tables_obj.tables_list.2
    "tableStorageProcessTable"               = var.storage_account_tables_obj.tables_list.3
    "tableStorageHomologationPartitionKey"   = var.storage_account_tables_obj.storage_table_entity_list_obj.7.partition_key
    "tableStorageHomologationTable"          = var.storage_account_tables_obj.storage_table_entity_list_obj.7.table_name
    "tableStorageProcessContentPartitionKey" = "PROCESS-CONTENT-PROVIDER"
    "tableStorageProcessPartitionKey"        = "PROCESS-FILE"
    "tableStorageProcessBlobPartitionKey"    = "PROCESS-FILE-PROVIDER"
    "WEBSITE_CONTENTOVERVNET"                = "1"
    "WEBSITE_VNET_ROUTE_ALL"                 = "1"
    "trastfiles__ServiceUri"                 = "https://ifttrastfilesprod.blob.core.windows.net/"
    "trasttables__tableServiceUri"           = "https://ifttrasttablesprod.table.core.windows.net/"
    "trastfiles__queueServiceUri"            = "https://ifttrastfilesprod.queue.core.windows.net"
  }

   lifecycle {
     ignore_changes = [
  #     app_settings,
  #     site_config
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

#---------------------------------------
# App Service Plan Creation - Cifin
#---------------------------------------
module "app_service_plan_function_cifin" {
  source                   = "git::git@github.com:bocc-principal/Infra_Azure_Modules_Web-.git//service_plan"
  name                     = "${var.tags.name_app}-appserviceplan-func-cifin-${var.tags.environment}"
  location                 = azurerm_resource_group.rg.location
  resource_group_name      = azurerm_resource_group.rg.name
  kind                     = var.service_plan_function_cifin_obj.kind
  sku                      = var.service_plan_function_cifin_obj.sku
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
# Insights Creation - Cifin
#-------------------------------
resource "azurerm_application_insights" "function_insights_cifin" {
  name                = "${var.tags.name_app}-insi-cifin-${var.tags.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  application_type    = "Node.JS"
  tags                = var.tags
}
#---------------------------------------
# Function Service Creation - Cifin
#---------------------------------------
resource "azurerm_linux_function_app" "function_cifin" {
  name                       = "${var.tags.name_app}-func-cifin-${var.tags.environment}"
  location                   = azurerm_resource_group.rg.location
  resource_group_name        = azurerm_resource_group.rg.name
  service_plan_id            = module.app_service_plan_function_cifin.app_service_plan_id
  storage_account_name       = module.storage_account_function_cifin.storage_account_name
  storage_account_access_key = module.storage_account_function_cifin.storage_primary_access_key
  virtual_network_subnet_id  = data.azurerm_subnet.subnet_snpw.id

  site_config {
    always_on         = true
    use_32_bit_worker = false
    minimum_tls_version = "1.3"
    http2_enabled = true

    application_stack {
      node_version = "20"
    }
  }

  client_certificate_mode = "Required"

  identity {
    type = "SystemAssigned"
  }

  tags = {
    bdo_environment          = var.tags.environment
    bdo_name_app             = var.tags.name_app
    bdo_business_domain      = var.tags.business_domain
    bdo_service_domain       = var.tags.service_domain
    bdo_business_area        = var.tags.business_area
    bdo_organizational_units = var.tags.organizational_units
    bdo_name_service         = "function_app"
    bdo_cost                 = var.tags.cost
    bdo_app_code             = "426"
  }


  app_settings = {
    "APPINSIGHTS_INSTRUMENTATIONKEY"        = azurerm_application_insights.function_insights_cifin.instrumentation_key
    "APPLICATIONINSIGHTS_CONNECTION_STRING" = azurerm_application_insights.function_insights_cifin.connection_string
    "ENVIROMENT"                            = "prod"
    "FUNCTIONS_EXTENSION_VERSION"           = "~4"
    "FUNCTIONS_WORKER_RUNTIME"              = "node"
    "PARAMETER_CIFIN_EXPIRED_DAY"           = "30"
    #"PARAMETER_COSMOSDB_CONTAINER_NAME"     = "${var.tags.name_app}-cifin-${var.tags.environment}"
    #"PARAMETER_COSMOSDB_DB_ID_NAME"         = "${var.tags.name_app}-database-${var.tags.environment}"
    #"PARAMETER_COSMOSDB_ENDPOINT"           = azurerm_cosmosdb_account.account_cifin_serverless.endpoint
    #"PARAMETER_COSMOSDB_KEY"                = azurerm_cosmosdb_account.account_cifin_serverless.primary_key
    "WEBSITE_NODE_DEFAULT_VERSION"          = "16"
    "WEBSITE_CONTENTOVERVNET"               = "1"
    "WEBSITE_VNET_ROUTE_ALL"                = "1"
    "trastfiles__ServiceUri"                = "https://ifttrastinfofinancprod.blob.core.windows.net/"
    "trastfiles__queueServiceUri"           = "https://ifttrastinfofinancprod.queue.core.windows.net/"
    "DATALAKESTORAGEBLOBURL"                = "https://ifttrastinfofinancprod.blob.core.windows.net/"
    "DATALAKESTORAGECONTAINER"              = "ift-tra-container-cifin-report"
    "SCM_DO_BUILD_DURING_DEPLOYMENT"        = true
  }

    lifecycle {
     ignore_changes = [
  #     app_settings,
  #     site_config
        client_certificate_mode
      ]
   }

  auth_settings {
    enabled          = true
    issuer           = "https://login.microsoftonline.com/${data.azurerm_client_config.client_config.tenant_id}"
    default_provider = "AzureActiveDirectory"
    active_directory {
      client_id = var.application_id_transversal
    }
    unauthenticated_client_action = "RedirectToLoginPage"
  }
}
