"""
Ticket_05_Generate_Employee_JSON.py
====================================
Reads Employee_Hierarchy_RoleAccess.xlsx and writes
  src/model_outputs/employees.json

This file is the single source of truth for:
  - Employee credentials (email + password for Login.jsx)
  - Role-based dashboard page access
  - Escalation matrix used by Tickets.jsx
  - Department / hierarchy for SLA assignment logic

Run ONCE after any changes to the Excel file:
    python Ticket_05_Generate_Employee_JSON.py

Output: src/model_outputs/employees.json
"""

import pandas as pd
import json
from pathlib import Path
from datetime import date

# ── Paths ──────────────────────────────────────────────────────────────────
EXCEL_PATH = Path("Data") / "Employee_Hierarchy_RoleAccess.xlsx"
OUTPUT_PATH = Path("src") / "model_outputs" / "employees.json"

# ── Role → dashboard pages mapping ─────────────────────────────────────────
ROLE_PAGES = {
    "IT Director":      ["dashboard","tickets","sla","maintenance","inventory","executive"],
    "Senior Manager":   ["dashboard","tickets","sla","inventory","executive"],
    "Team Lead":        ["dashboard","tickets","sla","maintenance"],
    "Senior Engineer":  ["dashboard","tickets","maintenance"],
    "Support Engineer": ["dashboard","tickets"],
    "Junior Engineer":  ["dashboard","tickets"],
    "Data Analyst":     ["dashboard","sla","executive"],
}

ROLE_COLOR = {
    "IT Director":     "#1E6DD6",
    "Senior Manager":  "#D97706",
    "Team Lead":       "#059669",
    "Senior Engineer": "#7C3AED",
    "Support Engineer":"#7C3AED",
    "Junior Engineer": "#6B7280",
    "Data Analyst":    "#0D9488",
}

def make_avatar(full_name: str) -> str:
    parts = full_name.strip().split()
    return "".join(p[0].upper() for p in parts[:2]) if len(parts) >= 2 else full_name[:2].upper()

def make_password(full_name: str) -> str:
    """Default demo password: firstname (lowercase) + 2025"""
    return full_name.strip().split()[0].lower() + "2025"

def parse_employees(xl: pd.ExcelFile) -> list[dict]:
    df = xl.parse("Employee_Hierarchy", skiprows=2)
    df.columns = [
        "employee_id","full_name","username","email","role","role_level",
        "department","specialization","experience_years","shift_type",
        "reports_to_id","reports_to_name",
    ]
    df = df.dropna(subset=["employee_id"])

    employees = []
    for _, row in df.iterrows():
        emp_id   = str(row["employee_id"]).strip()
        role     = str(row["role"]).strip()
        full_name = str(row["full_name"]).strip()

        employees.append({
            "employee_id":       emp_id,
            "full_name":         full_name,
            "username":          str(row["username"]).strip(),
            "email":             str(row["email"]).strip(),
            "role":              role,
            "role_level":        int(row["role_level"]),
            "department":        str(row["department"]).strip(),
            "specialization":    str(row["specialization"]).strip(),
            "experience_years":  int(row["experience_years"]),
            "shift_type":        str(row["shift_type"]).strip(),
            "reports_to_id":     str(row["reports_to_id"]).strip() if pd.notna(row["reports_to_id"]) else None,
            "reports_to_name":   str(row["reports_to_name"]).strip() if pd.notna(row["reports_to_name"]) else None,
            "avatar":            make_avatar(full_name),
            "password":          make_password(full_name),
            "dashboard_pages":   ROLE_PAGES.get(role, ["dashboard"]),
            "color":             ROLE_COLOR.get(role, "#6B7280"),
        })
    return employees

def parse_escalation_rules(xl: pd.ExcelFile) -> list[dict]:
    df = xl.parse("Escalation_Matrix", skiprows=2)
    df.columns = [
        "escalation_id","trigger_condition","sla_breach_prob_threshold",
        "time_elapsed_pct","priority_tier","notify_level_1","notify_level_2",
        "notify_level_3","action_required","escalation_type",
    ]
    df = df.dropna(subset=["escalation_id"])

    rules = []
    for _, row in df.iterrows():
        rules.append({
            "escalation_id":              str(row["escalation_id"]).strip(),
            "trigger_condition":          str(row["trigger_condition"]).strip(),
            "sla_breach_prob_threshold":  str(row["sla_breach_prob_threshold"]).strip(),
            "time_elapsed_pct":           str(row["time_elapsed_pct"]).strip(),
            "priority_tier":              str(row["priority_tier"]).strip(),
            "notify_level_1":             str(row["notify_level_1"]).strip(),
            "notify_level_2":             str(row["notify_level_2"]).strip() if pd.notna(row["notify_level_2"]) else None,
            "notify_level_3":             str(row["notify_level_3"]).strip() if pd.notna(row["notify_level_3"]) else None,
            "action_required":            str(row["action_required"]).strip(),
            "escalation_type":            str(row["escalation_type"]).strip(),
        })
    return rules

def main():
    if not EXCEL_PATH.exists():
        raise FileNotFoundError(f"Excel file not found at: {EXCEL_PATH.resolve()}\n"
                                f"Place Employee_Hierarchy_RoleAccess.xlsx in the Data/ folder.")

    print(f"Reading {EXCEL_PATH} …")
    xl = pd.ExcelFile(EXCEL_PATH)

    employees  = parse_employees(xl)
    escalations = parse_escalation_rules(xl)

    output = {
        "generated_at": str(date.today()),
        "source": str(EXCEL_PATH),
        "total_employees": len(employees),
        "employees": employees,
        "escalation_rules": escalations,
    }

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(json.dumps(output, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"\n✅ Wrote {len(employees)} employees to {OUTPUT_PATH}")
    print(f"   Escalation rules: {len(escalations)}")
    print("\nEmployee credentials (first name + '2025'):")
    print(f"  {'Employee ID':<8}  {'Name':<22}  {'Role':<20}  {'Email':<36}  {'Password'}")
    print("  " + "-"*100)
    for e in employees:
        print(f"  {e['employee_id']:<8}  {e['full_name']:<22}  {e['role']:<20}  {e['email']:<36}  {e['password']}")

if __name__ == "__main__":
    main()
