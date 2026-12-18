
import requests
import pandas as pd
from pathlib import Path
import time

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Six scheme codes provided in the internship assignment
SCHEME_CODES = {
    125497: "HDFC_Top_100_Direct_requested",
    119551: "SBI_Bluechip",
    120503: "ICICI_Bluechip",
    118632: "Nippon_Large_Cap",
    119092: "Axis_Bluechip",
    120841: "Kotak_Bluechip"
}


def fetch_nav():

    all_results = []

    print("=" * 65)
    print("MUTUAL FUND NAV DATA FETCH")
    print("=" * 65)

    for code, label in SCHEME_CODES.items():

        print(f"\nFetching scheme code: {code}")

        url = f"https://api.mfapi.in/mf/{code}"

        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()

            result = response.json()

            metadata = result.get("meta", {})
            records = result.get("data", [])

            if not records:
                print("No NAV records available.")
                continue

            df = pd.DataFrame(records)

            df["date"] = pd.to_datetime(
                df["date"], format="%d-%m-%Y", errors="coerce"
            )

            df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
            df["scheme_code"] = code
            df["scheme_name"] = metadata.get("scheme_name")
            df["fund_house"] = metadata.get("fund_house")

            filename = f"{code}_{label}_nav.csv"
            output_path = RAW_DIR / filename

            df.to_csv(output_path, index=False)

            actual_name = metadata.get("scheme_name", "Unknown")

            print("Actual scheme:", actual_name)
            print("Fund house:", metadata.get("fund_house"))
            print("NAV records:", len(df))
            print("Saved:", filename)

            all_results.append({
                "scheme_code": code,
                "requested_label": label,
                "actual_scheme_name": actual_name,
                "fund_house": metadata.get("fund_house"),
                "records": len(df),
                "status": "Success"
            })

        except Exception as error:
            print(f"Failed for {code}: {error}")

            all_results.append({
                "scheme_code": code,
                "requested_label": label,
                "actual_scheme_name": None,
                "fund_house": None,
                "records": 0,
                "status": f"Failed: {error}"
            })

        time.sleep(0.5)

    # Save fetch summary
    summary = pd.DataFrame(all_results)
    summary.to_csv(
        RAW_DIR / "nav_fetch_summary.csv",
        index=False
    )

    print("\n" + "=" * 65)
    print("FINAL NAV FETCH SUMMARY")
    print("=" * 65)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    fetch_nav()
