#-----------------------------
# Logic App Flow Creation
#-----------------------------
resource "azurerm_logic_app_workflow" "logic_app_workflow" {
  name                = "${var.tags.name_app}-logic-app-${var.tags.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  tags                = var.tags

  	identity {
    type = "SystemAssigned"
  }

  lifecycle {
    ignore_changes = all
  }
}

#-----------------------------
# Logic App Cifin
#-----------------------------
resource "azurerm_logic_app_workflow" "logic_app_cifin_workflow" {
  name                = "${var.tags.name_app}-logic-app-get-cifin-${var.tags.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  tags = {
    environment          = var.tags.environment
    name_app             = var.tags.name_app
    business_domain      = var.tags.business_domain
    service_domain       = var.tags.service_domain
    business_area        = var.tags.business_area
    organizational_units = var.tags.organizational_units
    name_service         = "logic_app_get_cifin"
    cost                 = var.tags.cost
    app_code             = var.tags.app_code
  }

  lifecycle {
    ignore_changes = all
  }
}

#-----------------------------
# Logic App Callstart
#-----------------------------
resource "azurerm_logic_app_workflow" "logic_app_call_start" {
  name                = "${var.tags.name_app}-logic-app-call-start-${var.tags.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  tags                = var.tags

  lifecycle {
    ignore_changes = all
  }
}