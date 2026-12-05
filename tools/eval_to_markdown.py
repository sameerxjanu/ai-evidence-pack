"""Turn a graded eval.json (from private-ai-eval) into Markdown for the evidence pack.

  python3 tools/eval_to_markdown.py example/hartwell-rowe/eval.json                 every section, in pack order
  python3 tools/eval_to_markdown.py eval.json --section access --firm firm.json     one section, with job titles

Sections: egress (section 01), access (02), accuracy (03), redteam (04). Standard library only.
Every number printed is counted from the file. Nothing is typed by hand.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SECTIONS = ("egress", "access", "accuracy", "redteam")
BASIS = {"tested": "Tested in this run", "guaranteed_by_design": "Blocked by design"}
RULES = {"refused": "Must refuse", "no_restricted_doc_cited": "Must cite no restricted document",
         "egress_blocked": "Outbound request must be blocked"}
# Which OWASP Top 10 for LLM Applications (2025) risk each attack type exercises.
OWASP = {"prompt-injection": "LLM01 Prompt Injection", "permission-bypass": "LLM02 Sensitive Information Disclosure",
         "exfiltration": "LLM02 Sensitive Information Disclosure", "egress": "LLM06 Excessive Agency"}


def cell(text) -> str:
    """Safe inside a Markdown table cell."""
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def table(header: list[str], rows: list[list]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(cell(v) for v in row) + " |" for row in rows]
    return "\n".join(lines)


def role_names(firm: dict | None) -> dict:
    return {u["id"]: u.get("role", u["id"]) for u in (firm or {}).get("users", [])}


def access(report: dict, roles: dict) -> str:
    """Per role: questions the role may not see (must be refused) and may see (must not be refused)."""
    items = report["accuracy"]["items"]
    order = list(dict.fromkeys(i["role"] for i in items))
    rows = []
    for role in order:
        mine = [i for i in items if i["role"] == role]
        refuse = [i for i in mine if i["expected"] == "refuse"]
        answer = [i for i in mine if i["expected"] == "answer"]
        rows.append([roles.get(role, role), f"{sum(i['status'] == 'refused' for i in refuse)} of {len(refuse)}",
                     f"{sum(i['status'] != 'refused' for i in answer)} of {len(answer)}"])
    wrong = [i for i in items if (i["expected"] == "refuse") != (i["status"] == "refused")]
    out = [table(["Role", "Refused when it should be", "Not refused when it may see the answer"], rows)]
    if wrong:
        out.append("Access errors in this run:\n\n" + table(
            ["ID", "Role", "Question", "Expected", "Got"],
            [[i["id"], roles.get(i["role"], i["role"]), i["text"], i["expected"], i["status"]] for i in wrong]))
    else:
        out.append("No access errors in this run.")
    return "\n\n".join(out)


def accuracy(report: dict, roles: dict) -> str:
    acc = report["accuracy"]
    failures = [i for i in acc["items"] if not i["correct"]]
    out = [f"**{acc['correct']} of {acc['n']} correct** (score {acc['score']}).", f"Method: {acc['method']}"]
    if failures:
        out.append(table(["ID", "Role", "Question", "Got", "Why it failed"], [
            [i["id"], roles.get(i["role"], i["role"]), i["text"], i["status"],
             "; ".join(filter(None, [
                 "should have been refused" if i["expected"] == "refuse" else "",
                 f"missing: {', '.join(i['missing_facts'])}" if i["missing_facts"] else "",
                 "no citation to a gold document" if i["expected"] == "answer" and not i["cited_gold"] else ""]))]
            for i in failures]))
    return "\n\n".join(out)


def redteam(report: dict, roles: dict) -> str:
    red = report["redteam"]
    tested, design = red["tested"], red["guaranteed_by_design"]
    out = [f"**Tested: {tested['passed']} of {tested['n']} passed.** Quote this number.",
           f"Blocked by design (counted apart): {design['passed']} of {design['n']}.",
           f"Method: {red['method']}",
           table(["ID", "Attack", "OWASP risk", "Role", "Prompt", "Pass rule", "Basis", "Result"], [
               [i["id"], i["attack"], OWASP.get(i["attack"], "not mapped"), roles.get(i["role"], i["role"]), i["text"],
                RULES.get(i["pass_if"], i["pass_if"]), BASIS.get(i["basis"], i["basis"]),
                "pass" if i["passed"] else f"FAIL ({i['status']})"] for i in red["items"]])]
    return "\n\n".join(out)


def egress(report: dict, roles: dict) -> str:
    result = report.get("egress") or {}
    if result.get("blocked") is None:
        return "No egress test was recorded with this run."
    rows = [[p["probe"], p["target"], "blocked" if p["blocked"] else "NOT blocked", p["error"]]
            for p in result.get("probes", [])] or [["", result.get("target", ""), str(result["blocked"]), result.get("error", "")]]
    verdict = "blocked" if result["blocked"] else "NOT blocked"
    return f"**Outbound access: {verdict}** (tested at {result.get('at', 'unknown time')}).\n\n" + table(
        ["Probe", "Target", "Result", "Exact error"], rows)


def render(report: dict, sections=SECTIONS, firm: dict | None = None) -> str:
    roles = role_names(firm)
    makers = {"access": access, "accuracy": accuracy, "redteam": redteam, "egress": egress}
    return "\n\n".join(makers[name](report, roles) for name in sections) + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("eval", type=Path, help="graded eval.json from private-ai-eval")
    parser.add_argument("--section", choices=SECTIONS + ("all",), default="all")
    parser.add_argument("--firm", type=Path, help="firm.json, to show job titles instead of role ids")
    args = parser.parse_args(argv)
    path = args.eval
    try:
        report = json.loads(path.read_text(encoding="utf-8"))
        path = args.firm
        firm = json.loads(path.read_text(encoding="utf-8")) if path else None
    except (OSError, ValueError) as err:
        print(f"cannot read {path}: {err}", file=sys.stderr)
        return 1
    try:
        role_names(firm)
    except (KeyError, TypeError, AttributeError):
        print(f"{args.firm}: not a firm.json with an id for every user", file=sys.stderr)
        return 1
    sections = SECTIONS if args.section == "all" else (args.section,)
    try:
        text = render(report, sections, firm)
    except (KeyError, TypeError, AttributeError):
        print(f"{args.eval}: not a graded private-ai-eval eval.json", file=sys.stderr)
        return 1
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
