terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

resource "local_file" "router_note" {
  filename = "${path.module}/output/router-inventory.txt"
  content  = <<-EOT
    device: cat8000v-0
    role: wan-edge
    managed_by: terraform
  EOT
}

output "file_path" {
  value = local_file.router_note.filename
}
