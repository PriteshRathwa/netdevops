# 1. Resource Group
resource "azurerm_resource_group" "netdevops_rg" {
  name     = "rg-netdevops-day32"
  location = "centralindia"

  tags = {
    environment = "lab"
    managed_by  = "terraform"
    day         = "32"
  }
}

# 2. Virtual Network
resource "azurerm_virtual_network" "campus_vnet" {
  name                = "vnet-netdevops-day32"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name
  address_space       = ["10.32.0.0/16"]

  tags = {
    environment = "lab"
    managed_by  = "terraform"
  }
}

# 3. Subnets
resource "azurerm_subnet" "web" {
  name                 = "snet-web"
  resource_group_name  = azurerm_resource_group.netdevops_rg.name
  virtual_network_name = azurerm_virtual_network.campus_vnet.name
  address_prefixes     = ["10.32.1.0/24"]
}

resource "azurerm_subnet" "app" {
  name                 = "snet-app"
  resource_group_name  = azurerm_resource_group.netdevops_rg.name
  virtual_network_name = azurerm_virtual_network.campus_vnet.name
  address_prefixes     = ["10.32.2.0/24"]
}

resource "azurerm_subnet" "mgmt" {
  name                 = "snet-mgmt"
  resource_group_name  = azurerm_resource_group.netdevops_rg.name
  virtual_network_name = azurerm_virtual_network.campus_vnet.name
  address_prefixes     = ["10.32.10.0/24"]
}

# 4. Network Security Groups (NSGs)
resource "azurerm_network_security_group" "web_nsg" {
  name                = "nsg-web"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name

  security_rule {
    name                       = "Allow-HTTPS-Inbound"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "443"
    source_address_prefix      = "Internet"
    destination_address_prefix = "*"
  }

  security_rule {
    name                       = "Allow-SSH-From-Mgmt"
    priority                   = 110
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "22"
    source_address_prefix      = "10.32.10.0/24"
    destination_address_prefix = "*"
  }

  tags = {
    tier       = "web"
    managed_by = "terraform"
  }
}

resource "azurerm_network_security_group" "app_nsg" {
  name                = "nsg-app"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name

  security_rule {
    name                       = "Allow-App-From-Web"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "8080"
    source_address_prefix      = "10.32.1.0/24"
    destination_address_prefix = "*"
  }

  security_rule {
    name                       = "Allow-SSH-From-Mgmt"
    priority                   = 110
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "22"
    source_address_prefix      = "10.32.10.0/24"
    destination_address_prefix = "*"
  }

  tags = {
    tier       = "app"
    managed_by = "terraform"
  }
}

# 5. NSG-to-Subnet Associations
resource "azurerm_subnet_network_security_group_association" "web_assoc" {
  subnet_id                 = azurerm_subnet.web.id
  network_security_group_id = azurerm_network_security_group.web_nsg.id
}

resource "azurerm_subnet_network_security_group_association" "app_assoc" {
  subnet_id                 = azurerm_subnet.app.id
  network_security_group_id = azurerm_network_security_group.app_nsg.id
}

# 6. Route Table (UDR) for App Tier
resource "azurerm_route_table" "app_rt" {
  name                = "rt-app-tier"
  location            = azurerm_resource_group.netdevops_rg.location
  resource_group_name = azurerm_resource_group.netdevops_rg.name

  route {
    name                   = "to-onprem-via-nva"
    address_prefix         = "192.168.0.0/16"
    next_hop_type          = "VirtualAppliance"
    next_hop_in_ip_address = "10.32.10.4"
  }

  route {
    name           = "block-direct-internet"
    address_prefix = "0.0.0.0/0"
    next_hop_type  = "None"
  }

  tags = {
    tier       = "app"
    managed_by = "terraform"
  }
}

# 7. Route Table-to-Subnet Association
resource "azurerm_subnet_route_table_association" "app_rt_assoc" {
  subnet_id      = azurerm_subnet.app.id
  route_table_id = azurerm_route_table.app_rt.id
}

# 8. Outputs
output "subnet_ids" {
  value = {
    web  = azurerm_subnet.web.id
    app  = azurerm_subnet.app.id
    mgmt = azurerm_subnet.mgmt.id
  }
}

output "app_route_table_id" {
  value = azurerm_route_table.app_rt.id
}
