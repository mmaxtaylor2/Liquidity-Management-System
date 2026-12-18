import pandas as pd


def to_usd(bank_df: pd.DataFrame, fx_path) -> pd.DataFrame:
    """Add a balance_usd column by converting each account at its currency's USD rate.

    Raises an error if an account's currency has no rate, so a new currency
    can never be summed into USD cash at face value.
    """
    fx = pd.read_csv(fx_path).set_index("currency")["usd_per_unit"]
    missing = set(bank_df["currency"]) - set(fx.index)
    if missing:
        raise ValueError(f"No FX rate for: {', '.join(sorted(missing))}. Add it to data/fx_rates.csv")
    out = bank_df.copy()
    out["balance_usd"] = out["balance"] * out["currency"].map(fx)
    return out
