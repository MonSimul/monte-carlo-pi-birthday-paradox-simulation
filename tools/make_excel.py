import json
import math
from pathlib import Path

import xlsxwriter

ROOT: Path = Path(__file__).parent.parent  # the proj root

# Colours: green is the accent, everything else is neutral.
INK: str = "#1c2526"
MUTED: str = "#6b7477"
RULE: str = "#e3e6e3"
GREY: str = "#8a9296"
GREEN: str = "#1f9d55"
GREEN_DK: str = "#14653a"
GREEN_LT: str = "#dff3e6"
GREEN_MID: str = "#a9dcbc"

RUNS: int = 10
COLUMNS: str = "BCDE"  # one column per N

with open(ROOT / "archery_results.json", encoding="utf-8") as file:
    archery: dict = json.load(file)

with open(ROOT / "birthday_results.json", encoding="utf-8") as file:
    birthday: dict = json.load(file)

workbook = xlsxwriter.Workbook(ROOT / "PUSL2018_Simulation_Results.xlsx")
workbook.set_properties({"title": "PUSL2018 Coursework C1 - simulation results"})


def style(**properties):
    base: dict = {"font_name": "Calibri", "font_size": 11, "font_color": INK, "valign": "vcenter"}
    base.update(properties)
    return workbook.add_format(base)


def number(pattern: str, key: bool = False):
    properties: dict = {"num_format": pattern, "align": "right", "bottom": 1, "bottom_color": RULE}
    if key:
        properties.update({"bold": True, "bg_color": GREEN_LT})
    return style(**properties)


TITLE = style(font_size=18, bold=True)
SUBTITLE = style(font_color=MUTED)
SECTION = style(bold=True, font_color="#ffffff", bg_color=GREEN_DK, indent=1)
HEADER = style(bold=True, bg_color=GREEN_LT, bottom=2, bottom_color=GREEN, align="right")
HEADER_LEFT = style(bold=True, bg_color=GREEN_LT, bottom=2, bottom_color=GREEN)
HEADER_N = style(bold=True, bg_color=GREEN_LT, bottom=2, bottom_color=GREEN, align="right",
                 num_format='"N = "#,##0')
LABEL = style(bottom=1, bottom_color=RULE)
LABEL_KEY = style(bottom=1, bottom_color=RULE, bold=True, bg_color=GREEN_LT)
NOTE = style(font_color=MUTED, italic=True, indent=1)
INDEX = style(bottom=1, bottom_color=RULE, align="left", num_format="0")

INTEGER = number("#,##0")
INTEGER_KEY = number("#,##0", key=True)
SIX = number("0.000000")
SIX_KEY = number("0.000000", key=True)
FOUR = number("0.0000")
TWO = number("0.00")
TWO_KEY = number("0.00", key=True)
PLAIN = number("General")
SCIENTIFIC = number("0.000000E+00")
TEXT = number("@")


def new_sheet(name: str, title: str, subtitle: str, label_width: int):
    sheet = workbook.add_worksheet(name)
    sheet.hide_gridlines(2)
    sheet.set_tab_color(GREEN)
    sheet.set_default_row(18)
    sheet.set_column("A:A", label_width)
    sheet.set_row(0, 32)
    sheet.write("A1", title, TITLE)
    sheet.write("A2", subtitle, SUBTITLE)
    sheet.set_landscape()
    sheet.set_paper(9)  # A4
    sheet.fit_to_pages(1, 0)
    return sheet


def section(sheet, row: int, last_column: str, text: str) -> None:
    sheet.set_row(row - 1, 22)
    sheet.merge_range(f"A{row}:{last_column}{row}", text, SECTION)


def font(size: int = 10, colour: str = INK, bold: bool = False) -> dict:
    return {"name": "Calibri", "size": size, "color": colour, "bold": bold}


