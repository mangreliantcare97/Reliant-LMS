def q(text, opts, ans, fb):
    return {"q": text, "opts": opts, "ans": ans, "fb": fb}


COURSES = [
    {
        "slug": "lone-working",
        "image": "/files/47.jpg",
        "title": "Lone Working Safety",
        "short": "Risk assessment, planning, communication and safe responses for staff who work alone. Mandatory only where the employer's risk assessment shows lone working.",
        "overview": "This course explains how to work safely when you are alone, whether in a person's home, a supported living setting, a community visit or an isolated part of a building. It covers the law, risk assessment, planning visits, communication and check-in systems, responding to aggression or emergencies and reporting.",
        "audience": "Health and social care staff who work alone or without direct supervision, including home care workers, personal assistants, community nurses, supported living staff, cleaners, maintenance workers and managers.",
        "prerequisites": "None. Staff should also complete their employer's lone working policy, personal safety training and local emergency procedures.",
        "jurisdiction": "Great Britain (England, Scotland and Wales), with England adult social care context",
        "duration": 40,
        "tags": "lone working, personal safety, home care, community, risk assessment",
        "course_type": "Theory only, non-accredited; optional unless the employer's risk assessment identifies lone-working activities",
        "review_date": "18 December 2026",
        "limitations": "This course is only mandatory where the employer's risk assessment identifies lone-working activities; otherwise it is optional or not applicable to a role. It does not replace risk assessment, personal safety training, the employer's lone working policy, a personal alarm or phone system, or emergency procedures. It is not self-defence training. If you are in immediate danger, call 999.",
        "objectives": [
            "Explain what lone working is and the employer's and worker's duties.",
            "Plan a lone visit and use communication and check-in arrangements to reduce risk.",
            "Respond safely to aggression, accidents and missed check-ins, and report concerns.",
        ],
        "sources": ["hswa_1974", "mgmt_hsw_regs", "hse_lone_worker", "hse_lone_risks", "hse_indg73", "cqc_reg12"],
        "modules": [
            {
                "title": "Module 1 Lone working and the law",
                "image": "/files/38.jpg",
                "lesson_title": "Who is a lone worker and what must employers do",
                "body": """
<h2>What is lone working?</h2>
<p>Lone working means working without direct supervision or with no colleague nearby. It does not only mean being the only person in a building. It includes care workers visiting people in their own homes, supported living staff on night shifts, community nurses, cleaners and maintenance staff working in empty areas, and staff working alone in a satellite office.</p>
<p>Lone working is not illegal, but it must be managed. Many care tasks, such as personal care in a person's home or supporting someone with a history of aggression, carry risks that are greater when no one is nearby.</p>
<h2>Employer and worker duties</h2>
<p>Under the Health and Safety at Work etc. Act 1974 and the Management of Health and Safety at Work Regulations 1999, employers must assess the risks to lone workers and put controls in place. HSE guidance says employers should:</p>
<ul>
<li>involve staff and their representatives in risk assessment;</li>
<li>assess the risks of lone working and put measures in place;</li>
<li>provide information, instruction, training and supervision;</li>
<li>provide suitable equipment, such as a phone, alarm or personal device, and training to use it;</li>
<li>have procedures for check-in, missed check-ins and emergencies.</li>
</ul>
<p>Workers must follow the safe systems of work, use equipment properly, cooperate with training and report hazards and incidents.</p>
<h2>Factors that increase risk</h2>
<ul>
<li>The person, family member or visitor: aggression, substance use, mental distress, safeguarding concerns.</li>
<li>The location and travel: isolated areas, poor mobile signal, parking, animals, deprivation and crime.</li>
<li>The task: personal care, lone manual handling, medication, infection exposure, working at height.</li>
<li>The worker: new or inexperienced staff, pregnancy, disability, fatigue, young workers.</li>
<li>Time and weather: night visits, lone opening and closing, extreme heat or cold.</li>
</ul>
<p><strong>Scenario:</strong> A home care provider asks a new worker to do a first visit alone to a person with a known history of aggression, with no check-in call arranged. This should not happen. The risk assessment should require shadowing, a buddy system or regular check-ins for a new worker until they are assessed as ready.</p>
""",
                "check": [
                    q("When should lone working training be mandatory for a role?",
                      ["Where the employer's risk assessment identifies lone-working activities", "For every employee in every role, always",
                       "Only for managers", "Only for staff who drive"], [0],
                      "Lone working training is mandatory where the risk assessment identifies lone-working activities. Otherwise it may be optional or not applicable."),
                    q("Which of these are employer duties for lone workers? Select all that apply.",
                      ["Assess the risks of lone working", "Provide check-in systems and equipment", "Provide training and supervision",
                       "Leave staff to manage all risks alone"], [0, 1, 2],
                      "Employers must assess risks, provide systems, equipment, training and supervision. Lone workers should not be left to manage all risks alone."),
                    q("True or false: Lone working is illegal.",
                      ["True", "False"], [1],
                      "Lone working is not illegal. It must be risk assessed and managed so far as is reasonably practicable."),
                ],
            },
            {
                "title": "Module 2 Preparing for and carrying out lone visits",
                "image": "/files/71.jpg",
                "lesson_title": "Plan, check, visit and check out",
                "body": """
<h2>Before the visit</h2>
<ul>
<li>Read the risk assessment and care plan for the person, including any risks of aggression, animals, smoking, infection or unsafe premises.</li>
<li>Check the address, access details and how to get there, including parking and mobile signal.</li>
<li>Share your rota, visit times and travel details with the office or a family member.</li>
<li>Make sure your work phone or personal alarm is charged and working. Carry emergency contact numbers.</li>
<li>Check whether you need a second worker or specialist equipment. If so, do not visit alone.</li>
<li>Have a check-in plan: when you will check in, how, and what happens if you do not.</li>
</ul>
<h2>During the visit</h2>
<ul>
<li>Assess the environment when you arrive. If something feels unsafe, do not enter. Ring the office and follow policy.</li>
<li>Introduce yourself and explain who you are.</li>
<li>Keep your phone or alarm on your person, not in a bag at the door.</li>
<li>Be aware of exits and keep a route to the door.</li>
<li>If a person or visitor becomes aggressive, stay calm, keep distance, avoid blocking exits, use de-escalation and leave if it is safe. Call 999 if you are in immediate danger.</li>
<li>Do not perform tasks that need two people, such as unsafe lifts or hoisting, on your own. Arrange help.</li>
<li>Do not accept gifts or personal social contact that crosses professional boundaries.</li>
</ul>
<h2>After the visit</h2>
<ul>
<li>Check in with the office as required and record your visit.</li>
<li>Report any incident, near miss or concern about the person's safety or environment.</li>
<li>Update risk information if something has changed.</li>
</ul>
<p><strong>Scenario:</strong> You arrive at a person's home and hear a dog barking aggressively behind the door, with no answer. You should not enter. Step away to a safe place, ring the office and follow the lone working and animal risk procedures. You may need a second worker or a different arrangement.</p>
""",
                "check": [
                    q("What should you do before a lone home visit?",
                      ["Check the risk assessment and care plan, make sure your phone or alarm works and share your visit details",
                       "Skip reading the care plan to save time", "Leave your phone in the car", "Tell nobody where you are going"], [0],
                      "Planning, risk information, working equipment and shared schedules are essential for lone worker safety."),
                    q("During a lone visit, a person becomes threatening. What should you do? Select all that apply.",
                      ["Keep a safe distance and stay calm", "Leave if it is safe to do so", "Call 999 if you are in immediate danger",
                       "Block the person's exit so they cannot move"], [0, 1, 2],
                      "Keep distance, use calm communication, leave if safe and call 999 in immediate danger. Blocking exits increases risk."),
                    q("You injure your back while working alone at a person's home. What should you do?",
                      ["Stop, call for help using your phone or alarm and follow the lone worker emergency procedure", "Try to drive yourself to hospital while in severe pain",
                       "Wait until your next visit to report it", "Hide the injury so you are not blamed"], [0],
                      "Call for help, make yourself safe and follow the lone worker emergency and accident reporting procedures."),
                ],
            },
            {
                "title": "Module 3 Communication, escalation and wellbeing",
                "image": "/files/41.jpg",
                "lesson_title": "Check-in systems and learning from incidents",
                "body": """
<h2>Check-in systems</h2>
<p>Employers should have a clear system for lone workers to check in and out. This may be a phone call, text message, app or monitored alarm. The system should include an agreed deadline and a missed check-in procedure. The office should try to contact the worker and, if there is no response and there is reason for concern, follow the escalation plan, which may include a welfare check by a colleague, the police or the emergency services. Never ignore a missed check-in.</p>
<h2>Escalation and emergency contacts</h2>
<p>Keep a list of emergency contacts: your manager or on-call manager, the office, the emergency services, the local authority safeguarding team and the person's GP or district nurse where relevant. For home care, the office may coordinate with the local authority. In an emergency, call 999 first.</p>
<h2>Personal safety equipment</h2>
<p>Use the equipment your employer provides, such as a mobile phone, personal alarm, lone worker device or torch. Check it works before each shift. Do not rely only on a personal mobile phone unless your employer's risk assessment allows it. Keep your phone charged.</p>
<h2>Wellbeing and support</h2>
<p>Lone working can be isolating and stressful. Report incidents, threats and near misses so your employer can act. After a serious incident, ask for debriefing and support. HSE guidance says employers should provide training, supervision and ways for lone workers to raise concerns. You should not be blamed for reporting a risk or an incident.</p>
<p><strong>Scenario:</strong> You miss your scheduled check-in because your phone has no signal. You should ring the office as soon as you get a signal and explain what happened, even if you are safe. The office should record the missed check-in and review the communication arrangements for that area.</p>
<p><strong>Reflection:</strong> What is your check-in arrangement, and what would you do if you had no phone signal at a visit?</p>
""",
                "check": [
                    q("What should happen if a lone worker misses a check-in?",
                      ["The office follows the missed check-in procedure, attempts contact and escalates to a welfare check or emergency services if concerned",
                       "Nothing until the next day", "The worker is automatically dismissed", "The office waits for the worker to call whenever they like"], [0],
                      "A missed check-in must never be ignored. The employer should follow the agreed escalation procedure."),
                    q("Which of these reduce risk for lone workers? Select all that apply.",
                      ["Sharing your rota and visit details", "Keeping your phone charged", "Using the agreed check-in system",
                       "Carrying large amounts of cash"], [0, 1, 2],
                      "Shared schedules, charged phones and check-ins reduce risk. Carrying cash increases the risk of theft."),
                    q("True or false: You should always challenge an aggressive person alone rather than leaving.",
                      ["True", "False"], [1],
                      "Your safety comes first. Leave if it is safe and call for help or 999. You are not expected to confront aggression alone."),
                ],
            },
        ],
        "final": [
            q("What is lone working?",
              ["Working without direct supervision or with no colleague nearby", "Only working night shifts",
               "Only working in a person's home", "Only working when a manager is absent"], [0],
              "Lone working includes anyone working without direct supervision or with no colleague nearby, whether in a care home, community or office."),
            q("What is the employer's main duty to lone workers?",
              ["Assess the risks and put safe systems, training, equipment and supervision in place", "Tell workers it is their responsibility",
               "Ban all lone working", "Provide a mobile phone only"], [0],
              "Employers must risk assess lone working and provide controls, training, equipment, supervision and check-in procedures."),
            q("True or false: Lone working is only an issue for home care workers.",
              ["True", "False"], [1],
              "Lone working affects anyone without nearby colleagues or supervision, including cleaners, maintenance staff, supported living staff and community workers."),
            q("Which of these should you do before a lone visit? Select all that apply.",
              ["Read the risk assessment and care plan", "Share your visit details with the office", "Check your phone or alarm is charged",
                       "Tell the office you will not be contactable"], [0, 1, 2],
              "Read the risk information, share visit details and check equipment. You should always be contactable through the agreed system."),
            q("You arrive at a house and feel unsafe because a visitor is shouting aggressively. What should you do?",
              ["Do not enter, move to a safe place and contact the office, calling 999 if in immediate danger",
                       "Enter quickly and hope it stops", "Shout back", "Wait silently in the doorway"], [0],
              "Do not put yourself at risk. Stay out, contact the office and call 999 if threatened or in danger."),
            q("What is a missed check-in procedure?",
              ["An agreed plan for what the office does if a lone worker does not check in by the deadline",
               "A staff absence form", "A type of personal alarm", "A rota change request"], [0],
              "The missed check-in procedure sets out how to try to contact the worker and when to escalate to a welfare check or emergency services."),
            q("Why should you report near misses and threats as a lone worker?",
              ["So the risk assessment and safety arrangements can be reviewed and improved", "To get the person into trouble",
                       "Because managers like paperwork", "It is not necessary if nothing happened"], [0],
              "Reporting near misses and threats helps the employer review risks and improve safety for the worker and others."),
            q("Which of these are safe practices during a lone visit? Select all that apply.",
              ["Keeping your phone on your person", "Being aware of exits", "Avoiding unsafe lone manual handling",
                       "Leaving your phone in your bag by the front door"], [0, 1, 2],
              "Keep your phone with you, know your exit and avoid unsafe lone manual handling. A phone left at the door may be out of reach."),
            q("What should you do if a person in the community has an emergency and you are alone?",
              ["Call 999, follow the emergency plan and give first aid within your training until help arrives",
               "Leave them alone and go to your next visit", "Call your manager first and wait", "Take them in your car to hospital"], [0],
              "Call 999 first, provide help within your competence and follow the local emergency and lone worker procedures."),
            q("Which of these support lone workers after a serious incident?",
              ["Debriefing, supervision and access to support services", "Being told to forget it", "Working extra shifts without support",
                       "Being blamed for reporting the incident"], [0],
              "Debriefing, supervision and wellbeing support help workers recover and help the organisation learn. Workers should not be blamed for reporting."),
        ],
    },
    {
        "slug": "medication-administration-theory",
        "image": "/files/pills_closeup.jpg",
        "title": "Medication Administration: Theory and Safe Practice Principles",
        "short": "Safe medication administration principles, records, consent, errors and storage for care staff. Theory only; completion does not authorise you to administer medicines.",
        "overview": "This course explains the principles of safe medication administration in adult social care. It covers roles and scope, the checks that must be made before giving medicines, records, consent, errors and near misses, storage and disposal, and working with prescribers and pharmacists.",
        "audience": "Care staff who support people with their medicines, including those preparing for employer-authorised administration training, and managers who oversee medicines.",
        "prerequisites": "None for this theory course. Before administering any medicine, you must have your employer's written authorisation, relevant training, supervised practice and a competency assessment under local policy.",
        "jurisdiction": "England (CQC, NICE SC1 and NG67, Skills for Care guidance). Medicines law is UK-wide with some variations.",
        "duration": 60,
        "tags": "medication administration, medicines, MAR, care, theory only, non-accredited",
        "course_type": "Theory only, non-accredited; completion does not authorise administration of medicines",
        "review_date": "18 December 2026",
        "limitations": "Completing this course does not authorise you to administer medicines and does not make you medication competent. You may only administer medicines if your employer authorises it and you have completed the required training, supervised practice and competency assessment under local policy. This course does not replace local medicines policy, prescriber instructions, the product information or advice from a pharmacist or prescriber. It does not cover advanced practice, controlled drugs in detail or clinical prescribing. If you are unsure, do not administer and escalate.",
        "objectives": [
            "Explain the roles, authorisation and local policy requirements for safe medicines administration.",
            "Apply the required checks before and after administering medicines, and record them accurately.",
            "Respond safely to refusals, errors, near misses and unsafe storage or disposal situations.",
        ],
        "sources": ["cqc_meds_competence", "cqc_meds_mgmt", "cqc_mar", "cqc_meds_delegate", "cqc_meds_gov", "nice_sc1", "nice_ng67", "cqc_reg12", "s4c_meds_comp"],
        "modules": [
            {
                "title": "Module 1 Scope, roles and safe systems",
                "image": "/files/60.jpg",
                "lesson_title": "Who may give medicines and within what limits",
                "body": """
<h2>Why medicines are a high-risk area</h2>
<p>Medicines can cause serious harm if given to the wrong person, in the wrong dose, by the wrong route, at the wrong time or when not prescribed. In adult social care, CQC expects providers to have safe systems for medicines management, trained and competent staff, accurate records, appropriate storage and clear arrangements for working with prescribers, pharmacists and other services. CQC Regulation 12 requires safe care and treatment, including the safe management of medicines.</p>
<h2>Who can administer medicines?</h2>
<p>Administering medicines is a regulated activity in law. Registered nurses and other registered healthcare professionals administer medicines within their professional standards and scope. Care workers may administer medicines only where:</p>
<ul>
<li>their employer has authorised them to do so and local policy allows it;</li>
<li>they have completed the required training, supervised practice and a competency assessment;</li>
<li>they are competent for the medicine, route and task;</li>
<li>the medicine has been prescribed for that person, or is covered by an agreed local policy such as a homely remedy protocol;</li>
<li>they follow the prescriber's instructions and the local medicines policy.</li>
</ul>
<p>CQC and NICE guidance stress that delegation of medicines tasks does not transfer professional accountability. Registered managers and nurses remain accountable for delegation and oversight. If you are asked to give a medicine that is not within your training, competence or authorisation, do not give it. Explain and escalate.</p>
<h2>Consent and mental capacity</h2>
<p>People have the right to accept or refuse medicines where they have capacity. Under the Mental Capacity Act 2005, if a person lacks capacity for a particular decision about their medicine, a best interests decision must be made with appropriate consultation and the least restrictive option. Covert administration (hiding medicine in food or drink) is only permissible in specific circumstances with proper assessment, legal advice and documentation under local policy. Never crush tablets or hide medicines without authorisation.</p>
<p><strong>Scenario:</strong> A colleague asks you to give a resident's antibiotics because the care home is short-staffed, even though you have not been assessed as competent for that route. You should decline politely, explain that you are not authorised for that task and tell the manager or nurse so the medicine is given safely and on time.</p>
""",
                "check": [
                    q("What authorises a care worker to administer medicines?",
                      ["Their employer's authorisation, required training, supervised practice and a competency assessment under local policy",
                       "A colleague asking them to help", "A resident's relative requesting it", "Reading a leaflet about the medicine"], [0],
                      "Care workers need employer authorisation, training, supervised practice and competence assessment before administering medicines."),
                    q("Which checks should be made before you administer a prescribed medicine? Select all that apply.",
                      ["Check the person's identity", "Check the prescription or medicines record, dose, route and time",
                       "Check for allergies and expiry", "Ask another resident if the tablet looks right"], [0, 1, 2],
                      "Check the person, prescription, dose, route, time, allergies and expiry. Never rely on another resident."),
                    q("A prescription is unclear or the dose is missing. What should you do?",
                      ["Do not administer until the prescription is clarified with the prescriber or pharmacist, and notify your manager",
                       "Guess the usual dose", "Ask the resident what they normally take", "Skip the medicine and say nothing"], [0],
                      "Never guess. Query unclear prescriptions with the prescriber or pharmacist, record and escalate."),
                ],
            },
            {
                "title": "Module 2 Safe administration and medication records",
                "image": "/files/62.jpg",
                "lesson_title": "Right person, right medicine, right record",
                "body": """
<h2>The standard checks</h2>
<p>Safe administration depends on a series of checks before the medicine is given. These are often described as the rights of administration:</p>
<ul>
<li><strong>Right person:</strong> confirm identity using the approved method, such as name, date of birth and photograph where used. Do not rely on room or bed number.</li>
<li><strong>Right medicine:</strong> check the name, strength and form against the prescription or medicines administration record (MAR).</li>
<li><strong>Right dose:</strong> check the amount against the current prescription.</li>
<li><strong>Right route:</strong> tablets, liquid, patches, eye drops, inhalers and injections are different routes and require appropriate competence.</li>
<li><strong>Right time:</strong> check the prescribed time and frequency.</li>
<li><strong>Right documentation:</strong> sign the MAR or electronic record immediately after administration.</li>
</ul>
<p>Also check the reason for the medicine, allergies, expiry date, the person's consent, and whether the person is able to swallow safely. Prepare medicines in a clean, well-lit area, clean your hands, use a medicine pot and avoid touching tablets. Follow your training for specific routes. For as-needed (PRN) medicines, follow the prescriber's protocol, the reason for use, maximum dose and the record of effect.</p>
<h2>Recording</h2>
<p>Medicines records must be accurate, prompt and complete. Sign and time the MAR only after the medicine has been given. Record refused, omitted, delayed or vomited doses and what you did about them. Never pre-sign, alter entries to hide mistakes or record for a colleague. Correct errors according to local policy, usually by drawing a single line through the error, initialling and dating it, so the original entry remains readable. Follow local policy for electronic systems, including not sharing logins.</p>
<h2>Refusals and capacity</h2>
<p>If a person with capacity refuses a medicine, respect the refusal, explain any risks, record it, tell the appropriate person and seek advice. Do not hide medicine in food or force it. If the person lacks capacity for that decision, the refusal and best interests decision should be managed under the Mental Capacity Act 2005 and local policy, with prescriber and nurse involvement.</p>
<p><strong>Scenario:</strong> A resident refuses their morning tablets and says they feel sick. You should not force or hide them. Record the refusal and reason, tell the nurse or manager and monitor the person, as the prescribed medicine may need review.</p>
""",
                "check": [
                    q("When should you sign the medication administration record (MAR)?",
                      ["Immediately after the medicine has been given, including the time", "Before you give it, to save time",
                       "At the end of the shift for all medicines", "Only if the resident asks you to"], [0],
                      "Sign and time the record only after administration. Pre-signing creates dangerous gaps and false records."),
                    q("Which of these should be recorded on the medicines record? Select all that apply.",
                      ["That a dose was given, with the time", "That a dose was refused and why", "That a dose was omitted or vomited and what you did",
                       "A dose you plan to give later"], [0, 1, 2],
                      "Record what actually happened: given, refused, omitted or vomited and the action taken. Do not record future administrations."),
                    q("A resident with capacity refuses their medicine. What should you do?",
                      ["Respect the refusal, explain the risks, record it and inform the nurse or manager", "Hide it in their food",
                       "Hold them and give it by force", "Give it to another resident who has the same tablets"], [0],
                      "A capable adult can refuse. Record the refusal, inform the team and never force, hide or share medicines."),
                ],
            },
            {
                "title": "Module 3 Errors, storage and improvement",
                "image": "/files/61.jpg",
                "lesson_title": "When things go wrong and how to keep systems safe",
                "body": """
<h2>Medication errors and near misses</h2>
<p>A medication error is any preventable event that may cause or lead to harm, including wrong dose, wrong medicine, wrong person, wrong time, missed dose, wrong route or failure to record. A near miss is when an error is discovered before the medicine is given.</p>
<p>If you make or discover an error:</p>
<ol>
<li>Check the person's condition and call for medical help if there is any immediate concern.</li>
<li>Tell your manager, nurse or prescriber immediately. Do not wait until the end of the shift.</li>
<li>Follow the local incident and safeguarding procedures and record the facts accurately.</li>
<li>Be open and honest with the person and their family in line with the duty of candour and your manager's guidance.</li>
<li>Keep relevant packaging, records and equipment for investigation.</li>
<li>Take part in the review so the system can be improved.</li>
</ol>
<p>Errors should be handled as learning opportunities as well as safety incidents. CQC expects providers to investigate medicines errors and use them to improve practice.</p>
<h2>Storage and disposal</h2>
<ul>
<li>Store medicines in their original containers, labelled with the person's name and directions, in a clean, secure place according to local policy and product instructions.</li>
<li>Some medicines need refrigeration. Keep a temperature record and follow the cold chain instructions.</li>
<li>Controlled drugs, if stocked, need extra security, records and checks according to the law and local policy.</li>
<li>Do not transfer medicines between containers or combine tablets. Never return dispensed medicines to stock.</li>
<li>Dispose of unwanted or expired medicines through the approved pharmacy or waste contractor. Record disposal as required. Do not put medicines in general waste or the sink.</li>
<li>Report missing medicines immediately.</li>
</ul>
<h2>Working with others</h2>
<p>Good medicines management involves the person, carers, prescribers, pharmacists, nurses and managers. Medicines should be reviewed regularly, especially after hospital discharge or a change in condition. Self-medication can be supported where the person is assessed as able and a risk assessment is in place. Raise concerns about polypharmacy, side effects or a medicine no longer needed with the appropriate professional.</p>
<p><strong>Scenario:</strong> You realise you gave a resident another resident's tablet. Tell your manager and the prescriber immediately, monitor the resident for any ill effects and record what happened. The organisation should complete a medication incident review and consider whether competency or procedures need attention.</p>
""",
                "check": [
                    q("You realise you have given a resident the wrong medicine. What should you do first?",
                      ["Check the resident's condition, get medical help if needed and report immediately to your manager and prescriber",
                       "Wait until the end of the shift", "Record it as given and say nothing", "Give the correct medicine straight away without advice"], [0],
                      "Immediate safety checks and prompt reporting are essential. The prescriber or nurse must advise on what to do next."),
                    q("Which of these are safe storage practices for medicines? Select all that apply.",
                      ["Keeping medicines in their original labelled containers", "Storing them securely according to policy",
                       "Recording fridge temperatures for medicines that need refrigeration", "Returning unused medicines to the general stock cupboard"], [0, 1, 2],
                      "Keep medicines in original containers, store securely and monitor fridge temperatures. Dispensed medicines should never be returned to stock."),
                    q("You find an out-of-date medicine on the medicines trolley. What should you do?",
                      ["Do not give it; remove and quarantine it according to local policy and report it", "Give it and note the date",
                       "Put it back in the cupboard", "Dispose of it in general waste"], [0],
                      "Do not administer expired medicines. Quarantine and report them and follow the local disposal process."),
                ],
            },
        ],
        "final": [
            q("Does completing this course authorise you to administer medicines?",
              ["No. You need employer authorisation, training, supervised practice and competency assessment under local policy",
               "Yes, if you pass the quiz", "Yes, if a colleague asks you to help", "Yes, for all oral medicines"], [0],
              "This is a theory course. Administration requires employer authorisation, training and assessed competence."),
            q("Who is accountable for delegated medicines tasks in a care home?",
              ["The registered professional or manager remains accountable for delegation, with oversight by the provider",
               "Nobody, because the task was delegated", "The resident's family", "The pharmacy only"], [0],
              "Delegation does not remove professional accountability. Providers must have oversight and competent staff."),
            q("Which of these are among the rights of medication administration? Select all that apply.",
              ["Right person", "Right medicine", "Right dose", "Right room colour"], [0, 1, 2],
              "The rights include person, medicine, dose, route, time and documentation. Room colour is irrelevant."),
            q("What should you do if a resident with capacity refuses their medicine?",
              ["Respect the refusal, explain the risks, record it and tell the nurse or manager", "Hide it in food",
                       "Force them to take it", "Give it later without telling anyone"], [0],
              "A capable adult can refuse. Record the refusal, inform the team and do not force or covertly administer."),
            q("True or false: You should sign the medicines record before giving the medicine to save time.",
              ["True", "False"], [1],
              "Never pre-sign. Records must be completed immediately after administration so they accurately show what has happened."),
            q("What is a near miss in medicines administration?",
              ["An error found before the medicine is given", "A medicine that has passed its expiry date",
               "A resident who refuses their medicine", "A medicine stored in a fridge"], [0],
              "A near miss is a prevented error. Reporting near misses helps improve systems before harm occurs."),
            q("You give the wrong dose to a resident. What is the correct response?",
              ["Check the person, seek medical advice, report immediately, record factually and take part in the review",
               "Give another dose to make up for it", "Write the correct dose in the record only", "Hide the error to avoid trouble"], [0],
              "Safety first, prompt reporting, honest recording and learning from the incident are required."),
            q("How should unused or expired medicines be disposed of?",
              ["Through the approved pharmacy or waste contractor, with records, as required by local policy",
                       "In general waste", "Down the sink", "Returned to the stock cupboard for another resident"], [0],
              "Medicines must be disposed of safely and lawfully through the approved route and recorded."),
            q("Which of these are safe medicines practices? Select all that apply.",
              ["Washing hands before preparing medicines", "Checking the MAR against the prescription", "Recording refused doses and informing the team",
                       "Crushing tablets to make them easier to swallow without advice"], [0, 1, 2],
              "Hand hygiene, checking records and reporting refusals are safe. Altering medicines, such as crushing tablets, needs proper authorisation and advice."),
            q("What should you do if you are unsure about a medicine task?",
              ["Do not proceed; check the policy and ask your manager, nurse or pharmacist", "Guess and carry on",
                       "Ask another care worker without medicines training", "Give half the dose to be safe"], [0],
              "If in doubt, stop and escalate. Guessing or improvising with medicines can cause serious harm."),
        ],
    },
    {
        "slug": "medication-competency",
        "image": "/files/62.jpg",
        "title": "Medication Competency: Theory and Workplace Observation Checklist",
        "short": "Revision of medication competence plus a structured workplace observation checklist. Online quiz alone is not enough: a competent assessor must observe and sign off.",
        "overview": "This course supports care staff and their assessors in preparing for and completing a workplace medication competency assessment. It covers what competence means, how observation works and the criteria in the observation checklist.",
        "audience": "Care staff who administer medicines and are preparing for competency assessment, and the managers or registered professionals who assess them.",
        "prerequisites": "Complete medication administration theory training and your employer's medicines policy. You must be authorised by your employer before administering medicines in the workplace.",
        "jurisdiction": "England (CQC and Skills for Care medicines guidance)",
        "duration": 60,
        "tags": "medication competency, observation, assessment, medicines, care, checklist",
        "course_type": "Theory plus workplace observation checklist; final competency sign-off by an appropriately competent assessor is mandatory",
        "review_date": "18 December 2026",
        "limitations": "This course does not make you medication competent and cannot substitute for direct observation of your practice by a competent assessor. Passing the quiz shows knowledge only. Final sign-off must be completed by an appropriately competent assessor appointed by your employer, following local policy and the Skills for Care medicines competency assessment guidance. Competence must be reviewed regularly, after changes and after incidents. This course does not authorise the administration of medicines.",
        "objectives": [
            "Describe the knowledge, skills and behaviours that make up medication competence.",
            "Explain how workplace observation, questioning and records review are used to assess competence.",
            "Use the observation checklist to prepare for assessment and understand what happens if gaps are found.",
        ],
        "sources": ["cqc_meds_competence", "s4c_meds_comp", "cqc_mar", "cqc_meds_delegate", "nice_sc1", "cqc_meds_gov", "cqc_reg12"],
        "modules": [
            {
                "title": "Module 1 What medication competence means",
                "image": "/files/pills_closeup.jpg",
                "lesson_title": "More than passing a quiz",
                "body": """
<h2>Competence in medicines</h2>
<p>Competence in medication administration means having the knowledge, skills and behaviours to give medicines safely and to recognise and respond when something is wrong. CQC guidance on training and competence says staff must be suitably trained, competent and supervised to carry out their role safely. Skills for Care publishes a medicines competency assessment guide for adult social care settings.</p>
<p>Competence covers the whole medicines process, including:</p>
<ul>
<li>ordering, receiving and checking medicines;</li>
<li>safe storage, including fridge temperatures and security;</li>
<li>confirming identity, consent and allergies;</li>
<li>the rights of administration: right person, medicine, dose, route, time and documentation;</li>
<li>infection prevention and safe preparation;</li>
<li>privacy and dignity;</li>
<li>recording accurately, including refusals and omissions;</li>
<li>PRN medicines and monitoring their effect;</li>
<li>handling errors, near misses and concerns;</li>
<li>safe disposal and returns.</li>
</ul>
<h2>Training plus assessed practice</h2>
<p>Reading a policy or completing e-learning is not enough. Staff must show they can apply their knowledge in real or simulated practice, communicate with residents, follow local policy and recognise when to stop and ask for help. A competent assessor should observe the staff member carrying out medicines tasks, ask questions about scenarios, review records and confirm that the person can work safely without prompting.</p>
<p><strong>Scenario:</strong> A new care worker has completed online medicines training and scored 90% on a quiz. Their manager asks them to start administering medicines the next day without any observed practice. This is unsafe and does not meet CQC expectations. The worker should complete supervised practice and a competency assessment first.</p>
""",
                "check": [
                    q("What does medication competence include?",
                      ["Knowledge, observed skills and safe behaviours across the whole medicines process", "Only passing a multiple-choice test",
                       "Only knowing tablet names", "Only reading a policy"], [0],
                      "Competence combines knowledge with observed practical skills, judgement and behaviours in the workplace."),
                    q("Which of these should be part of a medication competency assessment? Select all that apply.",
                      ["Direct observation of medicines administration", "Review of medicines records completed by the worker",
                       "Scenario questions and professional discussion", "Only a written exam"], [0, 1, 2],
                      "Competency assessment uses observation, record review and questioning. A written exam alone does not show practical competence."),
                    q("True or false: Passing this course quiz is sufficient to be signed off as medication competent.",
                      ["True", "False"], [1],
                      "The quiz checks knowledge only. Final competency requires direct observation and sign-off by a competent assessor."),
                ],
            },
            {
                "title": "Module 2 Assessment in the workplace",
                "image": "/files/34.jpg",
                "lesson_title": "How observation and sign-off work",
                "body": """
<h2>The assessor</h2>
<p>Final sign-off should be completed by an appropriately competent assessor, for example a registered manager, registered nurse or a senior care worker who has been trained and appointed to assess medicines competence under local policy. The assessor must be competent in the medicines tasks being assessed and must be able to observe practice safely without taking over the task unless there is an emergency or error.</p>
<h2>What the assessor observes</h2>
<p>The assessor will typically observe the worker in real or simulated administration and check:</p>
<ul>
<li>that the worker checks identity, prescription/MAR, dose, route, time and allergies;</li>
<li>that consent, privacy and dignity are respected;</li>
<li>that hand hygiene and infection prevention are followed;</li>
<li>that the medicine is prepared and administered correctly;</li>
<li>that the record is completed accurately and promptly;</li>
<li>that the worker follows policy for refusals, omissions and PRN medicines;</li>
<li>that the worker can explain what to do in scenarios such as an error, an unclear prescription or a missing medicine;</li>
<li>that the worker recognises their limits and escalates appropriately.</li>
</ul>
<h2>Before, during and after assessment</h2>
<p>Before assessment, read the local policy, complete the theory course and practise under supervision. During assessment, do the task as you would normally, do not cut corners and ask for clarification if you are unsure. If an error occurs or someone is at risk, the assessor must intervene and the incident must be reported and followed up.</p>
<p>After assessment, the assessor should give clear feedback, record the outcome and agree an action plan for any gaps. If competence is not demonstrated, the worker must not administer medicines without supervision until retraining and successful reassessment. The assessment should be repeated at intervals set by local policy and after any significant change or medication error.</p>
<p><strong>Scenario:</strong> During observation, a staff member cannot explain what to do when a resident has missed a dose. The assessor records a gap in knowledge of local procedures and agrees further training and reassessment before sign-off.</p>
""",
                "check": [
                    q("Who can complete the final medication competency sign-off?",
                      ["An appropriately competent assessor appointed under local policy, such as a registered manager, nurse or trained senior assessor",
                       "A colleague who has read the policy", "The worker themselves", "A friend or family member"], [0],
                      "Final sign-off must be by a competent assessor appointed under local policy, following the Skills for Care guidance."),
                    q("Which criteria should an assessor observe during medicines administration? Select all that apply.",
                      ["Correct checks of person, medicine, dose, route and time", "Consent, privacy and dignity",
                       "Hand hygiene and safe preparation", "Signing the MAR before the medicine is given"], [0, 1, 2],
                      "The assessor checks the rights of administration, consent, dignity, hygiene and accurate recording after administration. Pre-signing is unsafe."),
                    q("What should happen if a worker cannot demonstrate competence in an assessment?",
                      ["They should receive feedback, an action plan and further training and reassessment before unsupervised practice",
                       "They should be signed off anyway", "They should be dismissed immediately", "They should only handle harmless medicines"], [0],
                      "Gaps should be addressed with feedback, support and reassessment. Staff must not administer medicines unsupervised until competent."),
                ],
            },
            {
                "title": "Module 3 Maintaining competence and quality",
                "image": "/files/61.jpg",
                "lesson_title": "Reviews, learning and speaking up",
                "body": """
<h2>Competence is not a one-off</h2>
<p>Competence must be maintained. Employers should review medicines competence at regular intervals set by local policy, when a worker changes role or setting, when the medicines system or equipment changes, and after any medication error or near miss. Continuing professional development, updates and supervision help keep knowledge fresh.</p>
<h2>Learning from incidents</h2>
<p>Medicines incidents should be reported, investigated and reviewed. CQC expects providers to learn from mistakes and use them to improve systems, not just blame individuals. Workers should feel able to report errors and near misses without fear. Where a worker's competence is affected by stress, fatigue, illness or a change in circumstances, their manager should provide support and supervision.</p>
<h2>Quality assurance</h2>
<ul>
<li>Regular audits of medicines records, storage and fridge temperatures.</li>
<li>Medicines policies reviewed and updated with current guidance.</li>
<li>Staff training and competency records kept up to date.</li>
<li>Clear links with GPs, pharmacists and prescribers to review medicines.</li>
<li>Listening to residents and families about their medicines experience.</li>
<li>Monitoring for side effects, swallowing difficulties, polypharmacy and unnecessary medicines.</li>
</ul>
<p><strong>Scenario:</strong> After a medication error, the manager observes the staff member again, reviews the incident, provides refresher training and checks the local system for any contributing causes, such as a confusing MAR layout. The worker is re-assessed before working unsupervised.</p>
<p><strong>Reflection:</strong> Who is your workplace medicines assessor, and when is your next competency review due?</p>
""",
                "check": [
                    q("When should medication competence be re-assessed?",
                      ["At regular intervals set by policy, after a change in role or system and after medication errors", "Once only, at induction",
                       "Only when the worker asks", "Never"], [0],
                      "Competence should be reviewed regularly and after changes or incidents, in line with local policy."),
                    q("Which of these are signs of safe medication competency? Select all that apply.",
                      ["Following the rights of administration under observation", "Recording accurately and on time",
                       "Recognising limits and escalating concerns", "Pre-signing records to save time"], [0, 1, 2],
                      "Safe competency is shown by correct practice, accurate records and appropriate escalation. Pre-signing is a serious error."),
                    q("True or false: Once a worker has passed a medication competency assessment, their competence never needs review.",
                      ["True", "False"], [1],
                      "Competence must be reviewed regularly and after changes, errors or concerns. It does not last forever."),
                ],
            },
        ],
        "extra_lessons": [
            {
                "title": "Medication administration observation checklist (assessor sign-off required)",
                "body": """
<h2>How to use this observation checklist</h2>
<p>This checklist supports direct observation of a care worker's medication practice by a competent assessor. It does not replace the employer's local medicines policy or the Skills for Care medicines competency assessment guide. The assessor should observe the worker carrying out medicines tasks, ask scenario questions, review records and record evidence. If at any point the person is at risk, stop the observation and act.</p>
<h3>Section 1 Person and consent</h3>
<ul>
<li>Identifies the person using the approved method (name, date of birth, photograph where used).</li>
<li>Checks the person's consent and capacity for the particular decision; respects refusal; knows how to respond if the person lacks capacity.</li>
<li>Explains what the medicine is for and what is happening, using accessible communication.</li>
<li>Checks allergies and any relevant care plan information.</li>
<li>Protects privacy and dignity; maintains confidentiality.</li>
</ul>
<h3>Section 2 Checks before administration</h3>
<ul>
<li>Clean hands and safe, clean preparation area.</li>
<li>Checks the prescription or MAR for right person, medicine, dose, route and time.</li>
<li>Checks the medicine label, strength, form, expiry date and instructions.</li>
<li>Checks the medicine has been dispensed for this person.</li>
<li>Uses appropriate equipment and avoids touching tablets directly.</li>
<li>For PRN medicines, checks the prescriber's protocol, indication, dose interval and maximum dose.</li>
</ul>
<h3>Section 3 Administration</h3>
<ul>
<li>Administers safely through the correct route and only routes they are trained and authorised to use.</li>
<li>Observes and supports the person; confirms they have taken the medicine safely.</li>
<li>Follows infection prevention and control measures.</li>
<li>Responds appropriately if the person refuses, is unable to swallow, vomits or the medicine is unavailable.</li>
<li>Recognises when to stop and escalate to the manager, nurse, prescriber or pharmacist.</li>
</ul>
<h3>Section 4 Records, storage and disposal</h3>
<ul>
<li>Completes the MAR or electronic record immediately after administration, with signature, date, time and dose.</li>
<li>Records refusals, omissions, PRN indications and outcomes accurately according to policy.</li>
<li>Makes corrections according to policy without obliterating the original entry.</li>
<li>Stores medicines safely and securely; monitors fridge temperatures where required.</li>
<li>Disposes of or returns medicines through the approved route and records it.</li>
<li>Reports errors, near misses, missing medicines and concerns promptly.</li>
</ul>
<h3>Section 5 Scenario questions and professional discussion (assessor)</h3>
<ul>
<li>What would you do if the prescription is unclear or the dose is missing?</li>
<li>What would you do if the resident refuses their medicine and lacks capacity?</li>
<li>What would you do if you realise you have given the wrong medicine?</li>
<li>What would you do if a medicine is out of stock or out of date?</li>
<li>What would you do if the fridge temperature is above the safe range?</li>
</ul>
<h3>Sign-off (mandatory)</h3>
<p>I have observed the worker's practice and reviewed their records and responses.</p>
<p>Worker name: ____________________ Role: ____________________ Date: ____________________</p>
<p>Outcome: Competent / Competent with action plan / Not yet competent (circle one)</p>
<p>Strengths and feedback: ____________________________________________________________</p>
<p>Gaps and action plan (including retraining and reassessment date): ____________________________</p>
<p>Assessor name and role: ____________________ Signature: ____________________ Date: ____________________</p>
<p>Worker signature: ____________________ Date: ____________________</p>
<p><strong>Important:</strong> Online quiz completion alone is insufficient. Unsupervised medicines administration must not begin or continue until a competent assessor has signed off competence and the employer has authorised practice in line with local policy.</p>
""",
            },
        ],
        "final": [
            q("What makes someone medication competent?",
              ["A combination of knowledge, observed practical skills and safe behaviours, assessed in the workplace",
               "Passing a quiz", "Reading the policy", "Being employed for six months"], [0],
              "Competence requires demonstrated knowledge, skills and behaviours through supervised practice and workplace assessment."),
            q("True or false: An online quiz alone is enough to sign someone off as medication competent.",
              ["True", "False"], [1],
              "Online learning supports knowledge. Final sign-off requires direct observation by a competent assessor."),
            q("Who should sign off final medication competency?",
              ["An appropriately competent assessor appointed by the employer, such as a registered manager, nurse or trained assessor",
               "Any colleague", "The learner", "A pharmacist who has never observed the worker"], [0],
              "The assessor must be competent in the tasks and appointed under local policy to observe and sign off."),
            q("Which of these should be assessed during observation? Select all that apply.",
              ["Correct checks of the rights of administration", "Consent and privacy", "Accurate and prompt records",
                       "Whether the worker can guess when the prescription is unclear"], [0, 1, 2],
              "Assessors observe checks, consent, privacy and records. Workers should escalate unclear prescriptions, not guess."),
            q("What should a worker do during an assessment if they notice a resident is at risk?",
              ["Stop and act to keep the resident safe, as they would in normal practice", "Carry on to finish the assessment",
                       "Ask the assessor to look away", "Ignore it until after the assessment"], [0],
              "The safety of the person always comes first. The assessor should support and the incident should be reported."),
            q("After a medication error, what should happen to the worker's competence?",
              ["The incident should be reviewed, refresher training or support provided as needed, and competence re-assessed according to policy",
               "Nothing; once competent always competent", "The worker should immediately be dismissed",
               "The worker should sign off their own competence"], [0],
              "Competence is reviewed after errors and changes. Learning and re-assessment protect residents."),
            q("Which of these are signs of safe medicines practice under observation? Select all that apply.",
              ["Checking the MAR and prescription before giving", "Recording only after the medicine is given",
                       "Recognising when to ask for help", "Pre-signing the MAR for the whole shift"], [0, 1, 2],
              "Safe practice includes correct checks, accurate recording after administration and appropriate escalation. Pre-signing is unsafe."),
            q("How often should medication competence be reviewed?",
              ["At intervals set by local policy, after a change of role or system, and after incidents", "Only once at induction",
                       "Only if the worker requests it", "Every ten years"], [0],
              "Competence is maintained through regular review, updates after change and re-assessment after incidents."),
            q("What should happen if a worker does not yet demonstrate competence?",
              ["Feedback, an action plan, further supervised practice and reassessment before unsupervised medicines work",
               "They should be signed off to save time", "They should be left unsupervised to learn by trial and error",
               "They should be moved to another care home"], [0],
              "The worker must not work unsupervised until competent. Support, training and reassessment are required."),
            q("Which of these should be part of medicines quality assurance? Select all that apply.",
              ["Audits of records and storage", "Reviewing incidents and near misses", "Keeping training and competency records up to date",
                       "Hiding mistakes to protect the service's rating"], [0, 1, 2],
              "Audits, learning from incidents and training records are quality assurance. Hiding mistakes is unsafe and dishonest."),
        ],
    },
]
