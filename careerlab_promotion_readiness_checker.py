# criterion: (weight, current 0-10, target 0-10, evidence_items)
CRITERIA = {
    "Business impact": (25, 8, 9, 5),
    "Technical depth": (20, 9, 9, 6),
    "Leadership & mentoring": (20, 6, 8, 2),
    "Cross-team collaboration": (15, 7, 8, 3),
    "Visibility & communication": (10, 6, 8, 2),
    "Ownership & reliability": (10, 9, 9, 7),
}
ACTIONS = {
    "Business impact": "Ship one measurable, revenue-linked project this quarter",
    "Technical depth": "Lead a design review and publish a technical write-up",
    "Leadership & mentoring": "Mentor one junior and run a weekly knowledge session",
    "Cross-team collaboration": "Partner with another team on a shared initiative",
    "Visibility & communication": "Present results in a team demo / all-hands",
    "Ownership & reliability": "Own an on-call rotation or critical launch end-to-end",
}

def assess(criteria):
    rows, earned, maximum = [], 0, 0
    for name, (weight, cur, target, evidence) in criteria.items():
        earned += weight * min(cur, target) / target
        maximum += weight
        gap = max(0, target - cur)
        rows.append({"name": name, "weight": weight, "cur": cur, "target": target,
                     "gap": gap, "evidence": evidence, "priority": gap * weight})
    readiness = round(100 * earned / maximum, 1)
    rows.sort(key=lambda r: -r["priority"])
    return readiness, rows

def verdict(readiness):
    if readiness >= 90:
        return "Ready now - start the promotion conversation"
    if readiness >= 75:
        return "Nearly ready - close the top 1-2 gaps this quarter"
    if readiness >= 60:
        return "On track - build evidence over the next 2 quarters"
    return "Early stage - focus on core impact first"

def main():
    readiness, rows = assess(CRITERIA)
    print("=== Promotion Readiness Checker ===")
    print(f"Readiness score: {readiness}%")
    print(f"Verdict: {verdict(readiness)}\n")
    print(f"{'Criterion':<30}{'Now':>5}{'Target':>8}{'Gap':>5}{'Evidence':>10}")
    for r in rows:
        print(f"{r['name']:<30}{r['cur']:>5}{r['target']:>8}{r['gap']:>5}{r['evidence']:>10}")
    print("\nPriority development plan:")
    for r in rows:
        if r["gap"] > 0:
            print(f"  - {r['name']}: {ACTIONS[r['name']]}")
    strong = [r["name"] for r in rows if r["gap"] == 0]
    print("\nPromotion-case strengths:", ", ".join(strong))
    print("Talking point: lead with quantified impact, then the growth plan above.")

if __name__ == "__main__":
    main()
