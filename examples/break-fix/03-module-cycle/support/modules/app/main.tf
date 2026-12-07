variable "service" {
  type = string
}

variable "database_name" {
  type = string
}

output "connection" {
  value = "${var.service}:${var.database_name}"
}
