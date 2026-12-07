run "production_name_is_stable" {
  command = plan

  variables {
    stage = "production"
  }

  assert {
    condition     = output.queue_name == "orders-production"
    error_message = "Queue name contract changed."
  }
}

run "reject_unknown_stage" {
  command = plan

  variables {
    stage = "unknown"
  }

  expect_failures = [var.stage]
}
