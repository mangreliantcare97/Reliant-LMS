def q(text, opts, ans, fb):
    return {"q": text, "opts": opts, "ans": ans, "fb": fb}


COURSES = [
    {
        "slug": "mca-dols-lps",
        "image": "/files/72.jpg",
        "title": "Mental Capacity, DoLS and LPS: Current Law and Practice (England)",
        "short": "The Mental Capacity Act 2005, best interests, restraint and the current law on deprivation of liberty, including the June 2026 Supreme Court judgment. LPS is not in force.",
        "overview": "This course explains the Mental Capacity Act 2005 and how it applies in everyday care in England. It covers the five principles, assessing capacity, best interests decisions, restraint, deprivation of liberty, the Deprivation of Liberty Safeguards (DoLS) and the current position on the Liberty Protection Safeguards (LPS).",
        "audience": "Care staff, senior carers, registered managers, nurses and social care practitioners in England who support adults who may lack capacity or be deprived of their liberty.",
        "prerequisites": "None. Staff involved in DoLS applications or complex best interests decisions should also receive local specialist training and access legal advice.",
        "jurisdiction": "England (Mental Capacity Act 2005; Deprivation of Liberty Safeguards). Wales has its own DoLS arrangements, and Scotland and Northern Ireland have separate mental capacity and deprivation of liberty laws.",
        "duration": 60,
        "tags": "Mental Capacity Act, DoLS, LPS, deprivation of liberty, best interests, England",
        "course_type": "Theory only, non-accredited; specialist legal review and local policy required",
        "review_date": "18 December 2026",
        "limitations": "This course is general training, not legal advice, and the law in this area is changing. The Liberty Protection Safeguards (LPS) are not in force; DoLS continues to apply. On 2 June 2026 the Supreme Court gave a judgment on what constitutes a deprivation of liberty, and the government published guidance on 15 June 2026. Do not rely on older summaries of the 'acid test'. Always check the current GOV.UK, SCIE and CQC guidance and take advice from your local DoLS team, legal advisers and safeguarding leads. This course does not qualify you to authorise a deprivation of liberty or complete DoLS assessments.",
        "objectives": [
            "Apply the five principles of the Mental Capacity Act 2005 and assess capacity for a specific decision.",
            "Explain best interests decision-making, restraint and the least restrictive option.",
            "Describe the current law on deprivation of liberty, DoLS and the status of LPS, and when to escalate.",
        ],
        "sources": ["mca_2005", "mca_amend_2019", "scie_mca_dols", "scie_lps", "gov_dol_2026", "cqc_dols", "care_act_2014"],
        "modules": [
            {
                "title": "Module 1 The Mental Capacity Act 2005",
                "image": "/files/49.jpg",
                "lesson_title": "Principles, capacity assessment and support",
                "body": """
<h2>What the Mental Capacity Act covers</h2>
<p>The Mental Capacity Act 2005 (MCA) applies to people aged 16 and over in England and Wales. It provides a framework for people who may lack capacity to make decisions for themselves. It covers decisions about care and treatment, finances, contact, where a person lives and many everyday matters.</p>
<h2>The five principles</h2>
<ol>
<li><strong>Presumption of capacity:</strong> every adult is assumed to have capacity unless it is established that they lack it.</li>
<li><strong>Supported decision-making:</strong> a person must be given all practicable help and support to make their own decision before anyone concludes they cannot.</li>
<li><strong>Unwise decisions:</strong> a person is not to be treated as lacking capacity simply because they make an unwise or eccentric decision.</li>
<li><strong>Best interests:</strong> any act done or decision made for a person who lacks capacity must be done in their best interests.</li>
<li><strong>Least restrictive:</strong> before the act is done, consider whether there is a way of achieving the purpose that is less restrictive of the person's rights and freedom of action.</li>
</ol>
<h2>Assessing capacity</h2>
<p>Capacity is decision-specific and time-specific. A person may lack capacity to make a complex decision about property and affairs but have capacity to decide what to have for breakfast. The two-stage test is:</p>
<ol>
<li>Is there an impairment of, or disturbance in the functioning of, the person's mind or brain?</li>
<li>Is the impairment or disturbance sufficient to cause the person to be unable to make that particular decision at the time it needs to be made?</li>
</ol>
<p>A person is unable to make a decision if they cannot understand the relevant information, retain it long enough to use it, weigh or use it as part of the decision-making process, or communicate their decision by any means.</p>
<h2>Supporting the person</h2>
<p>Before deciding someone lacks capacity, use accessible information, choose the best time and place, involve people who know the person, use an interpreter or advocate, and allow time. Record how you supported them and why you reached your conclusion. If someone has previously made a Lasting Power of Attorney, an advance decision to refuse treatment or has a court-appointed deputy, check what decisions they can make.</p>
<p><strong>Scenario:</strong> A man with a learning disability wants to spend his benefit on lottery tickets and takeaways. Staff disagree with his choices. He can understand, retain, weigh and communicate the decision. He has capacity to make this unwise decision. Staff should offer support and information about money, not take over.</p>
""",
                "check": [
                    q("Which statement is one of the five principles of the Mental Capacity Act 2005?",
                      ["A person is not treated as lacking capacity simply because they make an unwise decision",
                       "Staff can decide for a person if they are older than 80", "The person who shouts loudest decides",
                       "Capacity is decided once and never reviewed"], [0],
                      "The five principles include the presumption of capacity, support to decide, the right to make unwise decisions, best interests and the least restrictive option."),
                    q("Which of these are part of supporting a person to make a decision? Select all that apply.",
                      ["Giving information in an accessible format", "Choosing a good time and place", "Involving an advocate or interpreter",
                       "Telling the person what you have already decided"], [0, 1, 2],
                      "Support includes accessible information, suitable timing, communication support and advocacy. Deciding for someone before assessment is wrong."),
                    q("A person with a learning disability wants to spend their money on something staff think is a bad idea. What should staff do?",
                      ["Assume capacity, support the person to understand the decision and respect their choice if they have capacity",
                       "Take control of their money immediately", "Tell them they are not allowed to decide", "Ask their GP to declare them incapable"], [0],
                      "Making an unwise decision does not mean a person lacks capacity. Capacity is decision-specific and must be assessed."),
                ],
            },
            {
                "title": "Module 2 Deprivation of liberty, DoLS and LPS",
                "image": "/files/15.jpg",
                "lesson_title": "The current law and what it means for care",
                "body": """
<h2>What is a deprivation of liberty?</h2>
<p>A deprivation of liberty is a serious restriction of a person's freedom. It can occur in care homes and hospitals when a person who lacks capacity to consent is under continuous supervision and control and is not free to leave, or where the arrangements amount to a deprivation of liberty under the current legal test. A deprivation of liberty can happen even when staff have good intentions and the person seems settled. It may involve physical restrictions, locked doors, medication used to control behaviour, constant supervision, restricting contact or preventing the person from going out.</p>
<h2>The June 2026 Supreme Court judgment</h2>
<p>On 2 June 2026, the Supreme Court gave a judgment on what constitutes a deprivation of liberty. The government published guidance on the change on 15 June 2026. The judgment affects how the definition of deprivation of liberty is understood across the UK. Because the law and guidance are developing, do not rely on older training material that describes the previous "acid test" as the complete test. Check the current GOV.UK guidance and take advice from your local DoLS team or legal advisers when assessing whether arrangements amount to a deprivation of liberty.</p>
<h2>DoLS and LPS: where the law stands</h2>
<p>The Deprivation of Liberty Safeguards (DoLS) are part of the Mental Capacity Act 2005. They provide a legal process for authorising the deprivation of liberty of people aged 18 or over who lack capacity to consent to arrangements in a care home or hospital in England, where the arrangements are in their best interests and necessary to prevent harm. A standard authorisation is assessed by the local authority (supervisory body), with a range of assessments, a relevant person's representative (RPR) and conditions and reviews. An urgent authorisation can be granted by the care home or hospital for a short period while the standard authorisation is assessed. DoLS only applies in registered care homes and hospitals; other settings may need a Court of Protection order.</p>
<p>The Liberty Protection Safeguards (LPS) were introduced by the Mental Capacity (Amendment) Act 2019 to replace DoLS. <strong>LPS are not in force.</strong> Implementation has been delayed and no new start date has been confirmed. DoLS therefore remains the system in England. Do not tell residents, families or staff that LPS are already in use or apply LPS as if they were law.</p>
<p><strong>Scenario:</strong> A care home manager wants to lock a residents' lounge door to stop a man with dementia from leaving the building unsupervised. Locking him in could amount to a deprivation of liberty. Staff should explore less restrictive alternatives, speak to the manager and DoLS lead, and ensure any deprivation of liberty is properly assessed and authorised under the current law.</p>
""",
                "check": [
                    q("What is the current status of the Liberty Protection Safeguards (LPS) in England?",
                      ["They are not in force; DoLS continues to apply", "They have replaced DoLS", "They only apply to children",
                       "They apply only in Wales"], [0],
                      "LPS are not in force. The delayed implementation means DoLS remains the authorisation system in England."),
                    q("Which of these can amount to a deprivation of liberty? Select all that apply.",
                      ["Locking doors to prevent a person leaving", "Constant supervision and control with no freedom to leave",
                       "Restricting contact with family or friends", "Offering a choice of meals"], [0, 1, 2],
                      "Locked doors, continuous supervision and control, and restrictions on contact can deprive a person of liberty. Offering meal choices is ordinary good care."),
                    q("What should you do if you think a resident is being deprived of their liberty?",
                      ["Follow your local policy and raise it promptly with your manager and the DoLS lead so the arrangements can be reviewed and, if needed, authorised",
                       "Ignore it because the person seems happy", "Apply LPS immediately", "Decide for yourself that it is authorised"], [0],
                      "Potential deprivation of liberty must be reviewed and, where necessary, authorised under the current law. Staff must escalate promptly."),
                ],
            },
            {
                "title": "Module 3 Best interests, restraint and everyday practice",
                "image": "/files/48.jpg",
                "lesson_title": "Making decisions and keeping restrictions lawful",
                "body": """
<h2>Best interests decisions</h2>
<p>If a person lacks capacity for a specific decision, any decision made for them must be in their best interests. The MCA requires you to consider:</p>
<ul>
<li>the person's past and present wishes and feelings;</li>
<li>the beliefs and values that would be likely to influence their decision if they had capacity;</li>
<li>other factors they would consider if able, such as their religion, culture, family and care responsibilities;</li>
<li>the views of appropriate people, such as relatives, carers, an attorney, deputy or advocate;</li>
<li>whether a less restrictive option would achieve the purpose;</li>
<li>the person's participation in the decision as far as possible.</li>
</ul>
<p>Best interests decisions should be recorded clearly, with the options considered, the reasons for the decision, who was consulted and the review date.</p>
<h2>Restraint</h2>
<p>Under the MCA, restraint includes using force or threatening to use force to make someone do something they are resisting, or restricting their freedom of movement, whether they are resisting or not. Restraint may only be used if:</p>
<ul>
<li>the person lacks capacity in relation to the matter;</li>
<li>it is reasonably believed necessary to prevent harm to the person; and</li>
<li>it is a proportionate response to the likelihood and seriousness of that harm.</li>
</ul>
<p>Restraint must be the least restrictive option, in the person's best interests and compliant with safeguarding and restraint reduction policies. Some restrictions amount to a deprivation of liberty and need authorisation. Sedation used to control behaviour, locking doors and restricting access are serious interventions that require proper legal consideration.</p>
<h2>Everyday practice</h2>
<p>Support people to make as many of their own decisions as possible. Record capacity assessments and best interests decisions. Involve independent mental capacity advocates (IMCAs) where the law requires, and relevant person's representatives for people under DoLS. Review restrictions regularly and remove them when no longer needed. Use the MCA Code of Practice and current SCIE, CQC and GOV.UK guidance.</p>
<p><strong>Scenario:</strong> A resident repeatedly tries to leave the building at night and lacks capacity to decide about safety. Staff must consider why he wants to leave, what harm might result and the least restrictive response. A locked door or constant observation may be a deprivation of liberty and must be referred for assessment and authorisation, not simply put in place by staff.</p>
<p><strong>Reflection:</strong> Find your employer's MCA and DoLS policy and the contact for your local DoLS team.</p>
""",
                "check": [
                    q("What must be considered when making a best interests decision?",
                      ["The person's wishes and feelings, beliefs and values, the views of relevant people and the least restrictive option",
                       "Only what staff think is easiest", "Only what the family wants", "The cost of care"], [0],
                      "Best interests decisions must consider the person's wishes, values, views of others and the least restrictive option, and be recorded."),
                    q("When may restraint be used under the Mental Capacity Act 2005? Select all that apply.",
                      ["The person lacks capacity in relation to the matter", "It is necessary to prevent harm to the person",
                       "It is a proportionate response to the likelihood and seriousness of harm", "Staff are short-staffed and need to hurry"], [0, 1, 2],
                      "Restraint must be for a person lacking capacity, be necessary to prevent harm to them and be proportionate. It must never be used for staff convenience."),
                    q("True or false: If staff have good intentions, a restriction on a person's freedom never needs authorisation.",
                      ["True", "False"], [1],
                      "Good intentions do not make a deprivation of liberty lawful. Restrictions and deprivations of liberty must be assessed and authorised under the current law where required."),
                ],
            },
        ],
        "final": [
            q("Which law provides the framework for decision-making for people who lack capacity in England and Wales?",
              ["The Mental Capacity Act 2005", "The Care Act 2014", "The Equality Act 2010", "The Human Rights Act 1998"], [0],
              "The Mental Capacity Act 2005 applies to people aged 16 and over in England and Wales."),
            q("What is the first principle of the Mental Capacity Act 2005?",
              ["A person must be assumed to have capacity unless it is established that they lack it", "Staff decide what is best",
               "Capacity is assessed by age", "Anyone over 65 lacks capacity"], [0],
              "The presumption of capacity is the first principle. Capacity must be assessed rather than assumed."),
            q("Which of these are part of the two-stage capacity test? Select all that apply.",
              ["Is there an impairment of or disturbance in the functioning of the mind or brain?",
               "Does the impairment mean the person cannot understand, retain, weigh or communicate the decision?",
               "Does the person make choices staff disagree with?", "Is the person over 65?"], [0, 1],
              "The two-stage test asks whether there is an impairment or disturbance and whether it prevents the person making the particular decision."),
            q("True or false: A person who makes an unwise decision is automatically treated as lacking capacity.",
              ["True", "False"], [1],
              "Making an unwise decision does not mean lacking capacity. People have the right to make their own choices."),
            q("What is the current position on LPS in England?",
              ["LPS are not in force; DoLS remains in use", "LPS have replaced DoLS", "LPS apply only to hospitals",
               "LPS started in 2024"], [0],
              "The Liberty Protection Safeguards are not in force. The DoLS system continues while implementation is delayed."),
            q("What happened in June 2026 regarding deprivation of liberty law?",
              ["The Supreme Court gave a judgment that changed the definition, and the government published guidance on 15 June 2026",
               "The Mental Capacity Act was repealed", "LPS came into force", "DoLS was abolished"], [0],
              "The Supreme Court judgment of 2 June 2026 changed the legal definition of deprivation of liberty, followed by GOV.UK guidance. Staff must refer to current guidance."),
            q("Which statement about best interests is correct?",
              ["The decision must consider the person's wishes, feelings, values and the least restrictive option", "Best interests means what the staff team prefers",
               "Best interests only applies to medical treatment", "Family wishes always override the person's past wishes"], [0],
              "Best interests is a holistic assessment that centres the person and the least restrictive option."),
            q("When may restraint be used under the MCA?",
              ["When the person lacks capacity for the matter, restraint is necessary to prevent harm to them and is proportionate",
               "When staff need to finish a task quickly", "When the person refuses to get up", "Whenever the family asks for it"], [0],
              "Restraint requires lack of capacity, necessity to prevent harm to the person and a proportionate response."),
            q("What should you do if you believe a resident may be deprived of their liberty?",
              ["Raise it promptly with your manager and the DoLS lead, consider less restrictive options and ensure assessment and authorisation under current law",
                       "Put the restriction in the care plan yourself", "Wait for the next CQC inspection", "Ignore it if the person is safe"], [0],
              "Potential deprivation of liberty must be escalated, least restrictive alternatives explored and the arrangement assessed and authorised if required."),
            q("Why must staff not rely on old training that uses the 'acid test' alone?",
              ["Because the Supreme Court judgment in June 2026 changed the definition of deprivation of liberty, so current guidance must be followed",
                       "Because DoLS was abolished", "Because only doctors can assess liberty", "Because the test only applies in Scotland"], [0],
              "The legal definition changed in 2026. Current GOV.UK, SCIE, CQC and local DoLS guidance must be followed."),
        ],
    },
    {
        "slug": "moving-handling-theory",
        "image": "/files/08.jpg",
        "title": "Safe Moving and Handling: Theory",
        "short": "Manual handling law, TILE risk assessment, safer movement principles, hoists and LOLER, and what to do after a fall. Theory only; practical training required.",
        "overview": "This course explains the law and risk assessment behind safe moving and handling in care settings. It covers the Manual Handling Operations Regulations 1992, the TILE approach, musculoskeletal health, lifting equipment, safer movement principles and responding safely to falls. It is theory only.",
        "audience": "Care assistants, support workers, nurses, activity staff and anyone who moves or supports people or objects at work.",
        "prerequisites": "None. You must complete practical moving and handling training, individual handling plan training and equipment-specific training before handling people.",
        "jurisdiction": "Great Britain (Manual Handling Operations Regulations 1992, Lifting Operations and Lifting Equipment Regulations 1998, HSE guidance)",
        "duration": 45,
        "tags": "moving and handling, manual handling, TILE, hoists, LOLER, theory only",
        "course_type": "Theory only, non-accredited; practical training and workplace competency required",
        "review_date": "18 December 2026",
        "limitations": "This course does not make you competent to move or handle people or use lifting equipment. It does not replace practical moving and handling training, individual risk assessments and handling plans, equipment training, or LOLER inspections. It does not give step-by-step instructions for hoisting or personal care techniques. Never move or handle a person in a way that conflicts with their plan or your training.",
        "objectives": [
            "Explain employer and employee duties under the Manual Handling Operations Regulations 1992 and related law.",
            "Apply the TILE approach to assess manual handling risks.",
            "Describe safer movement principles, lifting equipment checks and safe responses to falls and equipment faults.",
        ],
        "sources": ["mhor_1992", "hse_l23", "hse_moving_handling", "loler_1998", "mgmt_hsw_regs", "cqc_reg12"],
        "modules": [
            {
                "title": "Module 1 The law and risk assessment",
                "image": "/files/72.jpg",
                "lesson_title": "Avoid, assess, reduce",
                "body": """
<h2>The Manual Handling Operations Regulations 1992</h2>
<p>The Manual Handling Operations Regulations 1992 (MHOR) apply in Great Britain. They require employers to:</p>
<ol>
<li><strong>Avoid</strong> hazardous manual handling operations so far as is reasonably practicable.</li>
<li><strong>Assess</strong> any hazardous manual handling that cannot be avoided.</li>
<li><strong>Reduce</strong> the risk of injury from that handling so far as is reasonably practicable.</li>
</ol>
<p>Manual handling means transporting or supporting a load by hand or bodily force, including lifting, lowering, pushing, pulling, carrying, moving, holding or restraining. A load can be an object, an animal or a person. The regulations cover staff, and also people receiving care when they are moved by staff.</p>
<h2>The TILE approach</h2>
<p>When assessing a manual handling task, HSE guidance uses TILE:</p>
<ul>
<li><strong>Task:</strong> holding at a distance, twisting, stooping, reaching, repetitive handling, strenuous pushing or pulling, inadequate rest.</li>
<li><strong>Individual:</strong> the handler's strength, height, fitness, pregnancy, health conditions, training and experience.</li>
<li><strong>Load:</strong> weight, size, shape, grip, movement, whether it is a person who may be unable to cooperate, in pain or unpredictable.</li>
<li><strong>Environment:</strong> space, floor, lighting, temperature, stairs, noise, obstacles and the setting.</li>
</ul>
<h2>Lifting equipment and LOLER</h2>
<p>The Lifting Operations and Lifting Equipment Regulations 1998 (LOLER) require lifting equipment to be suitable, strong, stable, marked with safe working loads where appropriate, and examined by a competent person at statutory intervals. Hoists and slings are lifting equipment. They must be maintained, inspected and used by trained, competent staff. Equipment for lifting people must be thoroughly examined at least every six months, and other lifting equipment at least every twelve months, unless the risk assessment requires more frequent examination. Defects must be reported and equipment taken out of use.</p>
<p><strong>Scenario:</strong> A resident needs to be moved from bed to chair. A manual lift would be hazardous. The handling plan requires a hoist and two trained staff. The handlers check the hoist and sling before use, use the correct sling and follow the plan. If the hoist is faulty, they stop and report it.</p>
""",
                "check": [
                    q("What is the first duty under the Manual Handling Operations Regulations 1992?",
                      ["Avoid hazardous manual handling operations so far as is reasonably practicable", "Lift carefully",
                       "Train staff to lift more weight", "Provide back belts"], [0],
                      "The hierarchy is avoid, assess, reduce. Avoiding hazardous handling comes first."),
                    q("What does TILE stand for in manual handling risk assessment?",
                      ["Task, Individual, Load, Environment", "Time, Injury, Lifting, Equipment", "Training, Instruction, Load, Effort", "Task, Injury, Location, Equipment"], [0],
                      "TILE considers the Task, Individual, Load and Environment."),
                    q("True or false: If a load is light, no manual handling risk assessment is ever needed.",
                      ["True", "False"], [1],
                      "Even light loads can be hazardous depending on the task, posture, repetition or environment. Risk assessment should be proportionate to the risk."),
                ],
            },
            {
                "title": "Module 2 Safer movement, equipment and falls",
                "image": "/files/42.jpg",
                "lesson_title": "Protecting people and your back",
                "body": """
<h2>Why musculoskeletal injuries happen</h2>
<p>Back, shoulder, neck and other musculoskeletal injuries are common in care work. They are caused by repeated heavy or awkward handling, poor posture, twisting, reaching, lifting people manually, falls and slips, and rushing. Preventing injury protects staff careers and protects residents from being dropped or handled roughly.</p>
<h2>Safer movement principles</h2>
<ul>
<li>Follow the individual risk assessment and moving and handling plan for each person.</li>
<li>Use equipment such as hoists, stand aids, slide sheets and profiling beds as planned. Equipment should reduce risk, not replace training.</li>
<li>Communicate with the person, explain what will happen, check consent and support their participation where possible.</li>
<li>Protect dignity and privacy: close doors and curtains, keep the person covered and avoid unnecessary exposure.</li>
<li>Check the environment: clear space, brakes on, correct bed height, good lighting, no obstacles.</li>
<li>Avoid twisting, reaching and stooping. Keep loads close. For object handling, use a stable base and smooth movements.</li>
<li>Never lift a person manually when equipment is required. If equipment is unavailable, stop and escalate.</li>
<li>Work with colleagues when the plan requires two staff, and communicate clearly during the move.</li>
</ul>
<h2>If someone falls</h2>
<p>If you find a resident on the floor, do not lift or drag them up. Check for danger, check their response and breathing, look for injury and call for help. If they are seriously injured, unconscious or not breathing normally, call 999 or start emergency procedures. Keep them warm and comfortable, monitor them and follow your employer's post-fall procedure and assessments before moving them. Use equipment and help to move them only when it is safe and assessed.</p>
<h2>Equipment checks</h2>
<p>Before using a hoist or sling, check it is the right equipment, within its safe working load, in date for examination, free from damage, and that the sling is correct for the person and the hoist. Report and tag out any defect. Do not use damaged slings or hoists.</p>
<p><strong>Scenario:</strong> You find a resident on the bathroom floor, conscious but complaining of hip pain. You keep them still, keep them warm, call for the nurse and follow the post-fall procedure. You do not attempt to lift them yourself because that could worsen an injury.</p>
""",
                "check": [
                    q("You find a resident on the floor after a fall and they complain of hip pain. What should you do?",
                      ["Do not lift them; keep them still and warm, call for help and follow the post-fall procedure, calling 999 if needed",
                       "Help them up quickly and put them back to bed", "Lift them under the arms with a colleague", "Leave them to rest and check later"], [0],
                      "Do not manually lift a person after a fall. Check for injury, keep them comfortable and follow the post-fall policy."),
                    q("Which of these are safe moving and handling practices? Select all that apply.",
                      ["Following the person's individual handling plan", "Checking the hoist and sling before use",
                       "Explaining the move and protecting dignity", "Using a damaged sling if no other is available"], [0, 1, 2],
                      "Follow the plan, check equipment and protect dignity. Damaged equipment must never be used."),
                    q("The hoist you are about to use has a grinding noise and a frayed sling. What should you do?",
                      ["Take it out of use, label it, report the fault and use an alternative safe plan", "Use it carefully",
                       "Ask the resident to hold the sling", "Continue and mention it at the end of the week"], [0],
                      "Faulty equipment must be taken out of use and reported immediately. Do not put residents or staff at risk."),
                ],
            },
            {
                "title": "Module 3 Reporting, limits and preventing harm",
                "image": "/files/48.jpg",
                "lesson_title": "Speaking up and looking after yourself",
                "body": """
<h2>Know your limits</h2>
<p>You should not carry out a manual handling task that is unsafe or for which you have not been trained. If a resident's plan requires two staff, equipment or specific training, do not improvise. Stop, make the person comfortable and safe, and explain that you need to arrange the right support. Staff should not be disciplined for refusing an unsafe manual handling task.</p>
<h2>Reporting injuries and near misses</h2>
<p>Report back pain, strain or injury early so your manager can arrange support, risk assessment review and, where needed, occupational health. Report near misses such as a sling slipping, a hoist failing or a resident nearly falling during a transfer. Under RIDDOR, employers may need to report certain musculoskeletal injuries and other incidents; prompt internal reporting allows them to meet legal duties.</p>
<h2>Risk assessment and review</h2>
<p>Moving and handling risk assessments should be person-specific and reviewed when the person's condition, weight, mobility, cognition or environment changes, after an incident or near miss, and at planned intervals. Staff should contribute information from everyday practice. CQC Regulation 12 requires safe care and treatment.</p>
<h2>Your health</h2>
<p>Look after your own musculoskeletal health: stay active, report pain early, follow safe systems, use equipment and ask for help. Pregnant workers, disabled workers and workers with health conditions may need reasonable adjustments and a review of their risk assessments.</p>
<p><strong>Scenario:</strong> A relative asks you to lift their elderly father into bed because "it is only a short distance". You should explain that you cannot lift him manually, that equipment and a trained team are needed, and arrange the correct support according to his handling plan.</p>
<p><strong>Reflection:</strong> Where are your employer's moving and handling risk assessments and who can update them?</p>
""",
                "check": [
                    q("You are asked to lift a resident manually without equipment, but the handling plan requires a hoist. What should you do?",
                      ["Refuse politely, explain that the plan requires a hoist and arrange equipment, help or advice", "Lift them quickly to avoid a fuss",
                       "Lift them with one colleague without training", "Ask the resident's family to help lift"], [0],
                      "Follow the handling plan. Unsafe manual lifting can injure you and the resident. Stop and escalate."),
                    q("Which of these reduce the risk of manual handling injury? Select all that apply.",
                      ["Using the equipment specified in the plan", "Clear space and good lighting", "Reporting faulty hoists and slings promptly",
                       "Twisting while holding a resident at arm's length"], [0, 1, 2],
                      "Equipment, clear space, lighting and prompt reporting reduce risk. Twisting at arm's length increases it."),
                    q("True or false: Hoists only need a thorough examination when they break.",
                      ["True", "False"], [1],
                      "LOLER requires lifting equipment to be thoroughly examined by a competent person at statutory intervals, including equipment for lifting people."),
                ],
            },
        ],
        "final": [
            q("What do the Manual Handling Operations Regulations 1992 require employers to do first?",
              ["Avoid hazardous manual handling so far as is reasonably practicable", "Provide training only",
                       "Buy back belts", "Ask staff to lift less"], [0],
              "The first duty is to avoid hazardous manual handling. If it cannot be avoided, it must be assessed and the risk reduced."),
            q("Which of these are part of the TILE assessment? Select all that apply.",
              ["Task", "Individual", "Load", "Environment"], [0, 1, 2, 3],
              "TILE stands for Task, Individual, Load and Environment."),
            q("True or false: Manual handling includes supporting a person with bodily force.",
              ["True", "False"], [0],
              "A load can be an object or a person, and manual handling includes lifting, supporting, moving, pushing and pulling."),
            q("What does LOLER require for lifting equipment?",
              ["That it is suitable, maintained, thoroughly examined at statutory intervals and used by trained staff",
               "That it is inspected only after an accident", "That staff can use any equipment without training", "That only managers use hoists"], [0],
              "LOLER requires suitable equipment, examination by a competent person and safe use. Equipment for lifting people is examined at least every six months."),
            q("You find a resident on the floor. What should you do first?",
              ["Check for danger, check their response and breathing, call for help and follow the post-fall procedure",
                       "Lift them under the arms", "Leave them and finish your round", "Give them a hot drink"], [0],
              "Do not lift a fallen person manually. Assess, call for help and follow the post-fall procedure."),
            q("Which of these are safe practices when moving and handling people? Select all that apply.",
              ["Explaining the move and checking consent", "Protecting privacy and dignity", "Checking equipment and the environment first",
                       "Twisting your back to reach a sling"], [0, 1, 2],
              "Communicate, protect dignity and check equipment and space. Twisting increases the risk of injury."),
            q("What should you do if a resident's handling plan no longer seems safe?",
              ["Stop, make the person safe and report the concern so the plan can be reviewed", "Carry on because the plan is written down",
                       "Ignore it until the annual review", "Change the plan yourself without telling anyone"], [0],
              "Plans must be reviewed when circumstances change. Stop unsafe handling and escalate."),
            q("A relative pressures you to lift a resident without a hoist. What should you do?",
              ["Politely explain that safe handling requires the hoist and trained staff, and arrange the correct help", "Do it to keep them happy",
                       "Ask another untrained person to help", "Blame the resident"], [0],
              "Follow the handling plan and your training. Do not put the resident or yourself at risk by lifting unsafely."),
            q("Why should staff report back pain early?",
              ["So support, adjustments and a risk review can be put in place before it becomes a serious injury", "To get time off work",
                       "Because it is a sign of weakness", "So they can stop using hoists"], [0],
              "Early reporting allows the employer to support the worker and address the causes of injury."),
            q("What is an individual moving and handling plan?",
              ["A person-specific plan based on risk assessment that sets out how the person should be moved safely and what equipment is needed",
                       "A generic poster in the staff room", "A list of staff who can hoist", "A cleaning rota for hoists"], [0],
              "A handling plan is person-specific and is based on a risk assessment of the person's needs, equipment and environment."),
        ],
    },
    {
        "slug": "moving-handling-people-competency",
        "image": "/files/caregiver_walker.jpg",
        "title": "Moving and Handling People Competency: Theory and Workplace Assessment",
        "short": "Prepare for workplace competency assessment in people moving and handling, including an observation checklist. Online quiz alone is not enough; assessor sign-off is mandatory.",
        "overview": "This course prepares care staff and their assessors for a workplace people moving and handling competency assessment. It covers the knowledge and behaviours assessed, equipment checks, individual handling plans and the observation checklist.",
        "audience": "Care staff who move and handle people and are working towards or renewing competency, and the assessors or managers who observe them.",
        "prerequisites": "Complete practical moving and handling training, equipment training and your employer's moving and handling policy before assessment.",
        "jurisdiction": "Great Britain (Manual Handling Operations Regulations 1992, LOLER 1998, HSE guidance)",
        "duration": 60,
        "tags": "moving and handling competency, people handling, observation checklist, hoist, assessment",
        "course_type": "Theory plus workplace observation checklist; final competency sign-off by a competent assessor is mandatory",
        "review_date": "18 December 2026",
        "limitations": "This course does not make you competent in moving and handling people and cannot substitute for direct observation of your practice by a competent assessor. Passing this quiz shows knowledge only. Final sign-off must be completed by an appropriately competent assessor after practical training and workplace observation, following local policy. Competence must be reviewed after changes, incidents and at intervals set by your employer. This course does not provide step-by-step handling technique instruction.",
        "objectives": [
            "Describe the knowledge, skills and behaviours that make up competence in moving and handling people.",
            "Explain how workplace observation, equipment checks and individual handling plans are assessed.",
            "Use the observation checklist to prepare for assessment and understand what happens if gaps are found.",
        ],
        "sources": ["mhor_1992", "hse_l23", "hse_moving_handling", "loler_1998", "hse_hsg220", "cqc_reg12"],
        "modules": [
            {
                "title": "Module 1 What people handling competence means",
                "image": "/files/08.jpg",
                "lesson_title": "Knowledge, skills and behaviours",
                "body": """
<h2>Competence is practical</h2>
<p>Moving and handling people is one of the highest-risk activities in care work. Competence means having the knowledge, practical skills and behaviours to move people safely, using the right equipment and following the individual plan, while protecting dignity and rights. Reading policies or passing an online quiz cannot show that you can do this safely. Direct observation in the workplace by a competent assessor is essential.</p>
<p>Competence in people handling includes:</p>
<ul>
<li>understanding the Manual Handling Operations Regulations 1992, LOLER and local policy;</li>
<li>knowing the risks of manual handling and musculoskeletal injury;</li>
<li>understanding how to use and check the equipment your employer uses, such as hoists, slings, stand aids and slide sheets;</li>
<li>following individual risk assessments and handling plans;</li>
<li>communicating with the person, obtaining consent and protecting privacy and dignity;</li>
<li>recognising when a task needs two staff, equipment or specialist help;</li>
<li>stopping and reporting when something is unsafe;</li>
<li>reporting incidents, near misses and equipment faults.</li>
</ul>
<h2>The role of the assessor</h2>
<p>Final sign-off must be completed by an appropriately competent assessor appointed by the employer, such as a trained moving and handling assessor, registered manager or senior practitioner. The assessor must be competent in the techniques and equipment being assessed and must observe safely without taking over unless there is a risk to the person or worker.</p>
<p><strong>Scenario:</strong> A care worker has completed online moving and handling learning and watched a video of a hoist. Their manager asks them to start moving residents alone. This is unsafe. The worker needs practical training, supervised practice and observed competency assessment before working independently.</p>
""",
                "check": [
                    q("What does competence in moving and handling people include?",
                      ["Knowledge, practical skills with equipment and safe behaviours, assessed in the workplace", "Passing a quiz only",
                       "Watching a video", "Knowing how to lift with a straight back only"], [0],
                      "Competence combines knowledge, observed practical skills and safe behaviours in real or simulated practice."),
                    q("Which of these should an assessor observe? Select all that apply.",
                      ["Checking equipment before use", "Following the individual handling plan", "Communicating with the person and protecting dignity",
                       "Lifting the person manually when equipment is available"], [0, 1, 2],
                      "Observe equipment checks, following the plan and communication and dignity. Manual lifting when equipment is needed is unsafe."),
                    q("True or false: Passing this quiz is enough to be signed off as competent in moving and handling people.",
                      ["True", "False"], [1],
                      "The quiz checks knowledge only. Direct observation and sign-off by a competent assessor are mandatory."),
                ],
            },
            {
                "title": "Module 2 Individual plans, equipment and safe practice",
                "image": "/files/42.jpg",
                "lesson_title": "Assessing the person and checking equipment",
                "body": """
<h2>Individual risk assessment and handling plans</h2>
<p>Every person who needs help to move should have an individual moving and handling risk assessment and plan where required. The plan should be based on TILE (Task, Individual, Load, Environment) and consider the person's mobility, weight, ability to cooperate, pain, cognition, communication needs, medical conditions, falls risk, equipment needs and environment. It should identify the equipment, number of staff, technique and any precautions, and be reviewed when things change.</p>
<h2>Equipment competence</h2>
<p>Staff must be trained on the specific equipment they use and must follow the manufacturer's instructions and local policy. Before any move:</p>
<ul>
<li>check the equipment is the right type for the person and task;</li>
<li>check it is within its safe working load and has been thoroughly examined under LOLER;</li>
<li>check the sling is the correct size and type, undamaged and correctly attached;</li>
<li>check the environment: space, brakes, bed height, lighting and obstacles;</li>
<li>stop if anything is faulty or the plan cannot be followed safely.</li>
</ul>
<h2>Dignity, consent and communication</h2>
<p>Explain what you are going to do before you start, check the person's consent and capacity, reassure them and move at a calm pace. Close doors and curtains, keep the person covered and avoid unnecessary exposure. Work with the person's abilities; do not drag, pull or twist them. If a resident is distressed, stop when it is safe to do so and explore why.</p>
<p><strong>Scenario:</strong> Before hoisting a resident, you notice the sling label is frayed and the hoist's examination sticker is out of date. Do not use it. Take the equipment out of use, report it to the manager and arrange a safe alternative plan for the person's move.</p>
""",
                "check": [
                    q("What should you check before using a hoist and sling?",
                      ["The equipment is suitable and in date, the sling is correct and undamaged, and the plan is followed", "Only the sling colour",
                       "Only the resident's weight", "Nothing; the hoist is always ready to use"], [0],
                      "Check equipment suitability, LOLER inspection date, sling type and condition, the environment and the plan."),
                    q("Which of these are part of safe, dignified people handling? Select all that apply.",
                      ["Explaining the move and checking consent", "Closing doors and curtains and keeping the person covered",
                       "Checking the environment and equipment", "Rushing to fit in with the schedule"], [0, 1, 2],
                      "Communication, consent, privacy, equipment and environment checks are part of safe dignified handling. Rushing increases risk."),
                    q("A resident's condition changes and their existing handling plan no longer works. What should you do?",
                      ["Stop the unsafe handling, make the person comfortable and report it so the plan is reviewed", "Use the old plan anyway",
                       "Improvise a new technique yourself", "Ask the family to decide the technique"], [0],
                      "Handling plans must be current. Stop, make safe and escalate for review by the appropriate person."),
                ],
            },
            {
                "title": "Module 3 Assessment, sign-off and maintaining competence",
                "image": "/files/48.jpg",
                "lesson_title": "What the observation checks and what happens next",
                "body": """
<h2>How observation works</h2>
<p>The assessor observes real or simulated handling, checks the worker's knowledge with questions and reviews records. The worker is expected to follow the plan, check equipment, communicate with the person and colleagues, move safely and protect dignity. The assessor records evidence against each criterion in the observation checklist and gives feedback.</p>
<h2>Gaps and action plans</h2>
<p>If the worker cannot demonstrate competence in some areas, the assessor should record the gaps and agree an action plan, which may include further supervised practice, training or reading. The worker must not handle people independently in the areas not yet signed off. For serious safety concerns or unsafe practice, the assessor must intervene immediately and report the incident.</p>
<h2>Review and maintenance</h2>
<p>Competence should be reviewed at intervals set by local policy, after changes in a worker's role, health or the equipment used, after a handling incident or near miss, and when a worker returns from a long absence. Staff should update their skills as new equipment is introduced. The employer should keep training and assessment records and use incident data to improve practice.</p>
<p><strong>Scenario:</strong> During assessment, a worker communicates well and checks the sling, but forgets to apply the hoist brakes. The assessor stops the move, discusses why brakes matter and records a gap. The worker completes supervised practice and is re-assessed before sign-off.</p>
""",
                "check": [
                    q("Who can sign off people handling competency?",
                      ["An appropriately competent assessor appointed by the employer after observing practice", "The worker themselves",
                       "A colleague who has read the policy", "The resident's relative"], [0],
                      "Final sign-off must be by a competent assessor appointed under local policy, following observation."),
                    q("Which of these are assessed in a people handling observation? Select all that apply.",
                      ["Following the individual handling plan and equipment checks", "Communication, consent and dignity",
                       "Safe technique within training", "Working as fast as possible"], [0, 1, 2],
                      "Assessors look for plan adherence, equipment checks, safe technique, communication, consent and dignity, not speed."),
                    q("True or false: Once competent, a worker's moving and handling practice never needs reassessment.",
                      ["True", "False"], [1],
                      "Competence is reviewed at intervals and after changes, incidents or long absences. It must be kept up to date."),
                ],
            },
        ],
        "extra_lessons": [
            {
                "title": "Moving and handling people observation checklist (assessor sign-off required)",
                "body": """
<h2>How to use this observation checklist</h2>
<p>This checklist supports direct observation of a care worker's people moving and handling practice by a competent assessor. It does not replace practical moving and handling training, the employer's policy or the person's individual handling plan. It is not a technique manual. If the person or worker is at risk at any point, stop the observation and act.</p>
<h3>Section 1 Planning and the person</h3>
<ul>
<li>Identifies the person and checks their needs, mobility and current handling plan.</li>
<li>Confirms the equipment, number of staff and technique specified in the plan.</li>
<li>Explains what will happen, checks consent and capacity and responds to the person's wishes.</li>
<li>Protects privacy and dignity: doors and curtains closed, person covered and kept warm.</li>
<li>Checks the environment: space, lighting, floor, brakes, bed height and obstacles.</li>
<li>Communicates with the person and colleagues throughout the move.</li>
</ul>
<h3>Section 2 Equipment checks</h3>
<ul>
<li>Uses only equipment for which the worker has been trained and that is suitable for the person.</li>
<li>Checks the hoist or lifting equipment is in date for LOLER examination, undamaged and within its safe working load.</li>
<li>Checks the sling type, size, label and condition; attaches it correctly according to training and the plan.</li>
<li>Checks brakes, safety features and accessories before use.</li>
<li>Stops and reports any fault; never uses damaged or out-of-date equipment.</li>
</ul>
<h3>Section 3 During the move</h3>
<ul>
<li>Follows the plan and trained technique, with no manual lifting where equipment is required.</li>
<li>Moves smoothly and at a safe pace; avoids twisting, overreaching and uncontrolled movement.</li>
<li>Keeps the person supported, comfortable and informed; stops if the person is distressed or unsafe.</li>
<li>Works collaboratively with colleagues; gives and follows clear instructions.</li>
<li>Recognises when the task must stop and escalation or a plan review is needed.</li>
</ul>
<h3>Section 4 After the move and reporting</h3>
<ul>
<li>Settles the person safely, checks their comfort and wellbeing and meets any care needs.</li>
<li>Leaves equipment clean, charged or ready for use and reports faults.</li>
<li>Records the move as required and reports incidents or near misses promptly.</li>
<li>Can explain what to do if the plan fails, equipment is faulty or the person refuses.</li>
</ul>
<h3>Section 5 Scenario questions (assessor)</h3>
<ul>
<li>What would you do if the hoist battery is flat during a move?</li>
<li>What would you check before using a sling?</li>
<li>What would you do if a resident's condition changes and the plan no longer seems appropriate?</li>
<li>What would you do if a resident falls and is complaining of pain?</li>
</ul>
<h3>Sign-off (mandatory)</h3>
<p>I have observed the worker's practice, checked their knowledge and reviewed relevant records.</p>
<p>Worker name: ____________________ Role: ____________________ Date: ____________________</p>
<p>Outcome: Competent / Competent with action plan / Not yet competent (circle one)</p>
<p>Strengths and feedback: ____________________________________________________________</p>
<p>Gaps and action plan (including retraining and reassessment date): ____________________________</p>
<p>Assessor name and role: ____________________ Signature: ____________________ Date: ____________________</p>
<p>Worker signature: ____________________ Date: ____________________</p>
<p><strong>Important:</strong> Passing the online quiz alone is insufficient. Unsupervised moving and handling of people must not begin or continue until a competent assessor has signed off the relevant competencies and the employer has authorised practice in line with local policy.</p>
""",
            },
        ],
        "final": [
            q("What is required to be signed off as competent in moving and handling people?",
              ["Practical training plus direct observation and sign-off by a competent assessor", "Passing this online quiz",
                       "Watching a video", "Reading the policy"], [0],
              "Competence requires practical training, supervised practice and observed assessment by a competent assessor."),
            q("True or false: An online quiz alone is sufficient for moving and handling competency sign-off.",
              ["True", "False"], [1],
              "Online learning supports knowledge. Final sign-off requires observed practical competence."),
            q("Who should complete the final competency sign-off?",
              ["An appropriately competent assessor appointed by the employer", "The worker themselves",
                       "Any colleague", "A resident's family member"], [0],
              "Sign-off must be by a competent assessor after observing the worker's practice."),
            q("Which of these should be observed during a people handling assessment? Select all that apply.",
              ["Checking equipment and the environment", "Following the individual handling plan", "Communication, consent and dignity",
                       "Lifting the person manually when a hoist is available"], [0, 1, 2],
              "Assessors check equipment, plan adherence, communication, consent and dignity. Manual lifting when equipment is required is unsafe."),
            q("What should you do if the sling is frayed or the hoist examination is out of date?",
              ["Do not use the equipment; take it out of use, report it and arrange a safe alternative", "Use it carefully",
                       "Ask the resident to check it", "Use it but mention it next week"], [0],
              "Faulty or out-of-date equipment must never be used. Report it and arrange a safe alternative."),
            q("What should an assessor do if a worker forgets a safety step during observation?",
              ["Stop the move, discuss why it matters, record the gap and arrange further practice and reassessment",
                       "Ignore it to avoid embarrassment", "Sign them off anyway", "Shout at the worker in front of the resident"], [0],
              "Assessors must intervene if there is risk, give constructive feedback and ensure gaps are addressed before sign-off."),
            q("When should moving and handling competence be reviewed?",
              ["At intervals set by policy, after changes, incidents or long absences", "Only once at induction",
                       "Only when the worker asks", "Never"], [0],
              "Competence should be reviewed regularly and after changes, incidents or long absences."),
            q("Which of these are signs of safe people handling? Select all that apply.",
              ["Following the handling plan", "Protecting dignity and privacy", "Recognising when to stop and escalate",
                       "Working alone when the plan requires two staff"], [0, 1, 2],
              "Safe handling follows the plan, respects dignity and escalates when needed. Working alone when two staff are required is unsafe."),
            q("What is the first thing to do if a resident falls and complains of hip pain?",
              ["Do not lift them; keep them still and warm, call for help and follow the post-fall procedure",
                       "Lift them into bed with a colleague", "Ask them to stand up slowly", "Leave them on the floor and carry on"], [0],
              "Do not manually lift a fallen person. Keep them safe, call for help and follow the post-fall and emergency procedures."),
            q("Which of these should be part of moving and handling quality assurance? Select all that apply.",
              ["Keeping training and competency records", "Auditing handling incidents and near misses", "Reviewing individual handling plans when needs change",
                       "Using a hoist without LOLER examinations"], [0, 1, 2],
              "Records, incident review and plan reviews are quality assurance. Using equipment without statutory examinations is unsafe and unlawful."),
        ],
    },
]
