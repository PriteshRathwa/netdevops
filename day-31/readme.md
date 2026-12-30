### Day 31 – Azure Virtual Networks

#### Objective
Provision Azure networking infrastructure with Terraform, including a Resource Group and a Virtual Network (VNet) in Central India.

#### Lab Environment
| Component | Technology |
| :--- | :--- |
| Host OS | CachyOS |
| Shell | Fish |
| IaC Tool | Terraform (`>= 1.5`) |
| Cloud Platform | Microsoft Azure |
| Region | `centralindia` |
| Provider | `hashicorp/azurerm` 4.81.0 (`~> 4.0`) |
| CLI Tool | Azure CLI (`az`) |

#### Project Structure
```text
day-31/
├── providers.tf                   # Terraform and azurerm provider configuration
├── main.tf                        # Resource Group, VNet, tags, and outputs
├── .terraform.lock.hcl            # Locked provider version and checksums
├── .terraform/                    # Downloaded provider plugin (ignored)
├── terraform.tfstate              # Current state snapshot (ignored)
└── screenshots/
```

#### Practical Exercises
* Installed Azure CLI and authenticated with `az login` on CachyOS.
* Exported the Azure subscription ID for the Terraform provider through `ARM_SUBSCRIPTION_ID` instead of storing a subscription ID in source files.
* Configured the `hashicorp/azurerm` provider in `providers.tf` with Terraform requirements and the `features {}` provider block.
* Created Resource Group `rg-netdevops-day31` in `centralindia` with environment, owner, and day tags.
* Created VNet `vnet-netdevops-campus` with address space `10.31.0.0/16`.
* Added Terraform outputs for the Resource Group name, VNet resource ID, and VNet address space.
* Verified the two resources in Terraform state and against Azure.

#### Commands Run

Run the following commands from inside `day-31/`:

```bash
# Authenticate and set the subscription for this shell (Fish)
az login
set -gx ARM_SUBSCRIPTION_ID (az account show --query id -o tsv)

# Initialize and validate Terraform
terraform init
terraform fmt
terraform validate

# Preview and apply Azure resources
terraform plan
terraform apply

# Inspect Terraform state and outputs
terraform state list
terraform output

# Verify the live VNet with Azure CLI
az network vnet show \
  --resource-group rg-netdevops-day31 \
  --name vnet-netdevops-campus \
  --output table
```

#### Managed Resources

```text
azurerm_resource_group.netdevops_rg
azurerm_virtual_network.campus_vnet
```

Configured Resource Group:

```text
Name:     rg-netdevops-day31
Location: centralindia
Tags:     environment=lab, managed_by=terraform, day=31
```

Configured VNet:

```text
Name:          vnet-netdevops-campus
Address space: 10.31.0.0/16
Resource group: rg-netdevops-day31
Location:       centralindia
```

The VNet resource ID is stored in Terraform state under the `vnet_id` output and follows this Azure resource path:

```text
/subscriptions/<subscription-id>/resourceGroups/rg-netdevops-day31/providers/Microsoft.Network/virtualNetworks/vnet-netdevops-campus
```

#### Key Concepts Learned
* Mapping Azure infrastructure concepts to Terraform resources
* Resource Groups as Azure resource containers and lifecycle boundaries
* VNets as isolated Azure virtual network routing domains
* Using Azure CLI authentication with the AzureRM provider
* Passing Azure Resource Group attributes into a dependent VNet through resource references
* Verifying Terraform state through both state inspection and Azure CLI
* Keeping provider binaries and Terraform state files out of Git

#### Screenshots

1. Terraform Initialization  
![Terraform Initialization](screenshots/init.png)

2. Terraform Format and Validation  
![Terraform Format and Validation](screenshots/fmt&validate.png)

3. Terraform Plan  
![Terraform Plan 1](screenshots/plan1.png)
![Terraform Plan 2](screenshots/plan2.png)

4. Terraform Apply  
![Terraform Apply 1](screenshots/apply1.png)
![Terraform Apply 2](screenshots/apply2.png)

5. Azure Verification  
![Azure CLI Verification](screenshots/verification.png)
![Azure Portal](screenshots/azure_portal.png)

#### Outcome
Provisioned and verified an Azure Resource Group and VNet in `centralindia` using Terraform. The VNet `vnet-netdevops-campus` uses address space `10.31.0.0/16` and is managed with Terraform state.


