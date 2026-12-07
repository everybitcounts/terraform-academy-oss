# 01: A green validation, a broken output

A consumer expects the production queue name to be `orders-production`. A refactor changed the prefix. The module is valid HCL, but its output is a public contract.

**Your task:** restore the expected output in `starter/main.tf` and keep the stage validation intact. From the lab collection root run `python3 check.py 01`. Do not change the tests.

**Hint:** `terraform validate` checks the configuration, not whether an output still has the value callers expect for a given input.

[Walkthrough](SOLUTION.md)
