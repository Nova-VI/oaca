terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0.0"
    }
  }
}

provider "docker" {}

# Create a isolated virtual network for OACA infrastructure
resource "docker_network" "oaca_network" {
  name = "oaca-network"
}

# Provision the OACA Target Deployment Environment
resource "docker_container" "oaca_server" {
  name  = "oaca-target-server"
  image = "ubuntu:22.04"
  must_run = true
  command = ["tail", "-f", "/dev/null"]

  networks_advanced {
    name = docker_network.oaca_network.name
  }

  ports {
    internal = 8000
    external = 8000
  }
}

# Output the server name
output "server_name" {
  value       = docker_container.oaca_server.name
  description = "The name of the provisioned target server"
}