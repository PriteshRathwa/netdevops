resource "azurerm_resource_group" "netdevops_rg" {
  name     = "rg-netdevops-day33"
  location = "centralindia"

  tags = {
    environment = "lab"
    topology    = "hub-and-spoke"
    managed_by  = "terraform"
    day         = "33"
  }
}

resource "azurerm_virtual_network" "hub" {
  name                = "vnet-hub-day33"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name
  address_space       = ["10.100.0.0/16"]

  tags = {
    role       = "hub"
    managed_by = "terraform"
  }
}

resource "azurerm_subnet" "hub_firewall" {
  name                 = "snet-firewall"
  resource_group_name  = azurerm_resource_group.netdevops_rg.name
  virtual_network_name = azurerm_virtual_network.hub.name
  address_prefixes     = ["10.100.0.0/24"]
}

resource "azurerm_subnet" "hub_mgmt" {
  name                 = "snet-mgmt"
  resource_group_name  = azurerm_resource_group.netdevops_rg.name
  virtual_network_name = azurerm_virtual_network.hub.name
  address_prefixes     = ["10.100.1.0/24"]
}

resource "azurerm_network_security_group" "hub_mgmt_nsg" {
  name                = "nsg-hub-mgmt"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name

  security_rule {
    name                       = "Allow-SSH-Admin"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "22"
    source_address_prefix      = "Internet"
    destination_address_prefix = "*"
  }

  tags = {
    role       = "hub-mgmt"
    managed_by = "terraform"
  }
}

resource "azurerm_subnet_network_security_group_association" "hub_mgmt_assoc" {
  subnet_id                 = azurerm_subnet.hub_mgmt.id
  network_security_group_id = azurerm_network_security_group.hub_mgmt_nsg.id
}