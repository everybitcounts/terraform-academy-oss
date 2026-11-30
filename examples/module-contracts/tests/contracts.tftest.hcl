run "development_name_and_tags" {
  command = plan

  variables {
    environment = "dev"
    service     = "catalog"
  }

  assert {
    condition     = output.name == "dev-catalog"
    error_message = "The module must prefix the service name with its environment."
  }

  assert {
    condition = output.tags == tomap({
      Environment = "dev"
      Service     = "catalog"
      ManagedBy   = "Terraform"
    })
    error_message = "The module must return the agreed tag contract."
  }
}

run "production_name" {
  command = plan

  variables {
    environment = "prod"
    service     = "api"
  }

  assert {
    condition     = output.name == "prod-api"
    error_message = "Production names must include the production prefix."
  }
}

run "reject_unknown_environment" {
  command = plan

  variables {
    environment = "unknown"
    service     = "catalog"
  }

  expect_failures = [var.environment]
}

run "reject_invalid_service" {
  command = plan

  variables {
    environment = "test"
    service     = "Bad Name"
  }

  expect_failures = [var.service]
}
