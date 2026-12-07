# 02: A refactor would replace a working resource

The original configuration declared `terraform_data.worker`. The refactor changed it to `terraform_data.worker["orders"]` by switching to `for_each`. The object itself should not change.

**Your task:** make Terraform recognize the address change as a move without changing the input or new address. Edit `starter/main.tf` and run `python3 check.py 02` from the collection root. The checker creates local state from `seed/`, then looks at the plan for your edit without applying it.

**Hint:** Terraform treats addresses as identities. How can a configuration record an address change for everyone who uses it?

[Walkthrough](SOLUTION.md)
