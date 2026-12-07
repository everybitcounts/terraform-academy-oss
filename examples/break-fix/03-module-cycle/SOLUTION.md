# Walkthrough: module cycle

Give the database module the root `var.service` directly instead of feeding it `module.app.connection`. The app can then depend on the database name in one direction. The tests check both the default service and a second service name so a hardcoded connection will not pass. Run `python3 check.py 03 --solution` from the collection root.
