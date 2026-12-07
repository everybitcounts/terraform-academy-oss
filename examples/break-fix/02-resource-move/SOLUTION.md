# Walkthrough: resource move

Add a `moved` block from `terraform_data.worker` to `terraform_data.worker["orders"]`. The checker looks for the old address in the new object's `previous_address` and requires no create, delete, or update actions. Keeping the move in configuration shares the migration with everyone using the module. Run `python3 check.py 02 --solution` from the collection root.
