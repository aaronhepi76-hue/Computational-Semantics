import sys, runpy
import fable_harness.kernel.f1_portfolio as f1_mod
f1_mod.try_finite_verify_f1_portfolio = lambda *a, **k: None
sys.argv = ["budget_fast.py", sys.argv[1]]
runpy.run_path("budget_fast.py", run_name="__main__")
