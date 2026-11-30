terraform {
  required_version = ">= 1.12.0, < 2.0.0"
}

variable "environment" {
  type = string
  validation {
    condition     = contains(["dev", "test", "prod"], var.environment)
    error_message = "Environment must be dev, test, or prod."
  }
}

variable "service" {
  type = string
  validation {
    condition     = can(regex("^[a-z][a-z0-9-]{1,23}$", var.service))
    error_message = "Use 2 to 24 lowercase letters, digits or hyphens, starting with a letter."
  }
}

locals {
  name = "${var.environment}-${var.service}"
  tags = {
    Environment = var.environment
    Service     = var.service
    ManagedBy   = "Terraform"
  }
}

output "name" {
  value = local.name
}

output "tags" {
  value = tomap(local.tags)
}
