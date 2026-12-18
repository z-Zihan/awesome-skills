#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_paths: preflight write-target validation for approval-gated agents.

In environments where writes outside approved workspace roots trigger a human
approval prompt (and unattended runs then stall until timeout), plan write
targets first. This tool checks candidate paths against allowed roots.

Usage:
  check_paths.py --root /path/to/workspace --path p1 [--path p2 ...]
  (--root is repeatable; relative paths are resolved against the first root)

Exit codes: 0 = all targets inside allowed roots, 1 = at least one outside
(these would trigger approval), 2 = usage error.
"""
import argparse
import os
import sys


def main():
    ap = argparse.ArgumentParser(description="validate write targets against allowed roots")
    ap.add_argument("--root", action="append", required=True,
                    help="allowed root; repeatable")
    ap.add_argument("--path", action="append", required=True,
                    help="candidate write target; repeatable")
    a = ap.parse_args()

    roots = [os.path.abspath(r) for r in a.root]
    bad = []
    for p in a.path:
        ap_abs = p if os.path.isabs(p) else os.path.join(roots[0], p)
        ap_abs = os.path.abspath(ap_abs)
        if any(ap_abs == r or ap_abs.startswith(r + os.sep) for r in roots):
            status = "OK   "
        else:
            status = "OUTSIDE"
            bad.append(ap_abs)
        print("%s  %s" % (status, ap_abs))
    if bad:
        print("\nVERDICT: %d target(s) outside allowed roots — writing them would"
              " trigger a human approval prompt. Redirect to a workspace-relative"
              " path (e.g. a .tmp/ directory under the workspace root)." % len(bad))
        sys.exit(1)
    print("VERDICT: all targets inside allowed roots.")
    sys.exit(0)


if __name__ == "__main__":
    main()
