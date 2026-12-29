# Copyright (c) 2026, Frappe and Contributors
# See license.txt
"""Manual-testing dataset for a UK care & support worker LMS.

Run on a throwaway site:
    bench --site lms.localhost execute lms.demo.care_uk.seed

Creates five published courses with chapters, lessons and a quiz each, one
published batch, one QA administrator and five learners at different stages of
the course journey (completed, in progress, failed/retake, just enrolled,
unenrolled). Every step checks for an existing record first, so a second run
reports what is already there instead of duplicating it.
"""

import json

import frappe
from frappe.utils import add_days, now_datetime, nowdate

PASSWORD = "CareQA#2026"
CATEGORY = "Health & Social Care"
ADMIN_EMAIL = "care.qa.admin@example.com"
TAGS = "care, social care, uk, mandatory training"

ADMIN = {
	"email": ADMIN_EMAIL,
	"first_name": "Care",
	"last_name": "QA Admin",
	"roles": ["System Manager", "Moderator", "Course Creator"],
	"user_type": "System User",
}

# One learner per state a manual tester needs to walk through.
LEARNERS = [
	{
		"key": "L1",
		"email": "care.learner1@example.com",
		"first_name": "Amara",
		"last_name": "Okafor",
		"scenario": "Completed: 5/5 lessons (100%), quiz passed, assignment graded, certificate issued",
	},
	{
		"key": "L2",
		"email": "care.learner2@example.com",
		"first_name": "Priya",
		"last_name": "Sharma",
		"scenario": "In progress: 40% safeguarding, 25% medication, 0% dementia; quiz not attempted",
	},
	{
		"key": "L3",
		"email": "care.learner3@example.com",
		"first_name": "Tomasz",
		"last_name": "Nowak",
		"scenario": "Failed / retake: all lessons read, quiz failed at 20%, assignment awaiting grading",
	},
	{
		"key": "L4",
		"email": "care.learner4@example.com",
		"first_name": "Grace",
		"last_name": "Adeyemi",
		"scenario": "Just enrolled: enrolled in course and batch, 0% progress",
	},
	{
		"key": "L5",
		"email": "care.learner5@example.com",
		"first_name": "Callum",
		"last_name": "Reid",
		"scenario": "Unenrolled: no course enrollments, catalog browsing only",
	},
]

VIDEO = "https://www.youtube.com/watch?v=aqz-KE-bpKQ"

