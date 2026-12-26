### Day 30 – Terraform Providers and Resources

#### Objective
Use multiple Terraform providers, read existing files with a data source, generate dynamic values, create an SSH keypair, and chain resources through implicit and explicit dependencies.

#### Lab Environment
| Component | Technology |
| :--- | :--- |
| Host OS | CachyOS |
| IaC Tool | Terraform |
| Providers | `hashicorp/local` 2.9.1 (`~> 2.5`), `hashicorp/random` 3.9.1 (`~> 3.6`), `hashicorp/tls` 4.4.2 (`~> 4.0`) |
| State Backend | Local (`terraform.tfstate`) |

#### Project Structure
```text
day-30/
├── providers.tf                   # Terraform and provider version requirements
├── main.tf                        # Data source, resources, dependencies, and outputs
├── templates/
│   └── banner.txt                 # Static banner content read via local_file
├── .terraform.lock.hcl            # Locked provider versions and checksums
├── .terraform/                    # Downloaded provider plugins (ignored)
├── terraform.tfstate              # Current state snapshot (ignored)
├── terraform.tfstate.backup       # Previous state snapshot (ignored)
├── output/
│   ├── netdevops_ed25519.pub      # Generated SSH public key (ignored)
│   └── site-74e0.cfg              # Generated router configuration (ignored)
└── screenshots/
    ├── init.png                   # Provider initialization
    ├── syntax_check.png           # Format and validation
    ├── plan.png                   # Planned infrastructure changes
    └── apply.png                  # Applied infrastructure changes
```

#### Practical Exercises
* Declared Terraform and provider requirements in `providers.tf`, then initialized all three providers with `terraform init`.
* Used the read-only `data "local_file" "banner"` source to read `templates/banner.txt` without managing that template as a Terraform resource.
* Generated a random two-byte site ID and a Loopback0 octet with `random_id` and `random_integer`.
* Created an ED25519 SSH keypair with `tls_private_key`; the public key was written to `output/netdevops_ed25519.pub`.
* Used implicit dependencies in `local_file.router_config` by referencing provider and data source attributes.
* Added an explicit `depends_on = [local_file.ssh_pub_key]` dependency so the public-key file was created before the router configuration.
* Verified the generated site ID `74e0`, Loopback0 address `10.255.0.209/32`, state entries, and output paths.

#### Commands Run

Run the following commands from inside `day-30/`:

```bash
# 1. Initialize providers and update the dependency lock file
terraform init

# 2. Format and validate the configuration
terraform fmt
terraform validate

# 3. Preview and apply changes
terraform plan
terraform apply

# 4. Inspect state and output values
terraform state list
terraform output

# 5. Review generated files
cat output/site-*.cfg
cat output/netdevops_ed25519.pub
```

#### Verification

The state contains the following resources and data source:

```text
data.local_file.banner
local_file.router_config
local_file.ssh_pub_key
random_id.site_code
random_integer.loopback_octet
tls_private_key.netdevops_ssh
```

Verified outputs:

```text
generated_config_file = "./output/site-74e0.cfg"
site_id               = "74e0"
ssh_pubkey_path       = "./output/netdevops_ed25519.pub"
```

The generated configuration contains hostname `edge-74e0`, the MOTD banner from `templates/banner.txt`, and Loopback0 address `10.255.0.209/32`.

#### Key Concepts Learned
* Separating provider requirements and provider configuration with `providers.tf`
* Pinning provider versions and constraints with `.terraform.lock.hcl`
* Reading existing files with data sources without managing their lifecycle
* Generating deterministic Terraform state objects with random and TLS providers
* Chaining resources through implicit attribute references and explicit `depends_on`
* Inspecting state and outputs with `terraform state list` and `terraform output`
* Keeping provider binaries and state files out of Git

#### Screenshots

1. Terraform Initialization  
![Terraform Initialization](screenshots/init.png)

2. Format and Syntax Validation  
![Format and Syntax Validation](screenshots/syntax_check.png)

3. Terraform Plan  
![Terraform Plan](screenshots/plan.png)

4. Terraform Apply  
![Terraform Apply](screenshots/apply.png)

#### Outcome
Completed a multi-provider Terraform lab on CachyOS that generated a random router identity, Loopback0 address, MOTD banner configuration, and ED25519 public key with full dependency and local-state tracking.


