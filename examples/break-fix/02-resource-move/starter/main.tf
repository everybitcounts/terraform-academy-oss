resource "terraform_data" "worker" {
  for_each = toset(["orders"])
  input    = each.key
}