COURSES = [
	{
		"title": "Safeguarding Adults & Whistleblowing (Care Act 2014)",
		"intro": "Recognise abuse and neglect, and raise a concern the right way under the Care Act 2014.",
		"minutes": 45,
		"certify": True,
		"image": "https://images.unsplash.com/photo-1576765608535-5f04d1e3f289?w=900&q=80",
		"description": (
			"<p>Every adult in your care has the right to live free from abuse and neglect. "
			"This course covers the six types of abuse, how the Care Act 2014 defines "
			"safeguarding, and what to do the moment you have a concern.</p>"
			"<p>It also explains whistleblowing: what it protects, and how to raise a concern "
			"about your own organisation without fear of reprisal.</p>"
		),
		"chapters": [
			{
				"title": "Understanding Safeguarding",
				"lessons": [
					{
						"title": "What safeguarding means in adult social care",
						"preview": True,
						"body": (
							"## What safeguarding means\n\n"
							"Safeguarding is the action taken to protect an adult's right to live "
							"free from abuse and neglect. Under the **Care Act 2014** it has a "
							"precise legal meaning: protecting an adult who has care and support "
							"needs from abuse, and from the risk of abuse.\n\n"
							"### The six principles\n\n"
							"1. **Empowerment** - the person makes their own decisions\n"
							"2. **Prevention** - act before harm happens\n"
							"3. **Proportionality** - the least intrusive response that works\n"
							"4. **Protection** - support those in greatest need\n"
							"5. **Partnership** - agree what to do with the person\n"
							"6. **Accountability** - be transparent and answer for your actions\n\n"
							"> Your duty is to *notice and report*, not to investigate."
						),
					},
					{
						"title": "Recognising the types of abuse",
						"youtube": VIDEO,
						"body": (
							"## The ten categories\n\n"
							"Abuse is not only physical. Watch the short video, then read the list:\n\n"
							"- Physical, including restraint and misuse of medication\n"
							"- Domestic abuse, including coercive control\n"
							"- Sexual abuse, including indecent exposure\n"
							"- Psychological abuse and threats\n"
							"- Financial or material abuse, including doorstep crime\n"
							"- Modern slavery and human trafficking\n"
							"- Discriminatory abuse\n"
							"- Organisational abuse and neglect\n"
							"- Self-neglect\n"
							"- Neglect and acts of omission\n\n"
							"Where you see more than one, report all of them."
						),
					},
				],
			},
			{
				"title": "Acting on Concerns",
				"lessons": [
					{
						"title": "Raising a concern and whistleblowing",
						"body": (
							"## Your route to reporting\n\n"
							"1. Make the person safe, immediately.\n"
							"2. Record what you saw, in their words, with the time and date.\n"
							"3. Tell your line manager or the safeguarding lead the same day.\n"
							"4. If the concern is about the service itself, use the whistleblowing "
							"route.\n\n"
							"### Whistleblowing\n\n"
							"**Public Interest Disclosure Act 1998** (PIDA) protects a worker who "
							"raises a genuine concern in the right way. You can raise it with your "
							"employer, a prescribed regulator such as the **CQC**, or a relevant "
							"body. Retaliation, including dismissal, is unlawful.\n\n"
							"### Resources\n\n"
							"- [Care Act 2014 statutory guidance](https://www.gov.uk/government/publications/care-act-statutory-guidance)\n"
							"- [Care Quality Commission: raise a concern](https://www.cqc.org.uk/contact-us/report-concern)\n"
						),
					},
					{
						"title": "Safeguarding knowledge check",
						"quiz": True,
						"body": "Answer all five questions. A pass mark of 70% is required.",
					},
					{
						"title": "Assignment: Safeguarding incident report",
						"intro": (
							"Write the note you would file after the incident below. An evaluator "
							"grades it, so this is the lesson to use when testing the grading flow."
						),
						"assignment": {
							"title": "Safeguarding incident report",
							"type": "Text",
							"question": (
								"<p>A resident tells you a night carer took £40 from her purse. Write "
								"the incident note you would file: what you saw and heard, when, and "
								"what you did next. Quote her own words; do not record opinion as fact.</p>"
							),
							"answer": (
								"<p>Model answer: date and time; who was present; the resident's words "
								"in quotes; what was observed; the action taken (manager informed, "
								"incident log completed, safeguarding lead notified the same day).</p>"
							),
						},
					},
				],
			},
		],
		"quiz": {
			"title": "Safeguarding knowledge check",
			"questions": [
				{
					"text": "Which Act sets out the safeguarding duties for adults in England?",
					"options": ["The Care Act 2014", "The Children Act 1989", "The Mental Health Act 1983"],
					"correct": [0],
				},
				{
					"text": "What is your first duty when you believe an adult is at immediate risk?",
					"options": [
						"Investigate the allegation yourself",
						"Make the person safe",
						"Wait for your next shift",
					],
					"correct": [1],
				},
				{
					"text": "Which principle means using the least intrusive response that protects the person?",
					"options": ["Partnership", "Accountability", "Proportionality"],
					"correct": [2],
				},
				{
					"text": "Whistleblowing against your own employer is protected by which Act?",
					"options": [
						"Public Interest Disclosure Act 1998",
						"Health and Safety at Work Act 1974",
						"Data Protection Act 2018",
					],
					"correct": [0],
				},
				{
					"text": "A colleague keeps taking money from a resident's purse. What is this?",
					"options": ["Financial abuse", "Poor practice", "Not an issue if small amounts"],
					"correct": [0],
				},
			],
		},
	},
	{
		"title": "Safe Administration of Medication in Care Settings",
		"intro": "The medication cycle, the rights of administration, and what to do when something goes wrong.",
		"minutes": 40,
		"image": "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=900&q=80",
		"description": (
			"<p>Medication errors are among the most common incidents reported in care homes. "
			"This course covers the medication cycle, the rights of administration, covert "
			"administration, refusal, and correct recording and reporting.</p>"
		),
		"chapters": [
			{
				"title": "The Medication Cycle",
				"lessons": [
					{
						"title": "The rights of medication administration",
						"preview": True,
						"body": (
							"## Getting it right, every time\n\n"
							"Check all of the rights before you administer:\n\n"
							"| Right | What to check |\n|---|---|\n"
							"| Person | Identity, against the MAR chart |\n"
							"| Drug | Name and strength match the prescription |\n"
							"| Dose | Exactly as prescribed |\n"
							"| Route | Oral, topical, inhaled |\n"
							"| Time | Within the prescribed window |\n"
							"| Documentation | Sign the MAR immediately after |\n\n"
							"**Never** prepare medication for someone else to give, and never sign "
							"for medication you did not administer."
						),
					},
					{
						"title": "Recording, refusal and errors",
						"body": (
							"## When the person refuses\n\n"
							"- Respect the refusal and record it.\n"
							"- Do not hide medication in food or drink. Covert administration is "
							"only lawful with a best-interest decision and a prescriber's agreement.\n"
							"- Inform the prescriber if refusal continues.\n\n"
							"## When an error happens\n\n"
							"1. Check the person's condition.\n"
							"2. Call 111 or 999 if there is any risk to life.\n"
							"3. Inform the manager and the prescriber.\n"
							"4. Record the error factually on an incident form.\n"
							"5. Report it under **CQC** notification duties where required.\n\n"
							"An error you report is a near miss prevented from becoming harm."
						),
					},
				],
			},
			{
				"title": "High-Risk Situations",
				"lessons": [
					{
						"title": "High-risk medicines and safe storage",
						"youtube": VIDEO,
						"body": (
							"## Medicines that need extra care\n\n"
							"- **Controlled drugs (CDs)**: two signatures, locked cupboard, register\n"
							"- **Anticoagulants**: bleeding risk, regular INR checks\n"
							"- **Insulin**: correct device, correct dose, rotate sites\n"
							"- **Oxygen**: never near a naked flame\n\n"
							"### Storage\n\n"
							"Keep the trolley locked, the keys on your person, and the room at the "
							"temperature the label states. Return unused medicines to a pharmacy "
							"for disposal."
						),
					},
					{
						"title": "Medication safety check",
						"quiz": True,
						"body": "Five questions on the medication cycle. Pass mark 70%.",
					},
				],
			},
		],
		"quiz": {
			"title": "Medication safety check",
			"questions": [
				{
					"text": "Who should sign the MAR chart for a medicine?",
					"options": ["The person who administered it", "Any senior on shift", "The prescriber"],
					"correct": [0],
				},
				{
					"text": "A resident refuses their tablets. What do you do first?",
					"options": [
						"Crush them into the pudding",
						"Respect the refusal and record it",
						"Leave them on the bedside table",
					],
					"correct": [1],
				},
				{
					"text": "Which medicines need two signatures and a controlled drugs register?",
					"options": ["Controlled drugs", "Antibiotics", "Vitamin supplements"],
					"correct": [0],
				},
				{
					"text": "You give the wrong dose. What is the first step?",
					"options": [
						"Write it in the diary tomorrow",
						"Check the person's condition",
						"Wait to see if they notice",
					],
					"correct": [1],
				},
				{
					"text": "Covert administration of medication is:",
					"options": [
						"Always acceptable",
						"Only lawful with a best-interest decision",
						"A matter for the carer's judgement",
					],
					"correct": [1],
				},
			],
		},
	},
	{
		"title": "Infection Prevention & Control (IPC)",
		"intro": "Standard precautions, hand hygiene, PPE and outbreak management in care settings.",
		"minutes": 35,
		"image": "https://images.unsplash.com/photo-1584515933487-779824d29309?w=900&q=80",
		"description": (
			"<p>Infection prevention is everyone's job. This course covers standard "
			"precautions, the WHO five moments of hand hygiene, correct PPE use, cleaning, "
			"and what to do when an outbreak is suspected.</p>"
		),
		"chapters": [
			{
				"title": "Standard Precautions",
				"lessons": [
					{
						"title": "Hand hygiene and the five moments",
						"preview": True,
						"body": (
							"## The five moments for hand hygiene\n\n"
							"1. Before touching a person\n"
							"2. Before a clean or aseptic procedure\n"
							"3. After body fluid exposure risk\n"
							"4. After touching a person\n"
							"5. After touching their surroundings\n\n"
							"### How long?\n\n"
							"Use alcohol gel for **20-30 seconds**, or soap and water for **40-60 "
							"seconds** when hands are visibly soiled or the person has diarrhoea "
							"(norovirus is not killed by alcohol).\n\n"
							"Bare below the elbows: no rings, no wristwatch, no nail polish."
						),
					},
					{
						"title": "Personal protective equipment",
						"body": (
							"## Choosing the right PPE\n\n"
							"- **Gloves**: for contact with blood, body fluids, or broken skin\n"
							"- **Apron**: for close personal care\n"
							"- **Face mask**: for splash risk, or a coughing resident\n"
							"- **Eye protection**: for procedures that may splash\n\n"
							"### Order of putting on and taking off\n\n"
							"Put on: apron, mask, eye protection, gloves.\n"
							"Remove: gloves, apron, eye protection, mask - then wash your hands.\n\n"
							"Gloves are not a substitute for hand hygiene."
						),
					},
				],
			},
			{
				"title": "Outbreaks and Cleaning",
				"lessons": [
					{
						"title": "Suspecting an outbreak",
						"body": (
							"## Two or more, same place, same time\n\n"
							"An outbreak is two or more linked cases. Suspect one when several "
							"people develop vomiting or diarrhoea within 48 hours.\n\n"
							"1. Isolate affected people and use dedicated equipment.\n"
							"2. Tell the manager and the local health protection team.\n"
							"3. Increase cleaning, especially of touchpoints and toilets.\n"
							"4. Keep staff cohorts separate where you can.\n\n"
							"Norovirus can survive on surfaces for days. Clean with a chlorine "
							"releasing product at **1,000 ppm**."
						),
					},
					{
						"title": "IPC knowledge check",
						"quiz": True,
						"body": "Five questions on standard precautions. Pass mark 70%.",
					},
				],
			},
		],
		"quiz": {
			"title": "IPC knowledge check",
			"questions": [
				{
					"text": "How long should you wash hands with soap and water?",
					"options": ["10 seconds", "40-60 seconds", "5 seconds"],
					"correct": [1],
				},
				{
					"text": "Which is the first of the WHO five moments?",
					"options": [
						"Before touching a person",
						"After removing gloves",
						"Before leaving the building",
					],
					"correct": [0],
				},
				{
					"text": "Alcohol gel does not reliably kill which organism?",
					"options": ["Norovirus", "Influenza", "MRSA"],
					"correct": [0],
				},
				{
					"text": "When should gloves be worn?",
					"options": [
						"For every task",
						"For contact with blood or body fluids",
						"Only when the manager is watching",
					],
					"correct": [1],
				},
				{
					"text": "How many linked cases suggest an outbreak?",
					"options": ["One", "Two or more", "Ten or more"],
					"correct": [1],
				},
			],
		},
	},
	{
		"title": "Person-Centred Dementia Care & Communication",
		"intro": "Understand dementia, communicate well, and support daily living with dignity.",
		"minutes": 50,
		"image": "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?w=900&q=80",
		"description": (
			"<p>Dementia changes how a person experiences the world. This course covers the "
			"common types, person-centred communication, and practical support with eating, "
			"personal care and distressed behaviour.</p>"
		),
		"chapters": [
			{
				"title": "Understanding Dementia",
				"lessons": [
					{
						"title": "What dementia is, and what it is not",
						"preview": True,
						"body": (
							"## Dementia is a syndrome\n\n"
							"Dementia is a group of symptoms caused by disease of the brain. It is "
							"**not** a normal part of ageing.\n\n"
							"- **Alzheimer's disease**: most common, memory first\n"
							"- **Vascular dementia**: stepped decline, linked to stroke\n"
							"- **Lewy body dementia**: hallucinations, movement problems\n"
							"- **Frontotemporal dementia**: personality and language first\n\n"
							"### Person-centred care\n\n"
							"Tom Kitwood described dementia as a change in the person's *personhood*. "
							"See the person, not the diagnosis. Ask about their history, their work, "
							"what matters to them."
						),
					},
					{
						"title": "Communication that works",
						"youtube": VIDEO,
						"body": (
							"## Practical communication\n\n"
							"- Gain attention before speaking, and face the person.\n"
							"- Use short sentences, one idea at a time.\n"
							"- Allow time to answer. Do not finish their sentences.\n"
							"- Avoid 'do you remember?' - it invites failure.\n"
							"- Use names, not pronouns.\n\n"
							"### When words fail\n\n"
							"Behaviour is communication. A person who is agitated may be in pain, "
							"too hot, hungry, or frightened. Look for the need before treating the "
							"behaviour."
						),
					},
				],
			},
			{
				"title": "Everyday Care",
				"lessons": [
					{
						"title": "Supporting eating, drinking and personal care",
						"body": (
							"## Mealtimes\n\n"
							"- Offer familiar food, and show the food before naming it.\n"
							"- Reduce noise and clutter at the table.\n"
							"- Finger food helps a person who cannot use cutlery.\n"
							"- Watch for swallowing difficulty and report it.\n\n"
							"## Personal care\n\n"
							"Explain each step before you do it, keep the person covered, and give "
							"choices wherever you can. Dignity is not a luxury; it is the care.\n\n"
							"### Distressed behaviour\n\n"
							"Check for pain, infection, constipation, hunger, or a change of "
							"environment first. Record what happened just before."
						),
					},
					{
						"title": "Dementia care knowledge check",
						"quiz": True,
						"body": "Five questions on person-centred dementia care. Pass mark 70%.",
					},
					{
						"title": "Assignment: Dementia care communication reflection",
						"intro": (
							"Upload a one-page reflection. This assignment takes a file, so use it "
							"when testing the upload and grading flow."
						),
						"assignment": {
							"title": "Dementia care communication reflection",
							"type": "Document",
							"question": (
								"<p>Upload a one-page reflection (PDF or DOCX) describing a time a "
								"person with dementia became distressed: how you communicated, what "
								"you think caused the distress, and what you would do differently.</p>"
							),
						},
					},
				],
			},
		],
		"quiz": {
			"title": "Dementia care knowledge check",
			"questions": [
				{
					"text": "Is dementia a normal part of ageing?",
					"options": ["Yes", "No, it is caused by disease of the brain", "Only after 80"],
					"correct": [1],
				},
				{
					"text": "Which approach is person-centred?",
					"options": [
						"Ask 'do you remember?'",
						"Learn the person's history and preferences",
						"Correct their mistakes",
					],
					"correct": [1],
				},
				{
					"text": "A resident becomes agitated at bathtime. What do you check first?",
					"options": [
						"Whether they are in pain or frightened",
						"Whether they are being difficult",
						"Whether the rota allows more time",
					],
					"correct": [0],
				},
				{
					"text": "Which is good communication practice?",
					"options": [
						"Several instructions at once",
						"Short sentences, one idea at a time",
						"Finishing their sentences for them",
					],
					"correct": [1],
				},
				{
					"text": "Behaviour in dementia is best understood as:",
					"options": ["Attention seeking", "Communication of an unmet need", "A symptom to ignore"],
					"correct": [1],
				},
			],
		},
	},
	{
		"title": "Moving & Handling / Health & Safety in Social Care",
		"intro": "Risk assessment, safe moving principles, equipment and incident reporting.",
		"minutes": 40,
		"image": "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=900&q=80",
		"description": (
			"<p>Manual handling injuries are the largest single cause of lost working days in "
			"social care. This course covers the law, risk assessment, safe moving principles "
			"and correct incident reporting.</p>"
		),
		"chapters": [
			{
				"title": "Safe Moving Principles",
				"lessons": [
					{
						"title": "The law and risk assessment",
						"preview": True,
						"body": (
							"## What the law requires\n\n"
							"The **Manual Handling Operations Regulations 1992** set a clear "
							"hierarchy:\n\n"
							"1. Avoid hazardous manual handling so far as reasonably practicable\n"
							"2. Assess the risk of injury\n"
							"3. Reduce the risk\n\n"
							"The **Health and Safety at Work etc. Act 1974** places a duty on the "
							"employer and on you, to take reasonable care of yourself and others.\n\n"
							"### Before you move anyone\n\n"
							"Check the moving and handling plan, the equipment, the space and the "
							"person's ability to help."
						),
					},
					{
						"title": "Using hoists and equipment safely",
						"body": (
							"## Hoist checks\n\n"
							"- The hoist is charged and within its service date\n"
							"- The sling is the right size and not damaged\n"
							"- The correct loop attachments for the sling type\n"
							"- The floor is clear and the brakes are on\n\n"
							"**Never** leave a person suspended unattended, and never exceed the "
							"safe working load.\n\n"
							"### If equipment fails\n\n"
							"Lower the person safely if you can. Call for help. Do not improvise a "
							"lift. Report the equipment as out of service."
						),
					},
				],
			},
			{
				"title": "Reporting and Safety",
				"lessons": [
					{
						"title": "Reporting incidents and near misses",
						"body": (
							"## Why report\n\n"
							"A **near miss** is an event that could have caused harm. Reporting it is "
							"how the next injury is prevented.\n\n"
							"1. Make the area safe and support the person.\n"
							"2. Record what happened, factually, the same day.\n"
							"3. Report under **RIDDOR** where the law requires it (for example a "
							"specified injury, or an over-seven-day absence).\n"
							"4. Review the risk assessment and change the plan.\n\n"
							"### Lone working\n\n"
							"Tell someone where you are, keep a phone charged, and agree a check-in "
							"time."
						),
					},
					{
						"title": "Moving & handling knowledge check",
						"quiz": True,
						"body": "Five questions on safe moving and handling. Pass mark 70%.",
					},
				],
			},
		],
		"quiz": {
			"title": "Moving & handling knowledge check",
			"questions": [
				{
					"text": "What is the first step in the manual handling hierarchy?",
					"options": ["Assess the risk", "Avoid the hazardous handling", "Reduce the risk"],
					"correct": [1],
				},
				{
					"text": "Who is responsible for health and safety at work?",
					"options": ["The employer only", "The employer and the worker", "The CQC"],
					"correct": [1],
				},
				{
					"text": "You may leave a person suspended in a hoist if:",
					"options": ["It is only for a minute", "Never", "The carer is tired"],
					"correct": [1],
				},
				{
					"text": "A near miss should be:",
					"options": [
						"Ignored if no one was hurt",
						"Reported and recorded",
						"Mentioned at the Christmas party",
					],
					"correct": [1],
				},
				{
					"text": "Which law governs manual handling at work?",
					"options": ["Manual Handling Operations Regulations 1992", "Care Act 2014", "PIDA 1998"],
					"correct": [0],
				},
			],
		},
	},
]


