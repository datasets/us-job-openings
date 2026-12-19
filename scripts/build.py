"""Build data/*.csv from the BLS JOLTS files in archive/.

Keeps seasonally adjusted, national, all-size-class series: total nonfarm (us-job-openings-monthly.csv) and each
JOLTS industry (us-job-openings-by-industry.csv). Levels are in thousands; rates are per cent of employment (job
openings rate: openings / (employment + openings)). Series ids: JT + S/U + industry(6) + state(2) + area(5) +
size class(2) + data element(2) + L/R.

    python3 scripts/build.py
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive"
FILES = ["jt.data.2.JobOpenings", "jt.data.3.Hires", "jt.data.4.TotalSeparations", "jt.data.5.Quits",
         "jt.data.6.LayoffsDischarges", "jt.data.8.UnemployedPerJobOpeningRatio"]
ELEMENTS = {"JO": "job_openings", "HI": "hires", "QU": "quits", "LD": "layoffs", "TS": "separations"}
COLS = [c for e in ELEMENTS.values() for c in (f"{e}_thousands", f"{e}_rate")]


def tsv(name):
    with open(ARCHIVE / name, newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            yield {k.strip(): (v or "").strip() for k, v in r.items()}


def main():
    industries = {r["industry_code"]: r["industry_text"] for r in tsv("jt.industry")}
    national, by_ind = {}, {}
    for name in FILES:
        for r in tsv(name):
            sid = r["series_id"]
            if sid[2] != "S" or sid[9:18] != "00" + "00000" + "00" or not r["period"].startswith("M") or r["period"] == "M13":
                continue
            if r["value"] in ("", "-"):
                continue
            ind, el, rl = sid[3:9], sid[18:20], sid[20]
            date = f"{r['year']}-{r['period'][1:]}-01"
            row = by_ind.setdefault((ind, date), {"date": date, "industry_code": ind, "industry": industries[ind],
                                                    "preliminary": "false"})
            if el == "UO":
                row["unemployed_per_opening"] = r["value"]
            elif el in ELEMENTS:
                row[f"{ELEMENTS[el]}_{'thousands' if rl == 'L' else 'rate'}"] = r["value"]
            else:
                continue
            if "P" in r["footnote_codes"]:
                row["preliminary"] = "true"
    out = ROOT / "data"
    out.mkdir(exist_ok=True)
    nat = [dict((k, v) for k, v in r.items() if k not in ("industry_code", "industry"))
           for (ind, _), r in sorted(by_ind.items(), key=lambda t: t[0][1]) if ind == "000000"]
    ind_rows = [r for (ind, _), r in sorted(by_ind.items()) if ind != "000000"]
    for r in ind_rows:
        r.pop("unemployed_per_opening", None)
    write(out / "us-job-openings-monthly.csv", ["date"] + COLS + ["unemployed_per_opening", "preliminary"], nat)
    write(out / "us-job-openings-by-industry.csv", ["date", "industry_code", "industry"] + COLS + ["preliminary"], ind_rows)
    print(len(nat), "months to", nat[-1]["date"], "|", len(ind_rows), "industry-months,", len({r["industry_code"] for r in ind_rows}), "industries")


def write(path, fields, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n", restval="")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
