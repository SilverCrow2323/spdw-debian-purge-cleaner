# Recursive Deletion Inspection Failure Policy

SPDW Purge must never interpret an incomplete filesystem inspection as proof that a directory is safe to remove.

The recursive mount-boundary scan now fails closed when it cannot enumerate a directory or stat one of its entries. A permission or I/O error therefore blocks deletion just like a detected nested mount point. The target is left intact and the refusal is recorded through the existing audit path.

This deliberately prefers a false-positive refusal over crossing an unknown filesystem boundary. Users must resolve the inspection error and retry; the tool does not silently skip an unreadable subtree and continue deleting its parent.

Host regressions simulate an inaccessible directory and verify that both the safety predicate and the deletion primitive refuse the operation. They do not execute privileged deletion on a real mounted volume.