def seed():
	frappe.set_user("Administrator")
	summary = {"admin": None, "learners": [], "courses": [], "batch": None, "certificate": None}

	admin = ensure_user(ADMIN)
	summary["admin"] = {"email": ADMIN["email"], "user": admin, "roles": ADMIN["roles"]}

	learners = {}
	for spec in LEARNERS:
		name = ensure_user({**spec, "roles": ["LMS Student"], "user_type": "Website User"})
		learners[spec["key"]] = name
		summary["learners"].append(
			{"key": spec["key"], "email": spec["email"], "user": name, "scenario": spec["scenario"]}
		)

	ensure_category()

	courses = []
	for spec in COURSES:
		course = ensure_course(spec, admin)
		courses.append(course)
		summary["courses"].append({"name": course.name, "title": course.title, "image": course.image})

	batch = ensure_batch(admin, courses)
	summary["batch"] = {"name": batch.name, "title": batch.title}

	certificate = apply_scenarios(learners, courses, batch, admin)
	summary["certificate"] = certificate

	frappe.db.commit()
	summary["password"] = PASSWORD
	return json.dumps(summary, indent=1, default=str)


def ensure_user(spec):
	"""Create the account if the email is new, then make it match `spec` and reset its password."""
	name = frappe.db.get_value("User", {"email": spec["email"]}, "name")
	if not name:
		doc = frappe.get_doc(
			{
				"doctype": "User",
				"email": spec["email"],
				"first_name": spec["first_name"],
				"last_name": spec["last_name"],
				"user_type": spec.get("user_type", "Website User"),
				"send_welcome_email": 0,
				"roles": [{"role": role} for role in spec["roles"]],
			}
		)
		doc.flags.ignore_permissions = True
		doc.insert(ignore_permissions=True)
		name = doc.name

	doc = frappe.get_doc("User", name)
	have = {row.role for row in doc.roles}
	for role in spec["roles"]:
		if role not in have:
			doc.append("roles", {"role": role})
	doc.enabled = 1
	doc.user_type = spec.get("user_type", doc.user_type)
	doc.new_password = PASSWORD
	doc.flags.ignore_permissions = True
	doc.save(ignore_permissions=True)
	return name


