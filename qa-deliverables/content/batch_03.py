def q(text, opts, ans, fb):
    return {"q": text, "opts": opts, "ans": ans, "fb": fb}


COURSES = [
    {
        "slug": "coshh-awareness",
        "image": "/files/64.jpg",
        "title": "COSHH Awareness for Care Settings",
        "short": "Understand hazardous substances in care settings, the hierarchy of control, safety data sheets, safe storage and emergency response under COSHH.",
        "overview": "This course introduces the Control of Substances Hazardous to Health (COSHH) Regulations for care settings. It explains what hazardous substances staff may meet, how employers assess and control exposure, how to read labels and safety data sheets, and what to do after a spill or exposure.",
        "audience": "Care staff, cleaners, laundry, kitchen and maintenance staff, activity workers and managers who use or may be exposed to hazardous substances at work.",
        "prerequisites": "None. Complete task-specific training and read the local COSHH assessment before using any substance.",
        "jurisdiction": "Great Britain (England, Scotland and Wales). Northern Ireland has separate COSHH regulations.",
        "duration": 40,
        "tags": "COSHH, hazardous substances, health and safety, care settings, non-accredited",
        "course_type": "Theory only, non-accredited; task-specific training and local COSHH assessment required",
        "review_date": "18 December 2026",
        "limitations": "This course does not make you competent to use any specific substance and does not replace the local COSHH assessment, safety data sheet instructions, task-specific training or health surveillance. It does not cover specialist areas such as cytotoxic drug handling, legionella management, asbestos or clinical waste in detail. Always follow your employer's COSHH assessments and local policy.",
        "objectives": [
            "Explain the employer's duties under COSHH and apply the hierarchy of control to common care substances.",
            "Use labels, safety data sheets and local COSHH assessments to use and store substances safely.",
            "Describe first aid, spill response and reporting after an exposure or incident.",
        ],
        "sources": ["coshh_regs", "hse_coshh", "hse_coshh_basics", "hse_indg136"],
        "modules": [
            {
                "title": "Module 1 COSHH and controlling exposure",
                "image": "/files/65.jpg",
                "lesson_title": "What COSHH covers and how exposure is controlled",
                "body": """
<h2>What is COSHH?</h2>
<p>COSHH stands for the Control of Substances Hazardous to Health Regulations 2002. These regulations apply in Great Britain and require employers to protect workers, and others, from substances that can harm health. Hazardous substances include chemicals, products containing chemicals, fumes, dusts, mists, vapours, gases, biological agents and some waste.</p>
<h2>Hazardous substances in care settings</h2>
<ul>
<li>Cleaning and disinfecting products, including bleach and chlorine-releasing agents.</li>
<li>Laundry detergents and stain removers.</li>
<li>Hand gels and surface sanitisers.</li>
<li>Medicines, including cytotoxic or hormonal medicines that may need special handling.</li>
<li>Body fluids, blood, sharps and clinical waste.</li>
<li>Dishwasher and kitchen chemicals, paints, adhesives and garden products.</li>
</ul>
<h2>The hierarchy of control</h2>
<p>COSHH requires a risk assessment and adequate control of exposure. The most effective controls come first:</p>
<ol>
<li><strong>Eliminate</strong> the substance if it is not needed.</li>
<li><strong>Substitute</strong> it with something safer.</li>
<li><strong>Use engineering controls</strong>, such as ventilation or closed systems.</li>
<li><strong>Apply organisational controls</strong>, such as safe systems of work and training.</li>
<li><strong>Provide personal protective equipment (PPE)</strong> such as gloves, aprons or eye protection as a last line of defence.</li>
</ol>
<p>Some substances have workplace exposure limits. Exposure must be prevented or adequately controlled, including for pregnant workers and people with existing health conditions, who may need a risk assessment review.</p>
<p><strong>Scenario:</strong> A worker uses a strong disinfectant daily and develops a rash. The team should review the COSHH assessment, consider a gentler alternative, check gloves and skin care, and refer to occupational health. Replacing the product or changing the method is better than relying on PPE alone.</p>
""",
                "check": [
                    q("What is the main purpose of COSHH?",
                      ["To protect workers and others from the health risks of hazardous substances by assessing and controlling exposure",
                       "To ban all chemicals from care settings", "To make sure every task uses gloves", "To replace health and safety law"], [0],
                      "COSHH requires employers to assess the risks from hazardous substances and put adequate controls in place."),
                    q("Which of these are hazardous substances in a care setting? Select all that apply.",
                      ["Bleach-based disinfectant", "Cytotoxic medicines", "Body fluids and clinical waste", "Fresh tap water used for handwashing"], [0, 1, 2],
                      "Disinfectants, some medicines and body fluids or clinical waste are hazardous. Tap water is not a COSHH substance."),
                    q("True or false: PPE such as gloves and masks is the first and most effective control to rely on.",
                      ["True", "False"], [1],
                      "PPE is a last line of defence. COSHH requires more effective controls such as elimination, substitution and engineering first, then safe systems and PPE."),
                ],
            },
            {
                "title": "Module 2 Labels, safety data sheets and safe storage",
                "image": "/files/18.jpg",
                "lesson_title": "Finding and using the right information",
                "body": """
<h2>Local COSHH assessments</h2>
<p>Your employer should hold a COSHH assessment for each hazardous substance used at work. It should explain the risks, who may be exposed, the controls, what to do in an emergency and who is responsible. Know where yours are kept and read them before using a new substance.</p>
<h2>Labels and safety data sheets</h2>
<p>Product labels carry hazard symbols or pictograms, signal words such as "Danger" or "Warning", hazard statements and precautionary instructions. If a product is decanted into another container, it must still be clearly labelled. Never put a chemical into a drinks bottle, food container or unlabelled spray.</p>
<p>Safety data sheets (SDS) are supplied by the manufacturer or supplier. They contain more detail, including:</p>
<ul>
<li>Section 2: hazards, including the hazard classification.</li>
<li>Section 4: first aid measures.</li>
<li>Section 6: what to do after a spill.</li>
<li>Section 7: safe handling and storage.</li>
<li>Section 8: exposure controls and personal protection.</li>
</ul>
<p>Follow the dilution, mixing and storage instructions exactly. Never mix products such as bleach and acid or ammonia based cleaners, as this can release toxic gas.</p>
<h2>Safe storage</h2>
<p>Store substances in their original labelled containers, with lids firmly closed, in a locked COSHH cupboard or secure area away from food, medicines and heat. Keep only the minimum amount needed. Check expiry dates and rotate stock. Wash hands after use and before eating or drinking.</p>
<p><strong>Scenario:</strong> You notice a strong smell of bleach in the sluice. You should check that ventilation is working, make sure windows are open if safe, check the product has not been mixed, follow the local COSHH assessment and report the issue. Do not mix chemicals to make them stronger.</p>
""",
                "check": [
                    q("Where should you look for first aid and spill instructions for a cleaning product?",
                      ["The safety data sheet and local COSHH assessment", "A colleague's memory", "The product advert", "Social media"], [0],
                      "The safety data sheet sections on first aid and accidental release, together with the local COSHH assessment, give the specific instructions."),
                    q("Which of these are safe storage practices? Select all that apply.",
                      ["Keeping chemicals in clearly labelled original containers", "Storing away from food and medicines in a secure area",
                       "Closing lids firmly", "Decanting bleach into an unlabelled water bottle"], [0, 1, 2],
                      "Label containers, keep chemicals secure and away from food, close lids. Unlabelled drinks bottles are dangerous."),
                    q("What should you do if you find an unlabelled bottle containing a chemical?",
                      ["Do not use it, keep others away and report it to the manager or supervisor", "Smell it to identify it", "Taste a drop", "Pour it down the sink immediately"], [0],
                      "An unlabelled chemical is dangerous. Do not use or sniff it. Secure it and report it so it can be safely identified or disposed of."),
                ],
            },
            {
                "title": "Module 3 Exposure, spills and emergencies",
                "image": "/files/66.jpg",
                "lesson_title": "Responding if something goes wrong",
                "body": """
<h2>How substances harm health</h2>
<p>Hazardous substances can enter the body by breathing them in, through the skin or eyes, by swallowing, or through a sharps injury. Harm can be immediate, such as a chemical burn or asthma attack, or long-term, such as occupational asthma, dermatitis or gradual damage to organs.</p>
<p>Stop and report any symptoms that may be linked to work substances, such as new wheezing, sore eyes, skin rashes or dizziness. Early reporting protects you and your colleagues. Employers may provide health surveillance for certain substances.</p>
<h2>First aid for exposure</h2>
<p>Always check the safety data sheet and local policy for the specific product.</p>
<ul>
<li><strong>Eyes:</strong> rinse gently with clean water for at least 15 minutes, remove contact lenses if easy, and seek medical advice.</li>
<li><strong>Skin:</strong> remove contaminated clothing and wash thoroughly with soap and water. Do not scrub.</li>
<li><strong>Inhaled fumes:</strong> move to fresh air, stay calm and get medical help if symptoms continue.</li>
<li><strong>Swallowed:</strong> do not make the person vomit. Get urgent medical advice or call 999 if serious.</li>
<li><strong>Sharps injury:</strong> follow the local sharps and blood-borne virus exposure policy immediately.</li>
</ul>
<h2>Spills and incidents</h2>
<p>Clear up small spills using the correct spill kit and PPE, where it is safe and you are trained. Raise the alarm and evacuate if there is a dangerous gas, large spill or fire. Report every incident, near miss and exposure through your employer's reporting system so risks can be reviewed and, where law requires (for example under RIDDOR), reported externally.</p>
<p><strong>Scenario:</strong> A colleague decants bleach into an unlabelled spray bottle. You should stop them, explain the risk, make sure the bottle is properly labelled and stored, and tell the supervisor so the team can learn from it.</p>
""",
                "check": [
                    q("A cleaning chemical splashes into your eye. What should you do?",
                      ["Rinse with clean water for at least 15 minutes, remove contact lenses if easy, and seek medical advice",
                       "Rub the eye and carry on working", "Wait until the end of the shift", "Apply a home remedy from the cupboard"], [0],
                      "Eye exposure needs immediate prolonged rinsing, usually at least 15 minutes, and medical advice. Check the SDS."),
                    q("Which actions reduce the risk of harm from cleaning chemicals? Select all that apply.",
                      ["Follow the local COSHH assessment and dilution instructions", "Keep lids closed when not in use",
                       "Never mix products unless the instructions say it is safe", "Use the strongest amount to get the job done faster"], [0, 1, 2],
                      "Follow the assessment, dilute as instructed, close containers and do not mix products. More is not better and can be dangerous."),
                    q("A colleague reports new wheezing that started after they began using a strong cleaning spray. What should happen?",
                      ["They should stop and report it through the employer's health and safety and occupational health process, and the COSHH assessment should be reviewed",
                       "They should ignore it because it is normal", "They should keep spraying to build tolerance", "They should buy their own alternative product without telling anyone"], [0],
                      "Work-related asthma symptoms must be reported promptly so exposure can be controlled and medical advice sought."),
                ],
            },
        ],
        "final": [
            q("Which law requires employers in Great Britain to control exposure to hazardous substances?",
              ["The Control of Substances Hazardous to Health Regulations 2002", "The Data Protection Act 2018", "The Equality Act 2010", "The Health and Social Care Act 2008"], [0],
              "COSHH is the Control of Substances Hazardous to Health Regulations 2002. It applies in Great Britain."),
            q("What is the first step in the hierarchy of control?",
              ["Eliminate the hazard, for example by not using the substance", "Provide gloves and masks", "Give staff a briefing", "Put up warning signs"], [0],
              "Elimination is the most effective control, followed by substitution, engineering, organisational controls and finally PPE."),
            q("Which of these are hazardous substances or agents covered by COSHH? Select all that apply.",
              ["Bleach and disinfectants", "Blood and other body fluids", "Fumes from cleaning products", "Paper towels"], [0, 1, 2],
              "Disinfectants, body fluids and fumes are covered. Paper towels are not hazardous."),
            q("True or false: A COSHH assessment is only needed for chemicals that are stored in large quantities.",
              ["True", "False"], [1],
              "A COSHH assessment is needed for hazardous substances used or present at work, regardless of quantity, where there is a risk."),
            q("What information would you find in Section 4 of a safety data sheet?",
              ["First aid measures", "Staff pay rates", "The company's website address", "The product's marketing slogan"], [0],
              "Section 4 of a safety data sheet gives first aid measures. Section 2 covers hazards, Section 6 spills and Section 8 exposure controls."),
            q("Which of these are safe handling practices? Select all that apply.",
              ["Using the correct dilution stated on the product or COSHH assessment", "Keeping chemicals in labelled containers",
                       "Washing hands after use", "Mixing bleach with another cleaner to increase strength"], [0, 1, 2],
              "Correct dilution, labelling and hand hygiene are safe. Never mix chemicals unless the instructions specifically allow it."),
            q("A product splashes onto your forearm. What should you do?",
              ["Remove contaminated clothing, wash the skin thoroughly with soap and water and check the SDS for further advice",
               "Wipe it off with a dry cloth and continue", "Put a plaster over it without washing", "Apply another chemical to neutralise it"], [0],
              "Wash contaminated skin thoroughly and check the safety data sheet. Seek medical advice if needed."),
            q("What should you do if you find an unlabelled chemical in a care home cupboard?",
              ["Do not use it, secure the area and report it to your manager", "Smell it to identify it", "Pour it down the sink", "Use a small amount to test it"], [0],
              "Unlabelled chemicals should never be used or sniffed. Secure and report them for safe identification and disposal."),
            q("After a solvent-based product vapour gives you a headache and dizziness, what should you do?",
              ["Get fresh air, tell your manager and report the incident so controls and exposure can be reviewed",
               "Ignore it and continue working in the same room", "Open a bottle of perfume to cover the smell", "Take a friend's medication"], [0],
              "Fumes can be harmful. Move to fresh air, report symptoms and the incident, and review ventilation and controls."),
            q("Why should incidents and near misses be reported?",
              ["So the risk can be assessed, controls improved and lessons shared, and legal reporting duties met where relevant",
               "To get colleagues into trouble", "To increase paperwork only", "To avoid using PPE in future"], [0],
              "Reporting helps identify causes, improve controls and meet legal and regulatory duties. It is not about blame."),
        ],
    },
    {
        "slug": "confidentiality-in-care",
        "image": "/files/documents.jpg",
        "title": "Confidentiality and Information Sharing in Care",
        "short": "Everyday confidentiality, lawful information sharing, handling requests from families and the public, and reporting breaches safely.",
        "overview": "This course helps care workers protect personal information while sharing what is necessary for safe care. It covers the duty of confidence, the main legal rules, consent, capacity, safeguards for sharing with other agencies and how to handle requests and breaches.",
        "audience": "All health and social care staff who see, record or discuss personal information about the people they support.",
        "prerequisites": "None.",
        "jurisdiction": "England (with UK-wide data protection law notes)",
        "duration": 40,
        "tags": "confidentiality, information sharing, data protection, safeguarding, non-accredited",
        "course_type": "Theory only, non-accredited; local policy and manager or data protection advice required",
        "review_date": "18 December 2026",
        "limitations": "This course is general training, not legal advice. It does not replace your employer's confidentiality, information sharing, data protection or safeguarding policies. Complex requests, disputes, court orders and safeguarding decisions must go to your manager, data protection officer or safeguarding lead. Confidentiality duties continue after a person dies.",
        "objectives": [
            "Explain the duty of confidentiality and when information may lawfully be shared.",
            "Share only the minimum information needed for care and safety, using secure methods.",
            "Handle requests from relatives, the public and the person themselves, and report breaches promptly.",
        ],
        "sources": ["dpa_2018", "gdpr_ico", "duaa_ico", "care_act_2014", "care_act_guidance", "hra_1998", "cqc_reg17"],
        "modules": [
            {
                "title": "Module 1 The duty of confidentiality",
                "image": "/files/72.jpg",
                "lesson_title": "Why privacy matters and when sharing is allowed",
                "body": """
<h2>What confidentiality means</h2>
<p>Confidentiality is the duty to keep personal information private and to use it only for the purpose for which it was provided. In health and social care this duty comes from professional standards, the law (including the Human Rights Act 1998 right to respect for private life and the Data Protection Act 2018), your employment contract and your employer's policies.</p>
<p>People share sensitive information because they trust you. Breaches can cause embarrassment, distress, discrimination, financial harm or danger. Confidentiality continues after death and applies to all staff, including bank, agency and volunteer workers.</p>
<h2>Personal data and special category data</h2>
<p>Personal data is any information that identifies a living person. Health information, sexual life, ethnicity, religion, biometrics and some other categories are special category data and need extra protection. This includes names, addresses, dates of birth, photographs, care records, medication details and even information that identifies someone indirectly.</p>
<h2>Everyday risks</h2>
<ul>
<li>Talking about someone in the corridor, lift, canteen or staff room where others can hear.</li>
<li>Posting anything about the people you support on social media or in messaging groups.</li>
<li>Leaving care records or screens open where visitors can see them.</li>
<li>Sharing logins or passwords.</li>
<li>Discussing someone with friends or family.</li>
</ul>
<h2>When information may be shared</h2>
<p>Information may be shared with the person's consent, or where the law requires or permits it. Examples include protecting a person from serious harm, safeguarding children or adults, preventing or detecting a serious crime, complying with a court order, or providing care to the person. Never promise absolute secrecy; explain that you will share only what is needed to keep them and others safe.</p>
<p><strong>Scenario:</strong> A resident asks, "Is what I tell you private?" A good answer is: "Yes. I will only share what I need to with the people involved in your care or if you or someone else is at risk, and I will tell you how."</p>
""",
                "check": [
                    q("Which statement best describes the duty of confidentiality in care?",
                      ["Keep personal information private and share it only for the purpose it was given or when the law permits or requires it",
                       "Never share any information with anyone at all", "Only keep medical information confidential", "Confidentiality ends when a person dies"], [0],
                      "Confidentiality is not absolute. Information can be shared lawfully for care and safety, but only to the extent needed."),
                    q("Which of these are everyday confidentiality risks? Select all that apply.",
                      ["Discussing a resident in a cafe where colleagues can be overheard", "Posting about a resident on social media",
                       "Leaving a care record open on a shared screen", "Sending a care plan through an approved secure system to the GP"], [0, 1, 2],
                      "Public conversations, social media and visible screens risk breaches. Secure approved sharing with the GP for care is appropriate."),
                    q("True or false: A relative has an automatic right to see a capable adult's care records.",
                      ["True", "False"], [1],
                      "A capable adult's information is theirs. Relatives do not have an automatic right to it without consent or another lawful basis."),
                ],
            },
            {
                "title": "Module 2 Sharing information safely",
                "image": "/files/42.jpg",
                "lesson_title": "Need-to-know, consent and safeguarding",
                "body": """
<h2>Core principles for sharing</h2>
<p>Before sharing information, ask yourself:</p>
<ul>
<li>Is sharing lawful and necessary for the person's care or safety, or for another legal reason?</li>
<li>Am I sharing only the minimum information needed?</li>
<li>Am I sharing with the right person or agency, who needs it to do their job?</li>
<li>Have I checked the person's consent and capacity?</li>
<li>Am I using a secure method?</li>
<li>Have I recorded what I shared, with whom, when and why?</li>
</ul>
<h2>Consent and capacity</h2>
<p>Consent can be explicit, given clearly by the person, or implied, for example when a person accepts a referral to a district nurse. If the person lacks capacity to consent to sharing, make a best interests decision with the people who need to be involved and consider their past and present wishes. Share the minimum needed to protect their wellbeing.</p>
<h2>Safeguarding and public protection</h2>
<p>Safeguarding takes priority over confidentiality. If you believe an adult or child is at risk of abuse or neglect, share the concern promptly with your safeguarding lead and the local authority, even without the person's consent. The Care Act 2014 supports sharing information for safeguarding purposes. Do not delay a safeguarding referral to seek consent.</p>
<p><strong>Scenario:</strong> A daughter rings asking for detailed information about her mother's medication. Her mother has capacity and has asked staff not to share her information with her daughter. You should explain that you cannot discuss her mother's care without her consent, offer to pass on a message, and tell your manager if there are concerns about family pressure.</p>
""",
                "check": [
                    q("What principle should guide how much information you share with another professional?",
                      ["Share only the minimum necessary for the purpose, with the right people, lawfully", "Share everything in case it helps",
                       "Share only verbally to avoid records", "Share whatever the professional asks for without checks"], [0],
                      "The need-to-know principle means sharing only the minimum relevant information, with people who need it for their role."),
                    q("A relative asks for information about a resident who has capacity and has not consented. What should you do?",
                      ["Explain you cannot share without consent, offer to pass on a message and tell your manager if you have concerns",
                       "Tell them everything because they are family", "Ask another resident who knows them", "Give them the care record to read"], [0],
                      "The resident's wishes come first. Relatives do not have an automatic right to information about a capable adult."),
                    q("Which of these are good practices when sharing information? Select all that apply.",
                      ["Checking the recipient's identity", "Using an approved secure method", "Recording what was shared and why",
                       "Sharing login details with a colleague to speed things up"], [0, 1, 2],
                      "Verify identity, use secure channels and record sharing. Never share logins."),
                ],
            },
            {
                "title": "Module 3 Requests, breaches and secure records",
                "image": "/files/15.jpg",
                "lesson_title": "When others ask for information",
                "body": """
<h2>Requests from family, police, solicitors and the media</h2>
<p>Do not give information to police, solicitors, journalists, debt collectors, local authority staff or other organisations unless it is an emergency or you are authorised. Verify identity and refer the request to your manager or data protection officer. Safeguarding enquiries, court orders and emergency situations require careful handling by the appropriate people.</p>
<h2>Subject access requests</h2>
<p>A person has the right to ask for a copy of their own personal data under data protection law. This is called a subject access request. The organisation must respond within the time limits set by law, usually one month, unless an exemption or extension applies. If someone asks to see their records, take their request and contact details, pass it to the data protection officer or manager straight away and do not try to handle it yourself or alter records.</p>
<h2>Breaches</h2>
<p>A personal data breach is a security incident that leads to accidental or unlawful destruction, loss, alteration or disclosure of personal data. Examples include sending an email to the wrong person, losing a mobile phone or paper record, posting identifiable information publicly or a colleague accessing records they should not see.</p>
<p>Report any suspected breach immediately to your manager or data protection officer. Do not try to hide it, and do not delete evidence. The organisation will assess the risk, take action and, if required, tell the Information Commissioner's Office within 72 hours and inform the people affected.</p>
<p><strong>Scenario:</strong> You email a resident's hospital discharge letter to the wrong external address. Report it as a data breach immediately, tell your manager exactly what happened and to whom you sent it, and follow instructions. The organisation may need to contact the recipient and consider whether the resident must be told.</p>
<p><strong>Reflection:</strong> Where are your employer's confidentiality and data protection policies, and who is your data protection lead?</p>
""",
                "check": [
                    q("A person asks to see a copy of their own care records. What should you do?",
                      ["Pass the request to your manager or data protection officer under the subject access request procedure",
                       "Refuse, because care records belong to the council", "Photograph the record on your phone", "Ask them to apply to CQC"], [0],
                      "A person has a legal right to request their personal data. Subject access requests must go through the organisation's proper process."),
                    q("You realise you sent an email containing personal information to the wrong person. What should you do?",
                      ["Report it immediately as a possible data breach and follow instructions, without deleting evidence",
                       "Delete the email and say nothing", "Wait to see if anyone notices", "Ask the recipient to delete it and forget about it"], [0],
                      "Prompt internal reporting allows the organisation to assess the risk and take action. Concealment makes harm more likely."),
                    q("Which of these help keep information secure? Select all that apply.",
                      ["Locking your screen when you leave it", "Storing paper records in a locked cabinet",
                       "Checking the recipient before sending an email", "Using a personal phone to photograph care records without permission"], [0, 1, 2],
                      "Lock screens, secure paper records and check recipients. Taking photos on a personal device is not permitted unless authorised."),
                ],
            },
        ],
        "final": [
            q("What is the duty of confidentiality?",
              ["To keep personal information private and use or share it only for the purpose it was given, or where the law permits or requires",
               "To refuse to share information with anyone, including the person themselves", "To keep only medical records secret",
               "To share information only after a court order"], [0],
              "Confidentiality protects personal information while allowing lawful, necessary sharing for care, safeguarding and other limited purposes."),
            q("Which of these are examples of personal data in a care setting? Select all that apply.",
              ["A resident's name and date of birth", "A resident's medication record", "A photograph of a resident", "A blank care plan template"], [0, 1, 2],
              "Names, dates of birth, care records and photographs identify people. A blank template does not."),
            q("True or false: Sharing information without consent is always illegal.",
              ["True", "False"], [1],
              "The law allows sharing without consent in some situations, such as safeguarding, serious crime prevention or where there is a legal duty. Share only what is necessary."),
            q("Which principle should guide sharing with another care professional?",
              ["Need to know: share only what is necessary, with the person who needs it", "Share everything about the person to be safe",
               "Only share information by text message", "Let the professional access the record directly without checks"], [0],
              "Share the minimum necessary information with the right people, lawfully, securely and with a record."),
            q("Why does safeguarding take priority over confidentiality?",
              ["Because protecting a person from serious harm can justify sharing information without consent, as required by safeguarding law and guidance",
               "Because safeguarding records are never confidential", "Because the police own all care records", "Because failures to share can never cause harm"], [0],
              "Safeguarding law and guidance permit and support information sharing when needed to protect someone at risk. Do not delay a concern for consent."),
            q("A resident has capacity and tells staff not to give information to their son. Her son calls asking for updates. What should staff do?",
              ["Respect her wishes, explain they cannot share without consent, offer to pass on a message and escalate any concerns",
               "Tell the son everything", "Ask the son to ring the GP instead", "Tell the son the resident is confused"], [0],
              "The resident's right to confidentiality must be respected when she has capacity. Record her wishes and handle family concerns sensitively."),
            q("What should you do if someone asks to see their own care records?",
              ["Refer it to the manager or data protection officer as a subject access request", "Hand over the file immediately",
               "Refuse because records are for staff only", "Send a screenshot from your personal phone"], [0],
              "Subject access requests must go through the organisation's formal process, usually handled by the data protection officer within legal time limits."),
            q("Which of these is a personal data breach? Select all that apply.",
              ["Losing a work phone containing service user rota details", "Sending a care plan to the wrong email address",
               "A colleague sharing their password so others can view records", "Locking a paper record in a cabinet"], [0, 1, 2],
              "Lost devices, misdirected emails and password sharing are breaches. Locked records are good practice."),
            q("What should you do if you think you have caused a data breach?",
              ["Report it immediately, preserve evidence and follow instructions", "Delete the evidence and say nothing",
               "Wait until the next staff meeting", "Tell the person involved before reporting it internally"], [0],
              "Prompt internal reporting lets the organisation assess and manage the breach and meet legal duties. Do not delete evidence."),
            q("What should you do if the police ask you for information about a resident?",
              ["Verify identity, contact your manager and follow the lawful information sharing procedure, taking urgent safeguarding circumstances into account",
               "Give the information immediately to help", "Refuse to speak to them", "Post the request in the staff group chat"], [0],
              "Requests from police need checking and proper handling. Emergency and safeguarding situations may require immediate sharing through the proper route."),
        ],
    },
    {
        "slug": "data-cyber-security",
        "image": "/files/38.jpg",
        "title": "Data and Cyber Security in Care Settings",
        "short": "Everyday cyber security for care staff: phishing, passwords, devices, reporting incidents and why social care information is a target.",
        "overview": "This course introduces the everyday behaviours that protect care organisations and the people they support from cyber attacks and data loss. It covers why care data is attractive to criminals, common threats, secure working practices, phishing and what to do when something goes wrong.",
        "audience": "All staff, managers and volunteers in care organisations who use email, computers, mobile devices, online records or work remotely.",
        "prerequisites": "None.",
        "jurisdiction": "United Kingdom (UK data protection law; NCSC guidance)",
        "duration": 45,
        "tags": "cyber security, data security, phishing, social care, NCSC, non-accredited",
        "course_type": "Theory only, non-accredited; local IT and data security policies apply",
        "review_date": "18 December 2026",
        "limitations": "This course provides general awareness only. It is not technical or legal advice and does not make anyone a cyber security specialist. Follow your employer's IT policy, report all incidents to your IT provider or data protection lead, and never attempt to investigate an attack yourself. Cyber threats change quickly, so local training and phishing simulations should update this knowledge regularly.",
        "objectives": [
            "Explain why care organisations and their data are at risk from cyber attacks.",
            "Apply secure behaviours for passwords, multi-factor authentication, devices, email and remote working.",
            "Recognise phishing and report cyber incidents and data breaches promptly.",
        ],
        "sources": ["ncsc_small_org", "ncsc_10steps_data", "ico_security", "ico_security_outcomes", "duaa_ico", "duaa_act", "gdpr_ico"],
        "modules": [
            {
                "title": "Module 1 Why cyber security matters in care",
                "image": "/files/19.jpg",
                "lesson_title": "What is at risk and who attacks care services",
                "body": """
<h2>Valuable information</h2>
<p>Care organisations hold highly sensitive personal data: health conditions, medication, safeguarding histories, addresses, next of kin and financial details. This makes them attractive to criminals. A cyber attack can delay care, expose private information, cause distress and cost money to recover. It can also put people's safety at risk if records or equipment become unavailable.</p>
<h2>Common threats</h2>
<ul>
<li><strong>Phishing:</strong> fake emails, texts or calls trying to trick you into revealing passwords, paying money or clicking a harmful link.</li>
<li><strong>Ransomware:</strong> malicious software that locks systems or files until a payment is made.</li>
<li><strong>Malware and viruses</strong> spread through links, attachments or infected USB sticks.</li>
<li><strong>Weak or reused passwords</strong> and lack of multi-factor authentication.</li>
<li><strong>Lost or stolen devices</strong> that are not locked or encrypted.</li>
<li><strong>Insider risks</strong> from careless handling, sharing accounts or accessing records without a reason.</li>
</ul>
<h2>Legal and regulatory duties</h2>
<p>The UK GDPR, Data Protection Act 2018 and the Data (Use and Access) Act 2025 require organisations to keep personal data secure. Article 32 of the UK GDPR requires appropriate technical and organisational measures. The Data (Use and Access) Act 2025 made changes across data protection law; the Information Commissioner's Office updated its guidance in 2026. Staff should follow the current policies their organisation adopts.</p>
<p>The National Cyber Security Centre (NCSC) advises all organisations, including small ones, to treat cyber security as a core part of safety and governance, not an IT afterthought. Every member of staff has a role.</p>
<p><strong>Scenario:</strong> A care home receives an email that looks like it is from the NHS asking for a list of residents and their NHS numbers. This is valuable data. Staff should not reply or click links. They should report it to the manager and IT provider.</p>
""",
                "check": [
                    q("Why are care organisations attractive targets for cyber criminals?",
                      ["They hold sensitive personal and health information and often have limited IT resources",
                       "They have no computers", "Their information is publicly available", "Cyber attacks only target banks"], [0],
                      "Care data is valuable and sensitive. Small providers may have fewer defences, which attackers exploit."),
                    q("Which of these are common cyber threats? Select all that apply.",
                      ["Phishing emails", "Ransomware", "Password reuse across accounts", "Locking your screen when you walk away"], [0, 1, 2],
                      "Phishing, ransomware and password reuse are threats. Locking your screen is a protective behaviour."),
                    q("True or false: Cyber security is only the responsibility of the IT department.",
                      ["True", "False"], [1],
                      "Everyone has a role: strong passwords, caution with emails, device care and reporting incidents are shared responsibilities."),
                ],
            },
            {
                "title": "Module 2 Secure everyday working",
                "image": "/files/47.jpg",
                "lesson_title": "Passwords, devices, email and remote working",
                "body": """
<h2>Passwords and access</h2>
<ul>
<li>Use a strong passphrase that is long and hard to guess. Avoid names, dates of birth or simple patterns.</li>
<li>Never reuse your work password on personal accounts.</li>
<li>Never share passwords. Each person must have their own login, and access should be limited to what the role needs.</li>
<li>Use multi-factor authentication (MFA) wherever it is offered.</li>
<li>Use your organisation's approved password manager if available.</li>
</ul>
<h2>Devices and data</h2>
<ul>
<li>Lock your screen whenever you leave it, even for a moment.</li>
<li>Keep devices with you or store them securely. Never leave them visible in a car.</li>
<li>Install updates promptly when prompted by IT; updates fix security flaws.</li>
<li>Do not use personal phones, personal email or unapproved USB drives for work information.</li>
<li>Only use approved apps, cloud storage and remote access methods. Do not send care information from personal email.</li>
<li>Use a private, trusted network. Do not use public Wi-Fi for work systems unless your organisation provides an approved connection.</li>
<li>Clear desks of paper records and lock them away.</li>
</ul>
<h2>Recognising phishing</h2>
<p>Phishing messages often claim urgency, ask for money or gift cards, ask you to reset a password through a link, or come from an address that looks almost right. Check the sender carefully, hover over links without clicking and look for unexpected requests. If in doubt, contact the person or IT team using a number you already know. Do not use contact details in the suspicious message.</p>
<p><strong>Scenario:</strong> You receive an email that looks like it is from your manager: "Urgent: I need you to buy gift cards for a resident's family and send me the codes." This is a classic impersonation scam. Do not reply. Report it to your manager through the normal contact and tell IT.</p>
""",
                "check": [
                    q("What should you do if you get an urgent email asking you to click a link and reset your password?",
                      ["Do not click. Report it to IT and verify through an official route you already trust",
                       "Click the link and enter your password quickly", "Reply asking for more information", "Forward it to all colleagues"], [0],
                      "Unexpected password reset requests are classic phishing. Report and verify through trusted channels."),
                    q("Which of these are good password practices? Select all that apply.",
                      ["Using long, unique passphrases", "Using multi-factor authentication where available",
                       "Never sharing your password with colleagues", "Writing your password on a note stuck to your monitor"], [0, 1, 2],
                      "Unique long passphrases, MFA and not sharing passwords are good practice. A visible note defeats the point."),
                    q("You lose your work mobile phone on the bus. What should you do first?",
                      ["Report it immediately to your manager or IT support so it can be locked and remotely wiped",
                       "Wait until you finish your shift", "Buy a replacement and hope for the best", "Post your phone number online"], [0],
                      "Report a lost device straight away. Remote locking and wiping reduce the risk of data exposure and may be a legal reporting requirement."),
                ],
            },
            {
                "title": "Module 3 Incidents, phishing and reporting",
                "image": "/files/71.jpg",
                "lesson_title": "What to do when something goes wrong",
                "body": """
<h2>Report quickly, do not cover up</h2>
<p>Speed matters. If you think you have clicked a malicious link, opened a suspicious attachment, given away a password or lost a device, tell your manager or IT support immediately. Do not try to fix it yourself or investigate. Do not switch off or reset a device unless IT tells you to, because evidence may be needed.</p>
<h2>If you have entered your password on a fake site</h2>
<ol>
<li>Disconnect from the network if advised.</li>
<li>Report it immediately to IT or your manager.</li>
<li>Change the password from a trusted device if advised, and tell IT.</li>
<li>Watch for unusual activity, such as unexpected login alerts.</li>
</ol>
<h2>Ransomware and data breaches</h2>
<p>If a ransomware message appears, do not pay the ransom and do not try to remove the software yourself. Alert IT and your manager. Organisations are generally advised not to pay ransoms; paying does not guarantee recovery and can encourage further crime.</p>
<p>A personal data breach is a security incident affecting personal data, such as misdirected email, unauthorised access or lost devices. Report it internally straight away. The organisation must assess the risk and, where required, notify the Information Commissioner's Office within 72 hours of becoming aware, and tell affected people where there is a high risk.</p>
<h2>After any incident</h2>
<p>Record what happened factually, follow instructions and take part in any review. Organisations should learn from near misses as well as serious incidents. Phishing simulations and refresher training help keep skills sharp.</p>
<p><strong>Scenario:</strong> You scan a QR code from a poster and enter your work email and password before realising the website looks wrong. You report it to IT immediately and change your password from your work laptop. IT checks your account for suspicious activity and sends a warning to all staff.</p>
<p><strong>Reflection:</strong> Who would you report a suspected phishing email to, and can you find their contact details now?</p>
""",
                "check": [
                    q("You receive a ransomware pop-up on your work computer. What should you do?",
                      ["Do not pay, do not try to remove it yourself, and report it to IT and your manager immediately",
                       "Pay the ransom using a personal card", "Restart the computer repeatedly", "Delete the message and continue working"], [0],
                      "Report immediately and follow IT instructions. Paying ransoms is discouraged and does not guarantee recovery."),
                    q("Which of these should you do if you suspect a data breach? Select all that apply.",
                      ["Report it internally as soon as possible", "Keep a factual note of what happened",
                       "Preserve evidence such as the email or device", "Delete everything to hide the mistake"], [0, 1, 2],
                      "Prompt reporting, factual records and preserving evidence help the organisation manage the breach. Concealment is harmful."),
                    q("You entered your work password into a phishing page. What is the best response?",
                      ["Report it immediately, follow IT advice and change the password from a trusted device",
                       "Change nothing and hope nothing happens", "Tell your colleagues to use the same page", "Delete your account"], [0],
                      "Act fast: report, follow IT advice and change the password using a trusted device. Watch for unusual account activity."),
                ],
            },
        ],
        "final": [
            q("Which law requires organisations to keep personal data secure using appropriate technical and organisational measures?",
              ["The UK GDPR and Data Protection Act 2018, as amended by the Data (Use and Access) Act 2025", "The Health and Safety at Work etc. Act 1974",
               "The Care Act 2014", "The Fire Safety Act 2021"], [0],
              "Data protection law, including the UK GDPR, DPA 2018 and the DUAA 2025, requires appropriate security measures for personal data."),
            q("What is phishing?",
              ["A fraudulent attempt to trick people into revealing information, clicking a link or paying money",
               "A type of computer update", "A secure way to back up data", "A legal requirement for care records"], [0],
              "Phishing uses fake messages, calls or websites to trick people into harmful actions."),
            q("Which of these are signs that an email might be phishing? Select all that apply.",
              ["Urgency and threats", "Requests to buy gift cards or change bank details", "A sender address that almost matches a known contact",
               "A message you were expecting from a known colleague containing no links or requests"], [0, 1, 2],
              "Urgency, unusual payment requests and lookalike addresses are warning signs. Expected routine messages with no links or requests are lower risk."),
            q("True or false: You should share your work password with a trusted colleague when you are on leave.",
              ["True", "False"], [1],
              "Never share passwords. Use proper access arrangements and delegation processes set by your employer."),
            q("What does multi-factor authentication add to a password?",
              ["A second verification step, such as a code on your phone or a security key", "A longer password only",
               "A shared team login", "An antivirus program"], [0],
              "MFA requires a second form of proof beyond the password, making unauthorised access much harder."),
            q("Which of these are safe email practices? Select all that apply.",
              ["Checking the sender and hovering over links before clicking", "Using a known phone number to verify unusual payment requests",
                       "Reporting suspicious messages to IT", "Clicking unsubscribe on any suspicious email"], [0, 1, 2],
              "Check senders and links, verify unusual requests independently and report suspicious messages. Do not interact with suspicious links, including unsubscribe."),
            q("What should you do if your work laptop is stolen from your car?",
              ["Report it immediately to your manager and IT so it can be locked and wiped, and report to the police",
               "Wait and see if it turns up", "Only tell your colleagues", "Post about it on social media"], [0],
              "Report a stolen device straight away. Remote lock and wipe can protect data, and it may be a reportable incident."),
            q("What should you do if a ransomware attack locks your care records system?",
              ["Report it immediately to IT and your manager, follow local emergency plans and do not pay the ransom yourself",
               "Pay the ransom with a credit card", "Try to delete files yourself", "Keep the incident to yourself"], [0],
              "Report and follow the organisation's incident and business continuity plans. Do not pay ransoms or attempt technical fixes yourself."),
            q("Within what time must an organisation notify the ICO of a personal data breach that is likely to pose a risk to people's rights?",
              ["Within 72 hours of becoming aware of it", "Within 30 days", "Within one year", "Only if someone complains"], [0],
              "Where a breach is likely to result in a risk to people's rights and freedoms, the organisation must notify the ICO within 72 hours of becoming aware."),
            q("Which of these are appropriate ways to keep care information secure when working in the community?",
              ["Using only approved work devices and secure connections", "Keeping records locked away and screens out of public view",
                       "Locking devices when not in use", "Sending client details from your personal email to your personal phone"], [0, 1, 2],
              "Use approved devices, secure connections, locked storage and screen locks. Personal email and personal devices for work data are high risk unless explicitly authorised."),
        ],
    },
]