def style_chart(chart, title: str, x_name: str, y_name: str, x_axis: dict, y_axis: dict) -> None:
    axis: dict = {
        "name_font": font(10, MUTED),
        "num_font": font(10, MUTED),
        "line": {"color": GREY, "width": 0.75},
        "major_tick_mark": "none",
        "minor_tick_mark": "none",
    }
    chart.set_title({"name": title, "name_font": font(13, INK, bold=True), "overlay": False})
    chart.set_x_axis({**axis, "name": x_name, "major_gridlines": {"visible": False}, **x_axis})
    chart.set_y_axis({**axis, "name": y_name,
                      "major_gridlines": {"visible": True, "line": {"color": RULE, "width": 0.75}},
                      **y_axis})
    chart.set_chartarea({"border": {"none": True}, "fill": {"color": "#ffffff"}})
    chart.set_plotarea({"border": {"none": True}, "fill": {"color": "#ffffff"}})


# Task 1 (two sheets)
def archery_sheet(name: str, title: str, experiment: dict) -> None:
    rows: list[dict] = experiment["rows"]
    radius: float = experiment["radius"]
    sheet = new_sheet(
        name, title,
        f"Task 1. Seed {archery['seed']}, {RUNS} runs for each N.",
        label_width=36,
    )
    sheet.set_column("B:E", 15)

    # Row numbers
    hits_head, hits_first = 25, 26
    p_head, p_first = 38, 39
    est_head, est_first = 51, 52
    rnd_head, rnd_first = 64, 65

    # model
    section(sheet, 4, "E", "Model")
    sheet.write("A5", "Target radius r (m)", LABEL)
    sheet.write("B5", radius, PLAIN)
    sheet.write("A6", "Backboard area (m²)", LABEL)
    sheet.write("B6", 4, PLAIN)
    sheet.write("C6", "square of side 2 m", NOTE)
    sheet.write("A7", "Multiplier k = area / r²", LABEL)
    sheet.write_formula("B7", "=B6/B5^2", PLAIN, 4 / radius ** 2)
    sheet.write("C7", "π ≈ k × hits / N", NOTE)
    sheet.write("A8", "Exact P(hit) = π r² / area", LABEL)
    sheet.write_formula("B8", "=PI()*B5^2/B6", SIX, math.pi * radius ** 2 / 4)
    sheet.write("A9", "Exact π", LABEL)
    sheet.write_formula("B9", "=PI()", SIX, math.pi)

    # summary
    section(sheet, 11, "E", f"Summary of the {RUNS} runs")
    sheet.write("A12", "Statistic", HEADER_LEFT)
    labels: list[tuple[int, str, bool]] = [
        (13, "Mean of the estimates of π", True),
        (14, "Mode (estimates rounded to 2 d.p.)", True),
        (15, "Median", False),
        (16, "Standard deviation", False),
        (17, "Minimum", False),
        (18, "Maximum", False),
        (19, "Exact π", False),
        (20, "|mean − π|", False),
        (21, "Mean of the estimated P(hit)", False),
        (22, "Exact P(hit)", False),
    ]
    for row_number, text, key in labels:
        sheet.write(f"A{row_number}", text, LABEL_KEY if key else LABEL)

    # the four blocks of ten runs
    blocks: list[tuple[int, int, str]] = [
        (hits_head, hits_first, "1. Hits out of N arrows (program output)"),
        (p_head, p_first, "2. Estimated P(hit) = hits / N"),
        (est_head, est_first, "3. Estimated π = k × estimated P(hit)"),
        (rnd_head, rnd_first, "4. Estimated π rounded to 2 decimal places (used for the mode)"),
    ]
    for head, first, text in blocks:
        section(sheet, head - 1, "E", text)
        sheet.write(f"A{head}", "Run", HEADER_LEFT)
        for run in range(RUNS):
            sheet.write(f"A{first + run}", run + 1, INDEX)

    for column, row in zip(COLUMNS, rows):
        n: int = row["n"]
        estimates: list[float] = row["pi_est"]

        # N is typed once (above the hits); every other header refers to it.
        sheet.write(f"{column}{hits_head}", n, HEADER_N)
        for head in (12, p_head, est_head, rnd_head):
            sheet.write_formula(f"{column}{head}", f"={column}{hits_head}", HEADER_N, n)

        for run in range(RUNS):
            hits_cell: str = f"{column}{hits_first + run}"
            p_cell: str = f"{column}{p_first + run}"
            est_cell: str = f"{column}{est_first + run}"
            sheet.write(hits_cell, row["hits"][run], INTEGER)
            sheet.write_formula(p_cell, f"={hits_cell}/{column}${hits_head}", SIX,
                                row["p_est"][run])
            sheet.write_formula(est_cell, f"=$B$7*{p_cell}", SIX, estimates[run])
            sheet.write_formula(f"{column}{rnd_first + run}", f"=ROUND({est_cell},2)", TWO,
                                round(estimates[run], 2))

        p_range: str = f"{column}{p_first}:{column}{p_first + RUNS - 1}"
        est_range: str = f"{column}{est_first}:{column}{est_first + RUNS - 1}"
        rnd_range: str = f"{column}{rnd_first}:{column}{rnd_first + RUNS - 1}"
        mode = "no mode" if row["mode"] is None else row["mode"]

        sheet.write_formula(f"{column}13", f"=AVERAGE({est_range})", SIX_KEY, row["mean"])
        sheet.write_formula(f"{column}14", f'=IFERROR(MODE({rnd_range}),"no mode")', TWO_KEY, mode)
        sheet.write_formula(f"{column}15", f"=MEDIAN({est_range})", SIX, row["median"])
        sheet.write_formula(f"{column}16", f"=STDEV({est_range})", SIX, row["std"])
        sheet.write_formula(f"{column}17", f"=MIN({est_range})", SIX, row["min"])
        sheet.write_formula(f"{column}18", f"=MAX({est_range})", SIX, row["max"])
        sheet.write_formula(f"{column}19", "=$B$9", SIX, math.pi)
        sheet.write_formula(f"{column}20", f"=ABS({column}13-{column}19)", SIX,
                            row["abs_error_of_mean"])
        sheet.write_formula(f"{column}21", f"=AVERAGE({p_range})", SIX, row["mean_p_est"])
        sheet.write_formula(f"{column}22", "=$B$8", SIX, math.pi * radius ** 2 / 4)

    # chart: estimated pi against N
    sizes: str = f"={name}!$B${hits_head}:$E${hits_head}"
    chart = workbook.add_chart({"type": "scatter", "subtype": "straight_with_markers"})

    for run in range(RUNS):
        chart.add_series({
            "name": "Individual runs",
            "categories": sizes,
            "values": f"={name}!$B${est_first + run}:$E${est_first + run}",
            "line": {"none": True},
            "marker": {"type": "circle", "size": 6, "fill": {"color": GREEN_MID},
                       "border": {"color": "#ffffff", "width": 0.5}},
        })
    chart.add_series({
        "name": f"Mean of {RUNS} runs",
        "categories": sizes,
        "values": f"={name}!$B$13:$E$13",
        "line": {"color": GREEN, "width": 2.25},
        "marker": {"type": "circle", "size": 8, "fill": {"color": GREEN},
                   "border": {"color": "#ffffff", "width": 1.25}},
    })
    chart.add_series({
        "name": "Exact π",
        "categories": sizes,
        "values": f"={name}!$B$19:$E$19",
        "line": {"color": INK, "width": 1.25, "dash_type": "dash"},
        "marker": {"type": "none"},
    })
    style_chart(
        chart,
        f"Estimated π against N: {title.split(': ')[1]}",
        "Number of arrows, N (logarithmic scale)",
        "Estimated value of π",
        x_axis={"log_base": 10, "min": rows[0]["n"], "max": rows[-1]["n"], "crossing": "min",
                "num_format": "#,##0"},
        y_axis={"num_format": "0.00"},
    )
    # Ten series share the name "Individual runs": keep one legend entry.
    chart.set_legend({"position": "bottom", "font": font(10), "delete_series": list(range(1, RUNS))})
    chart.set_size({"width": 660, "height": 400})
    sheet.insert_chart("G4", chart)


