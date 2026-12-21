def q(text, opts, ans, fb):
    return {"q": text, "opts": opts, "ans": ans, "fb": fb}


COURSES = [
    {
        "slug": "nutrition-fluids-hydration",
        "image": "/files/27.jpg",
        "title": "Nutrition, Fluids and Hydration in Adult Care",
        "short": "Supporting eating, drinking and hydration safely: CQC Regulation 14, malnutrition and dehydration, texture-modified diets, assisted eating and monitoring.",
        "overview": "This course explains how to support people in adult social care to eat and drink well and stay hydrated. It covers the risks of malnutrition and dehydration, individual preferences and dietary needs, mouth care, swallowing problems, assisted eating and accurate monitoring and escalation.",
        "audience": "Care assistants, support workers, senior carers, activity staff, kitchen staff and managers in adult social care.",
        "prerequisites": "None. Staff who carry out nutrition screening (such as MUST) or prepare texture-modified food and thickened fluids must complete the specific training required by their employer and speech and language therapy.",
        "jurisdiction": "England (CQC Regulation 14; NICE CG32 and QS24)",
        "duration": 45,
        "tags": "nutrition, hydration, malnutrition, MUST, dysphagia, adult social care",
        "course_type": "Theory only, non-accredited; clinical screening and specialist dietary interventions require trained staff",
        "review_date": "18 December 2026",
        "limitations": "This course does not replace clinical nutrition assessment, MUST screening by trained staff, speech and language therapy plans for swallowing difficulties (dysphagia), dietitian advice, or your employer's policies. It does not provide individual dietary advice for conditions such as diabetes, kidney disease or food allergies. Always follow the person's care plan and advice from the appropriate healthcare professional.",
        "objectives": [
            "Explain why good nutrition and hydration matter and the risks of malnutrition and dehydration.",
            "Support people to eat and drink safely and with dignity, including texture-modified diets and thickened fluids when prescribed.",
            "Monitor food and fluid intake accurately and escalate concerns promptly.",
        ],
        "sources": ["cqc_reg14", "cqc_nutrition", "nice_qs24", "nice_cg32", "care_cert_2025", "care_act_2014"],
        "modules": [
            {
                "title": "Module 1 Why nutrition and hydration matter",
                "image": "/files/28.jpg",
                "lesson_title": "Food, drink and wellbeing",
                "body": """
<h2>The legal and regulatory duty</h2>
<p>CQC Regulation 14 requires care providers in England to make sure people have enough to eat and drink to meet their nutrition and hydration needs and receive support to eat and drink if they need it. Food and drink must be available at all times for people who need it. The Care Act 2014 places individual wellbeing at the centre of care and support.</p>
<h2>Malnutrition and dehydration</h2>
<p>Malnutrition means a lack of the right nutrients, not just not eating enough. It is common in older people and people who are unwell. Risk factors include poor appetite, difficulty chewing or swallowing, pain, low mood, dementia, medication side effects, dental problems, poverty, isolation and food that is unappealing or hard to reach. Signs can include weight loss, loose clothes or jewellery, tiredness, poor wound healing, muscle weakness and repeated infections.</p>
<p>Dehydration happens when a person does not take in enough fluid or loses too much. Signs include thirst, dry mouth, dark urine, confusion, dizziness, constipation, headache and increased falls. Older people may not feel thirsty and may need to be offered drinks regularly. Dehydration can lead to urinary tract infections, confusion and hospital admission.</p>
<h2>Food as pleasure and choice</h2>
<p>Food and drink are part of quality of life and dignity. Ask about preferences, culture, religion, routines and the dining experience. Some people prefer small portions at different times, or to eat with others. Involve the person in decisions about their food. Good nutrition is not only about calories; it is also about enjoyment and control.</p>
<p><strong>Scenario:</strong> A new resident eats very little at breakfast and says she is not hungry. Staff should record what she ate and drank, gently ask whether something is wrong (pain, constipation, low mood, dental pain, food she does not like), offer small portions and snacks, inform the nurse and monitor her. They should not force her to eat.</p>
""",
                "check": [
                    q("Which CQC regulation requires providers to meet people's nutrition and hydration needs?",
                      ["Regulation 14", "Regulation 10", "Regulation 17", "Regulation 18"], [0],
                      "CQC Regulation 14 is about meeting nutritional and hydration needs."),
                    q("Which of these are possible signs of dehydration in an older person? Select all that apply.",
                      ["Dry mouth and dark urine", "Confusion or dizziness", "Constipation", "Improved memory"], [0, 1, 2],
                      "Dry mouth, dark urine, confusion, dizziness and constipation can indicate dehydration. It can worsen confusion, not improve memory."),
                    q("A resident has a poor appetite at breakfast. What should you do?",
                      ["Record intake, gently explore possible causes, offer alternatives and inform the nurse or manager", "Insist they finish everything",
                       "Skip recording it", "Leave them until lunch without telling anyone"], [0],
                      "Record the intake, look for causes, offer choices and escalate to the nurse or manager. Never force food."),
                ],
            },
            {
                "title": "Module 2 Supporting eating, drinking and swallowing",
                "image": "/files/29.jpg",
                "lesson_title": "Safe and dignified mealtimes",
                "body": """
<h2>Texture-modified diets and thickened fluids</h2>
<p>Some people have dysphagia, meaning difficulty swallowing. They may need food and drinks in specific textures to swallow safely. In the UK, the International Dysphagia Diet Standardisation Initiative (IDDSI) framework describes texture levels for food and thickness levels for drinks. A speech and language therapist (SLT) assesses the person and advises the level they need. <strong>Only give the prescribed texture and thickness.</strong> Do not change the texture of food or drink, add thickener differently or give ordinary drinks to someone on thickened fluids unless the plan changes after specialist assessment. This can cause choking or aspiration, which can lead to pneumonia.</p>
<h2>Assisted eating</h2>
<ul>
<li>Prepare the person: sit them upright, ensure their glasses, hearing aids or dentures are in place and clean their mouth if needed.</li>
<li>Sit at eye level, introduce yourself and explain what is on the plate.</li>
<li>Ask how they would like to be supported and respect their pace and preference.</li>
<li>Offer small mouthfuls, allow time to chew and swallow, and check the mouth is empty before offering more.</li>
<li>Do not rush, feed someone lying flat or leave them with food they cannot manage alone.</li>
<li>Offer drinks regularly. Some people need thickened fluids or specific cups or straws per their plan.</li>
</ul>
<h2>Signs of swallowing difficulty</h2>
<p>Watch for coughing or choking during eating or drinking, a wet or gurgly voice, food being held in the mouth, drooling, taking a long time, or repeated chest infections. If you see these signs, stop feeding, keep the person upright and safe, and report them to the nurse or manager so the SLT can review.</p>
<h2>Mouth care and food safety</h2>
<p>Good oral hygiene makes eating more comfortable and reduces infection risk. Support the person with mouth care before and after meals where needed. Follow food safety and allergen procedures. Ensure meals are served at a safe temperature and that special diets are correct.</p>
<p><strong>Scenario:</strong> A resident on a texture-modified diet and thickened fluids asks for a glass of water. You should explain gently that the water needs to be thickened as prescribed and offer their prepared drink. If they continue to request ordinary water, tell the nurse or SLT so their needs can be reviewed. Do not give unthickened water because it is requested.</p>
""",
                "check": [
                    q("A resident is prescribed thickened fluids and a texture-modified diet. What should you do?",
                      ["Give only the prescribed texture and thickness, and ask for specialist advice if something changes", "Give ordinary water because it is healthier",
                       "Change the texture to make it easier", "Give thickened drinks only when they ask"], [0],
                      "Follow the SLT and care plan exactly. Changing texture or thickness can cause choking or aspiration."),
                    q("Which of these are good assisted eating practices? Select all that apply.",
                      ["Sitting at eye level and explaining what is on the plate", "Offering small mouthfuls and allowing time to swallow",
                       "Sitting the person upright", "Feeding quickly to finish before the food gets cold"], [0, 1, 2],
                      "Good assisted eating involves positioning, communication, small mouthfuls and time. Rushing increases choking risk."),
                    q("A resident coughs and has a wet voice while eating. What should you do?",
                      ["Stop feeding, keep them upright and safe, and report to the nurse or manager for review", "Give them more water",
                       "Carry on because it is normal", "Put them to bed flat"], [0],
                      "Coughing and a wet voice may indicate swallowing difficulty or aspiration. Stop, keep them safe and escalate."),
                ],
            },
            {
                "title": "Module 3 Monitoring, recording and escalation",
                "image": "/files/15.jpg",
                "lesson_title": "Spotting problems early",
                "body": """
<h2>Food and fluid charts</h2>
<p>Accurate food and fluid charts are essential for people at risk of malnutrition or dehydration. Record what the person actually eats and drinks as soon as possible, including the amount and type. Do not estimate generously or record what was offered instead of what was taken. Report low intake promptly. Charts should be reviewed by the nurse or manager so trends can be spotted before a crisis.</p>
<h2>Nutrition screening</h2>
<p>NICE guidance recommends screening for malnutrition, for example using the Malnutrition Universal Screening Tool (MUST), which considers body mass index, unplanned weight loss and the effect of acute illness. Screening should be carried out by staff trained to use the tool and repeated when the person's condition changes. NICE CG32 covers nutrition support for adults, including oral nutrition support, enteral tube feeding and parenteral nutrition. Dietitians and other specialist staff manage more complex needs.</p>
<h2>When to escalate</h2>
<ul>
<li>unplanned weight loss, or clothes or dentures becoming loose;</li>
<li>persistent poor appetite or missed meals over several days;</li>
<li>low fluid intake, dark urine, dry mouth or new confusion;</li>
<li>repeated coughing or choking during eating and drinking;</li>
<li>pressure ulcers, wounds that are slow to heal or repeated infections;</li>
<li>a person who needs help but is not receiving it at mealtimes.</li>
</ul>
<p>Escalate to the nurse, manager, GP, dietitian or speech and language therapist as appropriate. CQC also expects providers to monitor nutrition and hydration and respond to concerns. The Care Act wellbeing principle supports personalised care planning and review.</p>
<p><strong>Scenario:</strong> A resident has lost weight over three months and their food chart shows they often eat only a few spoonfuls. You record the concerns, tell the nurse and manager, and ask that nutrition screening and a dietitian referral be considered. The care plan is updated with preferred foods and small frequent snacks.</p>
<p><strong>Reflection:</strong> Where are the food and fluid charts kept in your workplace, and who reviews them?</p>
""",
                "check": [
                    q("Why must food and fluid charts be completed accurately?",
                      ["So poor intake, weight loss and dehydration can be spotted and acted on early", "To fill time on shift",
                       "To report residents to CQC", "Only to check the kitchen budget"], [0],
                      "Accurate charts reveal trends and allow early intervention before serious harm occurs."),
                    q("Which of these should be escalated to the nurse, manager or specialist? Select all that apply.",
                      ["Unplanned weight loss", "Persistent poor appetite or missed meals", "Coughing or choking during meals",
                       "A resident who ate a small portion once but is otherwise well"], [0, 1, 2],
                      "Weight loss, persistent poor intake and swallowing signs need escalation. A one-off small meal in a well person can be monitored."),
                    q("True or false: Any care worker can carry out a MUST nutrition screening without training.",
                      ["True", "False"], [1],
                      "Nutrition screening should be carried out by staff trained in the tool, with results interpreted and acted on appropriately."),
                ],
            },
        ],
        "final": [
            q("Which regulation requires care providers in England to meet nutritional and hydration needs?",
              ["Regulation 14", "Regulation 12", "Regulation 13", "Regulation 18"], [0],
              "CQC Regulation 14 covers meeting nutritional and hydration needs."),
            q("What is malnutrition?",
              ["A lack of the right nutrients, which can occur even if someone eats some food", "Only eating too much food",
               "Only drinking too little water", "A normal part of ageing"], [0],
              "Malnutrition is a deficiency or imbalance of nutrients. It can affect older and unwell people even when they eat."),
            q("Which of these increase the risk of poor nutrition or hydration? Select all that apply.",
              ["Dental pain or dentures that do not fit", "Low mood or dementia", "Difficulty swallowing", "Good appetite and easy access to drinks"], [0, 1, 2],
              "Dental problems, mood and cognition and swallowing difficulties increase risk. Good appetite and access to drinks protect against it."),
            q("A resident is on thickened fluids. What should you do if they ask for ordinary water?",
              ["Explain that their plan requires thickened fluids and offer their prepared drink; report repeated requests to the nurse or SLT for review",
                       "Give ordinary water because they asked", "Give a small amount of ordinary water without telling anyone",
                       "Add no thickener but use a straw"], [0],
              "Follow the SLT plan. Unthickened fluids can cause aspiration. Report requests so the plan can be reviewed."),
            q("What is the safest way to support a resident who needs help to eat?",
              ["Sit upright at eye level, offer small mouthfuls and allow time to chew and swallow", "Feed quickly to finish the meal",
                       "Feed them lying down so they are comfortable", "Leave them alone with a plate if they are tired"], [0],
              "Positioning, pacing and supervision are essential to prevent choking and promote dignity."),
            q("Which are signs of swallowing difficulty? Select all that apply.",
              ["Coughing during eating or drinking", "A wet or gurgly voice", "Food pocketed in the mouth", "Eating independently and comfortably"], [0, 1, 2],
              "Coughing, wet voice, pocketing and repeated chest infections suggest dysphagia. Comfortable independent eating is not a warning sign."),
            q("What should you do if a resident refuses to eat?",
              ["Respect the refusal, record it, explore possible causes and escalate if it continues", "Force feed them",
                       "Hide food in their drink", "Ignore it and record that they ate"], [0],
              "Never force feed or falsify records. Explore why, offer alternatives and escalate promptly."),
            q("Why is mouth care important for nutrition?",
              ["It keeps the mouth comfortable and reduces infection risk, making eating easier", "It replaces the need for fluids",
                       "It means dentures never need checking", "It is only for appearance"], [0],
              "Good oral care improves comfort, reduces infection and supports appetite and dignity."),
            q("What does NICE recommend for identifying malnutrition risk?",
              ["Screening by trained staff, for example with MUST, and referral for further assessment when needed",
                       "Weighing residents once a year only", "Asking residents to estimate their own weight", "Ignoring weight changes in older people"], [0],
              "NICE recommends screening and appropriate action such as a care plan and dietitian referral."),
            q("A resident on thickened fluids is found with an ordinary drink from a visitor. What should you do?",
              ["Gently stop them drinking it, check they are safe, explain the plan to them and the visitor, and report it",
                       "Let them finish it", "Shout at the visitor", "Change the care plan yourself"], [0],
              "Prevent unsafe drinking, check the person is well, explain the risk to the visitor and report so the care team can address it."),
        ],
    },
    {
        "slug": "person-centred-care",
        "image": "/files/04.jpg",
        "title": "Person-Centred Care in Adult Social Care",
        "short": "Putting the person at the centre: values, choice, care planning, positive risk-taking and reviewing care with the person.",
        "overview": "This course explains what person-centred care means in everyday practice. It covers the values behind it, CQC Regulation 9 and the Care Act wellbeing principle, care planning with the person, supporting choice and positive risk-taking, and reviewing care as needs change.",
        "audience": "All health and social care staff, including care assistants, support workers, senior carers and managers.",
        "prerequisites": "None.",
        "jurisdiction": "England (CQC Regulation 9; Care Act 2014; Mental Capacity Act 2005)",
        "duration": 45,
        "tags": "person-centred care, values, care planning, choice, wellbeing, non-accredited",
        "course_type": "Theory only, non-accredited; local care planning training and supervision apply",
        "review_date": "18 December 2026",
        "limitations": "This course supports person-centred practice but does not replace your employer's assessment and care planning training, local policies, safeguarding and mental capacity procedures, or supervision. Person-centred care also depends on organisational culture, staffing and leadership; this course cannot guarantee compliance with CQC Regulation 9 or the Care Act 2014.",
        "objectives": [
            "Explain the values and principles of person-centred care and the legal duties behind them.",
            "Contribute to care planning that reflects the person's goals, preferences, strengths and rights.",
            "Support choice and positive risk-taking, and review care with the person.",
        ],
        "sources": ["cqc_reg9", "cqc_reg10", "care_act_2014", "care_act_guidance", "mca_2005", "care_cert_2025"],
        "modules": [
            {
                "title": "Module 1 What person-centred care means",
                "image": "/files/53.jpg",
                "lesson_title": "Seeing the person, not the task",
                "body": """
<h2>The core idea</h2>
<p>Person-centred care means treating each person as an individual and basing their care on their own values, preferences, needs, goals and rights. It means working with the person and the people important to them, rather than deciding what is best for them without asking. It is not a single task; it is a way of working that runs through every interaction.</p>
<h2>Legal and regulatory foundations</h2>
<ul>
<li><strong>CQC Regulation 9 (Person-centred care):</strong> providers in England must ensure care and treatment is appropriate, meets the person's needs and reflects their preferences, and that people are supported to understand and make decisions about their care.</li>
<li><strong>Care Act 2014:</strong> the wellbeing principle puts the individual's wellbeing at the centre of care and support, including dignity, control, participation and quality of life.</li>
<li><strong>Mental Capacity Act 2005:</strong> adults have the right to make their own decisions where they have capacity, with support.</li>
<li><strong>Equality Act 2010 and Human Rights Act 1998:</strong> respect for identity, difference and rights.</li>
</ul>
<h2>Values in practice</h2>
<p>Person-centred values include individuality, independence, privacy, partnership, choice, dignity, respect and rights. In practice they mean finding out what matters to the person: their name and how they want to be addressed, their routines, culture and faith, relationships, sexuality, work and interests, what makes them laugh and what frightens them.</p>
<p><strong>Scenario:</strong> Mrs Jones has always had breakfast at 10am with the radio on. The home serves breakfast at 8am. Staff discuss this with her and adjust her routine so she can have a later breakfast with her radio if the kitchen and medication schedule allow. Care is shaped around her, not only around the rota.</p>
""",
                "check": [
                    q("What is the core of person-centred care?",
                      ["Basing care on the person's individual values, preferences, needs, goals and rights", "Doing tasks as quickly as possible",
                       "Making all decisions for the person to keep them safe", "Giving everyone the same routine"], [0],
                      "Person-centred care is guided by the individual and their wishes, not by staff routines or blanket rules."),
                    q("Which of these are person-centred practices? Select all that apply.",
                      ["Involving the person in decisions about their care", "Asking about their preferences and routines",
                       "Offering real choices", "Deciding what is best without asking the person"], [0, 1, 2],
                      "Involvement, asking about preferences and offering choices are person-centred. Deciding without asking is not."),
                    q("A resident wants breakfast later than the usual time. What should staff do?",
                      ["Discuss it with the resident and see how her routine can be supported safely", "Refuse because the routine is fixed",
                       "Give her breakfast at 8am and ignore her wishes", "Tell her family to decide"], [0],
                      "Care should be shaped around the person where possible, with practical adjustments and safe planning."),
                ],
            },
            {
                "title": "Module 2 Assessment, care planning and choice",
                "image": "/files/41.jpg",
                "lesson_title": "Working with the person to plan care",
                "body": """
<h2>Assessment and care plans</h2>
<p>Good assessment gathers information about the person's needs, strengths, preferences, goals, health conditions, communication needs, culture, relationships and risks. The person should be involved as fully as possible, with advocacy and communication support where needed. Where someone lacks capacity for a particular decision, best interests decisions under the Mental Capacity Act 2005 should involve them and relevant people.</p>
<p>A care plan should be a living document that tells staff what matters to the person and how to provide care consistently. It should include the person's own words where possible and be reviewed regularly with them.</p>
<h2>Choice within safety</h2>
<p>Person-centred care means offering real choices, not only choices between options staff prefer. It also involves balancing rights and safety, sometimes called positive risk-taking. Positive risk-taking means supporting a person to take reasonable risks that are important to their quality of life, after weighing the risks and benefits with them, agreeing a plan and reviewing it. It is not reckless permission; it is a shared, recorded decision that respects autonomy.</p>
<p><strong>Scenario:</strong> A resident with capacity wants to go to the local shop alone. Staff assess the route, her mobility, memory and road safety with her. They agree a plan: she goes at a quiet time, carries a phone or alarm, checks in on return, and the plan is reviewed. Refusing outright would be over-protective and restrict her rights.</p>
<h2>Families and carers</h2>
<p>Families are important, but an adult with capacity makes their own decisions. Involve relatives and friends as the person wishes, and consider their views when a person lacks capacity. Where conflict arises, support the person's wishes, offer advocacy and seek advice.</p>
""",
                "check": [
                    q("What should be central to a care plan?",
                      ["The person's assessed needs, goals, preferences and strengths", "The staff rota",
                       "What the manager prefers", "Only the medical diagnosis"], [0],
                      "Care plans should be person-centred and reflect the person's needs, goals and preferences."),
                    q("What is positive risk-taking?",
                      ["Supporting a person to take a reasonable risk after weighing risks and benefits with them and agreeing and reviewing a plan",
                       "Ignoring all risks", "Refusing every activity that might cause harm", "Making decisions without telling the person"], [0],
                      "Positive risk-taking balances autonomy and safety through shared decision-making and review."),
                    q("A resident with capacity wants to go out alone. What should staff do?",
                      ["Assess the risks with the resident, agree a safe plan and review it", "Lock the door to stop them leaving",
                       "Ask their son to decide for them", "Tell them they are not allowed"], [0],
                      "Respect the person's rights, assess and plan together, and support their choices. Over-protection can be restrictive."),
                ],
            },
            {
                "title": "Module 3 Delivering and reviewing person-centred care",
                "image": "/files/48.jpg",
                "lesson_title": "Keeping the person at the centre every day",
                "body": """
<h2>Consistency and continuity</h2>
<p>Person-centred care depends on good communication and handovers. Staff should know the person's preferences and plan, but also check with the person each day, because preferences and needs change. Continuity of carers, key workers and consistent routines help build trust.</p>
<h2>Everyday practice</h2>
<ul>
<li>Knock, introduce yourself and explain what you are doing.</li>
<li>Offer choices in personal care, food, clothing, activities and how time is spent.</li>
<li>Support the person to do things for themselves where possible.</li>
<li>Ask about pain, comfort and mood as well as physical needs.</li>
<li>Respond to behaviour as communication and look for unmet needs.</li>
<li>Support meaningful activities, relationships and contact with the community.</li>
<li>Listen to feedback and complaints and use them to improve care.</li>
</ul>
<h2>Review and change</h2>
<p>Care plans should be reviewed when the person's needs change, after an incident or hospital stay, and at agreed intervals. Reviews should involve the person and the people important to them. CQC and the Care Act expect care and support to be personalised, coordinated and reviewed. If you notice that the care plan no longer matches the person's needs or wishes, report it so the plan can be updated.</p>
<p><strong>Scenario:</strong> A new care plan for a man with dementia was written by staff without asking him or his daughter. The plan says he dislikes music, but his daughter says music has always been central to his life. Staff should update the plan to reflect his interests and history and involve him in choosing activities.</p>
<p><strong>Reflection:</strong> Think of a person you support. What is one thing they would change about their care if asked?</p>
""",
                "check": [
                    q("How can you help ensure care stays person-centred over time?",
                      ["Review the care plan with the person regularly and update it when needs or wishes change", "Write the plan once and never change it",
                       "Only review it when CQC visits", "Let staff decide all changes"], [0],
                      "Regular review with the person keeps care responsive and personal. Plans should be living documents."),
                    q("Which of these are signs of person-centred care? Select all that apply.",
                      ["The person is involved in decisions and knows their care plan", "Staff know and respect the person's preferences",
                       "Feedback and complaints are listened to", "Every resident follows the same activity timetable"], [0, 1, 2],
                      "Involvement, knowledge of preferences and responsive feedback are signs of person-centred care. A rigid timetable for everyone is not."),
                    q("True or false: Person-centred care means always giving the person whatever they ask for, regardless of risk or capacity.",
                      ["True", "False"], [1],
                      "Person-centred care balances rights, choice, capacity and safety. It involves supported decision-making and positive risk-taking, not reckless compliance."),
                ],
            },
        ],
        "final": [
            q("What does person-centred care mean?",
              ["Care based on the person's individual values, preferences, needs, goals and rights", "Care based only on the staff rota",
                       "Care decided by the manager for everyone", "Care that focuses only on physical tasks"], [0],
              "Person-centred care puts the individual's wishes, needs, goals and rights at the centre of all decisions and interactions."),
            q("Which CQC regulation requires person-centred care?",
              ["Regulation 9", "Regulation 14", "Regulation 17", "Regulation 18"], [0],
              "CQC Regulation 9 requires care and treatment to be appropriate, person-centred and meet people's needs and preferences."),
            q("Which of these are person-centred values? Select all that apply.",
              ["Individuality", "Dignity and respect", "Choice and independence", "Treating everyone identically"], [0, 1, 2],
              "Individuality, dignity, respect, choice and independence are person-centred values. Treating everyone identically ignores individual needs."),
            q("What should a person-centred care plan include?",
              ["The person's needs, goals, preferences, strengths and how they want to be supported", "Only the medical diagnosis",
                       "The staff's preferences", "The previous resident's plan copied over"], [0],
              "Care plans should be personal, co-produced and strengths-based, telling staff what matters to the person."),
            q("What is positive risk-taking?",
              ["Supporting a person to take a reasonable risk after weighing it with them and agreeing a plan", "Ignoring all risk",
                       "Refusing any activity with risk", "Letting the family decide everything"], [0],
              "Positive risk-taking is shared decision-making that supports quality of life and autonomy with a plan and review."),
            q("A resident with capacity makes a decision staff think is unwise. What should they do?",
              ["Respect the person's right to decide, offer information and support, and record their choice", "Override the choice for their safety",
                       "Ask the family to decide", "Lock them in their room"], [0],
              "Adults with capacity can make their own decisions, including unwise ones. Support them and record their wishes."),
            q("True or false: Family members can make decisions for an adult who has capacity.",
              ["True", "False"], [1],
              "An adult with capacity makes their own decisions. Family views can be considered, but they cannot override the person's wishes."),
            q("How can staff support a person to do things for themselves?",
              ["Encourage and support them to do what they can, providing help only where needed", "Do everything for them to save time",
                       "Ignore their abilities", "Make all choices for them"], [0],
              "Supporting independence and choice builds confidence, dignity and quality of life."),
            q("When should a care plan be reviewed?",
              ["When needs or wishes change, after incidents or hospital stays and at agreed intervals", "Only at the start of care",
                       "Only when CQC asks", "Never"], [0],
              "Reviews should be regular and triggered by change. They should involve the person."),
            q("A resident's care plan says they dislike music, but their daughter says music has always been important to them. What should staff do?",
              ["Update the assessment and plan with the person and involve them in activities they enjoy", "Ignore the daughter",
                       "Keep the plan because it was written by staff", "Stop all music"], [0],
              "Plans must reflect accurate personal history and preferences. Review with the person and those who know them well."),
        ],
    },
    {
        "slug": "pandemic-preparedness",
        "image": "/files/58.jpg",
        "title": "Pandemic and Outbreak Preparedness in Adult Social Care (including COVID-19)",
        "short": "Planning for pandemics and outbreaks in adult social care: risk assessment, outbreak plans, PPE, staffing, communication and response.",
        "overview": "This course helps adult social care staff and managers prepare for and respond to pandemics and outbreaks, including COVID-19 and other respiratory and gastrointestinal infections. It covers lessons from recent pandemics, outbreak plans, infection prevention, staffing and communication.",
        "audience": "Managers, senior carers, infection prevention leads and all adult social care staff in care homes, home care, supported living and day services.",
        "prerequisites": "Complete infection prevention and control training, PPE training and your employer's emergency and business continuity plans.",
        "jurisdiction": "England (UKHSA and DHSC adult social care guidance). Public health guidance differs in Wales, Scotland and Northern Ireland.",
        "duration": 45,
        "tags": "pandemic preparedness, outbreak, COVID-19, adult social care, UKHSA, business continuity",
        "course_type": "Theory only, non-accredited; local outbreak plan, drills and current UKHSA guidance required",
        "review_date": "18 December 2026",
        "limitations": "This course is general preparedness training, not clinical or public health advice. Guidance about COVID-19 and other infections changes as evidence develops. Always check the latest UKHSA and GOV.UK adult social care guidance, and follow advice from your local health protection team and commissioner. This course does not replace practical IPC and PPE training, emergency planning or business continuity arrangements.",
        "objectives": [
            "Explain why adult social care settings are vulnerable to pandemics and what lessons have been learned.",
            "Describe the key elements of an outbreak plan and how to prepare staff, supplies and communication.",
            "Recognise a suspected outbreak, report it promptly and support outbreak control, including COVID-19 and other respiratory infections.",
        ],
        "sources": ["ukhsa_ipc_asc", "ukhsa_outbreaks_asc", "ukhsa_report_ari", "ukhsa_outbreak_toolkit", "asc_guidance_collection", "ipc_code", "ukhsa_standard_precautions"],
        "modules": [
            {
                "title": "Module 1 Why pandemic preparedness matters",
                "image": "/files/21.jpg",
                "lesson_title": "Lessons from COVID-19 and other outbreaks",
                "body": """
<h2>Vulnerability of adult social care</h2>
<p>Adult social care settings bring together people who are often older, frail, living with long-term conditions or immunosuppressed. Residents share living spaces, receive close personal care and may be visited by many staff and family members. This makes it easy for respiratory and gastrointestinal infections, including COVID-19, influenza, respiratory syncytial virus (RSV) and norovirus, to spread.</p>
<p>A pandemic or widespread outbreak can cause staff shortages, supply shortages, pressure on hospitals, restrictions on visits and significant distress for residents and families. Good planning reduces harm and helps services continue to provide safe care.</p>
<h2>What COVID-19 taught us</h2>
<ul>
<li>Infection prevention and control, including hand hygiene, PPE and ventilation, is central to protecting people.</li>
<li>Outbreaks can escalate quickly and need early recognition and reporting.</li>
<li>Staff shortages need contingency planning, redeployment and support.</li>
<li>Communication with residents, families, staff and commissioners must be clear and regular.</li>
<li>Isolation and visiting restrictions have serious effects on wellbeing and mental health, and must be balanced with rights and current guidance.</li>
<li>Staff need training, supervision, wellbeing support and clear policies.</li>
<li>Vaccination and public health advice play an important role.</li>
</ul>
<h2>The current context</h2>
<p>COVID-19 is still one of the respiratory infections that can cause outbreaks in care settings, alongside influenza and other viruses. Current arrangements for infection prevention, testing, vaccination and visiting are set out in GOV.UK adult social care guidance and UKHSA resources, and are updated as the evidence changes. Providers should not rely on old pandemic rules; they should check current guidance and ensure their outbreak plan is up to date.</p>
<p><strong>Scenario:</strong> A manager hears on the news about a new respiratory virus spreading. Instead of waiting, they review the outbreak plan, check current UKHSA guidance for adult social care, check PPE stock and staff training, and brief the team at the next handover.</p>
""",
                "check": [
                    q("Why are adult social care settings particularly vulnerable to pandemics and outbreaks?",
                      ["Residents are often vulnerable, live communally and receive close personal care from many people", "They have no infection control policies",
                       "Staff never get ill", "Residents never leave their rooms"], [0],
                      "Close contact, vulnerable residents and shared living increase the risk of rapid spread."),
                    q("Which lessons from COVID-19 are important for future preparedness? Select all that apply.",
                      ["Infection prevention and control and PPE are central", "Staffing contingency and wellbeing support are needed",
                       "Clear communication with residents and families is essential", "Outbreaks only affect hospitals"], [0, 1, 2],
                      "IPC, staffing contingency, communication and wellbeing are key lessons. Adult social care was heavily affected by COVID-19."),
                    q("True or false: Outbreak plans are only needed in hospitals.",
                      ["True", "False"], [1],
                      "Adult social care providers also need outbreak plans and must be able to respond to outbreaks of respiratory and gastrointestinal infections."),
                ],
            },
            {
                "title": "Module 2 Preparing: plans, supplies and people",
                "image": "/files/25.jpg",
                "lesson_title": "Being ready before an outbreak",
                "body": """
<h2>The outbreak plan</h2>
<p>Every care provider should have an outbreak management plan that sets out:</p>
<ul>
<li>who is responsible for recognising, reporting and managing outbreaks, including an infection prevention lead and cover arrangements;</li>
<li>how to report suspected outbreaks to UKHSA, the local health protection team, commissioners and others;</li>
<li>how to isolate or cohort affected residents and separate staff and equipment;</li>
<li>PPE requirements and stock levels, including fit testing where required;</li>
<li>cleaning and disinfection arrangements;</li>
<li>staff exclusion, return-to-work and contingency staffing plans;</li>
<li>testing arrangements as advised by current guidance;</li>
<li>visiting arrangements and how to support communication with families;</li>
<li>communication with residents, staff, families, GPs and commissioners;</li>
<li>support for residents' mental health and wellbeing, and staff wellbeing;</li>
<li>business continuity, records and post-outbreak review.</li>
</ul>
<h2>Preparedness actions</h2>
<ul>
<li>Keep the plan up to date and test it through drills or tabletop exercises.</li>
<li>Train staff in IPC, PPE and outbreak roles. Keep training records.</li>
<li>Maintain adequate supplies of PPE, soap, hand rub, cleaning products, waste bags and linen bags, and have a plan for rapid restocking.</li>
<li>Know how to contact UKHSA and your local health protection team.</li>
<li>Identify spaces that can be used for isolation or cohorting.</li>
<li>Have up-to-date resident care plans and emergency contact details.</li>
<li>Support staff vaccination in line with current public health advice.</li>
<li>Plan for staff shortages and redeployment, and consider mutual aid with other providers.</li>
<li>Communicate with families about what will happen during an outbreak.</li>
</ul>
<p><strong>Scenario:</strong> A care home's outbreak plan has not been reviewed for two years and names a manager who has left. The current manager updates the plan, checks roles and contact numbers, runs a tabletop exercise and checks PPE stock levels.</p>
""",
                "check": [
                    q("What should an outbreak management plan include?",
                      ["Roles, reporting routes, isolation or cohorting, PPE, staffing contingency, communication and review", "Only a list of staff phone numbers",
                       "Only the fire evacuation plan", "The menu for the month"], [0],
                      "An outbreak plan covers roles, reporting, isolation, PPE, staffing, communication, wellbeing and review."),
                    q("Which actions help prepare an adult social care service for a pandemic or outbreak? Select all that apply.",
                      ["Keeping up-to-date PPE stocks", "Training staff in IPC and PPE", "Testing the outbreak plan with a drill or exercise",
                       "Waiting until an outbreak starts to write a plan"], [0, 1, 2],
                      "Stock, training and exercises build readiness. Writing a plan only during an outbreak is too late."),
                    q("New information appears in the news about a respiratory virus. What should the manager do?",
                      ["Review the outbreak plan and check current UKHSA and GOV.UK guidance for adult social care", "Rely on rules from the last pandemic",
                       "Ignore it until the CQC contacts them", "Close the service immediately"], [0],
                      "Managers should review plans, check current guidance, check supplies and brief staff promptly."),
                ],
            },
            {
                "title": "Module 3 Responding to an outbreak",
                "image": "/files/64.jpg",
                "lesson_title": "Recognise, report, control and learn",
                "body": """
<h2>Recognise and report early</h2>
<p>An outbreak is usually more cases of an infection than expected in a setting and time. Common outbreak infections in adult social care include COVID-19, influenza, RSV and other respiratory viruses, norovirus and other causes of diarrhoea and vomiting, and skin infections such as scabies. Report suspected outbreaks immediately to your manager and follow UKHSA guidance. For respiratory infections, UKHSA publishes routes for reporting outbreaks of acute respiratory infection in adult social care settings. Early reporting helps the health protection team give advice and prevents spread.</p>
<h2>Outbreak control measures</h2>
<ul>
<li><strong>Hand hygiene:</strong> follow standard precautions; use soap and water for diarrhoea and vomiting and norovirus.</li>
<li><strong>PPE:</strong> use the PPE required for the infection and task, and follow current UKHSA guidance.</li>
<li><strong>Isolation or cohorting:</strong> keep affected residents separate where possible, or group them together with dedicated staff and equipment.</li>
<li><strong>Cleaning:</strong> increase cleaning and disinfection of shared surfaces, bathrooms, equipment and frequently touched areas.</li>
<li><strong>Ventilation:</strong> keep rooms well ventilated in line with guidance.</li>
<li><strong>Visiting:</strong> follow current visiting guidance and balance the person's rights and wellbeing, especially at end of life. Support phone and video contact when visits are restricted.</li>
<li><strong>Staff:</strong> exclude unwell staff according to policy, monitor staff for symptoms, and follow current return-to-work guidance.</li>
<li><strong>Communication:</strong> keep residents, families, staff and commissioners informed; explain why measures are in place.</li>
<li><strong>Care:</strong> monitor residents, seek GP advice, ensure fluids and nutrition, and support emotional wellbeing.</li>
<li><strong>Records:</strong> keep a log of cases, actions and communications.</li>
</ul>
<h2>After the outbreak</h2>
<p>Review what happened, what worked, what did not and what needs to change. Update the outbreak plan, risk assessments and training. Support staff and residents who were affected. Share lessons with the team and commissioners. CQC and UKHSA guidance expect providers to learn from incidents and outbreaks.</p>
<p><strong>Scenario:</strong> Three residents in a care home develop a cough, fever and breathlessness over 24 hours. Staff report this immediately to the manager as a suspected respiratory outbreak. The manager contacts UKHSA and the local health protection team, starts isolation and cohorting precautions, staff wear appropriate PPE, cleaning is increased, visits are reviewed under current guidance and families are contacted.</p>
""",
                "check": [
                    q("Several residents develop a new cough and fever over 24 hours. What should you do?",
                      ["Report it immediately to your manager as a suspected outbreak and follow UKHSA and local health protection guidance",
                       "Wait a week to see if it spreads", "Assume it is a cold and change nothing",
                       "Ask families to visit more often"], [0],
                      "Early recognition and reporting are vital. Follow the outbreak plan and current UKHSA guidance."),
                    q("Which measures help control a respiratory outbreak in a care home? Select all that apply.",
                      ["Isolating or cohorting affected residents where possible", "Using appropriate PPE and hand hygiene", "Increasing cleaning and ventilation",
                       "Holding a communal singing session for residents and visitors"], [0, 1, 2],
                      "IPC measures, isolation or cohorting, PPE, cleaning and ventilation are core controls. Communal gatherings spread infection."),
                    q("A family asks to visit during an outbreak. What is the best response?",
                      ["Follow current visiting guidance and local policy, explain the reasons, support alternative contact and consider exceptional circumstances such as end of life",
                       "Refuse all visits without explanation", "Allow all visits regardless of guidance", "Tell the family to ask CQC"], [0],
                      "Visiting decisions must follow current guidance and balance safety with wellbeing, rights and exceptional circumstances."),
                ],
            },
        ],
        "final": [
            q("Why is pandemic preparedness important in adult social care?",
              ["Residents are vulnerable, live communally and receive close care, so infections can spread rapidly and disrupt services", "Because CQC requires a poster",
                       "Because staff never take sick leave", "Because pandemics only affect young people"], [0],
              "Vulnerable residents, close contact and communal living make planning essential to protect people and maintain services."),
            q("True or false: COVID-19 is no longer relevant to outbreak planning in care settings.",
              ["True", "False"], [1],
              "COVID-19 remains one of the respiratory infections that can cause outbreaks in care settings. Planning should cover COVID-19 alongside other infections."),
            q("Which of these were key lessons from the COVID-19 pandemic for adult social care? Select all that apply.",
              ["IPC and PPE are central", "Staff shortages and wellbeing must be planned for", "Clear communication with families is important",
                       "Visiting restrictions never affect wellbeing"], [0, 1, 2],
              "IPC, staffing, wellbeing and communication were key lessons. Visiting restrictions can harm wellbeing and must be balanced with rights and guidance."),
            q("What should an outbreak management plan include? Select all that apply.",
              ["Named roles and reporting routes", "Isolation or cohorting arrangements", "PPE, cleaning and staffing contingency plans",
                       "Only the fire evacuation procedure"], [0, 1, 2],
              "A plan covers roles, reporting, isolation or cohorting, PPE, cleaning, staffing, communication and review."),
            q("Who should a care home contact about a suspected outbreak of respiratory infection?",
              ["UK Health Security Agency and the local health protection team, following current guidance", "Only the residents' families",
                       "Only the local newspaper", "Nobody until the outbreak is over"], [0],
              "UKHSA and the local health protection team provide guidance and support for outbreaks. The provider should report promptly."),
            q("Which infection prevention measures are important during a COVID-19 or respiratory outbreak?",
              ["Hand hygiene, appropriate PPE, ventilation and cleaning", "Sharing equipment between affected and unaffected residents",
                       "Stop cleaning to save staff time", "Ignoring symptoms in staff"], [0],
              "Hand hygiene, PPE, ventilation and enhanced cleaning reduce transmission of respiratory infections."),
            q("What should you do if you think you have symptoms of a respiratory infection and are due to work?",
              ["Stay at home, tell your manager and follow current exclusion and return-to-work guidance", "Go to work and wear gloves",
                       "Work only with well residents", "Ignore symptoms unless someone complains"], [0],
              "Report symptoms, stay away from work and follow current guidance and local policy to protect residents and colleagues."),
            q("Why should visiting restrictions be handled carefully?",
              ["They can harm residents' and families' wellbeing and rights, so current guidance and exceptional circumstances must be considered",
                       "Because visitors are always infectious", "Because residents do not want visitors", "Because CQC bans all visits in outbreaks"], [0],
              "Restrictions must follow guidance and be proportionate, with support for alternative contact and consideration of end-of-life and exceptional visits."),
            q("What should happen after an outbreak ends?",
              ["Review what happened, update the outbreak plan and training, and support those affected", "Forget it and move on",
                       "Delete all records", "Blame individual staff members"], [0],
              "Post-outbreak review identifies lessons, improves plans and training and supports recovery."),
            q("Where can staff find current guidance on COVID-19 and other infections in adult social care?",
              ["GOV.UK adult social care guidance and UKHSA resources", "Old training slides from previous years",
                       "Social media rumours", "A single poster in the staff room"], [0],
              "UKHSA resources and the GOV.UK adult social care guidance collection are updated as guidance changes."),
        ],
    },
]
