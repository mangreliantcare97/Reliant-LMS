def q(text, opts, ans, fb):
    return {"q": text, "opts": opts, "ans": ans, "fb": fb}


COURSES = [
    {
        "slug": "basic-life-support-theory",
        "image": "/files/firstaid.jpg",
        "title": "Basic Life Support: Theory and Scenarios (Non-Accredited)",
        "short": "Current Resuscitation Council UK 2025 adult basic life support knowledge, including calling for help, CPR, AED use and aftercare. Theory only.",
        "overview": "This course explains the knowledge behind adult basic life support (BLS) in line with the Resuscitation Council UK Guidelines 2025. It covers recognising cardiac arrest, calling 999, chest compressions, rescue breaths, using an automated external defibrillator (AED) and supporting people after an emergency. It is theory and scenario learning only.",
        "audience": "Health and social care staff, care home and domiciliary workers, workplace first aiders and anyone who wants to understand adult basic life support. Staff who are expected to respond to emergencies must also complete practical BLS training and assessment.",
        "prerequisites": "None for the theory. Practical BLS, use of an AED and any paediatric or choking skills require instructor-led training and hands-on assessment.",
        "jurisdiction": "United Kingdom (Resuscitation Council UK Guidelines 2025 apply across the UK)",
        "duration": 45,
        "tags": "basic life support, CPR, AED, Resuscitation Council UK 2025, non-accredited",
        "course_type": "Theory and scenario only, non-accredited; does not replace practical BLS training or assessment",
        "review_date": "18 December 2026",
        "limitations": "This course does not make you competent in basic life support. It cannot replace accredited or instructor-led practical training, supervised practice and competency assessment. It does not cover paediatric BLS, choking, newborn resuscitation or advanced life support. Always follow your employer's emergency policy, your local resuscitation equipment and any valid individual emergency care plan. In an emergency, call 999.",
        "objectives": [
            "Recognise an adult who is unresponsive and not breathing normally and explain why 999 must be called immediately.",
            "Describe currently recommended adult chest compression rate, depth and compression-to-breath ratio.",
            "Explain how to use an AED safely as soon as it arrives and how to support a person who starts breathing.",
            "Describe handover, recording and support after a resuscitation attempt.",
        ],
        "sources": ["rcuk_bls_2025", "rcuk_summary_2025", "rcuk_hub_2025", "hse_first_aid"],
        "modules": [
            {
                "title": "Module 1 Recognising cardiac arrest and calling for help",
                "image": "/files/firstaid.jpg",
                "lesson_title": "The first minutes: check, call, get an AED",
                "body": """
<h2>Recognising cardiac arrest</h2>
<p>A person in cardiac arrest is unresponsive and not breathing normally. Their heart has stopped pumping blood effectively. They may make gasping, snorting or groaning sounds in the first minutes. These are <strong>agonal gasps</strong> and are a sign of cardiac arrest, not normal breathing. Do not delay because the person appears to be breathing slowly or noisily.</p>
<h2>Call 999 first</h2>
<p>Resuscitation Council UK Guidelines 2025 advise that anyone who is unresponsive should have an emergency call made to 999 immediately. Call for help, put the phone on speakerphone and follow the dispatcher's instructions. This change makes sure help is on the way while you check breathing and start resuscitation.</p>
<h2>Your first steps</h2>
<ol>
<li>Shout for help and check for a response.</li>
<li>Call 999 immediately, or ask someone else to call and to bring the nearest AED.</li>
<li>Open the airway, check breathing and look for other signs of life. Do not confuse agonal gasps with normal breathing.</li>
<li>If they are not breathing normally, start chest compressions.</li>
</ol>
<p>In a care setting, follow the local emergency plan, note the time and send someone to guide the ambulance crew. Valid individual emergency plans, such as a DNACPR or ReSPECT form, must be followed according to local policy, but never assume a plan exists.</p>
<p><strong>Scenario:</strong> You find a resident collapsed on the floor of their room, unresponsive. You shout for help, press the alarm bell, dial 999 on speakerphone and open the airway. The resident makes occasional gasps. You recognise this as abnormal breathing and start CPR as trained.</p>
""",
                "check": [
                    q("You find an adult who is unresponsive. What should you do first?",
                      ["Call for help, make an emergency call to 999 immediately and check breathing",
                       "Search for a DNACPR form before calling for help", "Wait five minutes to see if they wake", "Move them to a bed alone before checking"], [0],
                      "RCUK 2025 advises calling 999 for any unresponsive person before assessing breathing, while getting help and an AED."),
                    q("Which of these are signs of cardiac arrest? Select all that apply.",
                      ["The person is unresponsive", "The person is not breathing normally",
                       "The person makes occasional gasping sounds", "The person talks to you clearly"], [0, 1, 2],
                      "Unresponsive plus abnormal or absent breathing, including agonal gasps, indicates cardiac arrest. Talking clearly suggests they are not in cardiac arrest."),
                    q("True or false: Agonal gasps are a sign of normal breathing.",
                      ["True", "False"], [1],
                      "Agonal gasps are abnormal and are a sign of cardiac arrest. If the person is unresponsive and gasping, start CPR."),
                ],
            },
            {
                "title": "Module 2 Chest compressions and rescue breaths",
                "image": "/files/69.jpg",
                "lesson_title": "Delivering effective CPR",
                "body": """
<h2>High-quality chest compressions</h2>
<p>Chest compressions move blood around the body when the heart has stopped. To be effective in an adult:</p>
<ul>
<li>Place the person on a firm, flat surface and kneel beside them.</li>
<li>Put the heel of one hand in the centre of the chest, on the lower half of the breastbone, with the other hand on top. Interlock your fingers.</li>
<li>Keep your arms straight and press down vertically.</li>
<li>Compress to a depth of <strong>5 to 6 cm</strong> at a rate of <strong>100 to 120 compressions per minute</strong>.</li>
<li>Allow the chest to recoil fully between compressions, but do not take your hands off the chest.</li>
<li>Minimise interruptions. Swap the person doing compressions about every two minutes if possible.</li>
</ul>
<h2>Rescue breaths</h2>
<p>If you are trained and able to give rescue breaths, give <strong>30 chest compressions followed by 2 rescue breaths</strong>. Tilt the head back, lift the chin, pinch the nose, seal your lips around theirs and blow steadily for about one second, looking for the chest to rise. If rescue breaths are not possible, give chest compressions continuously. Continuous compressions are much better than no CPR.</p>
<h2>When to pause or stop</h2>
<p>Pause only when necessary, for example when the AED analyses the rhythm or when a specialist team takes over. Stop CPR when a healthcare professional tells you to, the person shows clear signs of life such as waking, breathing normally or moving purposefully, or you are physically exhausted. Otherwise continue.</p>
<p><strong>Scenario:</strong> You are alone with a resident in cardiac arrest and have not been trained in rescue breaths. You call 999 on speakerphone and start continuous chest compressions until the ambulance crew or another trained colleague arrives.</p>
""",
                "check": [
                    q("What compression rate and depth does RCUK recommend for an adult?",
                      ["60 to 80 per minute, 2 to 3 cm", "100 to 120 per minute, 5 to 6 cm", "120 to 150 per minute, 8 to 10 cm", "80 to 100 per minute, 4 to 5 cm"], [1],
                      "Adult chest compressions should be 5 to 6 cm deep at 100 to 120 per minute, with full recoil."),
                    q("What is the compression-to-breath ratio for adult CPR when rescue breaths are given?",
                      ["15:2", "30:2", "50:5", "10:1"], [1],
                      "Give 30 chest compressions followed by 2 rescue breaths. If you cannot give breaths, give continuous compressions."),
                    q("When may you stop CPR? Select all that apply.",
                      ["A healthcare professional takes over or tells you to stop", "The person shows clear signs of life such as waking or breathing normally",
                       "You are physically exhausted", "After exactly five minutes"], [0, 1, 2],
                      "Continue CPR until professional help takes over, the person shows signs of life or you are exhausted. There is no arbitrary five-minute stop point."),
                ],
            },
            {
                "title": "Module 3 AEDs, recovery and after an emergency",
                "image": "/files/59.jpg",
                "lesson_title": "Using an AED and supporting people afterwards",
                "body": """
<h2>Automated external defibrillators (AEDs)</h2>
<p>An AED checks the heart rhythm and may give a shock if needed. Early use greatly improves the chance of survival. Ask someone to fetch the nearest AED as soon as collapse is recognised. Do not delay compressions while waiting for it.</p>
<ul>
<li>Turn the AED on and follow its spoken and visual prompts.</li>
<li>Bare and dry the chest. Remove medication patches and dry wet skin. If the chest is very hairy, the prompt may advise shaving or using a second set of pads.</li>
<li>Attach the pads as shown on the pads: for an adult, one below the right collarbone and the other on the left side of the chest below the armpit.</li>
<li>Do not touch the person while the AED is analysing or delivering a shock. Shout "stand clear" and check no one is touching them.</li>
<li>Continue CPR as soon as the AED prompts you to.</li>
</ul>
<h2>If the person starts breathing</h2>
<p>If the person begins to breathe normally, stop CPR and place them in the recovery position on their side, keeping the airway open. Stay with them and keep checking breathing until the ambulance arrives. Do not give food or drink. If they stop breathing normally again, restart CPR.</p>
<h2>After the event</h2>
<p>Hand over clearly to the ambulance crew: what happened, when, what you did, how long CPR lasted and any relevant medication or emergency plans. Follow your employer's incident reporting procedures. Record the facts objectively. Support colleagues and witnesses, including debriefs where available, and replace used equipment promptly.</p>
<p><strong>Scenario:</strong> The AED arrives while you are doing compressions. Your colleague powers it on and applies the pads while you keep compressing. When the AED says it is analysing, you stop compressions, everyone stands clear, and you resume as soon as prompted.</p>
<p><strong>Reflection:</strong> Where is the nearest AED in your workplace, and who has been trained to use it?</p>
""",
                "check": [
                    q("What should you do as soon as an AED arrives during CPR?",
                      ["Turn it on, follow its prompts and continue CPR until it asks you to stand clear",
                       "Stop CPR and wait for the ambulance", "Attach the pads only after the ambulance arrives", "Test the AED on yourself first"], [0],
                      "Use the AED immediately. Power it on, follow the prompts and resume compressions after analysis or a shock."),
                    q("True or false: You should not touch the person while the AED analyses the rhythm or delivers a shock.",
                      ["True", "False"], [0],
                      "Everyone must stand clear during analysis and shock delivery so the AED can work safely and accurately."),
                    q("A person in cardiac arrest starts breathing normally after CPR. What should you do?",
                      ["Place them in the recovery position, stay with them, keep checking breathing and wait for the ambulance",
                       "Give them a drink of water", "Help them stand up and walk", "Leave them to recover alone"], [0],
                      "Place a breathing but unresponsive person in the recovery position, monitor them closely and hand over to the ambulance crew."),
                ],
            },
        ],
        "final": [
            q("Which statement reflects RCUK 2025 guidance on an unresponsive adult?",
              ["Call 999 immediately, then assess breathing", "Assess breathing for at least five minutes before calling",
               "Only call 999 if the person has no pulse", "Wait for a doctor before calling 999"], [0],
              "RCUK 2025 guidance says to call 999 for any unresponsive person before assessing breathing."),
            q("What are the signs of cardiac arrest in an adult?",
              ["Unresponsive and not breathing normally", "Unresponsive but breathing normally",
               "Chest pain while fully alert", "A fast pulse and normal breathing"], [0],
              "Cardiac arrest is recognised by unresponsiveness and absent or abnormal breathing, including gasping."),
            q("What is the recommended adult compression depth?",
              ["2 to 3 cm", "3 to 4 cm", "5 to 6 cm", "7 to 8 cm"], [2],
              "Compress the adult chest by 5 to 6 cm at 100 to 120 compressions per minute."),
            q("What is the recommended adult compression rate?",
              ["60 to 80 per minute", "80 to 100 per minute", "100 to 120 per minute", "140 to 160 per minute"], [2],
              "The recommended rate is 100 to 120 compressions per minute."),
            q("You are trained in rescue breaths. What ratio should you use for adult CPR?",
              ["15 compressions to 2 breaths", "30 compressions to 2 breaths", "5 compressions to 1 breath", "50 compressions to 5 breaths"], [1],
              "Use 30 compressions followed by 2 rescue breaths."),
            q("What should you do if you are unable or unwilling to give rescue breaths?",
              ["Give continuous chest compressions", "Stop CPR completely", "Give compressions every 30 seconds", "Wait for someone else"], [0],
              "Continuous chest compressions are recommended when rescue breaths are not possible. Doing something is far better than doing nothing."),
            q("Which factors help make chest compressions effective? Select all that apply.",
              ["Compressing at the correct depth", "Allowing the chest to recoil fully", "Minimising interruptions",
               "Leaning on the chest between compressions to keep it depressed"], [0, 1, 2],
              "Correct depth, full recoil and minimal interruptions are key. Do not lean on the chest between compressions."),
            q("True or false: An AED may give a shock and should only be used by a doctor.",
              ["True", "False"], [1],
              "AEDs are designed for use by trained members of the public and staff. They analyse the rhythm and only advise a shock when appropriate."),
            q("What should you do while the AED is analysing the heart rhythm?",
              ["Stop compressions and make sure nobody is touching the person", "Continue compressions as hard as possible",
               "Give two rescue breaths at the same time", "Move the person to another room"], [0],
              "Everyone must stand clear while the AED analyses and delivers a shock. Resume CPR as soon as prompted."),
            q("What should you do immediately after an emergency where CPR was attempted?",
              ["Hand over clearly to the ambulance crew, record facts, report the incident and access debrief support",
               "Discard the AED pads without telling anyone", "Ask other residents what they saw", "Post details on social media"], [0],
              "Clear handover, factual recording, incident reporting, equipment replacement and staff support are part of safe aftercare."),
        ],
    },
    {
        "slug": "behaviours-that-challenge",
        "image": "/files/03.jpg",
        "title": "Understanding Behaviours that Challenge in Care",
        "short": "A positive, rights-based introduction to understanding distressed behaviour as communication, preventing harm and responding safely within the law.",
        "overview": "This course helps care workers understand behaviour that services often call challenging. It explains how pain, illness, communication needs, trauma, environment and unmet needs can lead to distress, and how positive behaviour support, de-escalation and lawful practice can reduce harm.",
        "audience": "Care workers, support workers, senior carers, activity staff and managers supporting adults or children with learning disabilities, autism, dementia, mental health needs or behaviours that services find difficult.",
        "prerequisites": "None. Staff who may need to use physical intervention must complete separate, accredited training approved by their employer and must follow an individual plan.",
        "jurisdiction": "England (with UK-wide principles where noted)",
        "duration": 50,
        "tags": "behaviours that challenge, positive behaviour support, learning disability, autism, non-accredited",
        "course_type": "Theory only, non-accredited; specialist positive behaviour support and employer policy required",
        "review_date": "18 December 2026",
        "limitations": "This course does not train physical intervention, restraint or breakaway techniques. It does not replace positive behaviour support plans, speech and language therapy, occupational therapy, psychology or medical assessment. Restrictive practice must be lawful, necessary, proportionate and the least restrictive option, with proper authorisation and review. Never use punishment, humiliation or deprivation as a response. Follow your employer's safeguarding, restraint and incident policies at all times.",
        "objectives": [
            "Describe behaviour that challenges as communication and identify common unmet needs and health causes.",
            "Apply the principles of positive behaviour support to prevent distress and improve quality of life.",
            "Respond safely and lawfully when behaviour escalates, and know what to record and report.",
        ],
        "sources": ["hse_pbs_ng11", "cbf_policies", "mca_2005", "cqc_reg13", "care_act_2014"],
        "modules": [
            {
                "title": "Module 1 Behaviour as communication",
                "image": "/files/41.jpg",
                "lesson_title": "Looking beyond the label",
                "body": """
<h2>What do we mean by behaviour that challenges?</h2>
<p>Services often describe behaviour that challenges as actions that may hurt the person or others, damage property or limit the person's access to ordinary life. It is a description of behaviour, not a description of the person. Calling someone "challenging" or "naughty" labels them and hides the reasons for their distress.</p>
<p>Behaviour is usually a response to something. It may communicate:</p>
<ul>
<li><strong>Pain or illness:</strong> urinary tract infection, constipation, toothache, reflux, menstruation, injury or delirium.</li>
<li><strong>Communication needs:</strong> not being able to express a need, or not understanding what is happening.</li>
<li><strong>Fear or trauma:</strong> past experiences, feeling unsafe or being touched without consent.</li>
<li><strong>Environment:</strong> noise, overcrowding, heat, unfamiliar people, sudden change.</li>
<li><strong>Loss of control or choice:</strong> being rushed, having things done to you rather than with you.</li>
<li><strong>Boredom, loneliness or lack of meaningful activity.</strong></li>
<li><strong>Sensory differences, especially in autism, or dementia-related changes.</strong></li>
</ul>
<h2>Start with health and the person</h2>
<p>NICE guideline NG11 emphasises that behaviour that challenges is often a sign of unmet need and should be understood through a person-centred assessment. Always ask: could this be pain, illness or a side effect of medication? Has anything changed in the person's life or surroundings? When did the behaviour start, and what happened just before?</p>
<p><strong>Scenario:</strong> A man with a learning disability has started hitting out during morning personal care. He cannot tell you what is happening. Possible causes include pain, a new member of staff, being rushed or not understanding the task. Stop and make him safe; do not retaliate or restrain. Record when it happens, ask the team for a health check and discuss changes to the approach.</p>
""",
                "check": [
                    q("How should care staff understand behaviour that challenges?",
                      ["As a response to unmet needs, pain, communication difficulties or distress that needs understanding",
                       "As deliberate naughtiness that deserves consequences", "As a fixed part of the person's personality that cannot change",
                       "As something that only medication can address"], [0],
                      "Behaviour is communication. Understanding the function and underlying causes is the basis of positive behaviour support and NICE guidance."),
                    q("Which of these could be physical causes of changed behaviour? Select all that apply.",
                      ["A urinary tract infection", "Constipation or pain", "Toothache or dental infection", "Being deliberately manipulative"], [0, 1, 2],
                      "Infections, constipation, dental problems and pain are common physical causes. Viewing behaviour as manipulation is unhelpful and often wrong."),
                    q("A resident with dementia pushes your hand away during personal care. What is the safest first response?",
                      ["Pause the task, ensure safety, check for pain or fear and offer choice and reassurance",
                       "Hold their hands firmly and carry on", "Tell them off for being difficult", "Increase the speed so the task is over quickly"], [0],
                      "Pushing away can communicate pain, fear or non-consent. Pause, keep everyone safe, explore the reason and adjust your approach."),
                ],
            },
            {
                "title": "Module 2 Positive behaviour support and prevention",
                "image": "/files/42.jpg",
                "lesson_title": "Building a good life and reducing triggers",
                "body": """
<h2>What is positive behaviour support?</h2>
<p>Positive behaviour support (PBS) is a person-centred approach recommended by NICE for people with learning disabilities whose behaviour challenges. It aims to improve quality of life and reduce restrictive practice. It has three main layers:</p>
<ol>
<li><strong>Primary prevention:</strong> good support, communication, health care, choice, meaningful activities, positive relationships and a suitable environment.</li>
<li><strong>Secondary prevention:</strong> recognising early signs of distress and responding early with de-escalation.</li>
<li><strong>Reactive strategies:</strong> safe responses that protect everyone when distress escalates, planned in advance.</li>
</ol>
<h2>Practical prevention</h2>
<ul>
<li>Know the person: their routines, preferences, communication passport, triggers and what calms them.</li>
<li>Use accessible communication, give time to process and offer real choices.</li>
<li>Build a predictable environment where possible and warn the person before changes.</li>
<li>Offer meaningful activity and social contact.</li>
<li>Ask for a functional assessment or specialist PBS plan when patterns emerge.</li>
<li>Record behaviour objectively: what happened before, the behaviour and what followed. Avoid opinion and labels.</li>
</ul>
<p><strong>Scenario:</strong> A young adult becomes distressed and shouts during group activities in a busy lounge. Staff notice this happens when the television is loud and many people are talking. The team creates a quiet activity option, uses a visual schedule and offers a choice of where to sit. Incidents reduce.</p>
<p><strong>Reflection:</strong> Think of a person you support. What is one change to the environment or routine that could reduce distress?</p>
""",
                "check": [
                    q("What is the main aim of positive behaviour support?",
                      ["To improve the person's quality of life and meet their needs, reducing the need for restrictive practice",
                       "To make people comply with staff routines", "To punish unwanted behaviour fairly", "To replace all medication"], [0],
                      "PBS is proactive and person-centred. It builds quality of life and understanding rather than punishing people."),
                    q("Which of these are suitable de-escalation or prevention approaches? Select all that apply.",
                      ["Using a calm, quiet voice and giving simple choices", "Reducing noise and audience",
                       "Offering space and time", "Blocking all exits and threatening consequences"], [0, 1, 2],
                      "Calm communication, lower stimulation, space and time help prevent escalation. Blocking exits and threats increase fear and risk."),
                    q("True or false: Withholding food, drinks or activities as a consequence for behaviour is an acceptable part of positive behaviour support.",
                      ["True", "False"], [1],
                      "Withholding basic needs or activities as punishment is not acceptable. It is a form of deprivation and may be abusive."),
                ],
            },
            {
                "title": "Module 3 Responding safely, restraint and learning",
                "image": "/files/08.jpg",
                "lesson_title": "Law, safety and learning after an incident",
                "body": """
<h2>Responding when distress escalates</h2>
<p>Your first priority is safety for the person, other people and yourself. Keep your voice calm, use short sentences, reduce demands and give space if it is safe. Follow the person's behaviour support plan if there is one. Call for help early.</p>
<h2>Restrictive practice is a last resort</h2>
<p>Restrictive practice includes physical restraint, locking doors, removing belongings, using medication to control behaviour or restricting access. It is only lawful when it is:</p>
<ul>
<li>necessary to prevent serious harm;</li>
<li>proportionate to the risk;</li>
<li>the least restrictive option available at the time;</li>
<li>in line with the law (for example the Mental Capacity Act 2005 and, in care settings, authorisation for any deprivation of liberty) and your employer's policy.</li>
</ul>
<p>It must never be used for punishment, convenience or staff shortage. Certain holds, such as face-down prone restraint, carry a serious risk of death by restricting breathing and should be avoided unless there is no other option in an extreme emergency. Only staff trained in approved techniques may use physical intervention.</p>
<h2>After an incident</h2>
<p>Check the wellbeing of the person and offer first aid, reassure them and inform the appropriate people, such as the manager, family or advocate and GP. Record the facts promptly: what happened, who was present, what you did, any injuries and what followed. Report it through safeguarding and incident procedures. A post-incident review should identify lessons, update the support plan and provide support or debriefing for staff.</p>
<p><strong>Scenario:</strong> A colleague uses a face-down hold on a distressed resident to "calm him down". This is high risk. You should call for help, ensure the hold is ended as soon as it is safe, check the person's breathing and wellbeing, and report the incident to the manager immediately.</p>
""",
                "check": [
                    q("When may a restrictive intervention be used?",
                      ["Only as a last resort, when necessary and proportionate to prevent serious harm, and within the law and local policy",
                       "Whenever staff are short-staffed", "Whenever a person refuses a task", "To teach the person a lesson"], [0],
                      "Restrictive practice must be lawful, necessary, proportionate and the least restrictive option, with appropriate authorisation and review."),
                    q("Which actions are appropriate after a behavioural incident? Select all that apply.",
                      ["Check the person for injury and offer reassurance", "Record the facts objectively and report through the correct procedure",
                       "Review the support plan with the team", "Discard the records to protect staff"], [0, 1, 2],
                      "After an incident, check wellbeing, record and report factually, review the plan and support staff. Records should never be discarded."),
                    q("True or false: Face-down (prone) restraint is a low-risk technique that staff can use routinely.",
                      ["True", "False"], [1],
                      "Face-down restraint carries a serious risk of restricting breathing and causing death. It is not a routine technique and should be avoided."),
                ],
            },
        ],
        "final": [
            q("Which statement best matches a person-centred view of behaviour that challenges?",
              ["Behaviour is communication and usually reflects unmet needs, health problems or distress",
               "Behaviour is always a choice made to upset staff", "Behaviour is a fixed personality trait", "Behaviour should be ignored completely"], [0],
              "Behaviour that challenges is a sign to look for causes and unmet needs, not to blame the person."),
            q("Which of these could be an unmet need behind distressed behaviour? Select all that apply.",
              ["Pain or illness", "Not being understood", "Fear or trauma", "Being given too much choice"], [0, 1, 2],
              "Pain, communication barriers and fear or trauma are common causes. Choice tends to reduce distress when it is real and manageable."),
            q("What is the first step when someone's behaviour starts to escalate?",
              ["Keep everyone safe, stay calm and call for help early", "Raise your voice to regain control",
               "Grab the person to prevent them moving", "Clear the room by force"], [0],
              "Safety, calm communication and early help are the foundation of safe de-escalation."),
            q("True or false: Positive behaviour support focuses on improving quality of life as well as responding to incidents.",
              ["True", "False"], [0],
              "PBS is proactive. Good communication, health care, activity, choice and relationships reduce the need for reactive strategies."),
            q("Which of these should you record after a behavioural incident? Select all that apply.",
              ["What happened before, during and after", "What you saw and did, in objective language",
               "Any injuries and actions taken", "Your opinion that the person is attention seeking"], [0, 1, 2],
              "Records should be factual, objective and complete. Labels and opinions do not help and can be discriminatory."),
            q("When is restrictive practice lawful?",
              ["When it is necessary to prevent serious harm, proportionate, the least restrictive option and authorised under the law and policy",
               "Whenever staff decide it is needed", "Whenever the person refuses to cooperate", "When it saves time on a busy shift"], [0],
              "Restrictive practice is a last resort with strict legal and policy conditions. It must be necessary, proportionate, least restrictive and properly authorised."),
            q("What risk is most strongly associated with face-down restraint?",
              ["Restricted breathing and sudden death", "Improved behaviour", "Better sleep", "Reduced staff paperwork"], [0],
              "Prone restraint can restrict the airway and chest movement and is linked to deaths. It should be avoided."),
            q("A person lacks capacity to make a decision about their care. What does the Mental Capacity Act 2005 require?",
              ["Any decision must be made in their best interests, considering less restrictive options and their wishes and feelings",
               "Staff can decide anything without discussion", "Their family can always decide for them", "Nothing needs to be recorded"], [0],
              "Best interests decisions must consider the person's wishes, values, least restrictive option and consultation with appropriate people."),
            q("Which action is appropriate for staff after a serious incident?",
              ["Take part in a debrief, review the support plan and check the person's and staff wellbeing",
               "Refuse to write a statement", "Change the record to protect the team", "Ignore it because it is over"], [0],
              "Learning from incidents, updating plans and supporting everyone involved is essential for safe care."),
            q("Where can staff get specialist help for behaviour that challenges?",
              ["Through the person's GP, positive behaviour support team, learning disability or autism team and community specialists",
               "Only from the internet", "From other residents", "No specialist help exists"], [0],
              "GPs, community learning disability teams, psychology, speech and language therapy and intensive support teams can assess and support."),
        ],
    },
    {
        "slug": "communication-in-care",
        "image": "/files/53.jpg",
        "title": "Communication in Health and Social Care",
        "short": "Person-centred communication: understanding needs, accessible information, interpreters, supported decision-making and recording communication needs.",
        "overview": "This course explores the communication skills and adjustments that help people understand, be understood and make decisions about their care. It covers communication barriers, accessible formats, the Accessible Information Standard, professional interpreters and the Mental Capacity Act.",
        "audience": "All health and social care staff who communicate with people using services, including those supporting people with dementia, sensory loss, learning disabilities, autism, aphasia or limited English.",
        "prerequisites": "None.",
        "jurisdiction": "England (Accessible Information Standard and Care Act); UK-wide principles otherwise",
        "duration": 50,
        "tags": "communication, accessible information, Accessible Information Standard, decision making, non-accredited",
        "course_type": "Theory only, non-accredited; communication skills are assessed in the workplace",
        "review_date": "18 December 2026",
        "limitations": "This course does not replace speech and language therapy plans, individual communication passports, interpreter or advocate provision, or your employer's local policies. It is not a substitute for formal training in British Sign Language, Makaton, easy read production or accessible information implementation. Communication needs must always be met by the competent people and services responsible.",
        "objectives": [
            "Identify common communication barriers and adapt your communication to meet individual needs.",
            "Explain the Accessible Information Standard and how to use accessible formats, interpreters and communication support.",
            "Apply the Mental Capacity Act's communication requirements and record communication needs accurately.",
        ],
        "sources": ["nhs_ais", "nhs_ais_guidance", "mca_2005", "care_cert_2025", "equality_act", "ehrc_social_care"],
        "modules": [
            {
                "title": "Module 1 Communication as a two-way process",
                "image": "/files/41.jpg",
                "lesson_title": "Barriers, skills and checking understanding",
                "body": """
<h2>More than words</h2>
<p>Communication is how people share information, needs, choices and feelings. It involves speaking, listening, tone, facial expression, body language, touch, pictures, signs, gestures and writing. In care, communication also depends on trust, time and power. The person may be unwell, frightened, in pain or unsure whether they can refuse.</p>
<h2>Common barriers</h2>
<ul>
<li>Sensory loss: hearing or sight difficulties, without glasses or hearing aids.</li>
<li>Conditions affecting speech or language: stroke, aphasia, dementia, Parkinson's, motor neurone disease.</li>
<li>Learning disability or autism: differences in processing, literal understanding, sensory overload, need for routine.</li>
<li>Distress, pain, delirium or mental ill health.</li>
<li>Language: English may not be the person's first language.</li>
<li>Environment: noise, poor lighting, lack of privacy, feeling rushed.</li>
</ul>
<h2>Good communication skills</h2>
<p>Get the person's attention and face them. Check their hearing aid, glasses and communication aids. Speak clearly at a normal volume unless they ask otherwise. Use simple sentences and open questions. Allow time to respond. Do not finish sentences for them. Use pictures, objects, a communication passport or the person's preferred method. Check understanding by asking them to tell you in their own words or show you.</p>
<p><strong>Scenario:</strong> A person with dementia asks for their late husband repeatedly. Arguing with them or telling them he is dead may cause fresh grief. Respond to the feeling behind the question, reassure them, offer a comforting activity or look at a photo together, and focus on what they need now.</p>
""",
                "check": [
                    q("What is the best way to check that a person has understood what you said?",
                      ["Ask them to explain in their own words or show you what they will do", "Assume they understood because they nodded once",
                       "Speak more loudly and repeat the same words", "Ask a family member to confirm"], [0],
                      "Checking understanding, sometimes called teach-back, shows whether the message was received correctly."),
                    q("Which of these can be communication barriers? Select all that apply.",
                      ["Hearing loss without a working hearing aid", "Pain or delirium", "A noisy ward or busy room",
                       "A worker who uses clear, simple sentences"], [0, 1, 2],
                      "Sensory loss, illness, distress and noise all create barriers. Clear simple language helps communication."),
                    q("A resident with dementia repeatedly asks where their late wife is. What is the most helpful approach?",
                      ["Respond calmly to the feeling, reassure them and offer comfort or a distraction without arguing",
                       "Tell them firmly that she is dead and they must stop asking", "Ignore them until they stop", "Tell them she is coming tomorrow"], [0],
                      "Arguing or giving false promises is unhelpful. Respond to the emotion, reassure and redirect gently."),
                ],
            },
            {
                "title": "Module 2 Accessible information and communication support",
                "image": "/files/33.jpg",
                "lesson_title": "Matching information to need",
                "body": """
<h2>The Accessible Information Standard</h2>
<p>In England, the NHS Accessible Information Standard tells health and adult social care providers how to meet the information and communication needs of disabled people and people with sensory loss. The standard was updated in 2025. Providers should follow five steps:</p>
<ol>
<li><strong>Identify</strong> the person's information and communication needs.</li>
<li><strong>Record</strong> those needs in a clear and consistent way.</li>
<li><strong>Flag</strong> them prominently in the person's record so staff can see them.</li>
<li><strong>Share</strong> them with other providers as appropriate and with the person's consent.</li>
<li><strong>Meet</strong> them, for example by providing information in easy read, large print, braille, audio, BSL or other formats, and by providing communication support.</li>
</ol>
<h2>Reasonable adjustments</h2>
<p>The Equality Act 2010 requires care providers to make reasonable adjustments for disabled people. This can include longer appointments, quiet spaces, accessible buildings, written information in plain language, hearing loops and communication aids. Ask the person how they prefer to communicate and record the answer. Do not assume a need from a diagnosis.</p>
<h2>Professional interpreters</h2>
<p>When a person's English is not sufficient for important conversations, use a professional interpreter, not a family member, friend or child. Family members may filter or change information, and using children is inappropriate. For British Sign Language, use a registered BSL interpreter. For consent, safeguarding and complex decisions, professional interpreting is essential. Speak to the person, not the interpreter, and allow time.</p>
<p><strong>Scenario:</strong> A deaf man needs to discuss his care plan. His daughter offers to interpret. Thank her but explain that a professional BSL interpreter is needed for an accurate and independent conversation, and book one through the local interpreting service.</p>
""",
                "check": [
                    q("What is the aim of the Accessible Information Standard?",
                      ["To make sure people with disabilities and sensory loss can access information and communication support they can understand and use",
                       "To require all information to be in English only", "To reduce the number of appointments", "To replace face-to-face communication"], [0],
                      "The standard requires providers to identify, record, flag, share (with consent) and meet information and communication needs."),
                    q("Which of these are accessible information formats? Select all that apply.",
                      ["Easy read with pictures", "Large print", "British Sign Language video", "A dense leaflet in small print with no pictures"], [0, 1, 2],
                      "Easy read, large print and BSL are accessible formats. Dense small print is not."),
                    q("A relative offers to interpret for a safeguarding conversation. What should you do?",
                      ["Politely decline and use a professional, independent interpreter", "Accept, because it is quicker",
                       "Ask a child in the family to interpret", "Cancel the conversation without explanation"], [0],
                      "Safeguarding and consent conversations need accurate, independent interpreting. Family members, especially children, should not be used."),
                ],
            },
            {
                "title": "Module 3 Supported decision-making and recording needs",
                "image": "/files/15.jpg",
                "lesson_title": "Communication, capacity and records",
                "body": """
<h2>The Mental Capacity Act and communication</h2>
<p>Under the Mental Capacity Act 2005, a person must be assumed to have capacity unless proved otherwise. Before deciding that someone lacks capacity for a particular decision, you must take all practicable steps to help them make it. This includes providing information in an accessible way, using the person's preferred communication method, choosing the best time and place, and involving an advocate or interpreter if needed.</p>
<p>Capacity is decision-specific and time-specific. A person may lack capacity to make a complex financial decision but have capacity to choose what to eat. Making an unwise decision does not mean a person lacks capacity.</p>
<h2>Recording communication needs</h2>
<p>Record communication needs clearly in the care record or communication passport. Include what helps, what does not, how the person expresses pain or consent, and who to contact for support. Update the record when things change. Share the information only with people who need it for the person's care.</p>
<h2>When communication breaks down</h2>
<p>If you cannot understand what a person is telling you or they cannot understand you, stop and try another way. Ask a colleague who knows the person, use a communication aid, show objects or pictures, and allow more time. If there is a risk to safety or the person cannot make their needs known, escalate to the manager, GP, speech and language therapist or safeguarding team.</p>
<p><strong>Scenario:</strong> A woman with a learning disability says "no" repeatedly before a blood test but reaches out her arm. Her communication passport says she uses a "yes/no" board and becomes distressed with strangers. You use the board, involve a familiar support worker and give her time. She indicates she wants the test but is frightened of the needle. Reasonable adjustments are agreed.</p>
<p><strong>Reflection:</strong> Think of a person you support and write one sentence about how they communicate pain.</p>
""",
                "check": [
                    q("Before concluding that a person lacks capacity, what must you do?",
                      ["Take all practicable steps to support them to make the decision, including accessible communication",
                       "Ask a family member to decide", "Wait until they agree with staff", "Check their diagnosis only"], [0],
                      "The Mental Capacity Act requires all practicable steps to help the person make the specific decision, including communication support."),
                    q("True or false: A person who makes an unwise decision automatically lacks capacity.",
                      ["True", "False"], [1],
                      "People have the right to make unwise decisions. Capacity is assessed for the specific decision at the specific time."),
                    q("Which of these are good communication practice? Select all that apply.",
                      ["Using open questions and allowing time to answer", "Checking understanding",
                       "Recording the person's preferred communication method", "Talking about the person to their relative as if they are not there"], [0, 1, 2],
                      "Involving the person, checking understanding and recording preferences are good practice. Talking over the person is disrespectful and excludes them."),
                ],
            },
        ],
        "final": [
            q("Why is communication described as a two-way process?",
              ["It involves both sharing information and checking that the other person has understood it",
               "Only the speaker's words matter", "It only works if both people speak English", "It is only needed in meetings"], [0],
              "Communication requires listening, feedback and checking understanding, not just speaking."),
            q("Which of these are common communication barriers? Select all that apply.",
              ["Untreated hearing loss", "Delirium or pain", "Background noise", "A familiar support worker"], [0, 1, 2],
              "Sensory loss, illness, distress and noise create barriers. Familiar, trusted people can support communication."),
            q("What should you check before communicating with a person with hearing loss?",
              ["That their hearing aid is working and switched on, and that you have their attention",
               "That they can read lips perfectly", "That they are sitting in a dark room", "That you shout from another room"], [0],
              "Check hearing aids, reduce background noise, get attention and face the person. Do not assume lipreading or shout."),
            q("How can you check understanding after explaining a care task?",
              ["Ask the person to repeat it in their own words or show you", "Ask them if they understand and accept yes",
               "Give them a leaflet", "Ask a colleague if it was clear"], [0],
              "Teach-back or demonstration shows whether the person understands. A simple yes can hide confusion."),
            q("True or false: The Accessible Information Standard applies to NHS and adult social care providers in England.",
              ["True", "False"], [0],
              "The standard is for NHS and adult social care providers in England. It requires identifying, recording, flagging, sharing and meeting needs."),
            q("Which of these are accessible communication formats or support? Select all that apply.",
              ["Easy read", "Braille", "Registered BSL interpreter", "Technical jargon explained only to staff"], [0, 1, 2],
              "Easy read, braille and BSL interpreting are accessible. Jargon excludes people."),
            q("Why should professional interpreters be used for important conversations instead of family members?",
              ["They provide accurate, impartial communication and protect the person's rights and privacy",
               "They are always free", "Family members are not allowed in care settings", "Children translate more accurately"], [0],
              "Professional interpreters reduce errors and conflicts of interest. Family interpreters may filter information or feel pressured."),
            q("What does the Mental Capacity Act 2005 require you to do before deciding someone lacks capacity?",
              ["Take all practicable steps to help them make the decision, including communication support",
               "Consult a doctor first in every case", "Check whether they have made unwise choices in the past", "Ask their next of kin to agree"], [0],
              "You must support the person to make the specific decision before considering a best interests decision."),
            q("Which statement about capacity is correct?",
              ["Capacity is decision-specific and time-specific", "Once a person lacks capacity, they lack it for all decisions forever",
               "A person with dementia automatically lacks capacity", "Only psychiatrists can assess capacity"], [0],
              "Capacity is assessed for a specific decision at a specific time. Diagnosis alone never decides capacity."),
            q("A person's communication needs change after a stroke. What should you do?",
              ["Update their communication record and plan, and seek speech and language therapy advice",
               "Keep using the old approach so they get used to it", "Stop communicating with them until they recover",
               "Ask their family to decide what they want"], [0],
              "Communication needs change. Update records, adapt the approach and involve speech and language therapy."),
        ],
    },
]
