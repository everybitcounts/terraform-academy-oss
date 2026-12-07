# 03: Two modules depend on each other

The app needs the database name. A change made the database name depend on the app's connection string. Terraform now reports a dependency cycle.

**Your task:** break the cycle in `starter/main.tf` without removing either module or hardcoding the final connection string. Both modules should derive the service identity from the shared root input. Run `python3 check.py 03` from the collection root.

**Hint:** Follow the app connection output back to its database input. Which value was already available before either module ran?

[Walkthrough](SOLUTION.md)
