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
