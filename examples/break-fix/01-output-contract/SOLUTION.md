# Walkthrough: output contract

Change the `queue_name` output prefix from `tasks-` to `orders-`. Leave stage validation unchanged. The production test checks the exact output; the second test expects invalid stage input to be rejected. Run `python3 check.py 01 --solution` from the collection root to verify the reference fix.
