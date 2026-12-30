# 1. Resource Group container
resource "azurerm_resource_group" "netdevops_rg" {
  name     = "rg-netdevops-day31"
  location = "centralindia"

  tags = {
    environment = "lab"
    managed_by  = "terraform"
    day         = "31"
  }
}

# 2. Azure Virtual Network (VNet)
resource "azurerm_virtual_network" "campus_vnet" {
  name                = "vnet-netdevops-campus"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name
  address_space       = ["10.31.0.0/16"]

  tags = {
    environment = "lab"
    role        = "core-vnet"
    managed_by  = "terraform"
  }
}

# 3. Outputs for verification and Day 32 reuse
output "resource_group_name" {
  value = azurerm_resource_group.netdevops_rg.name
}

output "vnet_id" {
  value = azurerm_virtual_network.campus_vnet.id
}

output "vnet_address_space" {
  value = azurerm_virtual_network.campus_vnet.address_space
}
