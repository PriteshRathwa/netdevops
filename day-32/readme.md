### Day 32 – Subnets, NSGs, and Routing

#### Objective
Segment an Azure Virtual Network into web, application, and management subnets; apply Network Security Groups (NSGs); and associate a route table with the application subnet.

#### Lab Environment
| Component | Technology |
| :--- | :--- |
| Host OS | CachyOS |
| IaC Tool | Terraform (`>= 1.5`) |
| Cloud Provider | Microsoft Azure |
| Provider | `hashicorp/azurerm` 4.81.0 (`~> 4.0`) |
| Region | `centralindia` |
| State Backend | Local (`terraform.tfstate`, ignored via `../.gitignore`) |

#### Network Topology
| Component | Name | Configuration |
| :--- | :--- | :--- |
| Resource Group | `rg-netdevops-day32` | `centralindia` |
| Virtual Network | `vnet-netdevops-day32` | `10.32.0.0/16` |
| Web subnet | `snet-web` | `10.32.1.0/24`, associated with `nsg-web` |
| App subnet | `snet-app` | `10.32.2.0/24`, associated with `nsg-app` and `rt-app-tier` |
| Management subnet | `snet-mgmt` | `10.32.10.0/24`; no VM, NSG, or jumpbox is created by this configuration |
| App NSG | `nsg-app` | Allow TCP 8080 from `10.32.1.0/24`; allow TCP 22 from `10.32.10.0/24` |
| Web NSG | `nsg-web` | Allow TCP 443 from `Internet`; allow TCP 22 from `10.32.10.0/24` |
| App route table | `rt-app-tier` | `192.168.0.0/16` via virtual appliance `10.32.10.4`; `0.0.0.0/0` next hop `None` |

The route table is associated only with `snet-app`. The virtual appliance route configures a next-hop IP; this Terraform configuration does not create or validate an appliance at `10.32.10.4`. Traffic will need a real, reachable network virtual appliance for that route to provide forwarding.

The SSH rules permit inbound TCP 22 only when traffic originates from the management subnet. An NSG is a traffic filter, not an SSH host or jumpbox; this lab does not provision a node to connect to or from.

#### Project Structure
```text
day-32/
├── providers.tf                   # Terraform and AzureRM provider requirements
├── main.tf                        # Resource Group, VNet, subnets, NSGs, and routes
├── .terraform.lock.hcl            # Locked AzureRM provider version
├── .terraform/                    # Downloaded provider plugin (ignored)
├── terraform.tfstate              # Current state snapshot (ignored)
└── screenshots/
```

#### Commands Run

Run these commands from inside `day-32/`. Authenticate with Azure CLI first and set `ARM_SUBSCRIPTION_ID` in the current Fish shell:

```fish
az login
set -gx ARM_SUBSCRIPTION_ID (az account show --query id -o tsv)
```

Then run the Terraform workflow:

```bash
terraform init
terraform fmt
terraform validate
terraform plan
terraform apply
terraform state list
```

Azure CLI verification commands:

```bash
az network vnet subnet list \
  --resource-group rg-netdevops-day32 \
  --vnet-name vnet-netdevops-day32 \
  --output table

az network nsg rule list \
  --resource-group rg-netdevops-day32 \
  --nsg-name nsg-app \
  --output table

az network route-table route list \
  --resource-group rg-netdevops-day32 \
  --route-table-name rt-app-tier \
  --output table
```

To remove the resources when the lab is no longer needed, run `terraform destroy` from `day-32/` and confirm the prompt. This deletes the Terraform-managed Azure resources in this lab.

#### Terraform State

The current local state lists these managed objects:

```text
azurerm_network_security_group.app_nsg
azurerm_network_security_group.web_nsg
azurerm_resource_group.netdevops_rg
azurerm_route_table.app_rt
azurerm_subnet.app
azurerm_subnet.mgmt
azurerm_subnet.web
azurerm_subnet_network_security_group_association.app_assoc
azurerm_subnet_network_security_group_association.web_assoc
azurerm_subnet_route_table_association.app_rt_assoc
azurerm_virtual_network.campus_vnet
```

#### Key Concepts Learned
* Subnetting a VNet into separate tiers and accounting for Azure-reserved subnet addresses
* Applying NSG rules by direction, protocol, port, source, and priority
* Associating NSGs and route tables with specific subnets
* Configuring user-defined routes with `VirtualAppliance` and `None` next-hop types
* Understanding that a UDR reference does not provision its next-hop appliance
* Understanding that NSGs filter traffic but do not provide hosts or SSH access
* Inspecting Terraform-managed resources with `terraform state list`

#### Screenshots

1. Terraform initialization  
![Terraform initialization](screenshots/init.png)

2. Format and validation  
![Terraform format and validation](screenshots/fmt_and_validate.png)

3. Terraform plan  
![Terraform plan](screenshots/plan.gif)

4. Terraform apply  
![Terraform apply](screenshots/apply1.png)
![Terraform apply details](screenshots/apply2.png)

5. Azure resources and network policy  
![Resource Group](screenshots/01_resource_group.png)
![VNet and subnets](screenshots/02_vnet_subnets.png)
![App NSG rules](screenshots/03_nsg_app_rules.png)
![App route table and UDRs](screenshots/04_route_table_udr.png)

6. Azure CLI verification  
![Subnet list from Azure CLI](screenshots/NSGs%20%26%20Route%20Tables.png)
![App NSG rules from Azure CLI](screenshots/NSG%20rules%20on%20nsg-app.png)
![User-defined routes from Azure CLI](screenshots/User-Defined%20Routes.png)

#### Outcome
Configured and verified a three-subnet Azure VNet, two subnet-associated NSGs, and an application-subnet route table using Terraform. The current Terraform state still tracks these resources; they have not been destroyed.


