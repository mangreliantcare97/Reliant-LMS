def q(text, opts, ans, fb):
    return {"q": text, "opts": opts, "ans": ans, "fb": fb}


COURSES = [
    {
        "slug": "food-hygiene-safety",
        "image": "/files/29.jpg",
        "title": "Food Hygiene and Allergen Safety in Care Settings",
        "short": "The 4Cs, safe temperatures, HACCP, cross-contamination and the 14 allergens for staff who prepare or serve food in care.",
        "overview": "This course explains the food safety essentials for care settings, where people are often more vulnerable to food poisoning. It covers personal hygiene, cleaning, cooking, chilling, cross-contamination, HACCP, safe storage and the 14 allergens, including labelling rules that apply to care homes.",
        "audience": "Care staff, kitchen assistants, cooks, activity staff and anyone who prepares, handles or serves food to residents or service users.",
        "prerequisites": "None. Staff with lead responsibility for food safety should also complete an accredited food hygiene course and your employer's food safety management training.",
        "jurisdiction": "England (Food Standards Agency guidance). Scotland is served by Food Standards Scotland; local arrangements apply across the UK.",
        "duration": 45,
        "tags": "food hygiene, allergens, HACCP, 4Cs, Natasha's Law, non-accredited",
        "course_type": "Theory only, non-accredited; does not replace an accredited food hygiene qualification",
        "review_date": "18 December 2026",
        "limitations": "This course does not award a food hygiene certificate and is not a Level 2 food hygiene qualification. The Food Standards Agency does not issue certificates for food hygiene. It does not replace your employer's food safety management system based on HACCP, local allergen procedures, practical kitchen supervision or an accredited food hygiene course where your role requires one. It is not medical advice. Always follow local policy, care plans and current FSA guidance.",
        "objectives": [
            "Explain why food poisoning is a serious risk in care settings and apply the 4Cs and good personal hygiene.",
            "Describe safe receiving, storage, temperature control and HACCP records.",
            "Identify the 14 allergens and apply safe practice and accurate allergen information, including PPDS labelling rules for care settings.",
        ],
        "sources": ["food_hygiene_fsa", "fsa_allergens", "fsa_institutional", "ppds_labelling", "fsa_haccp"],
        "modules": [
            {
                "title": "Module 1 Food safety and the 4Cs",
                "image": "/files/28.jpg",
                "lesson_title": "Why care settings need high standards",
                "body": """
<h2>Vulnerable people and food poisoning</h2>
<p>Food poisoning is caused by eating food contaminated by bacteria, viruses or toxins, or by chemicals or allergens. Older people, people who are unwell, pregnant people and people with weakened immune systems are more likely to become seriously ill. In care settings, one mistake can affect many people.</p>
<h2>The 4Cs</h2>
<p>Food hygiene in practice is built around four areas:</p>
<ul>
<li><strong>Cleaning:</strong> clean work surfaces, equipment, chopping boards, cloths and hands before and after handling food. Clean as you go.</li>
<li><strong>Cooking:</strong> cook high-risk foods thoroughly; harmful bacteria are killed by sufficient heat.</li>
<li><strong>Chilling:</strong> keep high-risk foods cold and chill leftovers quickly. Do not leave food at room temperature for long periods.</li>
<li><strong>Cross-contamination:</strong> keep raw food and ready-to-eat food separate, use different boards and utensils, and wash hands after touching raw meat, eggs or poultry.</li>
</ul>
<h2>Personal hygiene</h2>
<p>Wash your hands with soap and warm water before preparing or serving food, after using the toilet, after handling raw food, after cleaning, after coughing or sneezing and after touching bins or pets. Dry hands thoroughly. Cover cuts with a waterproof dressing. Tie back long hair, wear clean clothing or an apron and avoid strong perfume. Do not eat, drink or smoke where food is prepared.</p>
<h2>If you are unwell</h2>
<p>Do not handle food if you have diarrhoea, vomiting, a fever or infected cuts or skin infection. Tell your manager immediately. Food handlers usually cannot return to food work until at least 48 hours after the last episode of diarrhoea or vomiting, or as advised by your employer or health professional. Follow the local exclusion policy.</p>
<p><strong>Scenario:</strong> You wake up with vomiting and diarrhoea on a shift day when you are rostered in the kitchen. You telephone your manager immediately, explain your symptoms, stay at home and follow the return-to-work policy.</p>
""",
                "check": [
                    q("What is the most important personal hygiene action for food handlers?",
                      ["Washing hands thoroughly with soap and warm water at key times", "Wearing gloves all the time",
                       "Using strong perfume", "Wearing the same apron for the whole week"], [0],
                      "Effective handwashing at the right times is the single most important way to prevent food contamination."),
                    q("What are the 4Cs of food hygiene? Select all that apply.",
                      ["Cleaning", "Cooking", "Chilling", "Colouring"], [0, 1, 2],
                      "The 4Cs are cleaning, cooking, chilling and cross-contamination. Colouring is not a food hygiene principle."),
                    q("You have had vomiting and diarrhoea. When can you usually return to food handling?",
                      ["Usually no sooner than 48 hours after the last symptoms, following employer policy and medical advice",
                       "As soon as you feel a little better", "The next day if you take medicine to stop the symptoms",
                       "Straight away if you wear gloves"], [0],
                      "Food handlers should stay off work until usually at least 48 hours after the last episode of diarrhoea or vomiting, in line with local policy."),
                ],
            },
            {
                "title": "Module 2 Safe food handling and HACCP",
                "image": "/files/27.jpg",
                "lesson_title": "Storage, temperatures and food safety management",
                "body": """
<h2>Receiving and storing food</h2>
<p>Check deliveries for damaged packaging, signs of thawing and correct temperatures. Label and date food when it arrives or is opened. Use a first in, first out system and check use-by dates; never use food past its use-by date. Keep raw meat, fish and eggs separate from ready-to-eat foods, stored below them in the fridge in covered containers. Keep the fridge clean and between 0 and 5°C and the freezer at -18°C or below. Never refreeze food that has been thawed.</p>
<h2>Temperature control</h2>
<p>Keep hot food above 63°C and cold food below 5°C. Cook food thoroughly so that the centre reaches at least 70°C for two minutes or an equivalent time and temperature. Reheat food only once and until it is piping hot throughout. Cool leftovers quickly, within two hours, then refrigerate or freeze. Use a probe thermometer to check temperatures, clean and sanitise the probe before and after use, and record what you find.</p>
<h2>HACCP and food safety management</h2>
<p>Food businesses, including care kitchens, must manage food safety using HACCP principles. HACCP means identifying hazards, deciding which points are critical to safety, setting limits, monitoring them, taking action when something goes wrong and keeping records. Many organisations use a documented system such as Safer Food, Better Business. Examples of records include fridge and freezer temperatures, cooking and reheating temperatures, cleaning schedules, supplier checks and training records.</p>
<p><strong>Scenario:</strong> A delivery of frozen peas arrives partly thawed and soft. You should reject it or record the problem and notify the supplier and manager. Do not refreeze it or put it in the freezer. Follow the local HACCP and supplier policy.</p>
<p><strong>Reflection:</strong> Find the temperature records in your kitchen or care setting. What should happen if a fridge is found at 9°C?</p>
""",
                "check": [
                    q("What is the correct fridge temperature range for storing high-risk food?",
                      ["0 to 5°C", "5 to 10°C", "10 to 15°C", "Below -18°C"], [0],
                      "High-risk food should be stored at 0 to 5°C. Freezers should be -18°C or colder."),
                    q("Which practices help prevent cross-contamination? Select all that apply.",
                      ["Using separate chopping boards for raw and ready-to-eat food", "Storing raw meat below ready-to-eat food in the fridge",
                       "Washing hands after handling raw poultry", "Using the same cloth for raw meat and plates"], [0, 1, 2],
                      "Separate boards, correct fridge arrangement and handwashing prevent cross-contamination. One cloth for raw meat and plates spreads bacteria."),
                    q("A delivery of frozen food arrives thawed. What should you do?",
                      ["Reject or record it and tell your manager, and do not refreeze it", "Put it straight in the freezer",
                       "Cook it and refreeze the leftovers", "Use it for today's lunch without checking"], [0],
                      "Do not accept or refreeze thawed frozen food. Record and report the issue and follow your supplier policy."),
                ],
            },
            {
                "title": "Module 3 Allergens and safe meals",
                "image": "/files/29.jpg",
                "lesson_title": "The 14 allergens and accurate information",
                "body": """
<h2>Food allergy can be life-threatening</h2>
<p>Some people have severe allergic reactions (anaphylaxis) to very small amounts of an allergen. In care settings, residents may rely on you to know what is in their food. There are <strong>14 allergens</strong> that must be declared when they are used as ingredients in food:</p>
<ol>
<li>Celery</li>
<li>Cereals containing gluten (wheat, rye, barley, oats and spelt)</li>
<li>Crustaceans (for example prawns, crab, lobster)</li>
<li>Eggs</li>
<li>Fish</li>
<li>Lupin</li>
<li>Milk</li>
<li>Molluscs (for example mussels, oysters, squid)</li>
<li>Mustard</li>
<li>Nuts (almonds, hazelnuts, walnuts, cashews, pecans, Brazil nuts, pistachios, macadamia)</li>
<li>Peanuts</li>
<li>Sesame seeds</li>
<li>Soya</li>
<li>Sulphur dioxide or sulphites, where above the legal level</li>
</ol>
<h2>Providing accurate information</h2>
<ul>
<li>Record known allergies and intolerances in the person's care plan and kitchen records, and share with relevant staff.</li>
<li>Always check labels and ingredient lists; if you cannot be certain, do not guess. Ask the cook, check the packaging or offer a safe alternative.</li>
<li>Prevent cross-contact: clean surfaces, boards, utensils and hands; use separate equipment for allergen-free meals where needed.</li>
<li>Tell the person or their advocate what is in the food when they ask.</li>
<li>Know the emergency plan for anaphylaxis and how to call 999.</li>
</ul>
<h2>Labelling law in care settings</h2>
<p>Natasha's Law changed labelling for food prepacked for direct sale (PPDS), such as a sandwich made and wrapped on site. PPDS foods must carry a label with the full ingredient list, with the 14 allergens emphasised, for example in bold, italics or capitals. Food Standards Agency guidance for institutional caterers confirms these rules apply to settings such as care homes and schools. Loose food served directly to order still needs accurate allergen information, which can be provided in writing, verbally by a trained person, or through signposting to a written source.</p>
<p><strong>Scenario:</strong> A resident with a peanut allergy asks for cake brought in by a visitor. The cake has no label and the cook is not sure of its ingredients. Do not serve it. Offer a safe alternative and explain why. Record the allergy and the decision.</p>
""",
                "check": [
                    q("How many allergens must be declared in food safety law?",
                      ["14", "8", "10", "21"], [0],
                      "There are 14 declarable allergens, including celery, gluten, eggs, fish, milk, nuts, peanuts and sesame."),
                    q("Which practices keep a resident with allergies safe? Select all that apply.",
                      ["Checking ingredient labels before serving food", "Recording allergies in the care plan and kitchen records",
                       "Cleaning equipment and hands to avoid cross-contact", "Giving a small amount to test the allergy"], [0, 1, 2],
                      "Check labels, record allergies and prevent cross-contact. Testing an allergen can be dangerous and is never appropriate."),
                    q("True or false: PPDS allergen labelling rules apply to care homes and schools.",
                      ["True", "False"], [0],
                      "Food Standards Agency guidance for institutional caterers confirms PPDS rules apply to care homes and schools as well as other settings."),
                ],
            },
        ],
        "final": [
            q("Why are people in care settings often more at risk from food poisoning?",
              ["They may be older, unwell, pregnant or have weakened immune systems", "They eat less food",
               "Their kitchens are always dirty", "Food poisoning only affects children"], [0],
              "Older, unwell, pregnant and immunosuppressed people are more vulnerable to severe illness from food poisoning."),
            q("Which of these are part of the 4Cs? Select all that apply.",
              ["Cleaning", "Cooking", "Chilling", "Cross-contamination"], [0, 1, 2, 3],
              "Cleaning, cooking, chilling and cross-contamination are the 4Cs."),
            q("What should a food handler do if they have diarrhoea or vomiting?",
              ["Stay off food work, tell their manager and usually wait until at least 48 hours after symptoms stop before returning",
               "Take anti-diarrhoeal medicine and carry on", "Wear extra gloves and carry on",
               "Work only with cold food"], [0],
              "Food handlers must report illness and stay off food work, usually until 48 hours after the last symptoms, following local policy."),
            q("What temperature should a fridge be kept at to store high-risk food safely?",
              ["0 to 5°C", "5 to 8°C", "8 to 10°C", "-18°C"], [0],
              "Fridges should be between 0 and 5°C. Freezers should be -18°C or below."),
            q("What does HACCP stand for and require?",
              ["Hazard Analysis and Critical Control Point, a system to identify hazards, set controls, monitor them and keep records",
               "Health and Care Catering Plan, a national menu", "High Allergy Control and Catering Procedure, an allergen law",
               "Hygiene Action for Catering and Care Practice, a cleaning rota"], [0],
              "HACCP is a systematic food safety management approach: identify hazards, set critical limits, monitor, take corrective action and keep records."),
            q("Which of these are safe fridge storage practices? Select all that apply.",
              ["Covering food", "Storing raw meat below ready-to-eat food", "Checking use-by dates",
                       "Storing leftovers uncovered on the top shelf"], [0, 1, 2],
              "Cover food, place raw food below ready-to-eat items and check dates. Uncovered leftovers on the top shelf are not safe."),
            q("Which of these are among the 14 declarable allergens? Select all that apply.",
              ["Celery", "Lupin", "Sulphur dioxide or sulphites at the legal level", "Potatoes"], [0, 1, 2],
              "Celery, lupin and sulphites are among the 14 allergens. Potatoes are not."),
            q("How can you prevent cross-contact for a resident with a severe allergy?",
              ["Clean surfaces, boards, utensils and hands, and use separate equipment where needed",
               "Use the same board but wipe it on your apron", "Serve a tiny amount to see if they react",
               "Ignore it because allergies are not serious"], [0],
              "Thorough cleaning and separate equipment prevent cross-contact. Small amounts can trigger anaphylaxis."),
            q("What does a PPDS food label need to show?",
              ["The full ingredient list with the 14 allergens emphasised", "Only the name of the food and price",
               "The chef's name", "A best before date only"], [0],
              "Prepacked for direct sale foods must show a full ingredient list with allergens emphasised, for example in bold."),
            q("A visitor brings in an unlabelled cake for a resident with a peanut allergy. What should you do?",
              ["Do not serve it unless the ingredients are confirmed; offer a safe alternative and record the decision",
               "Serve a small slice to test", "Remove the visible nuts and serve it", "Ask the visitor to taste it first"], [0],
              "Without reliable ingredient information, you cannot be sure the food is safe. Offer a safe alternative."),
        ],
    },
    {
        "slug": "fire-warden-theory",
        "image": "/files/extinguisher.jpg",
        "title": "Fire Warden Essentials: Theory and Walkthrough Checklist",
        "short": "The fire warden role in care settings: checks, fire doors, emergency sweeps, PEEPs, drills and record keeping. Includes a walkthrough checklist.",
        "overview": "This course prepares designated fire wardens in care settings to support fire prevention and emergency response. It explains the legal framework, routine checks, evacuation sweeps, personal evacuation plans, drills and record keeping, and includes a printable-style walkthrough checklist for local use.",
        "audience": "Staff appointed as fire wardens or fire marshals in care homes, supported living, domiciliary services and health settings, plus managers and senior staff who coordinate fire safety.",
        "prerequisites": "Complete fire safety awareness and your employer's local fire induction. This course supports, but does not replace, practical fire warden training and fire drills.",
        "jurisdiction": "England and Wales (Regulatory Reform (Fire Safety) Order 2005; Fire Safety Act 2021). Scotland and Northern Ireland have separate law.",
        "duration": 45,
        "tags": "fire warden, fire marshal, evacuation, fire safety, care homes, checklist",
        "course_type": "Theory plus workplace walkthrough checklist; practical fire warden training and employer appointment required; non-accredited",
        "review_date": "18 December 2026",
        "limitations": "This course does not award a fire warden qualification or make you the responsible person. It does not replace the employer's fire risk assessment, practical fire warden training, fire drills, extinguisher training or advice from a competent fire safety professional. Fire wardens should not fight fires beyond their training and should never put themselves at risk. The checklist must be adapted to your premises, fire risk assessment and local emergency plan.",
        "objectives": [
            "Explain the fire warden's role within the employer's fire safety duties and the responsible person's fire risk assessment.",
            "Carry out and record routine fire safety checks and a weekly walkthrough.",
            "Support safe evacuation or defend-in-place responses, including PEEPs, sweeps and handover to the fire and rescue service.",
        ],
        "sources": ["fire_safety_order", "fire_safety_guides", "fire_residential_care", "fire_duties_guide", "fire_safety_act"],
        "modules": [
            {
                "title": "Module 1 The fire warden role and the law",
                "image": "/files/fire_training.jpg",
                "lesson_title": "Who is responsible and what wardens do",
                "body": """
<h2>The legal framework</h2>
<p>In England and Wales, the Regulatory Reform (Fire Safety) Order 2005 (as amended by the Fire Safety Act 2021) places duties on the "responsible person" for the premises. In a care home this is usually the employer or the person with overall control of the premises. The responsible person must make a suitable and sufficient fire risk assessment, take general fire precautions, provide information, instruction and training to staff, and plan for emergencies. The Fire Safety Act 2021 clarified that the risk assessment must include the building's structure and external walls, including cladding and balconies, flat entrance doors and fire safety measures in any parts of the building under the responsible person's control.</p>
<h2>What a fire warden does</h2>
<p>A fire warden is not the responsible person. A fire warden is a trained member of staff who helps the employer put fire safety arrangements into practice. Typical duties include:</p>
<ul>
<li>checking fire doors, exit routes, alarms, signage and equipment in their area;</li>
<li>reporting hazards and defects;</li>
<li>helping to raise the alarm and support staff and visitors in an emergency;</li>
<li>checking that rooms and toilets are clear during an evacuation where it is safe to do so;</li>
<li>supporting personal emergency evacuation plans (PEEPs) and residents with additional needs;</li>
<li>liaising with the fire and rescue service and management;</li>
<li>recording drills, checks and incidents and taking part in reviews.</li>
</ul>
<p>Fire wardens do not have to fix every problem themselves. They check and report. The responsible person is accountable for the fire safety system.</p>
<p><strong>Scenario:</strong> A new fire warden is told by a colleague that the fire risk assessment is the warden's job. That is incorrect. The warden supports the arrangements; the responsible person owns the risk assessment and fire safety system.</p>
""",
                "check": [
                    q("Who is legally responsible for the fire risk assessment in care premises in England and Wales?",
                      ["The responsible person, usually the employer or person with overall control of the premises",
                       "The fire warden on each shift", "The local fire and rescue service", "The CQC inspector"], [0],
                      "The responsible person must make the fire risk assessment and put fire precautions in place. Fire wardens support the arrangements."),
                    q("Which of these are typical fire warden duties? Select all that apply.",
                      ["Checking fire doors and escape routes", "Supporting evacuation and checking rooms if safe",
                       "Recording drills and reporting defects", "Rewriting the employer's fire risk assessment alone"], [0, 1, 2],
                      "Fire wardens check, support and report. They do not replace the responsible person's duty to make the fire risk assessment."),
                    q("True or false: A fire warden should always try to put out a fire, even if not trained.",
                      ["True", "False"], [1],
                      "Only trained staff should attempt to fight a small fire, and only if it is safe. Otherwise raise the alarm, evacuate and call 999."),
                ],
            },
            {
                "title": "Module 2 Routine checks and the walkthrough",
                "image": "/files/firefighter.jpg",
                "lesson_title": "Getting ahead of fire risk",
                "body": """
<h2>Routine checks</h2>
<p>Fire wardens usually carry out visual checks in their area each shift or working day, with additional weekly, monthly and annual checks under the fire risk assessment and local schedule. Common checks include:</p>
<ul>
<li><strong>Escape routes:</strong> corridors, stairways and exits are clear of obstructions and unlocked where they should be.</li>
<li><strong>Fire doors:</strong> closed, undamaged, fitting properly, with no wedges, and not held open by furniture.</li>
<li><strong>Fire alarm call points:</strong> visible, unobstructed and correctly signed.</li>
<li><strong>Fire extinguishers and blankets:</strong> in place, in date, visible and not blocked.</li>
<li><strong>Emergency lighting:</strong> in place and tested according to schedule.</li>
<li><strong>Alarm panel:</strong> showing normal or any faults reported.</li>
<li><strong>Signage:</strong> fire exit and fire action signs visible and legible.</li>
<li><strong>Ignition sources:</strong> heaters, cooking equipment, laundry, smoking or vaping materials and electrical sockets.</li>
<li><strong>Oxygen:</strong> stored and used safely, with no smoking or naked flames near it.</li>
<li><strong>Contractors and hot work:</strong> permits in place and areas checked after work.</li>
</ul>
<h2>Recording and acting</h2>
<p>Record checks in the fire safety log. Record any defect, the action taken and who it was reported to. Defects such as a failed emergency light or faulty alarm should be reported immediately so the responsible person can arrange repairs or temporary measures. Do not conceal missing or broken equipment.</p>
<h2>PEEPs and residents</h2>
<p>Check that PEEPs for residents with mobility, cognitive or sensory needs are current and that staff on shift know their role. PEEPs should be reviewed when a person's condition or room changes. Fire wardens should know which residents need assistance, where they are likely to be and what equipment is required.</p>
<p><strong>Scenario:</strong> During a walkthrough you find an emergency light in a stairwell that does not light when tested. You record the defect, report it to the manager immediately and check that temporary lighting is available for the area until it is repaired.</p>
<p><strong>Reflection:</strong> Where is your fire safety log, and who owns the actions in it?</p>
""",
                "check": [
                    q("What should you do if you find a fire door wedged open?",
                      ["Remove the obstruction, close the door, record and report the issue", "Leave it because it is convenient",
                       "Prop it open wider to help residents evacuate", "Ignore it during busy periods"], [0],
                      "Fire doors contain fire and smoke. They must be kept closed, and the obstruction should be removed and reported."),
                    q("Which items should be recorded in the fire safety log? Select all that apply.",
                      ["Alarm tests and emergency lighting checks", "Defects found and actions taken", "Fire drills and evacuation times",
                       "The colour of the staff room carpet"], [0, 1, 2],
                      "Tests, defects, actions and drills are important records. Carpet colour is not a fire safety record."),
                    q("A resident's health deteriorates and they can no longer walk to the fire exit. What should happen?",
                      ["Their PEEP and care plan should be reviewed and updated, and staff informed", "Nothing, because it is only their health",
                       "Only the fire service needs to know", "They should be left out of fire drills"], [0],
                      "PEEPs must reflect current needs and be shared with staff so everyone knows how to support evacuation."),
                ],
            },
            {
                "title": "Module 3 Emergency response, sweeps and drills",
                "image": "/files/fire_ext1.jpg",
                "lesson_title": "What to do when the alarm sounds",
                "body": """
<h2>When the alarm sounds or a fire is found</h2>
<ol>
<li>Raise the alarm if you discover a fire and make sure 999 is called.</li>
<li>Go to your designated position or follow the instructions in the local emergency plan.</li>
<li>If it is safe, check the rooms and toilets in your assigned area, calling out and checking for people who need help.</li>
<li>Close doors behind you as you move. Do not use lifts unless the plan directs it.</li>
<li>Help people move to the assembly point or to a place of safety, following the plan and any PEEP.</li>
<li>Report to the incident controller or manager that your area is clear, or raise the alarm if someone is missing or trapped.</li>
<li>Meet and inform the fire and rescue service, giving clear information about the building, the fire and anyone still inside.</li>
</ol>
<h2>Defend-in-place and evacuation</h2>
<p>Many care homes are designed with fire compartments so residents who cannot move quickly can stay in their rooms or a protected area while the fire is contained. This "defend in place" approach only works if fire doors are closed, walls and doors are undamaged and staff follow the plan. Other premises may require immediate horizontal or full evacuation. The fire warden must know which plan applies to their building and their role in it.</p>
<h2>Do not take risks</h2>
<p>If the fire or heat blocks your route, do not continue the sweep. Retreat to a place of safety, close doors and tell the incident controller what you found. You cannot help anyone if you become a casualty.</p>
<h2>Drills and review</h2>
<p>Fire drills should be carried out regularly in line with the fire risk assessment and local policy. They test the alarm, communication, evacuation routes, PEEPs, staff roles and the assembly arrangements. Record the date, evacuation time, staff and residents involved, any problems and actions. Review and update the fire plan after drills or real incidents. New staff should be briefed before their first shift.</p>
<p><strong>Scenario:</strong> You are sweeping bedrooms on the first floor when you find smoke in the corridor. You close the door to the affected area, help the residents nearest you to the protected room, and report the smoke location to the incident controller and fire service. You do not continue deeper into the smoke.</p>
""",
                "check": [
                    q("During an evacuation sweep, which areas are often forgotten?",
                      ["Toilets, bathrooms and communal rooms", "The main entrance", "The manager's office", "The car park"], [0],
                      "Toilets, bathrooms, shower rooms and communal areas are commonly missed during sweeps and must be checked if safe."),
                    q("Which actions are appropriate for a fire warden on discovering a fire? Select all that apply.",
                      ["Raise the alarm", "Ensure 999 is called", "Help evacuate people if safe",
                       "Carry on with the sweep through heavy smoke"], [0, 1, 2],
                      "Raise the alarm, ensure 999 is called and help people to safety. Never continue into heavy smoke or danger."),
                    q("A resident is missing at the assembly point. What should the fire warden do?",
                      ["Tell the incident controller and fire and rescue service immediately, including where they were last seen",
                       "Re-enter the building alone to search", "Go home and come back later", "Wait and say nothing"], [0],
                      "Report the missing person's details and last known location to the fire service immediately. Do not re-enter alone."),
                ],
            },
        ],
        "extra_lessons": [
            {
                "title": "Fire warden walkthrough checklist (local use)",
                "body": """
<h2>How to use this checklist</h2>
<p>Use this checklist during your walkthrough. Adapt it to your premises, fire risk assessment and local policy. Tick each item only if it is safe to check. Record any defect in the fire safety log and report it to the responsible person or manager. This checklist supports the employer's arrangements; it does not replace the fire risk assessment.</p>
<h3>Escape routes and doors</h3>
<ul>
<li>Are all corridors, stairways and exit routes clear of obstruction?</li>
<li>Are final exits unlocked or fitted with a working emergency fastening device?</li>
<li>Are fire doors closed, undamaged and free from wedges or holds?</li>
<li>Do fire doors fit their frames and close fully?</li>
<li>Is emergency lighting in place and tested to schedule?</li>
<li>Are fire exit signs visible, illuminated where required and legible?</li>
</ul>
<h3>Alarm and equipment</h3>
<ul>
<li>Is the fire alarm panel showing normal, with no unreported faults?</li>
<li>Are call points visible and unobstructed?</li>
<li>Are extinguishers and fire blankets in place, in date and unobstructed?</li>
<li>Has the weekly alarm test been completed and recorded?</li>
<li>Is the emergency grab bag or evacuation equipment available where required?</li>
</ul>
<h3>Fire prevention</h3>
<ul>
<li>Are electrical sockets and cables in good condition, with no overloads?</li>
<li>Are cooking, heating and laundry equipment clean and used safely?</li>
<li>Are smoking and vaping rules followed, with no evidence of smoking in bedrooms?</li>
<li>Is oxygen stored and used away from ignition sources and smoking?</li>
<li>Are waste bins and linen stored away from heat sources and exits?</li>
<li>Have contractors been briefed and hot work permits completed where needed?</li>
</ul>
<h3>People and plans</h3>
<ul>
<li>Are PEEPs for residents requiring assistance up to date?</li>
<li>Do staff on shift know their evacuation role and assembly point?</li>
<li>Have new staff received fire safety induction?</li>
<li>Has a fire drill been completed and recorded within the scheduled period?</li>
</ul>
<h3>Sign-off</h3>
<p>Warden name: ____________________ Date and time: ____________________</p>
<p>Defects found and action taken: ________________________________________</p>
<p>Reported to: ____________________ Signature: ____________________</p>
<p><strong>Important:</strong> If you find an immediate danger, raise the alarm and call 999. Do not delay evacuation to complete the checklist.</p>
""",
            },
        ],
        "final": [
            q("Who is the responsible person for fire safety in a care home?",
              ["Usually the employer or the person with overall control of the premises", "The fire warden",
               "The CQC", "The local fire and rescue service"], [0],
              "The responsible person owns the fire risk assessment and fire safety measures. Fire wardens support them."),
            q("What is the main law for fire safety in care premises in England and Wales?",
              ["The Regulatory Reform (Fire Safety) Order 2005", "The Fire Safety (Scotland) Regulations 2006",
               "The Care Standards Act 2000", "The Health and Safety (First-Aid) Regulations 1981"], [0],
              "The Regulatory Reform (Fire Safety) Order 2005, as amended by the Fire Safety Act 2021, applies in England and Wales."),
            q("Which of these are fire warden duties? Select all that apply.",
              ["Checking escape routes and fire doors", "Reporting defects", "Supporting evacuation and roll call",
                       "Writing the employer's fire risk assessment"], [0, 1, 2],
              "Wardens check, report and support emergency response. The responsible person owns the fire risk assessment."),
            q("True or false: A fire door may be wedged open during the day if it makes life easier for staff.",
              ["True", "False"], [1],
              "Fire doors must be kept closed so that smoke and fire are contained. Wedging them open is a serious hazard."),
            q("Which areas should be checked during a warden sweep if it is safe to do so? Select all that apply.",
              ["Bedrooms", "Bathrooms and toilets", "Communal lounges and dining rooms", "Rooms that are already full of smoke"], [0, 1, 2],
              "Sweep all assigned rooms and bathrooms. Never enter smoke-filled areas or put yourself at risk."),
            q("What is a PEEP?",
              ["A personal emergency evacuation plan for a person who needs help to evacuate", "A type of fire extinguisher",
               "A fire door certificate", "A staff fire drill rota"], [0],
              "A PEEP records how an individual will be safely evacuated or supported in a fire."),
            q("You find a faulty emergency light during a check. What should you do?",
              ["Record it, report it immediately and make sure temporary measures are in place", "Ignore it until the annual service",
               "Fix the wiring yourself", "Remove the light so nobody notices"], [0],
              "Report faults and log them immediately so repairs and temporary arrangements can be made."),
            q("What information should a fire warden give the fire and rescue service on arrival?",
              ["The location and extent of the fire, whether everyone is accounted for, and the location of anyone missing",
               "Only the building's postcode", "The names of all staff on shift", "Nothing, as the manager will speak"], [0],
              "Clear information about the fire, occupancy, missing people and hazards helps firefighters act safely and quickly."),
            q("What is defend-in-place?",
              ["A plan where residents stay in protected rooms or areas while the fire is contained, relying on fire doors and compartmentation",
               "A plan where everyone fights the fire", "A plan to ignore the alarm until the fire service arrives",
               "A plan where residents gather in the car park"], [0],
              "Defend-in-place uses fire compartments and closed fire doors to protect residents who cannot evacuate quickly. It only works if the plan and building are suitable."),
            q("After a fire drill, what should the fire warden do? Select all that apply.",
              ["Record the drill, evacuation time and problems found", "Review the fire plan and PEEPs",
                       "Report issues to the responsible person", "Hide defects so the drill looks successful"], [0, 1, 2],
              "Drills are learning opportunities. Record honestly, review and act on problems."),
        ],
    },
    {
        "slug": "first-aid-awareness",
        "image": "/files/69.jpg",
        "title": "First Aid Awareness Non-Accredited",
        "short": "Non-accredited first aid awareness for care staff: scene safety, calling 999, CPR awareness, choking, bleeding, burns and stroke recognition. Not a first aid qualification.",
        "overview": "This course gives care staff basic first aid awareness for common emergencies. It covers scene safety, calling for help, adult CPR awareness, choking, severe bleeding, burns, head injury, stroke, seizures and anaphylaxis recognition. It is not an accredited first aid course and does not make you a designated workplace first aider.",
        "audience": "Care staff, volunteers and ancillary staff who want basic emergency awareness. It is also suitable as refresher knowledge for staff who have previously completed practical training.",
        "prerequisites": "None. Practical skills such as CPR, recovery position, bandaging and use of an adrenaline auto-injector require hands-on training and assessment.",
        "jurisdiction": "United Kingdom (HSE first aid at work requirements and Resuscitation Council UK 2025 guidance)",
        "duration": 45,
        "tags": "first aid awareness, non-accredited, emergencies, CPR awareness, care staff",
        "course_type": "Theory and scenario only, non-accredited awareness; does not make you a qualified first aider",
        "review_date": "18 December 2026",
        "limitations": "This course is not an accredited First Aid at Work or Emergency First Aid at Work qualification and does not satisfy the HSE requirement for trained workplace first aiders. It does not replace practical first aid training, annual refresher training, your employer's emergency procedures or clinical advice. It covers awareness only, not paediatric or advanced life support. Always call 999 for a serious emergency and follow the instructions of the ambulance service.",
        "objectives": [
            "Explain the employer's first aid duties and the limits of this awareness course.",
            "Describe the emergency response for an unresponsive adult, choking, severe bleeding, burns and head injury.",
            "Recognise the signs of stroke, seizure, anaphylaxis and serious illness, call for help and record the event.",
        ],
        "sources": ["hse_first_aid", "hse_first_aid_training", "first_aid_regs", "rcuk_bls_2025", "rcuk_hub_2025"],
        "modules": [
            {
                "title": "Module 1 First aid at work and your role",
                "image": "/files/firstaid.jpg",
                "lesson_title": "What the law expects and where your limits are",
                "body": """
<h2>Employer duties</h2>
<p>The Health and Safety (First-Aid) Regulations 1981 require employers in Great Britain to provide adequate and appropriate equipment, facilities and trained personnel so that employees receive first aid if they are injured or become ill at work. What is "adequate and appropriate" depends on the risks of the workplace, the size of the workforce and the needs of others on the premises. Employers should assess first aid needs as part of their risk assessment.</p>
<p>Care settings often provide first aid to residents and visitors as part of care, as well as to staff. The registered provider's obligations under health and care regulations sit alongside health and safety law.</p>
<h2>Trained first aiders</h2>
<p>Where the risk assessment identifies a need for trained first aiders, they must hold a valid certificate from a recognised training provider, such as First Aid at Work (FAW) or Emergency First Aid at Work (EFAW). HSE recommends annual refresher training to keep skills current, and certificates must be renewed before they expire. This awareness course does not qualify you as a workplace first aider and does not meet that requirement.</p>
<h2>Your role as an aware responder</h2>
<ul>
<li>Check for danger to yourself and others before approaching.</li>
<li>Shout for help and call 999 or direct someone else to call.</li>
<li>Do only what you are trained and able to do. Do not put yourself at risk.</li>
<li>Stay with the person, keep them comfortable and monitor them until help arrives.</li>
<li>Hand over clearly to the ambulance crew or a trained first aider.</li>
<li>Record the incident and report it through your employer's procedures.</li>
</ul>
<p><strong>Scenario:</strong> A colleague collapses in the staff room. You check the scene is safe, shout for help, phone 999 on speakerphone and check whether they are responsive and breathing normally. The trained first aider arrives and takes over.</p>
""",
                "check": [
                    q("What does HSE require employers to provide for first aid at work?",
                      ["Adequate and appropriate first aid equipment, facilities and trained personnel based on the risks",
                       "A first aid box only, with no trained staff", "A defibrillator in every building, regardless of risk",
                       "First aid training for visitors only"], [0],
                      "The First-Aid Regulations 1981 require adequate and appropriate equipment, facilities and trained persons, determined by risk assessment."),
                    q("True or false: Completing this awareness course makes you a qualified workplace first aider.",
                      ["True", "False"], [1],
                      "This is a non-accredited awareness course. Workplace first aiders need a valid accredited qualification such as First Aid at Work or Emergency First Aid at Work."),
                    q("What should you do first when you find someone collapsed?",
                      ["Check the scene for danger to yourself and others before approaching", "Start CPR immediately without checking",
                       "Move them to a chair", "Give them water"], [0],
                      "Scene safety comes first so you do not become a second casualty. Then shout for help, call 999 and assess."),
                ],
            },
            {
                "title": "Module 2 Common emergencies: CPR, choking, bleeding and burns",
                "image": "/files/59.jpg",
                "lesson_title": "Knowing what to do while help is on the way",
                "body": """
<h2>Unresponsive adult and CPR awareness</h2>
<p>If an adult is unresponsive, shout for help and call 999 immediately. Open the airway and check for normal breathing. Agonal gasps are not normal breathing. If they are not breathing normally, start chest compressions in the centre of the chest, 5 to 6 cm deep at 100 to 120 per minute. If trained and able, give 30 compressions to 2 rescue breaths; otherwise give continuous compressions. Use an AED as soon as it arrives and follow its prompts. Module content in the Basic Life Support theory course covers this in more depth. Practical training is essential.</p>
<h2>Choking</h2>
<p>If a conscious adult is choking and can cough, encourage them to keep coughing. If they cannot cough effectively or cannot breathe, give up to 5 sharp back blows between the shoulder blades. If the obstruction is not cleared, give up to 5 abdominal thrusts. Call 999 if the obstruction does not clear quickly or the person collapses. If they collapse, start CPR. Anyone who has had abdominal thrusts should be medically assessed.</p>
<h2>Severe bleeding</h2>
<p>Apply firm direct pressure to the wound with a clean dressing or cloth. If blood soaks through, add another dressing on top and keep pressing. Call 999 for severe or uncontrolled bleeding, and treat for shock by laying the person down and keeping them warm if this does not cause pain or breathing difficulty. Do not remove an object stuck in a wound; press around it.</p>
<h2>Burns and scalds</h2>
<p>Stop the burning process and make the area safe. Cool the burn with cool running water for 20 minutes. Remove clothing and jewellery near the burn unless it is stuck to the skin. Do not use ice, creams, butter or toothpaste. Cover the burn loosely with clean non-fluffy material or cling film, lengthways. Call 999 for large, deep, facial or airway burns, or if the person is shocked.</p>
<p><strong>Scenario:</strong> A resident tips hot tea onto their lap. You move them away from the source, cool the scalded area under cool running water for 20 minutes, call for the nurse and arrange medical assessment according to local policy.</p>
""",
                "check": [
                    q("A conscious adult is choking and cannot breathe effectively. What should you do after encouraging coughing?",
                      ["Give up to 5 sharp back blows and, if unsuccessful, up to 5 abdominal thrusts, calling 999 if it does not clear",
                       "Give them a glass of water", "Lay them flat and start CPR immediately", "Wait five minutes"], [0],
                      "For severe choking, give back blows, then abdominal thrusts if needed. Call 999 if the obstruction does not clear or they collapse."),
                    q("How should a burn be cooled?",
                      ["With cool running water for 20 minutes", "With ice for 10 minutes", "With butter or cream", "With a hot compress"], [0],
                      "Cool burns with cool running water for 20 minutes, remove tight items unless stuck, and cover loosely with clean non-fluffy material."),
                    q("A colleague falls and hits their head. They are confused and have vomited. What should you do?",
                      ["Call 999, keep them still and comfortable, monitor their breathing and level of response, and stay with them",
                       "Help them stand up and walk", "Give them painkillers and send them home", "Leave them alone to rest"], [0],
                      "Confusion and vomiting after a head injury are red flags. Call 999, keep the person still and monitor them until help arrives."),
                ],
            },
            {
                "title": "Module 3 Recognising serious illness and aftercare",
                "image": "/files/58.jpg",
                "lesson_title": "Stroke, seizures, anaphylaxis and recording",
                "body": """
<h2>Stroke: think FAST</h2>
<p>Stroke is a medical emergency. Use <strong>FAST</strong>:</p>
<ul>
<li><strong>Face:</strong> has the face fallen on one side? Can they smile?</li>
<li><strong>Arms:</strong> can they raise both arms and keep them up?</li>
<li><strong>Speech:</strong> is their speech slurred or strange?</li>
<li><strong>Time:</strong> if you see any of these signs, call 999 immediately and note the time symptoms started.</li>
</ul>
<h2>Heart attack and sepsis awareness</h2>
<p>A heart attack may cause chest pain or pressure, pain spreading to the arm, jaw, neck or back, sweating, breathlessness, nausea or feeling faint. Call 999, sit the person down, keep them calm and comfortable, and follow the ambulance service's instructions. Do not give aspirin unless advised by a health professional or the emergency services.</p>
<p>Sepsis is a life-threatening reaction to infection. Signs can include confusion, rapid breathing, a fast heartbeat, fever or low temperature, mottled or pale skin, not passing urine and feeling very unwell. In a care setting, a resident whose condition changes suddenly should be escalated promptly to a nurse or doctor; call 999 if they are seriously unwell.</p>
<h2>Seizures</h2>
<p>If someone has a seizure, protect them from injury, cushion their head, move dangerous objects away, loosen tight clothing around the neck, time the seizure and do not restrain them or put anything in their mouth. Do not give food or drink until they are fully alert. Call 999 if the seizure lasts more than 5 minutes, is the first seizure, occurs repeatedly, or the person is injured or has breathing difficulties.</p>
<h2>Anaphylaxis</h2>
<p>Anaphylaxis is a severe allergic reaction. Signs include swelling of the lips, tongue, face or throat, difficulty breathing, a hoarse voice, skin rash, dizziness or collapse. Call 999 immediately. If the person has an adrenaline auto-injector and you are trained and authorised, use it as their plan directs. Keep them lying down, or sitting if breathing is difficult, and monitor them.</p>
<h2>After the event</h2>
<p>Hand over to the ambulance crew or first aider. Record the time, what happened, what you did and the person's response. Report the incident through your employer's procedures, restock the first aid kit, and support the person and any witnesses. Consider whether the emergency was caused by a care or environmental risk that needs reviewing.</p>
<p><strong>Scenario:</strong> A resident suddenly develops a drooping face and slurred speech. You note the time, call 999 and keep them comfortable and still while waiting. You do not give them food or drink.</p>
""",
                "check": [
                    q("What does FAST stand for in stroke recognition?",
                      ["Face, Arms, Speech, Time", "Fever, Allergy, Shock, Temperature", "Fall, Assess, Stabilise, Treat", "First Aid, Safety, Treatment"], [0],
                      "FAST stands for Face, Arms, Speech and Time. Call 999 immediately if any sign is present."),
                    q("Which actions are correct when someone is having a seizure? Select all that apply.",
                      ["Protect them from injury and cushion their head", "Time the seizure", "Do not restrain them or put anything in their mouth",
                       "Hold them down firmly"], [0, 1, 2],
                      "Protect, cushion, time and do not restrain or put objects in the mouth. Holding someone down can cause injury."),
                    q("A resident collapses and is unresponsive and not breathing normally. What should you do?",
                      ["Call 999, start chest compressions and get the AED", "Give rescue breaths only", "Wait for the nurse",
                       "Put them in the recovery position and leave them"], [0],
                      "Unresponsive and not breathing normally means cardiac arrest. Call 999, start CPR and use an AED as soon as it arrives."),
                ],
            },
        ],
        "final": [
            q("Which law requires employers to provide first aid equipment, facilities and trained personnel at work?",
              ["The Health and Safety (First-Aid) Regulations 1981", "The Care Act 2014", "The Equality Act 2010", "The Fire Safety Act 2021"], [0],
              "The Health and Safety (First-Aid) Regulations 1981 require adequate and appropriate first aid provision in Great Britain."),
            q("True or false: This course is an accredited First Aid at Work qualification.",
              ["True", "False"], [1],
              "This is a non-accredited awareness course. It does not replace First Aid at Work or Emergency First Aid at Work training."),
            q("What should you do first at any emergency scene?",
              ["Check for danger to yourself, the casualty and others", "Start CPR immediately", "Move the casualty to a bed", "Phone the GP"], [0],
              "Make sure the scene is safe before helping, so you do not become a casualty yourself."),
            q("What should you do if an adult is unresponsive and not breathing normally?",
              ["Call 999 immediately, start chest compressions and use an AED when available", "Wait for a nurse to arrive",
               "Give them water", "Place them in the recovery position and wait"], [0],
              "Call 999 immediately, start chest compressions and use an AED as soon as it arrives."),
            q("A conscious adult is choking and cannot cough effectively. What is the recommended sequence?",
              ["Up to 5 back blows, then up to 5 abdominal thrusts, calling 999 if unresolved", "Two rescue breaths then CPR",
               "Give them a drink of water", "Lie them flat and raise their legs"], [0],
              "Give up to 5 back blows and then up to 5 abdominal thrusts. Call 999 if the obstruction does not clear or they collapse."),
            q("How long should a burn be cooled under cool running water?",
              ["20 minutes", "2 minutes", "Until it stops hurting", "At least one hour"], [0],
              "Cool a burn with cool running water for 20 minutes, then cover loosely with non-fluffy material."),
            q("What does the T in FAST stand for?",
              ["Time: call 999 immediately and note when symptoms started", "Treatment: give aspirin", "Temperature: cool the person", "Transport: drive them to hospital"], [0],
              "Time means call 999 immediately and record the time symptoms began, because stroke treatment is time-critical."),
            q("Which are red flags after a head injury? Select all that apply.",
              ["Confusion or memory problems", "Vomiting", "Drowsiness or difficulty waking", "A small bruise on the arm only"], [0, 1, 2],
              "Confusion, vomiting and drowsiness are signs of a serious head injury. Call 999 or seek urgent medical advice."),
            q("What is anaphylaxis and what should you do?",
              ["A severe allergic reaction; call 999, follow the person's plan and use an adrenaline auto-injector if trained and authorised",
               "A mild rash; give an antihistamine and carry on", "A fit; restrain the person", "A faint; give them a drink of water"], [0],
              "Anaphylaxis is life-threatening. Call 999 immediately and follow the person's emergency plan and local policy."),
            q("What should you do after an emergency has been handed over to the ambulance crew?",
              ["Record what happened and what you did, report the incident, restock supplies and support those involved",
               "Discard all records to protect privacy", "Post about it on social media", "Ignore the incident because the person was taken to hospital"], [0],
              "Record factually, report the incident, restock equipment and consider support and lessons learned."),
        ],
    },
]
