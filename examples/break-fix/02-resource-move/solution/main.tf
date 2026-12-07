resource "terraform_data" "worker" {
  for_each = toset(["orders"])
  input    = each.key
}

moved {
  from = terraform_data.worker
  to   = terraform_data.worker["orders"]
}
