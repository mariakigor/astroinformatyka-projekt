import pandas as pd
import numpy as np
from pathlib import Path


# PRZYGOTOWANIE DANYCH
PROJECT_ROOT = Path(__file__).resolve().parent
DATA_PATH = PROJECT_ROOT / "data" / "raw"
phot_dir = DATA_PATH / "phot" / "I"

phot_ids = {path.stem for path in phot_dir.glob("*.dat")}

ident = pd.read_csv(
    DATA_PATH / "ident.dat",
    sep=r"\s+",
    header=None,
    usecols=[0, 1],
    names=["id", "category"]
)

columns = [
    "id",
    "I_mag",
    "V_mag",
    "period",
    "epoch",
    "depth_primary",
    "depth_secondary"
]

ecl = pd.read_csv(
    DATA_PATH / "ecl.dat",
    sep=r"\s+",
    header=None,
    names=columns,
    na_values="-"
)

ell = pd.read_csv(
    DATA_PATH / "ell.dat",
    sep=r"\s+",
    header=None,
    names=columns,
    na_values="-"
)


parameters = pd.concat([ecl, ell], ignore_index=True)

stars = ident.merge(parameters, on="id", how="left")



valid_stars = stars[
    stars["period"].notna()
    & stars["epoch"].notna()
    & stars["id"].isin(phot_ids)
].copy()




# KRZYWA ZFAZOWANA
def get_phased_light_curve(star_id):
    star = valid_stars.loc[
        valid_stars["id"] == star_id
    ].iloc[0]

    light_curve = pd.read_csv(
        DATA_PATH / "phot" / "I" / f"{star_id}.dat",
        sep=r"\s+",
        header=None,
        names=["time", "magnitude", "error"]
    )

    light_curve = light_curve.replace(
        [np.inf, -np.inf], np.nan
    ).dropna(subset=["time", "magnitude"])

    period = star["period"]
    epoch = star["epoch"]

    light_curve["phase"] = (
        (light_curve["time"] - epoch) % period
    ) / period

    return light_curve.sort_values("phase")


# KRZYWA NIEZFAZOWANA
def get_unphased_light_curve(star_id):

    light_curve = pd.read_csv(
        phot_dir / f"{star_id}.dat",
        sep=r"\s+",
        header=None,
        names=["time", "magnitude", "error"]
    )

    light_curve = light_curve.dropna(
        subset=["time", "magnitude"]
    )

    time_min = light_curve["time"].min()
    time_max = light_curve["time"].max()

    if time_max == time_min:
        raise ValueError(f"Nieprawidłowy zakres czasu: {star_id}")

    light_curve["normalized_time"] = (
        (light_curve["time"] - time_min) /
        (time_max - time_min)
    )

    return light_curve.sort_values(
        "normalized_time"
    ).reset_index(drop=True)