def ensure_category():
	if not frappe.db.exists("LMS Category", CATEGORY):
		# The category's name is the category, so a duplicate insert fails on the primary key.
		frappe.get_doc({"doctype": "LMS Category", "category": CATEGORY}).insert(ignore_permissions=True)
	return CATEGORY


def ensure_course(spec, admin):
	existing = frappe.db.get_value("LMS Course", {"title": spec["title"]}, "name")
	if existing:
		course = frappe.get_doc("LMS Course", existing)
	else:
		course = frappe.get_doc(
			{
				"doctype": "LMS Course",
				"title": spec["title"],
				"short_introduction": spec["intro"],
				"description": spec["description"],
				"category": CATEGORY,
				"image": spec["image"],
				"tags": TAGS,
				"status": "Approved",
				"estimated_minutes": spec["minutes"],
				"published": 0,
				"published_on": nowdate(),
				"instructors": [{"instructor": admin}],
				"enable_certification": 1 if spec.get("certify") else 0,
				"require_passing_score": 1,
				"passing_score": 70,
				"enforce_lesson_completion": 0,
			}
		)
		course.flags.ignore_permissions = True
		course.insert(ignore_permissions=True)

	quiz = ensure_quiz(spec, course, admin)

	chapter_names = []
	for chapter_spec in spec["chapters"]:
		chapter_names.append(ensure_chapter(course, chapter_spec, quiz, admin))

	# Inserting lessons rewrites the course, so save from a fresh copy of it and
	# replace the chapter list wholesale rather than appending to stale state.
	course.reload()
	course.set("chapters", [{"chapter": name} for name in chapter_names])
	course.published = 1
	course.flags.ignore_permissions = True
	course.save(ignore_permissions=True)

	# The lesson counter is maintained by the editor; set it so catalog cards
	# and the course header show the right number without opening the editor.
	frappe.db.set_value(
		"LMS Course",
		course.name,
		"lessons",
		frappe.db.count("Course Lesson", {"course": course.name}),
		update_modified=False,
	)
	return course


