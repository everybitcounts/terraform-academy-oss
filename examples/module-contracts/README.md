# Testing Terraform module contracts without cloud credentials

This original exercise teaches the difference between configuration validity and a module's behavioral contract. The root module accepts an environment and service name and returns a normalized name and tags. It declares no resources, remote backend, data sources, external providers or provisioners.

## Practice

Use a local copy of this example and Terraform 1.12 or newer within the declared version range. CI pins Terraform 1.12.2 for reproducibility.

```sh
terraform fmt -check -recursive
terraform init -backend=false -input=false
terraform validate
terraform test
```

Run from this directory. The four planned tests check a development name and tags, a production name, and expected validation failures for invalid environment and service inputs. No cloud credentials or deployment are required. CI records actual execution separately; expected outcomes in this guide are not test results.

For an optional learning exercise, add a new valid service case and its expected name and tags. Then change the naming expression in a disposable local copy and observe whether the corresponding test detects the broken contract.

## What this proves

A passing result demonstrates the declared assertions and input validation behavior for the selected Terraform version and inputs. It does not prove live cloud availability, IAM behavior, provider compatibility, production readiness or certification readiness. Those require their own controlled tests.

## Sources and further learning

- [Terraform test language](https://developer.hashicorp.com/terraform/language/tests)
- [Terraform validate](https://developer.hashicorp.com/terraform/cli/commands/validate)
- [Terraform test command](https://developer.hashicorp.com/terraform/cli/commands/test)
- [Terraform Academy public learning guides](https://www.terraformacademy.app/max/guides/)

This standalone educational example is distinct from the browser lab simulator.
