# Finite verification

Use Python 3.10 or later with NumPy. In the repository root run

```sh
python3 verification/verify.py
```

The script checks the complex phase convention and probe powers, integrates a two-mode posterior update, and checks the rounded batch sizes against the cost bound. A successful run ends with `OK`. The assertions in [the script](verify.py) apply to the displayed finite cases. The general statements require the [proof](../science/result.md).
