"""Pytest settings for the constructor bridge's fixture tests: nothing under fixtures/ is collected (the brought-in
files include the round 4 build's test_m1.py, which runs on import; the M1 fixture code is run by test_m1.py)."""

collect_ignore_glob = ["fixtures/*"]