def ensure_chapter(course, chapter_spec, quiz, admin):
	name = frappe.db.get_value(
		"Course Chapter", {"course": course.name, "title": chapter_spec["title"]}, "name"
	)
	if name:
		chapter = frappe.get_doc("Course Chapter", name)
	else:
		chapter = frappe.get_doc(
			{
				"doctype": "Course Chapter",
				"title": chapter_spec["title"],
				"course": course.name,
			}
		)
		chapter.flags.ignore_permissions = True
		chapter.insert(ignore_permissions=True)

	lesson_names = [
		ensure_lesson(course, chapter, lesson_spec, quiz, admin) for lesson_spec in chapter_spec["lessons"]
	]
	chapter.reload()
	chapter.set("lessons", [{"lesson": lesson} for lesson in lesson_names])
	chapter.flags.ignore_permissions = True
	chapter.save(ignore_permissions=True)
	return chapter.name


def ensure_lesson(course, chapter, lesson_spec, quiz, admin):
	if lesson_spec.get("assignment"):
		# Assignments are EditorJS blocks, not markdown macros: the course player
		# only renders the submission card from a lesson's `content`.
		values = {
			"chapter": chapter.name,
			"course": course.name,
			"body": "",
			"content": assignment_content(
				lesson_spec, ensure_assignment(course, lesson_spec["assignment"], admin)
			),
			"youtube": "",
			"quiz_id": "",
			"include_in_preview": 0,
		}
	else:
		body = lesson_spec["body"]
		if lesson_spec.get("quiz") and quiz:
			body = f'{body}\n\n{{{{ Quiz("{quiz}") }}}}'
		values = {
			"chapter": chapter.name,
			"course": course.name,
			"body": body,
			"content": "",
			"youtube": lesson_spec.get("youtube") or "",
			"quiz_id": quiz if lesson_spec.get("quiz") else "",
			"include_in_preview": 1 if lesson_spec.get("preview") else 0,
		}

	name = frappe.db.get_value(
		"Course Lesson", {"course": course.name, "title": lesson_spec["title"]}, "name"
	)
	if name:
		frappe.db.set_value("Course Lesson", name, values)
		return name

	lesson = frappe.get_doc({"doctype": "Course Lesson", "title": lesson_spec["title"], **values})
	lesson.flags.ignore_permissions = True
	lesson.insert(ignore_permissions=True)
	return lesson.name


