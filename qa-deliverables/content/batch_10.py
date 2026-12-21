def q(text, opts, ans, fb):
    return {"q": text, "opts": opts, "ans": ans, "fb": fb}


COURSES = [
    {
        "slug": "records-and-reporting",
        "image": "/files/15.jpg",
        "title": "Care Records and Reporting",
        "short": "Good record keeping in care: legal duties, factual writing, correcting errors, electronic records, sharing and reporting incidents and concerns.",
        "overview": "This course explains why care records matter and how to write them well. It covers CQC and data protection requirements, factual and objective recording, correcting mistakes, electronic record security, confidentiality, and reporting incidents, safeguarding concerns and near misses.",
        "audience": "All health and social care staff who write care notes, complete charts, use electronic records or report incidents.",
        "prerequisites": "None. Complete your employer's training on its recording systems and local policies.",
        "jurisdiction": "England (CQC Regulation 17; UK data protection law)",
        "duration": 40,
        "tags": "care records, record keeping, reporting, CQC, data protection, non-accredited",
        "course_type": "Theory only, non-accredited; local systems training and policy apply",
        "review_date": "18 December 2026",
        "limitations": "This course does not replace your employer's policy on records, local training on paper or electronic systems, or legal advice. It does not cover every specialty record or statutory notification. If a record is needed for a safeguarding enquiry, complaint, inquest or legal process, follow your manager's instructions and preserve the original record.",
        "objectives": [
            "Explain why care records matter and the legal and regulatory standards that apply.",
            "Write clear, factual, objective and timely records and correct mistakes properly.",
            "Use electronic records securely and report incidents, near misses and safeguarding concerns accurately.",
        ],
        "sources": ["cqc_reg17", "cqc_good_records", "dpa_2018", "gdpr_ico", "duaa_ico", "ico_security", "care_cert_2025"],
        "modules": [
            {
                "title": "Module 1 Why care records matter",
                "image": "/files/17.jpg",
                "lesson_title": "Records are part of safe care",
                "body": """
<h2>More than paperwork</h2>
<p>Care records show what was assessed, planned, done and observed. They support continuity of care when different staff are on shift, protect people from harm and provide evidence of the care given. Good records help staff spot changes in a person's condition, communicate with colleagues and demonstrate that care was safe, effective and person-centred. Poor records can hide mistakes, delay treatment and put people at risk.</p>
<h2>What the law and regulators expect</h2>
<p>CQC Regulation 17 (Good governance) requires providers in England to keep accurate, complete, legible and up-to-date records of care and treatment, and to ensure records are held securely and confidentially and can be accessed by people who need them. CQC guidance on good records says records should be:</p>
<ul>
<li>accurate and factually correct;</li>
<li>relevant and useful for the person's care;</li>
<li>up to date, with entries timed and dated;</li>
<li>legible and attributable to the person who wrote them;</li>
<li>secure and confidential;</li>
<li>easily understood by those who need them.</li>
</ul>
<p>Records also contain personal data and are covered by the UK GDPR and Data Protection Act 2018. Records belong to the organisation, not to the member of staff who wrote them. People have a right of access to their own records under data protection law. Records may need to be kept for set periods under retention schedules and may be needed after a person's death.</p>
<h2>Your responsibilities</h2>
<p>You must record the care you provide and any changes or concerns. Never enter false, misleading or pre-signed information. Never leave blank spaces where someone could add information later. Never use real patient, resident or service user information in training notes, quizzes or social media.</p>
<p><strong>Scenario:</strong> A resident falls, and you help them back to bed. If you do not record the fall, the next shift may not know to check for pain or injury, and the organisation cannot review why it happened. Record the fall, your observations, what you did and who you told.</p>
""",
                "check": [
                    q("Why are care records important?",
                      ["They support safe care, continuity, accountability and evidence of what happened", "They are only for CQC inspections",
                       "They are optional if staff are busy", "They belong to the individual member of staff"], [0],
                      "Care records support communication, safety, continuity and accountability. They belong to the organisation and are subject to data protection law."),
                    q("Which of these does CQC expect from care records? Select all that apply.",
                      ["Accurate, complete and legible", "Up to date and timed", "Secure and confidential", "Written in a way that hides mistakes"], [0, 1, 2],
                      "Records should be accurate, complete, legible, current, secure and transparent. Hiding mistakes is unsafe and dishonest."),
                    q("True or false: Care records belong to the member of staff who wrote them.",
                      ["True", "False"], [1],
                      "Care records belong to the organisation. Staff must keep them secure and accurate and may not take or share them without authorisation."),
                ],
            },
            {
                "title": "Module 2 Writing good records",
                "image": "/files/49.jpg",
                "lesson_title": "Factual, objective and timely",
                "body": """
<h2>Write facts, not opinions</h2>
<p>Record what you saw, heard and did, using clear, neutral language. Distinguish between what was observed and what you were told. Avoid labels, assumptions and judgements such as "aggressive", "manipulative", "attention seeking", "confused as usual" or "poor appetite". Instead describe the behaviour and context objectively.</p>
<p>For example, instead of "Resident was aggressive at lunch", write: "At 12:30 in the dining room, Jane Smith raised her voice, pushed her plate away and said 'I don't want this'. I spoke calmly, asked if she was in pain and offered an alternative meal. She said her mouth hurt. I informed the nurse at 12:40."</p>
<h2>Essential details</h2>
<ul>
<li>Date and time of the entry, and the date and time of the event if different.</li>
<li>The person's full name and identifying details as required by your system.</li>
<li>Your name, role and signature, or your unique electronic login.</li>
<li>What happened, what you observed, what you did, what the person said, who you informed and any plan or follow-up.</li>
<li>Consent, capacity and best interests where relevant to a decision.</li>
</ul>
<h2>Timeliness and corrections</h2>
<p>Write entries as soon as possible after the event, ideally at the time. If you have to write a late entry, record the actual time of the event and the time you are writing, note that it is a late entry and why. Never backdate a record as if it had been written earlier.</p>
<p>If you make a mistake on paper, do not use correction fluid, scribble it out or overwrite it. Draw a single line through the error so it remains readable, write the correction, sign and date it. On electronic systems, follow the correction and audit-trail procedure; do not delete entries that may need to be preserved. If a record is needed as evidence, do not alter it.</p>
<p><strong>Scenario:</strong> At 17:00 you remember at 15:00 you saw a resident with a reddened heel. You record the observation with the time it occurred, note that the entry is being made late and why, and tell the nurse immediately so the skin can be checked.</p>
""",
                "check": [
                    q("Which of these is the best record entry?",
                      ["At 12:30 Jane Smith pushed her plate away, said her mouth hurt and I informed the nurse", "Jane was difficult at lunch again",
                       "Lunch fine", "Jane was attention seeking as usual"], [0],
                      "Good records describe what was observed and said, with times and actions, rather than opinions or labels."),
                    q("Which of these should be included in a care record? Select all that apply.",
                      ["Date and time", "What you observed and did", "Who you informed", "Your opinion that the resident is manipulative"], [0, 1, 2],
                      "Dates, times, observations and actions are essential. Labels and opinions are not appropriate."),
                    q("You remember an event at 15:00 but only write it up at 17:00. What should you do?",
                      ["Record the actual event time, note it is a late entry and the time of writing, and inform the relevant person",
                       "Write it as if it happened at 17:00", "Backdate the entry to look timely", "Leave it out because it is late"], [0],
                      "Late entries should state the actual time of the event, that the entry is late, when it was written and why. Never backdate."),
                ],
            },
            {
                "title": "Module 3 Electronic records, sharing and reporting",
                "image": "/files/38.jpg",
                "lesson_title": "Secure systems and speaking up",
                "body": """
<h2>Electronic care records</h2>
<p>Electronic records improve access and legibility but bring risks. Use your own login only, never share passwords and lock your screen when you leave. Record in real time where possible. If the system is down, follow your employer's business continuity procedure, which may involve approved paper forms. Record on the paper form, then enter the information into the system when it is available, noting that it is a late entry. Do not delay urgent reporting, such as a safeguarding concern or a serious incident, because the computer is down.</p>
<h2>Sharing records</h2>
<p>Share records only with people who need them for the person's care or another lawful reason, using secure methods. Check the recipient before sending anything. Never send personal information from personal email, take photos of records on personal phones or post them online. Subject access requests from people wanting their own records should go to your data protection lead. Records must be stored and disposed of securely in line with retention schedules and data protection law.</p>
<h2>Reporting incidents and concerns</h2>
<p>Accurate reporting protects people and staff. Report:</p>
<ul>
<li>accidents, injuries, falls and near misses;</li>
<li>medication errors and near misses;</li>
<li>safeguarding concerns or allegations of abuse;</li>
<li>missing persons, violence and aggression;</li>
<li>equipment faults and environmental hazards;</li>
<li>information breaches and complaints.</li>
</ul>
<p>Write the facts, not blame. Use the incident, safeguarding or other system your employer uses and tell your manager promptly. Safeguarding concerns must be passed on without delay and should not be investigated by the person who raised them. Some incidents may need to be notified to CQC or reported under RIDDOR by the registered provider; your manager will decide.</p>
<p><strong>Scenario:</strong> You notice a colleague has written a care note for a resident they did not actually visit. This is falsification. Report your concern to the manager or through the whistleblowing route. Falsified records can put people at serious risk and undermine trust.</p>
<p><strong>Reflection:</strong> Where are your employer's record keeping and incident reporting policies, and who is your data protection lead?</p>
""",
                "check": [
                    q("What should you do if the electronic care record system is down?",
                      ["Follow the business continuity procedure, record on approved paper forms and enter them later, while ensuring urgent concerns are reported immediately",
                       "Stop recording until the system is back", "Use your personal phone notes app and leave them there",
                       "Wait until the end of the week to remember what happened"], [0],
                      "Use the approved business continuity arrangements. Urgent safeguarding and incidents must still be reported without delay."),
                    q("Which of these are safe practices for electronic records? Select all that apply.",
                      ["Using your own login and locking your screen", "Checking the recipient before sharing information",
                       "Reporting suspected data breaches promptly", "Sharing your password with a colleague to cover your break"], [0, 1, 2],
                      "Unique logins, screen locking, checking recipients and reporting breaches keep records secure. Sharing passwords is not allowed."),
                    q("You think a colleague has falsified a care record. What should you do?",
                      ["Report the concern promptly through the manager or whistleblowing procedure and do not alter the record yourself",
                       "Change the record to correct it yourself", "Ignore it to avoid trouble", "Tell other residents"], [0],
                      "Falsified records are a serious concern. Report it through the proper route and preserve the original record."),
                ],
            },
        ],
        "final": [
            q("Which CQC regulation requires good governance, including accurate and secure records?",
              ["Regulation 17", "Regulation 9", "Regulation 14", "Regulation 18"], [0],
              "CQC Regulation 17 requires providers to maintain accurate, complete, legible and secure records and good governance systems."),
            q("Why are care records important?",
              ["They support safe care, continuity, accountability and evidence of care", "They are only for billing",
                       "They are optional for busy staff", "They are only needed for complaints"], [0],
              "Records support safe, consistent care, communication, accountability and evidence."),
            q("Which of these are features of a good care record? Select all that apply.",
              ["Factual and objective", "Timed and dated", "Attributable to the author", "Full of staff opinions and labels"], [0, 1, 2],
              "Good records are factual, objective, timed, dated and attributable. Opinions and labels should not be recorded."),
            q("True or false: You should use correction fluid to hide a mistake on a paper care record.",
              ["True", "False"], [1],
              "Never use correction fluid. Draw a single line through the error so it remains readable, write the correction, sign and date it."),
            q("You write an entry late. What must you do?",
              ["Record the actual event time, note that it is a late entry with the time of writing and the reason", "Backdate it to the event time",
                       "Leave it out", "Ask a colleague to sign it for you"], [0],
              "Late entries must be honest about when the event happened and when they were written, and must not be backdated."),
            q("What should you do if the electronic record system is unavailable?",
              ["Follow the business continuity plan, use approved paper records and ensure urgent concerns are reported immediately",
                       "Do nothing until the system returns", "Use a personal phone photo of notes", "Ask a resident to remember for you"], [0],
              "Follow business continuity procedures and never let a system outage delay urgent safeguarding or incident reporting."),
            q("Which of these must be reported through the appropriate procedure? Select all that apply.",
              ["A fall with no injury", "A medication near miss", "A safeguarding concern", "A colleague's birthday"], [0, 1, 2],
              "Falls, near misses and safeguarding concerns must be reported. A birthday is not reportable."),
            q("Who may see a person's care records?",
              ["Only people who need them for the person's care or another lawful reason, using secure methods", "Anyone who asks",
                       "All staff regardless of role", "Friends and family without consent"], [0],
              "Access is on a need-to-know basis and must be lawful, secure and recorded as required."),
            q("You suspect a colleague has falsified a care record. What should you do?",
              ["Report it promptly through your manager or whistleblowing route and preserve the original record", "Change the record yourself",
                       "Keep quiet", "Confront the colleague in front of residents"], [0],
              "Falsification is serious and must be reported and investigated properly. Do not alter original records."),
            q("Why must records be kept securely and disposed of properly?",
              ["Because they contain personal data protected by data protection law and must be kept only as long as needed", "To make more space",
                       "So staff can take them home", "Because CQC collects all old records"], [0],
              "Records contain personal data and must be stored securely, retained according to schedules and disposed of lawfully."),
        ],
    },
    {
        "slug": "safeguarding-adults",
        "image": "/files/48.jpg",
        "title": "Safeguarding Adults at Risk",
        "short": "Recognising abuse and neglect, the Care Act 2014 principles, responding to disclosures, recording and reporting concerns and working with safeguarding processes.",
        "overview": "This course explains adult safeguarding in England under the Care Act 2014. It covers the types and signs of abuse and neglect, the six safeguarding principles, how to respond to a disclosure, record and report concerns, and how safeguarding enquiries and plans work.",
        "audience": "All staff, volunteers and students in health and adult social care who work with adults who may be at risk of abuse or neglect.",
        "prerequisites": "None. Complete your employer's local safeguarding adults training and policy, and know your safeguarding lead and local authority contact routes.",
        "jurisdiction": "England (Care Act 2014; Care and Support Statutory Guidance; CQC Regulation 13). Wales, Scotland and Northern Ireland have separate adult safeguarding law and procedures.",
        "duration": 55,
        "tags": "safeguarding adults, Care Act 2014, abuse, neglect, safeguarding, non-accredited",
        "course_type": "Theory only, non-accredited; local safeguarding procedures and specialist training apply",
        "review_date": "18 December 2026",
        "limitations": "This course does not make you a safeguarding lead or an investigator. It does not replace your employer's safeguarding policy, local authority safeguarding procedures or specialist safeguarding training. Complex decisions about consent, capacity, criminal offences and information sharing require advice from your safeguarding lead, local authority or legal advisers. All scenarios are fictional. The Care Act statutory guidance and local arrangements are updated periodically; check current versions.",
        "objectives": [
            "Explain adult safeguarding duties, the Care Act 2014 principles and the different forms of abuse and neglect.",
            "Recognise the signs of abuse and neglect and respond appropriately to a disclosure or suspicion.",
            "Record and report concerns promptly and understand the safeguarding enquiry and planning process.",
        ],
        "sources": ["care_act_2014", "care_act_guidance", "scie_safeguarding", "cqc_reg13", "regs_2014", "mca_2005", "care_cert_2025"],
        "modules": [
            {
                "title": "Module 1 Adult safeguarding and the law",
                "image": "/files/72.jpg",
                "lesson_title": "Principles, duties and who is at risk",
                "body": """
<h2>The Care Act 2014</h2>
<p>The Care Act 2014 created the main adult safeguarding framework in England. It requires local authorities to make enquiries, or ask others to make them, when there is a concern that an adult with care and support needs may be at risk of abuse or neglect. The Care and Support Statutory Guidance explains how safeguarding should work in practice. CQC Regulation 13 also requires care providers to protect people from abuse and improper treatment.</p>
<h2>Who is an adult at risk?</h2>
<p>Adult safeguarding applies to a person aged 18 or over who:</p>
<ul>
<li>has needs for care and support, whether or not the local authority is meeting those needs;</li>
<li>is experiencing, or at risk of, abuse or neglect; and</li>
<li>as a result of those needs is unable to protect themselves against the abuse or neglect or the risk of it.</li>
</ul>
<p>Safeguarding applies wherever the person lives: in their own home, a care home, a hospital, supported living or the community. Abuse can be committed by relatives, partners, neighbours, paid staff, volunteers, other residents, friends or strangers.</p>
<h2>The six safeguarding principles</h2>
<ol>
<li><strong>Empowerment:</strong> supporting people to make their own decisions and give informed consent.</li>
<li><strong>Prevention:</strong> taking action before harm occurs.</li>
<li><strong>Proportionality:</strong> responding in the least restrictive and least intrusive way appropriate to the risk.</li>
<li><strong>Protection:</strong> supporting and representing people in greatest need.</li>
<li><strong>Partnership:</strong> working with the person, their family, carers and other agencies.</li>
<li><strong>Accountability:</strong> ensuring safeguarding is delivered in a transparent and responsible way.</li>
</ol>
<p><strong>Scenario:</strong> An older man living at home has unexplained bruising and his daughter controls his money. He has care and support needs and may be unable to protect himself. This should be reported as a safeguarding concern, whether or not he wants action at first.</p>
""",
                "check": [
                    q("Which law established the main adult safeguarding duties in England?",
                      ["The Care Act 2014", "The Mental Capacity Act 2005", "The Children Act 1989", "The Equality Act 2010"], [0],
                      "The Care Act 2014 and its statutory guidance set out adult safeguarding duties in England."),
                    q("Which of these are categories of abuse or neglect recognised in adult safeguarding? Select all that apply.",
                      ["Physical abuse", "Psychological abuse", "Financial or material abuse", "Neglect"], [0, 1, 2, 3],
                      "Physical, psychological, financial and neglect are recognised categories of abuse or neglect."),
                    q("True or false: Adult safeguarding only applies to older people living in care homes.",
                      ["True", "False"], [1],
                      "Safeguarding applies to adults with care and support needs in any setting, including their own home, and to people of working age as well as older people."),
                ],
            },
            {
                "title": "Module 2 Recognising and responding",
                "image": "/files/53.jpg",
                "lesson_title": "Signs, disclosures and immediate safety",
                "body": """
<h2>Forms and signs of abuse and neglect</h2>
<ul>
<li><strong>Physical abuse:</strong> hitting, shaking, burning, inappropriate restraint, misuse of medication. Signs include bruises, burns, fractures, fear, or repeated injury without explanation.</li>
<li><strong>Psychological abuse:</strong> threats, humiliation, intimidation, isolation, coercion, controlling behaviour. Signs can include withdrawal, fear, low self-esteem or changes in behaviour.</li>
<li><strong>Sexual abuse:</strong> sexual assault, unwanted sexual acts or exploitation. Signs include injuries, distress, sexually transmitted infections, pregnancy or disclosure.</li>
<li><strong>Financial or material abuse:</strong> theft, fraud, coercion over money or property, misuse of benefits or power of attorney. Signs include missing money, unpaid bills, unusual bank activity or sudden changes to a will.</li>
<li><strong>Neglect and acts of omission:</strong> failing to provide food, fluids, heat, medication, personal care, medical attention or a safe environment. Signs include malnutrition, dehydration, pressure sores, unwashed clothing, untreated medical problems or medication missing.</li>
<li><strong>Discriminatory abuse:</strong> harassment or treatment based on race, religion, disability, sexual orientation, gender identity or other protected characteristics.</li>
<li><strong>Organisational abuse:</strong> poor care or neglect resulting from systems, routines or management failures.</li>
<li><strong>Domestic abuse:</strong> coercive and controlling behaviour, physical, emotional, sexual or financial abuse by a partner, ex-partner or family member.</li>
<li><strong>Modern slavery:</strong> trafficking, forced labour, servitude or exploitation.</li>
<li><strong>Self-neglect:</strong> a person's inability or unwillingness to care for their own hygiene, health or surroundings.</li>
</ul>
<h2>Responding to a disclosure</h2>
<p>If a person tells you about abuse:</p>
<ul>
<li>Listen calmly and do not interrupt or ask leading questions.</li>
<li>Do not promise absolute secrecy. Explain that you may need to share what they say to keep them safe.</li>
<li>Reassure them that they are not to blame.</li>
<li>Check immediate safety and whether they need medical attention; call 999 if there is an emergency or immediate risk.</li>
<li>Record exactly what they said, using their own words, and what you saw.</li>
<li>Report promptly to your manager or safeguarding lead and local authority, following your policy.</li>
<li>Do not investigate yourself, question the alleged abuser or discuss the allegation widely.</li>
</ul>
<h2>Consent and capacity</h2>
<p>Adults with capacity have the right to make their own decisions, including refusing some actions. If a capable adult does not want a safeguarding referral, staff should still explore their wishes, offer support and report the concern if there is risk to them or others, or a serious crime may have been committed, following local policy. If a person lacks capacity for the decision, act in their best interests under the Mental Capacity Act 2005 and involve an advocate where required.</p>
<p><strong>Scenario:</strong> A resident tells you her son takes her money. You listen without interrupting, explain that you may need to share the information to keep her safe, record what she says, ensure she is safe and inform your manager. You do not confront the son.</p>
""",
                "check": [
                    q("A resident discloses abuse. What should you do first?",
                      ["Listen calmly, reassure them, do not promise secrecy, ensure safety and report promptly", "Ask detailed questions to establish the facts",
                       "Promise not to tell anyone", "Confront the alleged abuser immediately"], [0],
                      "Listen, reassure, explain confidentiality limits, check safety and report. Do not investigate or confront the alleged abuser."),
                    q("Which of these should you record after a disclosure? Select all that apply.",
                      ["What the person said, using their own words", "What you observed, with dates and times", "What you did and who you informed",
                       "Your theory about who is definitely guilty"], [0, 1, 2],
                      "Record the person's words, observations, your actions and who was informed. Speculation is not evidence."),
                    q("A resident with capacity refuses a safeguarding referral but is at risk of serious harm from her son. What should you do?",
                      ["Respect her wishes where possible, explore concerns and still follow local safeguarding procedures, sharing the concern with your safeguarding lead",
                       "Do nothing because she refused", "Tell her son what she said", "Force her to go to the police station"], [0],
                      "Capacity does not remove the duty to protect people or share serious concerns. Follow local safeguarding procedures and keep her informed."),
                ],
            },
            {
                "title": "Module 3 Safeguarding enquiries, plans and escalation",
                "image": "/files/42.jpg",
                "lesson_title": "How concerns are investigated and resolved",
                "body": """
<h2>What happens after a referral</h2>
<p>The local authority decides whether the concern meets the criteria for a safeguarding enquiry under section 42 of the Care Act 2014. The enquiry aims to establish whether action is needed to protect the adult and, if so, what action. It may be carried out by the local authority or delegated to another agency, such as the police, a care provider or the NHS. A safeguarding enquiry is not a criminal investigation, although the police may lead a criminal investigation in parallel.</p>
<h2>Your role</h2>
<ul>
<li>Report concerns promptly and factually.</li>
<li>Cooperate with the enquiry, providing records and information as required.</li>
<li>Continue to support the person and keep them informed.</li>
<li>Attend safeguarding meetings or contribute a written report when asked.</li>
<li>Follow the safeguarding plan and record actions.</li>
<li>Report any further concerns immediately.</li>
</ul>
<p>An independent advocate may be appointed for the adult if they have substantial difficulty being involved and no appropriate person to support them. The person should be at the centre of the process, and outcomes should reflect what they want to achieve.</p>
<h2>If you are worried nothing is being done</h2>
<p>If you raise a concern and feel it is not being acted on, do not drop it. Speak to a more senior manager, the safeguarding lead, the local authority safeguarding team or your employer's whistleblowing route. You should not be victimised for raising a genuine concern. CQC can also be contacted about concerns in registered services.</p>
<h2>Learning and prevention</h2>
<p>Serious case reviews and safeguarding adults reviews look at cases where serious harm or death occurred to identify lessons. Providers should learn from incidents, complaints and safeguarding enquiries and improve care. CQC Regulation 13 and the fundamental standards require safe care and protection from abuse and improper treatment.</p>
<p><strong>Scenario:</strong> You have reported a safeguarding concern and heard nothing for two weeks. You do not assume it is being handled. You contact your manager or safeguarding lead, and if necessary the local authority safeguarding team, to ask for an update and confirm the concern was received.</p>
<p><strong>Reflection:</strong> Who is your safeguarding lead, and where is the contact information for your local authority safeguarding team?</p>
""",
                "check": [
                    q("Who decides whether a section 42 safeguarding enquiry is needed?",
                      ["The local authority", "The care worker who raised the concern", "The care home manager", "The person's family"], [0],
                      "The local authority decides whether the criteria for a safeguarding enquiry are met and how it will be carried out."),
                    q("What is your role in the safeguarding process? Select all that apply.",
                      ["Recognise and report concerns promptly", "Record facts accurately", "Cooperate with the enquiry and follow the safeguarding plan",
                       "Lead the investigation yourself"], [0, 1, 2],
                      "Staff recognise, report, record, cooperate and follow plans. They do not investigate the allegation themselves."),
                    q("You feel your safeguarding concern is not being acted on. What should you do?",
                      ["Escalate to a more senior manager, safeguarding lead, the local authority or whistleblowing route", "Forget about it",
                       "Confront the alleged abuser", "Tell other residents"], [0],
                      "Persist and escalate through the proper routes. Genuine concerns should not be dropped."),
                ],
            },
        ],
        "final": [
            q("What is the main law for adult safeguarding in England?",
              ["The Care Act 2014", "The Mental Health Act 1983", "The Children Act 2004", "The Health and Safety at Work etc. Act 1974"], [0],
              "The Care Act 2014 and the Care and Support Statutory Guidance set out adult safeguarding in England."),
            q("Which of these is a safeguarding principle in the Care Act 2014? Select all that apply.",
              ["Empowerment", "Prevention", "Partnership", "Punishment"], [0, 1, 2],
              "The six principles are empowerment, prevention, proportionality, protection, partnership and accountability. Punishment is not a safeguarding principle."),
            q("Which of these are categories of abuse or neglect? Select all that apply.",
              ["Physical abuse", "Financial abuse", "Neglect", "Self-neglect"], [0, 1, 2, 3],
              "Physical abuse, financial abuse, neglect and self-neglect are all recognised forms of abuse or neglect."),
            q("A resident tells you they are being hurt by a member of staff. What should you do?",
              ["Listen, reassure, ensure immediate safety, record what they said and report it promptly through safeguarding procedures",
                       "Promise not to tell anyone", "Ask the member of staff if it is true", "Wait until the next staff meeting"], [0],
              "Listen, do not promise secrecy, ensure safety and report promptly. Do not confront the alleged abuser or investigate yourself."),
            q("True or false: An adult with capacity can never be safeguarded against their wishes.",
              ["True", "False"], [1],
              "Adults with capacity have rights, but staff must still explore concerns and share information where there is risk to the person or others. Local procedures guide action."),
            q("What does the six safeguarding principle of proportionality mean?",
              ["Responding in the least restrictive and least intrusive way appropriate to the risk", "Doing the same thing for every concern",
                       "Ignoring small concerns", "Always calling the police"], [0],
              "Proportionality means the response should match the risk and be the least restrictive and intrusive option."),
            q("When should you report a safeguarding concern?",
              ["Promptly, immediately after ensuring safety, following your employer's procedure", "Only if you are certain abuse occurred",
                       "At the end of the month", "Only if the person asks you to"], [0],
              "Report promptly even if you are unsure. It is not your role to investigate or decide whether abuse occurred."),
            q("Which of these are possible signs of neglect? Select all that apply.",
              ["Pressure sores or untreated medical needs", "Malnutrition or dehydration", "Unwashed clothing and poor hygiene",
                       "A resident who is well dressed and well fed"], [0, 1, 2],
              "Pressure sores, malnutrition, dehydration and poor hygiene can indicate neglect. Being well dressed and fed is not a sign of neglect."),
            q("What should you do if you suspect a colleague is abusing a resident?",
              ["Ensure the resident's immediate safety, report promptly through the safeguarding and whistleblowing procedures and record facts",
                       "Ignore it because they are a colleague", "Warn the colleague and leave it there", "Tell other residents"], [0],
              "Immediate safety and prompt reporting are essential. Staff must be protected when raising genuine concerns."),
            q("Who can carry out a safeguarding enquiry?",
              ["The local authority or another agency to which it delegates the enquiry, such as the police or NHS", "Only the person's family",
                       "Only the care worker who raised the concern", "Only a care home manager"], [0],
              "The local authority makes enquiries or asks another agency to do so. Staff cooperate with the enquiry."),
        ],
    },
    {
        "slug": "safeguarding-children",
        "image": "/files/classroom.jpg",
        "title": "Safeguarding Children and Young People",
        "short": "Recognising abuse and neglect, responding to disclosures, recording facts and reporting to safeguarding leads and children's social care in England.",
        "overview": "This course explains the fundamentals of safeguarding children and young people for staff working in health and social care settings. It covers the legal framework, categories of abuse and neglect, signs, responding to disclosures, recording and reporting, and working with safeguarding partners.",
        "audience": "Health and social care staff, volunteers, students and managers who may come into contact with children and young people, including in adult services where children visit or are cared for, and staff working with families.",
        "prerequisites": "None. Staff with designated safeguarding lead responsibilities must complete the specific training required for that role.",
        "jurisdiction": "England (Children Act 1989 and 2004; Working Together to Safeguard Children 2026; Keeping Children Safe in Education 2026). Wales, Scotland and Northern Ireland have separate guidance and law.",
        "duration": 55,
        "tags": "safeguarding children, child protection, Working Together 2026, KCSIE 2026, non-accredited",
        "course_type": "Theory only, non-accredited; local safeguarding children training and procedures apply",
        "review_date": "18 December 2026",
        "limitations": "This course does not make you a designated safeguarding lead and does not replace the local safeguarding children training required by your employer or Local Safeguarding Children Partnership. Keeping Children Safe in Education 2026 is statutory guidance for schools and colleges in England; staff in other settings should follow their own safeguarding arrangements and Working Together to Safeguard Children 2026. Always follow local procedures and seek advice from your safeguarding lead. All scenarios are fictional.",
        "objectives": [
            "Explain the child safeguarding legal framework and the principle that the child's welfare is paramount.",
            "Recognise the categories and signs of abuse and neglect and respond appropriately to a disclosure.",
            "Record and report concerns promptly to the designated safeguarding lead and children's social care, and escalate when needed.",
        ],
        "sources": ["working_together_2026", "kcsie_2026", "children_act_1989", "children_act_2004", "care_cert_2025"],
        "modules": [
            {
                "title": "Module 1 The child safeguarding framework",
                "image": "/files/33.jpg",
                "lesson_title": "Children's rights, duties and abuse categories",
                "body": """
<h2>Putting the child first</h2>
<p>The Children Act 1989 states that when a court determines any question about a child's upbringing, the child's welfare is paramount. In safeguarding, every decision should put the child's safety and wellbeing first. Children have a right to be protected from harm, to be heard and to have their views taken into account according to their age and understanding.</p>
<h2>Legal and policy framework in England</h2>
<ul>
<li><strong>Children Act 1989:</strong> sets out duties to children in need, child protection and the welfare principle.</li>
<li><strong>Children Act 2004:</strong> provides the framework for multi-agency safeguarding and information sharing, including Local Safeguarding Children Boards (now safeguarding partners).</li>
<li><strong>Working Together to Safeguard Children 2026:</strong> statutory guidance on multi-agency working to safeguard and promote the welfare of children. It was published in March 2026 and updated in November 2026.</li>
<li><strong>Keeping Children Safe in Education 2026:</strong> statutory guidance for schools and colleges in England, in force from 1 September 2026 and updated in November 2026. It is an important reference for safeguarding practice, although it applies directly to schools and colleges.</li>
</ul>
<h2>Categories of abuse and neglect</h2>
<p>Working Together identifies four main categories of abuse and neglect:</p>
<ol>
<li><strong>Physical abuse:</strong> hitting, shaking, throwing, poisoning, burning, drowning, suffocating or causing fabricated illness.</li>
<li><strong>Emotional abuse:</strong> persistent emotional maltreatment causing severe adverse effects on emotional development, including humiliation, terrorising, scapegoating or exploitation.</li>
<li><strong>Sexual abuse:</strong> forcing or enticing a child to take part in sexual activities, whether or not violence is used, including online exploitation.</li>
<li><strong>Neglect:</strong> persistent failure to meet a child's basic physical or psychological needs, such as food, shelter, supervision, medical care or emotional warmth.</li>
</ol>
<p>Children can also be harmed by domestic abuse, child criminal and sexual exploitation, online abuse, bullying, radicalisation and other forms of harm. Some groups of children are more vulnerable, including children with disabilities, children in care, young carers and children who are missing from education or home.</p>
<p><strong>Scenario:</strong> A parent using your adult social care service frequently brings their young child, who is often hungry and unwashed and is left waiting outside for long periods. You should be concerned for the child's welfare and report it through your safeguarding route.</p>
""",
                "check": [
                    q("What principle does the Children Act 1989 set out about a child's welfare?",
                      ["The child's welfare is paramount in decisions about their upbringing", "The parents' wishes always come first",
                       "The child's views are never relevant", "The welfare principle only applies to looked-after children"], [0],
                      "The Children Act 1989 makes the child's welfare paramount."),
                    q("What are the four categories of abuse and neglect in Working Together? Select all that apply.",
                      ["Physical abuse", "Emotional abuse", "Sexual abuse", "Neglect"], [0, 1, 2, 3],
                      "The four categories are physical abuse, emotional abuse, sexual abuse and neglect, alongside other forms of harm."),
                    q("True or false: Safeguarding children is only the responsibility of school staff.",
                      ["True", "False"], [1],
                      "Safeguarding is everyone's responsibility. Any adult who works with children or families, or who comes into contact with them, should act on concerns."),
                ],
            },
            {
                "title": "Module 2 Recognising and responding",
                "image": "/files/34.jpg",
                "lesson_title": "Signs, disclosures and immediate action",
                "body": """
<h2>Signs of possible abuse or neglect</h2>
<p>No single sign proves abuse, but patterns and changes matter. Possible signs include:</p>
<ul>
<li>unexplained bruises, burns, bites or injuries, especially in non-mobile children or in patterns or locations that do not fit the explanation;</li>
<li>fear of a particular person or place, flinching, withdrawal or becoming unusually aggressive;</li>
<li>sexual knowledge, behaviour or language inappropriate for the child's age;</li>
<li>persistent hunger, poor hygiene, unsuitable clothing, untreated medical or dental needs, or being left unsupervised;</li>
<li>frequent absence from school or nursery, running away or going missing;</li>
<li>low self-esteem, self-harm, bedwetting, sleep problems or developmental regression;</li>
<li>signs of online harm or exploitation, such as unexplained gifts, money, phones, secrecy or contact with older people.</li>
</ul>
<h2>If a child discloses</h2>
<ul>
<li>Stay calm, listen and do not interrupt or ask leading questions.</li>
<li>Reassure the child that they have done the right thing by telling you.</li>
<li>Do not promise secrecy. Explain gently that you will need to tell someone whose job is to keep them safe.</li>
<li>Use open prompts such as "Tell me more" or "What happened next?" rather than suggesting names or details.</li>
<li>Do not challenge the alleged abuser or the parents or ask the child to repeat the disclosure to others.</li>
<li>Record what the child said, using their exact words, what you observed, the date, time and place, who was present, and what you did.</li>
<li>Report immediately to your designated safeguarding lead or manager and follow local safeguarding procedures.</li>
</ul>
<h2>Emergency situations</h2>
<p>If a child is in immediate danger, or needs urgent medical attention, call 999. If you believe a child is at risk of significant harm, report it without delay. Consent from parents or carers should be sought where possible, unless doing so would place the child at greater risk. Safeguarding information can be shared without consent where necessary to protect the child.</p>
<p><strong>Scenario:</strong> A child at a family support session shows you a burn on their arm and says "Daddy did it when he was angry." You stay calm, thank them for telling you, do not promise to keep it secret, record their words and report immediately to the designated safeguarding lead. You do not ring the father.</p>
""",
                "check": [
                    q("A child tells you they are being hurt. What is the best response?",
                      ["Listen calmly, do not ask leading questions, explain that you must tell someone to keep them safe, record and report",
                       "Promise not to tell anyone", "Ask them to show you the injury in detail", "Confront the person they named"], [0],
                      "Listen, do not promise secrecy, record their words and report promptly. Do not investigate or confront."),
                    q("Which of these should you record when a child makes a disclosure? Select all that apply.",
                      ["The child's exact words", "Date, time and place", "What you observed and who was present", "Your conclusion about who is guilty"], [0, 1, 2],
                      "Record the child's words, dates, times, observations and actions. Do not speculate about guilt."),
                    q("A child is at immediate risk of serious harm. What should you do?",
                      ["Call 999 if there is an emergency and report the concern immediately through safeguarding procedures", "Wait for the next supervision meeting",
                       "Contact the alleged abuser first", "Ask the child to tell their teacher tomorrow"], [0],
                      "Urgent situations need immediate action: call 999 and report to your safeguarding lead and local authority."),
                ],
            },
            {
                "title": "Module 3 Referral, working together and escalation",
                "image": "/files/48.jpg",
                "lesson_title": "Your role in the safeguarding system",
                "body": """
<h2>Reporting and referral</h2>
<p>In England, concerns about a child should be reported to your designated safeguarding lead (DSL) or manager, who will decide whether to make a referral to the local authority children's social care team. You should still report directly to children's social care if the DSL or manager is unavailable or if you believe a child is at immediate risk. Many areas have a front door or multi-agency safeguarding hub for referrals. You do not need to be certain that abuse has occurred to report a concern.</p>
<h2>Working together</h2>
<p>Working Together to Safeguard Children 2026 sets out how agencies, including health, social care, police, education and early help, should work together. Responses can include early help, a child in need assessment, a child protection enquiry and a child protection plan. Staff contribute information, attend meetings where appropriate and follow plans. Information sharing is essential; consent should be sought where possible, but the safety of the child comes first.</p>
<h2>Escalation and allegations against staff</h2>
<p>If you disagree with a decision not to act, escalate your concern to a more senior manager, the local authority or the Local Safeguarding Children Partnership's procedures. Do not drop a genuine concern. If you have a concern about an adult who works with children, report it to the DSL or manager, who will follow the local managing allegations procedure.</p>
<h2>Recording and confidentiality</h2>
<p>Keep records factual, secure and confidential. Share only with those who need the information to safeguard the child. Do not discuss cases in public areas or on social media. Staff should be supported after raising concerns and should not be victimised.</p>
<p><strong>Scenario:</strong> You report a concern to the DSL, who says they will not refer it to children's social care. You remain worried that the child is at risk. You ask for the reasons in writing and, if you still have concerns, escalate to a senior manager or the local authority safeguarding team, following your employer's escalation procedure.</p>
<p><strong>Reflection:</strong> Who is your designated safeguarding lead, and how would you contact children's social care in an emergency?</p>
""",
                "check": [
                    q("Where should you report a concern about a child's safety in the first instance?",
                      ["To your designated safeguarding lead or manager, and directly to children's social care if they are unavailable or the child is at immediate risk",
                       "To the child's parents first", "To the alleged abuser", "Only to the police at the next shift"], [0],
                      "Report to your DSL or manager promptly. If unavailable or in an emergency, contact children's social care or the police directly."),
                    q("Which of these support effective safeguarding of children? Select all that apply.",
                      ["Recording concerns factually", "Sharing information appropriately with agencies", "Following up on plans and meetings",
                       "Investigating the allegation yourself before reporting"], [0, 1, 2],
                      "Recording, appropriate information sharing and working with agencies are key. Staff should not investigate allegations themselves."),
                    q("Your safeguarding lead decides not to refer a concern you believe is serious. What should you do?",
                      ["Escalate through the local procedures to a senior manager, the local authority or the safeguarding partnership", "Drop it because the lead decided",
                       "Tell the family that the lead did nothing", "Post about it online"], [0],
                      "You should escalate if you remain concerned. Safeguarding procedures have escalation routes to protect children."),
                ],
            },
        ],
        "final": [
            q("Which Act sets out that a child's welfare is paramount?",
              ["The Children Act 1989", "The Care Act 2014", "The Mental Capacity Act 2005", "The Equality Act 2010"], [0],
              "The Children Act 1989 sets out the welfare principle and duties to children in need."),
            q("Which statutory guidance covers multi-agency safeguarding of children in England and was updated in November 2026?",
              ["Working Together to Safeguard Children 2026", "Keeping Children Safe in Education 2026", "Care and Support Statutory Guidance", "The NHS Constitution"], [0],
              "Working Together to Safeguard Children 2026 was published in March 2026 and updated in November 2026."),
            q("True or false: Keeping Children Safe in Education 2026 is statutory guidance for schools and colleges in England.",
              ["True", "False"], [0],
              "KCSIE 2026 is statutory guidance for schools and colleges. It is in force from 1 September 2026 and was updated in November 2026."),
            q("Which of these are categories of abuse and neglect in Working Together? Select all that apply.",
              ["Physical abuse", "Emotional abuse", "Sexual abuse", "Neglect"], [0, 1, 2, 3],
              "The four categories are physical abuse, emotional abuse, sexual abuse and neglect."),
            q("A child discloses abuse to you. What should you do?",
              ["Listen calmly, do not ask leading questions, do not promise secrecy, record their words and report promptly", "Promise to keep it a secret",
                       "Investigate by questioning the family", "Ask the child to tell you every detail repeatedly"], [0],
              "Listen, reassure, explain confidentiality limits, record and report. Do not investigate or promise secrecy."),
            q("True or false: You must be certain that abuse has occurred before reporting a concern.",
              ["True", "False"], [1],
              "You do not need proof. Report any reasonable concern so the local authority and safeguarding partners can assess it."),
            q("Which of these could be a sign of neglect in a child? Select all that apply.",
              ["Persistent hunger or poor hygiene", "Untreated medical or dental needs", "Frequent absence from school",
                       "Having a routine and supportive home life"], [0, 1, 2],
              "Hunger, poor hygiene, untreated needs and school absence can be signs of neglect. A supportive home life is protective."),
            q("What should you do if a child is in immediate danger?",
              ["Call 999 and report the concern through safeguarding procedures immediately", "Wait until the next working day",
                       "Ask the child to come back later", "Speak to the alleged abuser first"], [0],
              "Call 999 for an emergency and report the concern immediately to your safeguarding lead and local authority."),
            q("What is the role of the designated safeguarding lead (DSL)?",
              ["To support staff with safeguarding concerns, coordinate referrals and liaise with other agencies", "To investigate crimes",
                       "To provide legal advice to families", "To take over all parental responsibility"], [0],
              "The DSL supports staff, coordinates safeguarding and liaises with children's social care and other agencies. Staff should still report concerns directly."),
            q("You disagree with the decision made after your safeguarding referral. What should you do?",
              ["Escalate your concern through the proper escalation route in local procedures", "Give up because the decision is final",
                       "Tell other parents about the case", "Contact the child directly to investigate"], [0],
              "Escalate through the local procedures if you remain concerned. Children's safety depends on professionals persisting when needed."),
        ],
    },
]