# Task 2
def birthday_sheet() -> None:
    name: str = "Birthday"
    exact: dict = birthday["exact"]
    sim: dict = birthday["simulation"]
    thr: dict = birthday["threshold"]
    small: list[dict] = thr["confirm_small"]
    large: list[dict] = thr["confirm_large"]
    table: list[dict] = thr["exact_table"]
    group: int = birthday["group_size"]
    best: int = thr["smallest_group_size"]

    sheet = new_sheet(
        name, "Task 2: the birthday problem",
        f"Seed {birthday['seed']}.",
        label_width=44,
    )
    sheet.set_column("B:B", 17)
    sheet.set_column("C:O", 14)
    sheet.set_column("K:L", 19)

    # Row numbers
    check_head, check_first = 31, 32
    check_last: int = check_first + len(small) - 1
    curve_head, curve_first = check_last + 4, check_last + 5
    curve_last: int = curve_first + len(table) - 1
    shared_range: str = f"C{curve_first}:C{curve_last}"

    # model
    section(sheet, 4, "C", "Model")
    sheet.write("A5", "Days in a year (equally likely)", LABEL)
    sheet.write("B5", birthday["days"], INTEGER)
    sheet.write("A6", "Group size n", LABEL)
    sheet.write("B6", group, INTEGER)

    # A: exact
    section(sheet, 8, "C", "A. Exact probability by counting")
    sheet.write("A9", "Ways all birthdays are different, P(365, n)", LABEL)
    sheet.write_formula("B9", "=PERMUT(B5,B6)", SCIENTIFIC, float(exact["ways_all_different"]))
    sheet.write("C9", f"365 × 364 × … × {birthday['days'] - group + 1}", NOTE)
    sheet.write("A10", "All possible ways, 365^n", LABEL)
    sheet.write_formula("B10", "=B5^B6", SCIENTIFIC, float(exact["total_ways"]))
    sheet.write("A11", "P(all different)", LABEL)
    sheet.write_formula("B11", "=B9/B10", SIX, exact["p_all_different"])
    sheet.write("A12", "P(at least one shared birthday)", LABEL_KEY)
    sheet.write_formula("B12", "=1-B11", SIX_KEY, exact["p_shared"])

    # B: 500-group simulation
    section(sheet, 14, "C", f"B. Simulation of {sim['trials']:,} groups of {group}")
    sheet.write("A15", "Groups simulated", LABEL)
    sheet.write("B15", sim["trials"], INTEGER)
    sheet.write("A16", "Groups with a shared birthday (program output)", LABEL)
    sheet.write("B16", sim["shared"], INTEGER)
    sheet.write("A17", "Estimated probability = shared / groups", LABEL_KEY)
    sheet.write_formula("B17", "=B16/B15", SIX_KEY, sim["estimate"])
    sheet.write("A18", "Standard error = √(p(1 − p) / groups)", LABEL)
    sheet.write_formula("B18", "=SQRT(B17*(1-B17)/B15)", SIX, sim["std_error"])
    sheet.write("A19", "95% confidence interval, lower", LABEL)
    sheet.write_formula("B19", "=B17-1.96*B18", SIX, sim["ci95_low"])
    sheet.write("A20", "95% confidence interval, upper", LABEL)
    sheet.write_formula("B20", "=B17+1.96*B18", SIX, sim["ci95_high"])
    sheet.write("A21", "|estimate − exact|", LABEL)
    sheet.write_formula("B21", "=ABS(B17-B12)", SIX, abs(sim["estimate"] - sim["exact"]))

    # C: smallest group size
    section(sheet, 23, "O", "C. Smallest group size whose exact probability is above the threshold")
    sheet.write("A24", "Threshold", LABEL)
    sheet.write("B24", thr["threshold"], PLAIN)
    sheet.write("A25", "Smallest n with exact probability > threshold", LABEL_KEY)
    sheet.write_formula("B25", f"=MATCH(TRUE,INDEX({shared_range}>B24,0),0)", INTEGER_KEY, best)
    sheet.write("C25", "first row of table D above the threshold", NOTE)
    sheet.write("A26", "Exact probability at that n", LABEL)
    sheet.write_formula("B26", f"=INDEX({shared_range},B25)", SIX, table[best - 1]["exact"])
    sheet.write("A27", "Chart label", LABEL)
    sheet.write_formula("B27", '="n = "&B25&":  P = "&TEXT(B26,"0.0000")', TEXT,
                        f"n = {best}:  P = {table[best - 1]['exact']:.4f}")
    sheet.write("A28", "Groups per size, small simulation", LABEL)
    sheet.write("B28", small[0]["trials"], INTEGER)
    sheet.write("A29", "Groups per size, large simulation", LABEL)
    sheet.write("B29", large[0]["trials"], INTEGER)

    headers: list[str] = [
        "Exact P(shared)", "Shared, small", "P, small", "± 95%, small", "Shared, large",
        "P, large", "± 95%, large", "CI lower, large", "CI upper, large", "Exact > threshold?",
        "Large CI vs 0.5", "Threshold", "Chart x, small", "Chart x, large",
    ]
    sheet.write(f"A{check_head}", "Group size n", HEADER_LEFT)
    for column, text in zip("BCDEFGHIJKLMNO", headers):
        sheet.write(f"{column}{check_head}", text, HEADER)

    for offset, (s, big) in enumerate(zip(small, large)):
        r: int = check_first + offset
        margin_small: float = 1.96 * s["std_error"]
        margin_large: float = 1.96 * big["std_error"]
        if big["ci95_low"] > thr["threshold"]:
            verdict: str = "above"
        elif big["ci95_high"] < thr["threshold"]:
            verdict = "below"
        else:
            verdict = "straddles"

        sheet.write(f"A{r}", s["n"], INDEX)
        sheet.write_formula(f"B{r}", f"=1-PERMUT($B$5,A{r})/$B$5^A{r}", SIX, s["exact"])
        sheet.write(f"C{r}", s["shared"], INTEGER)
        sheet.write_formula(f"D{r}", f"=C{r}/$B$28", FOUR, s["estimate"])
        sheet.write_formula(f"E{r}", f"=1.96*SQRT(D{r}*(1-D{r})/$B$28)", FOUR, margin_small)
        sheet.write(f"F{r}", big["shared"], INTEGER)
        sheet.write_formula(f"G{r}", f"=F{r}/$B$29", SIX, big["estimate"])
        sheet.write_formula(f"H{r}", f"=1.96*SQRT(G{r}*(1-G{r})/$B$29)", SIX, margin_large)
        sheet.write_formula(f"I{r}", f"=G{r}-H{r}", SIX, big["estimate"] - margin_large)
        sheet.write_formula(f"J{r}", f"=G{r}+H{r}", SIX, big["estimate"] + margin_large)
        sheet.write_formula(f"K{r}", f'=IF(B{r}>$B$24,"yes","no")', TEXT,
                            "yes" if s["exact"] > thr["threshold"] else "no")
        sheet.write_formula(
            f"L{r}", f'=IF(I{r}>$B$24,"above",IF(J{r}<$B$24,"below","straddles"))', TEXT, verdict)
        sheet.write_formula(f"M{r}", "=$B$24", PLAIN, thr["threshold"])
        sheet.write_formula(f"N{r}", f"=A{r}-0.12", TWO, s["n"] - 0.12)
        sheet.write_formula(f"O{r}", f"=A{r}+0.12", TWO, s["n"] + 0.12)

    # D: the exact curve
    section(sheet, curve_head - 1, "D",
            f"D. Exact probability for every group size from 1 to {len(table)}")
    sheet.write(f"A{curve_head}", "Group size n", HEADER_LEFT)
    for column, text in zip("BCD", ["P(all different)", "P(shared)", "Threshold"]):
        sheet.write(f"{column}{curve_head}", text, HEADER)

    for offset, entry in enumerate(table):
        r = curve_first + offset
        is_best: bool = entry["n"] == best
        sheet.write(f"A{r}", entry["n"], INDEX)
        sheet.write_formula(f"B{r}", f"=PERMUT($B$5,A{r})/$B$5^A{r}", SIX, 1 - entry["exact"])
        sheet.write_formula(f"C{r}", f"=1-B{r}", SIX_KEY if is_best else SIX, entry["exact"])
        sheet.write_formula(f"D{r}", "=$B$24", PLAIN, thr["threshold"])

    # chart 1: the exact curve
    sizes: str = f"={name}!$A${curve_first}:$A${curve_last}"
    curve = workbook.add_chart({"type": "scatter", "subtype": "straight"})
    curve.add_series({
        "name": "Exact probability",
        "categories": sizes,
        "values": f"={name}!$C${curve_first}:$C${curve_last}",
        "line": {"color": GREEN, "width": 2.25},
    })
    curve.add_series({
        "name": "Threshold 0.5",
        "categories": sizes,
        "values": f"={name}!$D${curve_first}:$D${curve_last}",
        "line": {"color": INK, "width": 1.25, "dash_type": "dash"},
    })
    curve.add_series({
        "name": f"={name}!$B$27",
        "categories": f"={name}!$B$25",
        "values": f"={name}!$B$26",
        "line": {"none": True},
        "marker": {"type": "circle", "size": 9, "fill": {"color": GREEN_DK},
                   "border": {"color": "#ffffff", "width": 1.5}},
        "data_labels": {"series_name": True, "position": "right",
                        "font": font(10, INK, bold=True), "fill": {"color": "#ffffff"}},
    })
    style_chart(
        curve, "Probability of a shared birthday against group size",
        "Group size, n", "P(at least one shared birthday)",
        x_axis={"min": 0, "max": len(table), "major_unit": 10},
        y_axis={"min": 0, "max": 1, "major_unit": 0.25, "num_format": "0.00"},
    )
    curve.set_legend({"position": "bottom", "font": font(10), "delete_series": [2]})
    curve.set_size({"width": 700, "height": 370})
    sheet.insert_chart("E4", curve)

    # chart 2: the simulations around the answer
    first, last = check_first, check_last
    check = workbook.add_chart({"type": "scatter", "subtype": "straight_with_markers"})
    check.add_series({
        "name": "Threshold 0.5",
        "categories": f"={name}!$A${first}:$A${last}",
        "values": f"={name}!$M${first}:$M${last}",
        "line": {"color": INK, "width": 1.25, "dash_type": "dash"},
        "marker": {"type": "none"},
    })
    check.add_series({
        "name": "Exact probability",
        "categories": f"={name}!$A${first}:$A${last}",
        "values": f"={name}!$B${first}:$B${last}",
        "line": {"color": INK, "width": 1.5},
        "marker": {"type": "circle", "size": 6, "fill": {"color": INK},
                   "border": {"color": "#ffffff", "width": 1}},
    })
    check.add_series({
        "name": f"Simulation, {small[0]['trials']:,} groups (95% CI)",
        "categories": f"={name}!$N${first}:$N${last}",
        "values": f"={name}!$D${first}:$D${last}",
        "line": {"none": True},
        "marker": {"type": "square", "size": 7, "fill": {"color": GREY},
                   "border": {"color": "#ffffff", "width": 1}},
        "y_error_bars": {"type": "custom",
                         "plus_values": f"={name}!$E${first}:$E${last}",
                         "minus_values": f"={name}!$E${first}:$E${last}",
                         "line": {"color": GREY, "width": 1.25}},
    })
    check.add_series({
        "name": f"Simulation, {large[0]['trials']:,} groups (95% CI)",
        "categories": f"={name}!$O${first}:$O${last}",
        "values": f"={name}!$G${first}:$G${last}",
        "line": {"none": True},
        "marker": {"type": "diamond", "size": 8, "fill": {"color": GREEN},
                   "border": {"color": "#ffffff", "width": 1}},
        "y_error_bars": {"type": "custom",
                         "plus_values": f"={name}!$H${first}:$H${last}",
                         "minus_values": f"={name}!$H${first}:$H${last}",
                         "line": {"color": GREEN_DK, "width": 1.25}},
    })
    # Vertical range
    lowest: float = min(s["estimate"] - 1.96 * s["std_error"] for s in small)
    highest: float = max(s["estimate"] + 1.96 * s["std_error"] for s in small)
    style_chart(
        check, f"Confirming n = {best} by simulation",
        "Group size, n", "P(at least one shared birthday)",
        x_axis={"min": small[0]["n"] - 1, "max": small[-1]["n"] + 1, "major_unit": 1},
        y_axis={"min": math.floor(lowest * 10) / 10, "max": math.ceil(highest * 10) / 10,
                "major_unit": 0.1, "num_format": "0.00"},
    )
    check.set_legend({"position": "bottom", "font": font(10)})
    check.set_size({"width": 700, "height": 400})
    sheet.insert_chart(f"F{curve_head}", check)


archery_sheet("Target", "Task 1: full target (radius 1 m)", archery["full_target"])
archery_sheet("Bullseye", "Task 1: bullseye (radius 0.5 m)", archery["bullseye"])
birthday_sheet()

workbook.close()
print("saved PUSL2018_Simulation_Results.xlsx")