def assignment_content(lesson_spec, assignment):
	"""EditorJS document holding the task text and the assignment block."""
	blocks = [
		{"type": "header", "data": {"text": lesson_spec["title"], "level": 2}},
		{"type": "paragraph", "data": {"text": lesson_spec["intro"]}},
		{"type": "assignment", "data": {"assignment": assignment}},
	]
	return json.dumps({"time": int(now_datetime().timestamp() * 1000), "blocks": blocks, "version": "2.29.0"})


def ensure_assignment(course, config, admin):
	existing = frappe.db.get_value(
		"LMS Assignment", {"title": config["title"], "course": course.name}, "name"
	)
	if existing:
		return existing

	assignment = frappe.get_doc(
		{
			"doctype": "LMS Assignment",
			"title": config["title"],
			"type": config["type"],
			"question": config["question"],
			"answer": config.get("answer") or "",
			"course": course.name,
			"authors": [{"author": admin}],
			"grade_assignment": 1,
			"show_answer": 1,
		}
	)
	assignment.flags.ignore_permissions = True
	assignment.insert(ignore_permissions=True)
	return assignment.name


def ensure_quiz(spec, course, admin):
	title = spec["quiz"]["title"]
	existing = frappe.db.get_value("LMS Quiz", {"title": title, "course": course.name}, "name")
	if existing:
		return existing

	quiz = frappe.get_doc(
		{
			"doctype": "LMS Quiz",
			"title": title,
			"course": course.name,
			"total_marks": len(spec["quiz"]["questions"]),
			"passing_percentage": 70,
			"show_answers": 1,
			"max_attempts": 3,
			"shuffle_questions": 0,
			"authors": [{"author": admin}],
		}
	)
	for question_spec in spec["quiz"]["questions"]:
		question = frappe.get_doc(
			{
				"doctype": "LMS Question",
				"question": question_spec["text"],
				"type": "Choices",
				"marks": 1,
			}
		)
		for index, option in enumerate(question_spec["options"], start=1):
			question.set(f"option_{index}", option)
			question.set(f"is_correct_{index}", 1 if index - 1 in question_spec["correct"] else 0)
		question.flags.ignore_permissions = True
		question.insert(ignore_permissions=True)
		quiz.append("questions", {"question": question.name, "marks": 1})

	quiz.flags.ignore_permissions = True
	quiz.insert(ignore_permissions=True)
	return quiz.name


