output "vnet_ids" {
  value = {
    hub        = azurerm_virtual_network.hub.id
    spoke_prod = azurerm_virtual_network.spoke_prod.id
    spoke_dev  = azurerm_virtual_network.spoke_dev.id
  }
}

output "peering_links" {
  value = [
    azurerm_virtual_network_peering.hub_to_prod.name,
    azurerm_virtual_network_peering.prod_to_hub.name,
    azurerm_virtual_network_peering.hub_to_dev.name,
    azurerm_virtual_network_peering.dev_to_hub.name,
  ]
}