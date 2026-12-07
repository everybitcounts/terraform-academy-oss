variable "stage" {
  type = string

  validation {
    condition     = contains(["sandbox", "production"], var.stage)
    error_message = "Stage must be sandbox or production."
  }
}

output "queue_name" {
  value = "orders-${var.stage}"
}