def ensure_batch(admin, courses):
	title = "UK Care Induction Cohort"
	assessments = [
		{
			"assessment_type": "LMS Quiz",
			"assessment_name": frappe.db.get_value("LMS Quiz", {"course": courses[0].name}, "name"),
		},
		{
			"assessment_type": "LMS Assignment",
			"assessment_name": frappe.db.get_value("LMS Assignment", {"course": courses[0].name}, "name"),
		},
		{
			"assessment_type": "LMS Quiz",
			"assessment_name": frappe.db.get_value("LMS Quiz", {"course": courses[2].name}, "name"),
		},
	]
	assessments = [row for row in assessments if row["assessment_name"]]

	existing = frappe.db.get_value("LMS Batch", {"title": title}, "name")
	if existing:
		# A re-run adds content the batch predates, so top it up rather than skip.
		batch = frappe.get_doc("LMS Batch", existing)
		have = {(row.assessment_type, row.assessment_name) for row in batch.assessment}
		missing = [row for row in assessments if (row["assessment_type"], row["assessment_name"]) not in have]
		if missing:
			batch.reload()
			for row in missing:
				batch.append("assessment", row)
			batch.flags.ignore_permissions = True
			batch.save(ignore_permissions=True)
		return batch

	start = add_days(nowdate(), -14)
	batch = frappe.get_doc(
		{
			"doctype": "LMS Batch",
			"title": title,
			"published": 1,
			"start_date": start,
			"end_date": add_days(start, 28),
			"start_time": "09:00:00",
			"end_time": "17:00:00",
			"timezone": "Europe/London",
			"seat_count": 20,
			"medium": "Online",
			"category": CATEGORY,
			"description": (
				"Induction cohort for new care and support workers: safeguarding, infection "
				"control and medication safety, over four weeks."
			),
			"batch_details": (
				"<p>Welcome to the UK Care Induction Cohort. Complete the safeguarding and "
				"infection prevention courses before your first supervised shift.</p>"
				"<p>Sessions run 09:00-17:00, Europe/London.</p>"
			),
			"instructors": [{"instructor": admin}],
			# Sample content: publishing it must not email every user on the site.
			"notification_sent": 1,
			"courses": [{"course": courses[0].name}, {"course": courses[2].name}],
			"assessment": assessments,
		}
	)
	batch.flags.ignore_permissions = True
	batch.insert(ignore_permissions=True)
	return batch


def apply_scenarios(learners, courses, batch, admin):
	safeguarding, medication, _ipc, dementia = courses[0], courses[1], courses[2], courses[3]

	# L4 is enrolled but has not started; the batch brings the course with it.
	enroll(safeguarding.name, learners["L4"])
	enroll(medication.name, learners["L2"])
	# Carries the file-upload assignment, so an in-progress learner can reach it.
	enroll(dementia.name, learners["L2"])
	enroll(safeguarding.name, learners["L2"])
	enroll(safeguarding.name, learners["L1"])
	enroll(safeguarding.name, learners["L3"])

	for key in ("L1", "L2", "L4"):
		join_batch(batch.name, learners[key])

	safeguarding_lessons = ordered_lessons(safeguarding.name)
	medication_lessons = ordered_lessons(medication.name)

	# L1: everything read, quiz passed, graded, certificate issued.
	complete_lessons(safeguarding.name, learners["L1"], safeguarding_lessons)
	quiz = frappe.db.get_value("LMS Quiz", {"course": safeguarding.name}, "name")
	submit_quiz(quiz, safeguarding.name, learners["L1"], correct=5)
	grade(safeguarding.name, learners["L1"], score=100, passed=True)
	certificate = issue_certificate(learners["L1"], safeguarding, batch)
	link_certificate(safeguarding.name, learners["L1"], certificate)

	# L2: half way through safeguarding, a quarter through medication, quiz untouched.
	complete_lessons(safeguarding.name, learners["L2"], safeguarding_lessons[:2])
	complete_lessons(medication.name, learners["L2"], medication_lessons[:1])

	# L3: read everything, then failed the check and must retake. One of five
	# questions right is 20%, below the 70% pass mark.
	complete_lessons(safeguarding.name, learners["L3"], safeguarding_lessons)
	submit_quiz(quiz, safeguarding.name, learners["L3"], correct=1)
	grade(safeguarding.name, learners["L3"], score=20, passed=False)

	# Assignment states: one submission graded, one still in the evaluator's queue.
	incident = frappe.db.get_value(
		"LMS Assignment",
		{"course": safeguarding.name, "title": "Safeguarding incident report"},
		"name",
	)
	incident_lesson = frappe.db.get_value(
		"Course Lesson",
		{"course": safeguarding.name, "title": "Assignment: Safeguarding incident report"},
		"name",
	)
	submit_assignment(
		incident,
		safeguarding.name,
		incident_lesson,
		learners["L1"],
		(
			'<p>At 14:10 on 9 December 2026 the resident told me: "The night carer '
			'took forty pounds from my purse." Her purse was on the bed and open. '
			"I stayed with her, recorded her words exactly, informed the duty manager "
			"at 14:20 and completed an incident form. The manager notified the "
			"safeguarding lead the same afternoon.</p>"
		),
		status="Pass",
		evaluator=admin,
		comments=(
			"<p>Good factual note. Keep the resident's words in quotes and record "
			"the manager's response verbatim next time.</p>"
		),
	)
	submit_assignment(
		incident,
		safeguarding.name,
		incident_lesson,
		learners["L3"],
		(
			"<p>Resident said money was missing. I told the manager and wrote it "
			"in the book. She seemed upset.</p>"
		),
		status="Not Graded",
	)

	# L4: nothing yet.
	recalculate(safeguarding.name, learners["L4"])
	recalculate(medication.name, learners["L2"])
	recalculate(safeguarding.name, learners["L2"])

	return certificate


def enroll(course, member):
	if frappe.db.exists("LMS Enrollment", {"course": course, "member": member}):
		return
	doc = frappe.get_doc({"doctype": "LMS Enrollment", "course": course, "member": member})
	doc.flags.ignore_permissions = True
	doc.insert(ignore_permissions=True)


def join_batch(batch, member):
	if frappe.db.exists("LMS Batch Enrollment", {"batch": batch, "member": member}):
		return
	doc = frappe.get_doc({"doctype": "LMS Batch Enrollment", "batch": batch, "member": member})
	doc.flags.ignore_permissions = True
	doc.insert(ignore_permissions=True)


