# ---------- SPOKE 1: PROD ----------
resource "azurerm_virtual_network" "spoke_prod" {
  name                = "vnet-spoke-prod-day33"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name
  address_space       = ["10.101.0.0/16"]

  tags = {
    role       = "spoke-prod"
    managed_by = "terraform"
  }
}

resource "azurerm_subnet" "prod_app" {
  name                 = "snet-prod-app"
  resource_group_name  = azurerm_resource_group.netdevops_rg.name
  virtual_network_name = azurerm_virtual_network.spoke_prod.name
  address_prefixes     = ["10.101.1.0/24"]
}

resource "azurerm_network_security_group" "prod_nsg" {
  name                = "nsg-spoke-prod"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name

  security_rule {
    name                       = "Allow-SSH-From-Hub-Mgmt"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "22"
    source_address_prefix      = "10.100.1.0/24"
    destination_address_prefix = "*"
  }

  security_rule {
    name                       = "Allow-HTTPS-From-Hub"
    priority                   = 110
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "443"
    source_address_prefix      = "10.100.0.0/24"
    destination_address_prefix = "*"
  }
}

resource "azurerm_subnet_network_security_group_association" "prod_nsg_assoc" {
  subnet_id                 = azurerm_subnet.prod_app.id
  network_security_group_id = azurerm_network_security_group.prod_nsg.id
}

resource "azurerm_route_table" "prod_rt" {
  name                = "rt-spoke-prod"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name

  route {
    name                   = "to-dev-via-hub-nva"
    address_prefix         = "10.102.0.0/16"
    next_hop_type          = "VirtualAppliance"
    next_hop_in_ip_address = "10.100.0.4"
  }

  route {
    name                   = "default-via-hub-nva"
    address_prefix         = "0.0.0.0/0"
    next_hop_type          = "VirtualAppliance"
    next_hop_in_ip_address = "10.100.0.4"
  }
}

resource "azurerm_subnet_route_table_association" "prod_rt_assoc" {
  subnet_id      = azurerm_subnet.prod_app.id
  route_table_id = azurerm_route_table.prod_rt.id
}

# ---------- SPOKE 2: DEV ----------
resource "azurerm_virtual_network" "spoke_dev" {
  name                = "vnet-spoke-dev-day33"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name
  address_space       = ["10.102.0.0/16"]

  tags = {
    role       = "spoke-dev"
    managed_by = "terraform"
  }
}

resource "azurerm_subnet" "dev_app" {
  name                 = "snet-dev-app"
  resource_group_name  = azurerm_resource_group.netdevops_rg.name
  virtual_network_name = azurerm_virtual_network.spoke_dev.name
  address_prefixes     = ["10.102.1.0/24"]
}

resource "azurerm_network_security_group" "dev_nsg" {
  name                = "nsg-spoke-dev"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name

  security_rule {
    name                       = "Allow-SSH-From-Hub-Mgmt"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "22"
    source_address_prefix      = "10.100.1.0/24"
    destination_address_prefix = "*"
  }
}

resource "azurerm_subnet_network_security_group_association" "dev_nsg_assoc" {
  subnet_id                 = azurerm_subnet.dev_app.id
  network_security_group_id = azurerm_network_security_group.dev_nsg.id
}

resource "azurerm_route_table" "dev_rt" {
  name                = "rt-spoke-dev"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name

  route {
    name                   = "to-prod-via-hub-nva"
    address_prefix         = "10.101.0.0/16"
    next_hop_type          = "VirtualAppliance"
    next_hop_in_ip_address = "10.100.0.4"
  }
}

resource "azurerm_subnet_route_table_association" "dev_rt_assoc" {
  subnet_id      = azurerm_subnet.dev_app.id
  route_table_id = azurerm_route_table.dev_rt.id
}