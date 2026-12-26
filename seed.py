import csv, random
from pathlib import Path

random.seed(7)
out = Path("csv"); out.mkdir(exist_ok=True)
names = [f"{f} {l}" for f, l in zip(
    "Amani Baraka Chausiku Dalila Eshe Faraji Goma Hasani Imara Jabali Kito Lulu Mosi Nia Omari Penda Rehani Sauda Tabia Zuri".split(),
    "Alpha Bravo Charlie Delta Echo Foxtrot Golf Hotel India Juliet Kilo Lima Mike November Oscar Papa Quebec Romeo Sierra Tango".split())]

def messy(name):
    return random.choice([name]*7 + [name.upper(), name.lower(), f" {name} "])

def money(n):
    return random.choice([str(n)]*6 + [f"{n:,}"]) if n else random.choice(["", "0", "-"])

def write(filename, rows):
    with open(out / filename, "w", newline="") as f:
        csv.writer(f).writerows(rows)

def seed():
    months = {"January": ["Deaths "], "February": ["Deaths "], "March": [],
            "April": ["Deaths1 ", "Deaths2"], "May": ["Deaths1", "Deaths2"],
            "June": ["Deaths3"], "July": ["Deaths3 "], "August": ["Deaths3 "],
            "September": ["Deaths "], "October": ["Deaths3", "Deaths5", "Deaths4"],
            "November": ["Deaths4", "Deaths5"]}
    totals = []
    for month, deaths in months.items():
        via = [] if month == "October" else ["VIA"]
        head = ["Member Names", "Monthly contribution", *via, "Fines", *deaths, "Previous balances", "", ""]
        rows, sums = [head], {}
        for name in names:
            row = [messy(name)]
            for col in head[1:-2]:
                if col == "VIA":
                    row.append(random.choice(["M-Pesa", "Cash", "mpesa", "bank"])); continue
                n = {"Monthly contribution": random.choice([200, 200, 200, 0]),
                    "Fines": random.choice([0, 0, 0, 50]),
                    "Previous balances": random.choice([0, 0, 500, 1200])}.get(col, random.choice([100, 100, 0]))
                sums[col.strip()] = sums.get(col.strip(), 0) + n
                row.append(money(n))
            rows.append(row + ["", ""])
        write(f"{month} Transactions.csv", rows)
        totals += [[month, col, t] for col, t in sums.items()]

    write("Members.csv", [["Member Name", "National ID", "Gender", "Phone Number"]] +
        [[n, f"FAKE-{i:03}", random.choice("MF"), f"FAKE-PHONE-{i:03}"] for i, n in enumerate(names)])

    # Attendance: marks (P, A, AP) and fine amounts are guesses
    dates = "1-4 2-1 3-1 4-5 5-3 6-7 7-5 8-2 9-6 10-4 11-1 12-6".split()
    month_names = ("January February March April May June July August "
                "September October November December").split()
    rows = [["Member Name", *[f"2026-{d}" for d in dates], "Absent Count", "Apologies Count",
            "Absent Fines", "Apologies Fines", "Total Fines", *month_names, "", "", "", ""]]
    for name in names:
        marks = random.choices(["P", "A", "AP"], weights=[8, 1, 1], k=12)
        a, ap = marks.count("A"), marks.count("AP")
        rows.append([messy(name), *marks, a, ap, a*100, ap*50, a*100 + ap*50,
                    *[{"P": 0, "A": 100, "AP": 50}[m] for m in marks], "", "", "", ""])
    write("Members Attendance.csv", rows)

    # Arrears: only the first header row is known. The second row is INVENTED.
    rows = [["", "", "2025-2026 Arrears", *[""]*8, "2025-2026 Payment", *[""]*14],
            ["No", "Member Name", *[f"Item {i}" for i in range(1, 9)], "Total",
            *month_names, "Total", "Balance"]]
    for i, name in enumerate(names, 1):
        owed = random.choices([0, 100, 200], k=8)
        left, paid = sum(owed), []
        for _ in month_names:
            p = min(left, random.choice([0, 0, 100])); paid.append(p); left -= p
        rows.append([i, messy(name), *owed, sum(owed), *paid, sum(paid), left])
    write("Arrears 2025 2026.csv", rows)

    write("answer_key.csv", [["Month", "Column", "Correct total"], *totals])
    print("Done")