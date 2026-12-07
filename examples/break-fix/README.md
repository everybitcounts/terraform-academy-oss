# Terraform Break/Fix Labs

**The plan is wrong. Fix the configuration without changing the checks.**

Three short incidents for practicing Terraform troubleshooting in the real CLI. Fork this repository or copy this directory for a team exercise. No cloud account, credentials, provider downloads, or Terraform Academy login are needed. These labs do not contact or provision cloud services.

## Try it

Use Terraform 1.12.2 (the tested version) and Python 3.9+ on your PATH. From this directory:

```sh
python3 check.py 01
```

An untouched starter exits nonzero on purpose. Read the incident, edit that lab's `starter/` directory, and rerun the same command. The checker copies each fixture into a fresh temporary directory before running Terraform. For lab 02 it applies **only** the included seed, which uses Terraform's built-in `terraform_data` to create disposable local state. It never applies the learner's configuration.

| Lab | Incident | What the check protects |
| --- | --- | --- |
| [01: Output contract](01-output-contract/) | A refactor changed a production queue name | The agreed output value and rejection of invalid input |
| [02: Resource move](02-resource-move/) | A `for_each` refactor plans to delete and recreate something | The original object moves to the new address with no resource changes |
| [03: Module cycle](03-module-cycle/) | Two modules depend on each other | An acyclic graph that still produces the expected connection string |

For maintainers: `python3 check.py all --baseline` verifies that each starter fails for the intended reason. `python3 check.py all --solution` verifies all reference fixes. Without a flag, `all` checks your starter edits. On Windows, use `py -3` if `python3` isn't available. For a different Terraform binary, set the `TERRAFORM_BIN` environment variable.

If you add a lab, keep its starter, check, and walkthrough separate. A new lab should prove both that the starter fails for the right reason and that the intended fix passes. More [free Terraform study resources](https://www.terraformacademy.app/max/guides/).