def ordered_lessons(course):
	from lms.lms.utils import get_ordered_lesson_rows

	return [row.name for row in get_ordered_lesson_rows(course)]


def complete_lessons(course, member, lessons):
	for lesson in lessons:
		if frappe.db.exists("LMS Course Progress", {"lesson": lesson, "member": member}):
			continue
		chapter = frappe.db.get_value("Course Lesson", lesson, "chapter")
		doc = frappe.get_doc(
			{
				"doctype": "LMS Course Progress",
				"lesson": lesson,
				"chapter": chapter,
				"course": course,
				"member": member,
				"status": "Complete",
			}
		)
		doc.flags.ignore_permissions = True
		doc.insert(ignore_permissions=True)
	recalculate(course, member)


def recalculate(course, member):
	from lms.lms.utils import recalculate_course_progress

	recalculate_course_progress(course, member)


def submit_quiz(quiz, course, member, correct):
	existing = frappe.db.get_value("LMS Quiz Submission", {"quiz": quiz, "member": member}, "name")
	if existing:
		own_submission(existing, "LMS Quiz Submission", member)
		return
	questions = frappe.get_all(
		"LMS Quiz Question",
		filters={"parent": quiz},
		pluck="question",
		order_by="idx asc",
	)
	rows = []
	for index, question_name in enumerate(questions):
		question = frappe.get_doc("LMS Question", question_name)
		options = [i for i in range(1, 11) if question.get(f"option_{i}")]
		right = index < correct
		if right:
			answer = ", ".join(
				question.get(f"option_{i}") for i in options if question.get(f"is_correct_{i}")
			)
		else:
			wrong = next((i for i in options if not question.get(f"is_correct_{i}")), options[0])
			answer = question.get(f"option_{wrong}")
		rows.append(
			{
				"question_name": question_name,
				"question": question.question,
				"answer": answer,
				"is_correct": int(right),
				"marks": int(right),
				"marks_out_of": 1,
			}
		)
	total = len(rows) or 1
	doc = frappe.get_doc(
		{
			"doctype": "LMS Quiz Submission",
			"quiz": quiz,
			"course": course,
			"member": member,
			"result": rows,
			"score": correct,
			"score_out_of": len(rows),
			"percentage": round(correct / total * 100, 2),
			"passing_percentage": 70,
		}
	)
	doc.flags.ignore_permissions = True
	# Learners can only read their own submissions (if_owner), so the row has to
	# be created as the learner, not as the administrator running the seeder.
	original = frappe.session.user
	frappe.set_user(member)
	try:
		doc.insert(ignore_permissions=True)
	finally:
		frappe.set_user(original)


def submit_assignment(assignment, course, lesson, member, answer, status, evaluator=None, comments=""):
	if not assignment or not lesson:
		return
	existing = frappe.db.get_value(
		"LMS Assignment Submission", {"assignment": assignment, "member": member}, "name"
	)
	if existing:
		own_submission(existing, "LMS Assignment Submission", member)
		return
	details = frappe.db.get_value("LMS Assignment", assignment, ["title", "type", "question"], as_dict=True)
	doc = frappe.get_doc(
		{
			"doctype": "LMS Assignment Submission",
			"assignment": assignment,
			"assignment_title": details.title,
			"type": details.type,
			"member": member,
			"member_name": frappe.db.get_value("User", member, "full_name"),
			"answer": answer,
			# Graded below, as the evaluator would: a learner cannot grade themselves.
			"status": "Not Graded",
			"question": details.question,
			"course": course,
			"lesson": lesson,
		}
	)
	doc.flags.ignore_permissions = True
	# Learners can only read their own submissions (if_owner), so the row has to
	# be created as the learner, not as the administrator running the seeder.
	original = frappe.session.user
	frappe.set_user(member)
	try:
		doc.insert(ignore_permissions=True)
	finally:
		frappe.set_user(original)

	if status != "Not Graded" or evaluator or comments:
		frappe.db.set_value(
			"LMS Assignment Submission",
			doc.name,
			{"status": status, "evaluator": evaluator, "comments": comments},
		)


def own_submission(name, doctype, member):
	"""Hand an existing row to its member: without this the learner cannot read it."""
	if frappe.db.get_value(doctype, name, "owner") != member:
		frappe.db.set_value(doctype, name, "owner", member, update_modified=False)


def grade(course, member, score, passed):
	enrollment = frappe.db.get_value("LMS Enrollment", {"course": course, "member": member})
	if not enrollment:
		return
	frappe.db.set_value(
		"LMS Enrollment",
		enrollment,
		{"score": score, "passed_on": now_datetime() if passed else None},
	)


def issue_certificate(member, course, batch):
	existing = frappe.db.get_value("LMS Certificate", {"member": member, "course": course.name}, "name")
	if existing:
		return existing
	doc = frappe.get_doc(
		{
			"doctype": "LMS Certificate",
			"member": member,
			"member_name": frappe.db.get_value("User", member, "full_name"),
			"course": course.name,
			"course_title": course.title,
			"batch_name": batch.name,
			"batch_title": batch.title,
			"issue_date": nowdate(),
			"template": "Certificate",
			"published": 1,
		}
	)
	doc.flags.ignore_permissions = True
	doc.insert(ignore_permissions=True)
	return doc.name


def link_certificate(course, member, certificate):
	enrollment = frappe.db.get_value("LMS Enrollment", {"course": course, "member": member})
	if enrollment and certificate:
		frappe.db.set_value("LMS Enrollment", enrollment, {"certificate": certificate})
