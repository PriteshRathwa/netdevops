### Day 29 – Terraform Fundamentals and State

#### Objective
Learn Infrastructure as Code (IaC) fundamentals with Terraform, understand the declarative workflow (`init`, `plan`, `apply`, `destroy`), and observe how Terraform tracks infrastructure state and detects configuration drift using `terraform.tfstate`.

#### Lab Environment
| Component | Technology |
| :--- | :--- |
| Host OS | CachyOS |
| IaC Tool | Terraform |
| Provider | `hashicorp/local` 2.9.1 (`~> 2.5` constraint) |
| State Backend | Local (`terraform.tfstate`) |

#### Project Structure
```text
day-29/
├── main.tf                        # Desired-state HCL configuration
├── .terraform.lock.hcl            # Provider dependency lock file (committed)
├── .terraform/                    # Downloaded provider plugins (ignored via ../.gitignore)
├── terraform.tfstate              # Current state snapshot (ignored via ../.gitignore)
├── output/
│   └── router-inventory.txt       # Managed local file resource (ignored via ../.gitignore)
└── screenshots/
    ├── init.png                   # Terraform initialization output
    └── apply.png                  # Terraform apply output
```

#### Practical Exercises
* Installed Terraform on CachyOS and initialized the working directory with `terraform init`, selecting the `hashicorp/local` provider and locking version 2.9.1 in `.terraform.lock.hcl`.
* Defined a `local_file` resource named `router_note` and an output named `file_path` in `main.tf` to manage `output/router-inventory.txt`.
* Ran `terraform plan` and `terraform apply` to create the managed file and generate `terraform.tfstate`.
* Verified drift detection by deleting `output/router-inventory.txt` manually and confirming that Terraform detected the missing resource and recreated it.
* Modified the inventory role from `edge` to `wan-edge` in `main.tf` and reapplied the configuration to update the managed file.
* Updated the parent repository `.gitignore` to exclude `.terraform/`, `*.tfstate`, `*.tfstate.*`, and `day-29/output/` so provider binaries and state files are not committed.

#### Commands Run

Run the following commands from inside `day-29/`:

```bash
# 1. Initialize working directory and download provider
terraform init

# 2. Preview changes against current state
terraform plan

# 3. Apply configuration and generate terraform.tfstate
terraform apply

# 4. Tear down managed resources (optional)
terraform destroy
```

#### Key Concepts Learned
* Declarative versus imperative infrastructure management using HCL
* Terraform lifecycle: `init` → `plan` → `apply` → `destroy`
* How `terraform.tfstate` maps configuration resources to real-world objects
* Drift detection and recreation of missing managed files
* Git hygiene for Terraform projects: commit `.terraform.lock.hcl`, but ignore provider binaries and state files

#### Screenshots

1. Terraform Initialization (screenshots/init.png)
![Terraform Initialization](screenshots/init.png)

2. Terraform Apply (screenshots/apply.png)
![Terraform Apply](screenshots/apply.png)

#### Outcome
Completed the local Terraform state lab, verified managed-file creation and drift detection, and configured repository `.gitignore` rules for safe IaC version control.


