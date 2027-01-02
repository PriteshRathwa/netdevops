### Day 33 – Terraform-Based Hub-and-Spoke Network

#### Objective
Use Terraform to deploy a multi-file Azure Hub-and-Spoke network with a hub VNet, production and development spokes, bidirectional hub-to-spoke peerings, subnet NSGs, and user-defined routes.

#### Lab Environment
| Component | Technology |
| :--- | :--- |
| Host OS | CachyOS |
| IaC Tool | Terraform (`>= 1.5`) |
| Cloud Provider | Microsoft Azure |
| Provider | `hashicorp/azurerm` 4.81.0 (`~> 4.0`) |
| Region | `centralindia` |
| State Backend | Local Terraform state |

#### Architecture
| Component | Resource Name | CIDR / Configuration |
| :--- | :--- | :--- |
| Resource Group | `rg-netdevops-day33` | `centralindia` |
| Hub VNet | `vnet-hub-day33` | `10.100.0.0/16` |
| Hub firewall subnet | `snet-firewall` | `10.100.0.0/24`; route next-hop IP `10.100.0.4` is referenced but no appliance is created |
| Hub management subnet | `snet-mgmt` | `10.100.1.0/24`, associated with `nsg-hub-mgmt` |
| Production spoke | `vnet-spoke-prod-day33` | `10.101.0.0/16`; app subnet `10.101.1.0/24` |
| Development spoke | `vnet-spoke-dev-day33` | `10.102.0.0/16`; app subnet `10.102.1.0/24` |
| Peerings | Hub ↔ Prod and Hub ↔ Dev | Four directional peering resources; no direct Prod ↔ Dev peering |
| Production route table | `rt-spoke-prod` | Routes `10.102.0.0/16` and `0.0.0.0/0` to `10.100.0.4` |
| Development route table | `rt-spoke-dev` | Route `10.101.0.0/16` to `10.100.0.4` |

The route tables point to `10.100.0.4` as a virtual appliance next hop, but this lab does not provision an Azure Firewall, NVA, or VM at that address. The UDRs therefore model the intended routing design; forwarding through that next hop requires a real, reachable appliance and appropriate routing configuration.

#### Project Structure
```text
day-33/
├── providers.tf                   # Terraform and AzureRM provider requirements
├── hub.tf                         # Resource Group, hub VNet/subnets, and hub management NSG
├── spokes.tf                      # Prod/dev VNets, NSGs, subnets, and route tables
├── peering.tf                     # Bidirectional hub-to-spoke peerings
├── outputs.tf                     # VNet IDs and peering names
├── .terraform.lock.hcl            # Locked AzureRM provider version
├── .terraform/                    # Downloaded provider plugin (ignored)
├── terraform.tfstate              # Local state (ignored; currently has no resources)
└── screenshots/
    ├── init.png
    ├── fmt_validate.png
    ├── plan1.png
    ├── apply.gif
    ├── apply1.gif
    ├── apply.mp4
    ├── vnet_list.png
    └── azure_cli_verification.png
```

#### Practical Exercises
* Organized the Azure configuration across `providers.tf`, `hub.tf`, `spokes.tf`, `peering.tf`, and `outputs.tf`.
* Defined a hub VNet and dedicated firewall and management subnets, plus production and development spoke VNets and application subnets.
* Associated NSGs with the hub management subnet and both spoke application subnets.
* Configured four directional peering resources between the hub and the two spokes, with forwarded traffic enabled. No direct Prod-to-Dev peering is configured.
* Associated route tables with both spoke application subnets. The production table includes a default route and a route to the dev address space; the development table includes a route to the prod address space.
* Ran Terraform formatting, validation, planning, and apply, then checked VNet and peering information with Azure CLI.
* Ran `terraform destroy`. The local state currently lists no managed resources.

#### Security and Routing Notes
* `nsg-hub-mgmt` allows inbound SSH from the `Internet` service tag. That means the rule is not restricted to a trusted administrator IP range. Before using this configuration outside a disposable lab, replace the source with a trusted CIDR or remove the public SSH rule.
* Spoke SSH rules allow traffic sourced from the hub management subnet. The Terraform configuration does not create an SSH host, jumpbox, or VM.
* VNet peering is not transitive. Enabling forwarded traffic does not by itself provide hub transit; a configured forwarding appliance and suitable routes are required.
* The configured UDR next hop `10.100.0.4` is only a reference in the route tables, not a deployed firewall.

#### Commands Run

Run the commands from inside `day-33/`. Authenticate with Azure CLI and set the subscription ID in the current Fish shell:

```fish
az login
set -gx ARM_SUBSCRIPTION_ID (az account show --query id -o tsv)
```

Initialize and validate:

```bash
terraform init
terraform fmt -check
terraform validate
```

Create and apply a saved plan:

```bash
terraform plan -out=day33.tfplan
terraform apply day33.tfplan
```

Verify Azure resources:

```bash
az network vnet list \
  --resource-group rg-netdevops-day33 \
  --output table

az network vnet peering list \
  --resource-group rg-netdevops-day33 \
  --vnet-name vnet-hub-day33 \
  --query "[].{Name:name, State:peeringState, Forwarded:allowForwardedTraffic}" \
  --output table

az network route-table route list \
  --resource-group rg-netdevops-day33 \
  --route-table-name rt-spoke-prod \
  --output table
```

After verification, remove the Terraform-managed lab resources:

```bash
terraform destroy
```

Saved plan files can contain infrastructure details and should not be committed. Review them before sharing or storing them.

#### Key Concepts Learned
* Splitting Terraform resources into files by network function
* Hub-and-Spoke segmentation and the non-transitive nature of VNet peering
* Configuring both directions of each VNet peering
* Associating subnet-level NSGs and route tables
* Using UDRs to specify a virtual appliance next hop, while recognizing that a route does not create the appliance
* Creating and applying a saved Terraform plan
* Verifying Azure control-plane resources with Azure CLI and cleaning them up with `terraform destroy`

#### Screenshots

1. Terraform initialization  
![Terraform initialization](screenshots/init.png)

2. Format and validation  
![Terraform format and validation](screenshots/fmt_validate.png)

3. Terraform plan  
![Terraform plan](screenshots/plan1.png)

4. Terraform apply  
![Terraform apply](screenshots/apply.gif)

5. Azure CLI Verification (VNets, Peerings & UDRs)
![Azure CLI Verification](screenshots/azure_cli_verification.png)


#### Outcome
Configured a multi-file Terraform Hub-and-Spoke Azure network with hub-to-spoke peerings, NSGs, and spoke route tables. The resources were destroyed after verification; the local Terraform state currently contains no managed resources. The route tables reference an NVA address, but an NVA itself is not part of this deployment.


