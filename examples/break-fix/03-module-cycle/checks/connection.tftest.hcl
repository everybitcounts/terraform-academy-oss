run "default_service" {
  command = plan

  assert {
    condition     = output.connection == "catalog:catalog-db"
    error_message = "The default service connection changed."
  }
}

run "another_service" {
  command = plan

  variables {
    service = "billing"
  }

  assert {
    condition     = output.connection == "billing:billing-db"
    error_message = "The connection must be derived from the root service variable."
  }
}
