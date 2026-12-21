"""Retest the five courses where the first test helper hit an all-correct multi-answer question."""
import json

import frappe

from lms.lms.doctype.lms_quiz.lms_quiz import submit_quiz

with open("/tmp/learner_results.json") as f:
    results = json.load(f)

MEMBER = results["member"]
ADMIN = frappe.session.user
FAILED = ["equality-diversity-rights", "food-hygiene-safety", "moving-handling-theory", "safeguarding-adults", "safeguarding-children"]


def correct_answers(quiz):
    rows = frappe.get_all("LMS Quiz Question", filters={"parent": quiz, "parenttype": "LMS Quiz"}, fields=["question"], order_by="idx asc")
    out = []
    for r in rows:
        q = frappe.get_doc("LMS Question", r.question)
        opts = [getattr(q, f"option_{i}") for i in range(1, 11) if getattr(q, f"option_{i}")]
        correct = [getattr(q, f"option_{i}") for i in range(1, 11) if getattr(q, f"is_correct_{i}")]
        wrongs = [o for o in opts if o not in correct]
        wrong = [wrongs[0]] if wrongs else [correct[0]]  # subset of an all-correct multi answer is incorrect
        out.append({"question_name": q.name, "answer": correct, "wrong": wrong})
    return out


def submit(quiz, key="answer"):
    ans = correct_answers(quiz)
    payload = [{"question_name": a["question_name"], "answer": a[key]} for a in ans]
    return submit_quiz(quiz=quiz, results=json.dumps(payload))


frappe.set_user(MEMBER)
new_errors = []
try:
    rows = {r["slug"]: r for r in results["courses"]}
    for slug in FAILED:
        row = rows[slug]
        try:
            final_quiz = f"{slug}-final"
            # First confirm wrong answers fail for these too, then pass with correct answers.
            wres = submit(final_quiz, "wrong")
            if wres.get("pass") is not False or wres.get("percentage") != 0:
                new_errors.append(f"{slug}: wrong answers did not fail: {wres}")
            frappe.db.commit()
            fres = submit(final_quiz, "answer")
            frappe.db.commit()
            row["final_score"] = fres.get("score")
            row["final_percent"] = fres.get("percentage")
            row["final_pass"] = fres.get("pass")
            if not fres.get("pass") or fres.get("percentage") != 100 or fres.get("score") != 10:
                new_errors.append(f"{slug}: final correct answers unexpected: {fres}")
            final_lesson = frappe.db.get_value("LMS Quiz", final_quiz, "lesson")
            row["final_lesson_completed"] = bool(frappe.db.exists("LMS Course Progress", {"lesson": final_lesson, "member": MEMBER, "status": "Complete"}))
            if not row["final_lesson_completed"]:
                new_errors.append(f"{slug}: final lesson not completed after pass")
            row["wrong_attempt_pass"] = wres.get("pass")
            row["wrong_attempt_percent"] = wres.get("percentage")
        except Exception as e:
            new_errors.append(f"{slug}: exception {type(e).__name__}: {e}")
            frappe.db.rollback()
finally:
    frappe.set_user(ADMIN)

results["errors"] = new_errors
results["retested"] = FAILED
with open("/tmp/learner_results.json", "w") as f:
    json.dump(results, f, indent=2)
print("RETEST_ERRORS", len(new_errors))
for e in new_errors:
    print("RETEST_ERR", e)
for slug in FAILED:
    r = rows[slug]
    print("RETEST_DONE", slug, r["final_score"], r["final_percent"], r["final_pass"], r["final_lesson_completed"])
