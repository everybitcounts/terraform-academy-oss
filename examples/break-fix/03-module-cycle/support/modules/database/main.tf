variable "service" {
  type = string
}

output "name" {
  value = "${var.service}-db"
}
