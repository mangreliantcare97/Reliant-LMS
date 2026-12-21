def q(text, opts, ans, fb):
    return {"q": text, "opts": opts, "ans": ans, "fb": fb}


COURSES = [
    {
        "slug": "dignity-in-care",
        "image": "/files/09.jpg",
        "title": "Dignity and Respect in Care",
        "short": "What dignity looks like in everyday care: privacy, choice, consent, respectful communication and challenging poor practice.",
        "overview": "This course explores dignity and respect as practical, everyday behaviours in health and social care. It covers privacy in personal care, autonomy and consent, respectful communication, inclusion and how to challenge practice that undermines dignity.",
        "audience": "All health and social care staff, including care assistants, support workers, activity staff, volunteers and managers.",
        "prerequisites": "None.",
        "jurisdiction": "England (CQC Regulation 10; UK-wide human rights and care principles)",
        "duration": 40,
        "tags": "dignity, respect, privacy, person-centred care, non-accredited",
        "course_type": "Theory only, non-accredited; local policy and supervised practice apply",
        "review_date": "18 December 2026",
        "limitations": "This course supports dignified practice but does not replace your employer's policies, practical moving and handling, infection prevention or personal care training, or individual care plans. It does not cover specialist therapeutic approaches. Regulation 10 of the Health and Social Care Act 2008 (Regulated Activities) Regulations 2014 requires providers in England to treat people with dignity and respect; this course does not guarantee compliance.",
        "objectives": [
            "Describe what dignity and respect mean in everyday care practice.",
            "Protect privacy, promote autonomy and obtain consent during personal and intimate care.",
            "Challenge behaviour that undermines dignity and escalate concerns appropriately.",
        ],
        "sources": ["cqc_reg10", "care_cert_2025", "care_act_2014", "care_act_guidance", "mca_2005", "equality_act"],
        "modules": [
            {
                "title": "Module 1 What dignity looks like in practice",
                "image": "/files/53.jpg",
                "lesson_title": "Respect, choice and the small things that matter",
                "body": """
<h2>Dignity is more than a value statement</h2>
<p>Dignity means recognising that every person has worth and deserves respect. In practice it shows in how you speak, how you touch, how you listen and how much control the person has over their own life. Respect means treating people as individuals, not as tasks or diagnoses.</p>
<p>CQC Regulation 10 requires care providers in England to treat people with dignity and respect. The Care Act 2014 puts individual wellbeing and the person's wishes at the centre of care and support.</p>
<h2>Everyday dignity</h2>
<ul>
<li><strong>Choice:</strong> offering real options in what to wear, eat, when to get up and how care is given.</li>
<li><strong>Privacy:</strong> knocking before entering, closing doors and curtains, covering the body, keeping conversations private.</li>
<li><strong>Communication:</strong> using the person's preferred name, introducing yourself, explaining what you are doing and why, and not using pet names such as "love" or "darling" unless the person invites it.</li>
<li><strong>Independence:</strong> supporting people to do what they can for themselves rather than taking over.</li>
<li><strong>Inclusion:</strong> respecting culture, religion, relationships, sexuality, gender identity and personal history.</li>
<li><strong>Staff conduct:</strong> not talking over people, not using baby talk, not discussing people in public areas, not making jokes at their expense.</li>
</ul>
<p><strong>Scenario:</strong> A resident chooses to wear a bright green top with orange trousers. A colleague says it looks silly and suggests you choose a matching outfit for her. You should support the resident's choice. Her clothes are her decision, and dignity includes the right to make choices others might not make.</p>
<p><strong>Reflection:</strong> Think of a recent shift. What did you do that helped someone feel respected? What could you do differently tomorrow?</p>
""",
                "check": [
                    q("Which response best shows dignity when supporting a resident to get dressed?",
                      ["Offer a choice of clothes and support them to dress in the way they prefer",
                       "Choose an outfit that matches and dress them quickly", "Use a pet name to make them smile",
                       "Tell them their choice of clothes is inappropriate"], [0],
                      "Dignity means respecting the person's choices and supporting them to stay in control of their own care."),
                    q("Which behaviours can undermine a resident's dignity? Select all that apply.",
                      ["Talking over the resident to a colleague during personal care", "Using pet names the resident dislikes",
                       "Discussing the resident's care in a busy public area", "Knocking before entering a bedroom"], [0, 1, 2],
                      "Talking over someone, unwanted pet names and public discussion are disrespectful. Knocking first protects privacy and dignity."),
                    q("A resident wants to wear an outfit that does not match. What should you do?",
                      ["Respect their choice and support them to wear it", "Lay out a matching outfit instead",
                       "Tell them other people will laugh", "Ask their family to choose for them"], [0],
                      "Personal choice is part of dignity. Staff should not impose their own taste on the people they support."),
                ],
            },
            {
                "title": "Module 2 Privacy, autonomy and intimate care",
                "image": "/files/04.jpg",
                "lesson_title": "Consent and privacy in personal care",
                "body": """
<h2>Preparing for personal care</h2>
<p>Personal and intimate care can make people feel vulnerable. Before you start:</p>
<ol>
<li>Knock, wait for a reply and introduce yourself.</li>
<li>Explain what you are going to do and why, in a way the person understands.</li>
<li>Check consent. If the person says no or pulls away, stop, check what is wrong and try another way.</li>
<li>Close doors and curtains and uncover only the part of the body you are working on.</li>
<li>Keep the person covered where possible and keep them warm.</li>
<li>Support them to wash or dress themselves as far as they can.</li>
</ol>
<h2>Consent and mental capacity</h2>
<p>Adults with capacity have the right to accept or refuse care, even if their choice seems unwise. Under the Mental Capacity Act 2005, you must take all practicable steps to support a person to make the decision. If they cannot make it, act in their best interests, considering their past and present wishes, using the least restrictive option and consulting the right people.</p>
<h2>When someone refuses care</h2>
<p>Refusal is information. Explore why: pain, fear, embarrassment, culture, a preference for a particular gender of carer, or misunderstanding. Offer alternatives such as a shower instead of a bath, a different time, or a familiar carer. Record the refusal and your actions, and discuss with your manager or care team. Never force personal care unless there is an emergency or a lawful best interests decision, and even then use the least restrictive approach.</p>
<p><strong>Scenario:</strong> A resident has declined a bath for three days. She says she is fine. You should talk with her, check for pain or fear, offer other ways to keep clean, check whether she has capacity for the decision, record the conversation and raise it with the nurse or manager. Do not force her into the bath.</p>
""",
                "check": [
                    q("What should you do before starting personal care?",
                      ["Knock, explain what you are going to do, check consent and ensure privacy", "Start quickly to save time",
                       "Leave the door open so colleagues can help", "Ask a colleague to hold the person still"], [0],
                      "Explain, check consent and protect privacy before personal care. Preparation is part of safe, dignified practice."),
                    q("Which actions help protect a person's privacy during care? Select all that apply.",
                      ["Closing curtains and doors", "Covering parts of the body not being cared for",
                       "Knocking and waiting before entering", "Discussing their care in a public corridor"], [0, 1, 2],
                      "Closing doors, covering the body and knocking protect privacy. Public discussion breaches confidentiality and dignity."),
                    q("A resident with capacity repeatedly declines a bath. What is the best response?",
                      ["Explore the reasons, offer alternatives, check capacity for the decision and record the discussion",
                       "Insist that the bath is for her own good", "Force her into the bath quickly", "Ignore the refusal and do nothing else"], [0],
                      "Refusal should be explored and respected. Offer alternatives and escalate with the team, but never use force without a lawful basis."),
                ],
            },
            {
                "title": "Module 3 Respect, inclusion and speaking up",
                "image": "/files/48.jpg",
                "lesson_title": "Challenging poor practice and promoting respect",
                "body": """
<h2>Respect for identity and difference</h2>
<p>Dignity includes respect for a person's culture, religion or belief, race, disability, sexual orientation and gender identity. Ask people about their preferences and needs rather than assuming. Examples include diet and fasting, prayer times, dress, personal care preferences, the gender of carers, and how someone likes to be addressed.</p>
<p>People who are LGBTQ+ may have experienced discrimination and may worry about how staff will treat them or their relationships. Treat partners and families with the same respect you give anyone else, according to the person's wishes. People with dementia, learning disabilities or communication needs must be given time, accessible information and support to express their wishes.</p>
<h2>Compassion and small kindnesses</h2>
<p>Compassion is not just a feeling; it is shown in behaviour. Being kind, patient, honest and reliable matters. Remember the person's history, hobbies and relationships. A short friendly conversation can matter as much as a clinical task.</p>
<h2>Challenging poor practice</h2>
<p>If you see or hear something that undermines dignity, such as a colleague using a harsh tone, ridiculing someone, ignoring a reasonable request or discussing private information in public, act. If it is safe, speak calmly and privately to the colleague and support the person. Report the concern through your manager, safeguarding or whistleblowing route. Dignity breaches can be abuse or neglect and must be taken seriously.</p>
<p><strong>Scenario:</strong> You hear a colleague repeatedly call residents "sweetie" after they have asked not to be called that. You should speak with your colleague privately, explain why it matters and mention it to the manager if it continues. Support the residents to have their wishes heard and recorded.</p>
<p><strong>Reflection:</strong> What is one dignity issue in your workplace that you find hard to raise, and who could support you to raise it?</p>
""",
                "check": [
                    q("You hear a colleague repeatedly use pet names that a resident has asked them not to use. What should you do?",
                      ["Speak to your colleague privately and, if it continues, report it to your manager so the resident's wishes are respected",
                       "Ignore it because it is only a nickname", "Tell the resident to accept it", "Shout at your colleague in front of the resident"], [0],
                      "Respect the resident's request, raise the issue calmly and escalate if needed. Public confrontation can embarrass the resident."),
                    q("True or false: Dignity only matters during personal care.",
                      ["True", "False"], [1],
                      "Dignity applies to every interaction: communication, meals, activities, decision-making, visiting and end-of-life care."),
                    q("A resident has capacity, but her family wants to make all decisions for her. What should you do?",
                      ["Support the resident to make her own decisions, explain this sensitively and involve an advocate if needed",
                       "Let the family decide because they know best", "Ask the family to speak for her at meetings", "Tell the resident she must agree with her family"], [0],
                      "Adults with capacity have the right to make their own decisions. Families can contribute but cannot override the person's wishes."),
                ],
            },
        ],
        "final": [
            q("What does dignity mean in care practice?",
              ["Recognising each person's worth and respecting their choices, privacy, identity and independence",
               "Doing things quickly for people", "Making decisions for people to protect them", "Using friendly pet names with everyone"], [0],
              "Dignity is shown through respect for the person's autonomy, privacy, identity and individual preferences."),
            q("Which actions support a person's dignity during personal care? Select all that apply.",
              ["Explaining what you will do and why", "Closing doors and curtains", "Checking consent before touching",
               "Uncovering the whole body at once for speed"], [0, 1, 2],
              "Explanation, privacy and consent are essential. Exposing the whole body unnecessarily undermines dignity."),
            q("What is the CQC regulation that requires care providers in England to treat people with dignity and respect?",
              ["Regulation 10", "Regulation 14", "Regulation 18", "Regulation 12"], [0],
              "Regulation 10 of the Regulated Activities Regulations 2014 is about dignity and respect."),
            q("True or false: A capable adult may refuse a bath even if staff think they should have one.",
              ["True", "False"], [0],
              "Adults with capacity can refuse care. Staff should explore reasons, offer alternatives and record the refusal."),
            q("What is the best approach when a person refuses personal care?",
              ["Explore reasons, offer alternatives, assess capacity if needed and record and escalate the discussion",
               "Force them to accept the care", "Ignore the refusal and walk away", "Tell their family to make them agree"], [0],
              "Refusal is communication. Explore, offer alternatives and work with the team. Never force care without a lawful basis."),
            q("Why is using a person's preferred name important?",
              ["It shows respect and recognises them as an individual", "It saves time", "It is the same as using a nickname", "It makes staff feel friendly"], [0],
              "Names are part of identity and respect. Ask what the person wants to be called and use it."),
            q("Which of these are examples of dignity in communication? Select all that apply.",
              ["Introducing yourself and explaining what you are doing", "Speaking directly to the person rather than over them",
                       "Using accessible communication methods", "Talking about the person's care to colleagues in the corridor"], [0, 1, 2],
              "Introductions, direct communication and accessibility show respect. Public discussion breaches privacy."),
            q("A resident's washing routine does not fit the care home's usual schedule. What should staff consider?",
              ["The resident's preferences, routine and right to choose, and whether reasonable adjustment is possible",
               "The staff rota only", "What is easiest for the laundry", "What other residents do"], [0],
              "Dignity and person-centred care mean accommodating individual routines and preferences where reasonably possible."),
            q("You see a colleague mocking a resident's memory problems. What should you do?",
              ["Ensure the resident is supported, challenge or report the behaviour through the proper route and record what happened",
               "Join in so the colleague does not feel singled out", "Ignore it, as it was only a joke", "Tell other residents about it"], [0],
              "Mocking a person is humiliating and may be abuse. Intervene safely, support the person and report the concern."),
            q("How can staff promote dignity at the end of life?",
              ["Respect the person's wishes and beliefs, provide privacy and comfort, and support those important to them",
               "Keep the person isolated to avoid disturbance", "Limit visitors at all times", "Stop talking to the person"], [0],
              "End-of-life dignity includes respecting wishes, beliefs and relationships, privacy, comfort and compassionate communication."),
        ],
    },
    {
        "slug": "equality-diversity-rights",
        "image": "/files/32.jpg",
        "title": "Equality, Diversity and Human Rights in Care",
        "short": "The Equality Act 2010, protected characteristics, reasonable adjustments, human rights and inclusive practice in health and social care.",
        "overview": "This course introduces equality, diversity and human rights law and how it applies in everyday care. It explains the protected characteristics, discrimination, reasonable adjustments, the Human Rights Act and inclusive practice, with practical scenarios for care settings.",
        "audience": "All health and social care staff, volunteers, students and managers.",
        "prerequisites": "None.",
        "jurisdiction": "England (Equality Act 2010 and Human Rights Act 1998 apply across Great Britain and the UK respectively, with differences in Wales, Scotland and Northern Ireland)",
        "duration": 50,
        "tags": "equality, diversity, human rights, Equality Act 2010, inclusive care, non-accredited",
        "course_type": "Theory only, non-accredited; not legal advice",
        "review_date": "18 December 2026",
        "limitations": "This course is general awareness training, not legal advice. It does not cover every provision of the Equality Act 2010 or the Human Rights Act 1998 and does not replace your employer's equality, diversity and inclusion policy, legal advice or specialist training. The Public Sector Equality Duty applies to public authorities and bodies carrying out public functions; it does not apply in the same way to every private care provider. Complex cases should be referred to your manager or equality lead.",
        "objectives": [
            "Identify the nine protected characteristics and forms of unlawful discrimination.",
            "Explain reasonable adjustments and apply inclusive practice to diverse care needs.",
            "Describe the relevance of the Human Rights Act 1998 and the Public Sector Equality Duty to care.",
            "Respond appropriately to discrimination and bias in the workplace.",
        ],
        "sources": ["equality_act", "ehrc_code_2026", "ehrc_social_care", "ehrc_psed", "hra_1998", "nhs_ais", "cqc_equality", "care_act_2014"],
        "modules": [
            {
                "title": "Module 1 Equality law and protected characteristics",
                "image": "/files/11.jpg",
                "lesson_title": "The Equality Act 2010 in care",
                "body": """
<h2>What the Equality Act protects</h2>
<p>The Equality Act 2010 protects people from discrimination in employment, the provision of services, housing and public functions. In a care setting it applies both to the people you support and to staff. There are nine protected characteristics:</p>
<ol>
<li>Age</li>
<li>Disability</li>
<li>Gender reassignment</li>
<li>Marriage and civil partnership</li>
<li>Pregnancy and maternity</li>
<li>Race</li>
<li>Religion or belief</li>
<li>Sex</li>
<li>Sexual orientation</li>
</ol>
<h2>Types of discrimination</h2>
<ul>
<li><strong>Direct discrimination:</strong> treating someone less favourably because of a protected characteristic.</li>
<li><strong>Indirect discrimination:</strong> a rule or practice that applies to everyone but disadvantages people with a particular characteristic, unless it can be objectively justified.</li>
<li><strong>Harassment:</strong> unwanted behaviour related to a protected characteristic that violates dignity or creates an intimidating, hostile, degrading, humiliating or offensive environment.</li>
<li><strong>Victimisation:</strong> treating someone badly because they made or supported a complaint about discrimination.</li>
</ul>
<h2>Reasonable adjustments</h2>
<p>Employers and service providers have a duty to make reasonable adjustments for disabled people. This can include changing how a service is provided, adapting premises or equipment, providing extra support or information in accessible formats. The duty is anticipatory for service providers: they should think ahead about what disabled people may need, not wait for someone to ask.</p>
<p><strong>Scenario:</strong> A care home's staff training policy says nobody can attend training unless they can climb two flights of stairs. A care assistant with a mobility impairment is excluded from promotion. Unless the rule can be justified and no reasonable adjustment is possible, this may be indirect discrimination. The employer should consider a ground-floor room or online training as a reasonable adjustment.</p>
""",
                "check": [
                    q("How many protected characteristics are listed in the Equality Act 2010?",
                      ["Nine", "Five", "Seven", "Twelve"], [0],
                      "There are nine protected characteristics under the Equality Act 2010."),
                    q("Which of these are protected characteristics? Select all that apply.",
                      ["Disability", "Religion or belief", "Sexual orientation", "Having a criminal record"], [0, 1, 2],
                      "Disability, religion or belief and sexual orientation are protected. A criminal record is not a protected characteristic under the Act."),
                    q("A woman is refused promotion because she is pregnant. What type of discrimination is this?",
                      ["Direct discrimination", "Indirect discrimination", "No discrimination because of health and safety", "Reasonable adjustment"], [0],
                      "Treating someone less favourably because of pregnancy or maternity is direct discrimination."),
                ],
            },
            {
                "title": "Module 2 Human rights and inclusive practice",
                "image": "/files/33.jpg",
                "lesson_title": "Rights, difference and good care",
                "body": """
<h2>The Human Rights Act 1998</h2>
<p>The Human Rights Act gives effect in UK law to the European Convention on Human Rights. Public authorities, including NHS bodies and local authorities, must act compatibly with Convention rights, and courts must take the Act into account. Rights relevant to care include:</p>
<ul>
<li>the right to life (Article 2);</li>
<li>freedom from torture and inhuman or degrading treatment (Article 3);</li>
<li>the right to liberty and security (Article 5);</li>
<li>the right to a fair trial (Article 6);</li>
<li>respect for private and family life, home and correspondence (Article 8);</li>
<li>freedom of thought, conscience and religion (Article 9);</li>
<li>freedom of expression (Article 10);</li>
<li>the right not to be discriminated against in the enjoyment of these rights (Article 14).</li>
</ul>
<p>Some rights are absolute, such as freedom from torture and inhuman or degrading treatment. Others are limited and can be restricted by law when necessary and proportionate, for example to protect the rights of others or public safety. Care decisions should respect rights, dignity and the person's individual circumstances.</p>
<h2>Inclusive practice</h2>
<ul>
<li>Ask about preferences and needs rather than making assumptions based on age, disability, ethnicity, faith or appearance.</li>
<li>Respect diet, fasting, prayer, dress, festivals and end-of-life wishes.</li>
<li>Provide accessible information and communication support, including the Accessible Information Standard in England.</li>
<li>Treat LGBTQ+ people and their relationships with respect; do not assume sexuality or gender identity.</li>
<li>Support people with dementia or learning disabilities to express their views and make choices.</li>
<li>Challenge stereotypes and exclusion, including exclusion from activities or decisions.</li>
</ul>
<p><strong>Scenario:</strong> A Muslim resident says he intends to fast during Ramadan. You should discuss his wishes and health needs with him, the nurse and the GP, support safe arrangements if fasting is appropriate, and avoid assuming he must or must not fast. Choices about faith belong to the resident.</p>
""",
                "check": [
                    q("Which statement about Human Rights Act 1998 rights is correct?",
                      ["Some rights are absolute, while others can be limited by law when necessary and proportionate",
                       "All rights are absolute in every circumstance", "The Act only applies to prisoners",
                       "The Act replaced the Equality Act 2010"], [0],
                      "Article 3 rights such as freedom from torture and inhuman treatment are absolute. Many other rights are qualified and can be restricted when lawful, necessary and proportionate."),
                    q("Which of these are inclusive care practices? Select all that apply.",
                      ["Asking the person about their cultural or religious needs", "Providing an interpreter when needed",
                       "Making reasonable adjustments for a disability", "Assuming an older person cannot make decisions about their care"], [0, 1, 2],
                      "Ask, adapt, interpret and adjust. Assumptions based on age are discriminatory and poor practice."),
                    q("A gay resident wants his partner involved in his care planning, but his family objects. What should you do?",
                      ["Respect the resident's wishes, include his partner as he asks and address the family politely",
                       "Exclude the partner because the family objects", "Tell the family that the partner must leave",
                       "Ask the resident to hide his relationship"], [0],
                      "The resident's right to private and family life and his choices should be respected. His partner should be treated with the same respect as any other relative."),
                ],
            },
            {
                "title": "Module 3 Challenging discrimination and the PSED",
                "image": "/files/42.jpg",
                "lesson_title": "Speaking up, public duties and fairness at work",
                "body": """
<h2>Recognising and challenging discrimination</h2>
<p>Discrimination can be obvious, such as a racist comment, or subtle, such as repeated microaggressions, excluding someone from activities, or applying rules more harshly to some people. If you witness discrimination:</p>
<ol>
<li>Make the person safe and check their wellbeing.</li>
<li>Do not argue in front of the person if that would distress them further.</li>
<li>Record what happened factually.</li>
<li>Raise it with your manager or the safeguarding lead, and use the complaints or whistleblowing process if needed.</li>
<li>Follow your employer's policies on bullying, harassment and discrimination.</li>
</ol>
<h2>The Public Sector Equality Duty</h2>
<p>The Public Sector Equality Duty (PSED) applies to public authorities and organisations carrying out public functions. It requires them, when making decisions, to have due regard to the need to:</p>
<ul>
<li>eliminate unlawful discrimination, harassment and victimisation;</li>
<li>advance equality of opportunity between people who share a protected characteristic and those who do not;</li>
<li>foster good relations between people who share a protected characteristic and those who do not.</li>
</ul>
<p>This means equality should be considered at the start of policy and service decisions, not treated as an afterthought. Private care providers are not subject to the PSED in the same way, but CQC and funders expect equality and human rights to be built into care.</p>
<h2>Fairness at work and the Accessible Information Standard</h2>
<p>Equality at work means fair recruitment, promotion, pay and reasonable adjustments, and a workplace free from harassment. The Accessible Information Standard in England requires NHS and adult social care providers to meet the accessible information and communication needs of disabled people. The Equality and Human Rights Commission has set out the equality and human rights requirements for adult social care.</p>
<p><strong>Scenario:</strong> A colleague makes a racist remark to a care worker. You should support the colleague, record what was said and report it. Racist harassment is serious and may amount to unlawful discrimination and misconduct.</p>
<p><strong>Reflection:</strong> What does your equality and diversity policy say, and where can you find it?</p>
""",
                "check": [
                    q("You hear a colleague make a racist remark to a resident. What should you do?",
                      ["Make sure the resident is safe, support them, record the facts and report it through the proper procedure",
                       "Ignore it because you are not a manager", "Laugh so the resident does not feel singled out",
                       "Confront the colleague in front of the resident"], [0],
                      "Racist remarks are harassment and a safeguarding concern. Protect the person, record and report promptly."),
                    q("Which of these could be a reasonable adjustment for a disabled worker? Select all that apply.",
                      ["Flexible working hours", "Adapted equipment", "Providing instructions in an accessible format",
                       "Lowering the standard of care required"], [0, 1, 2],
                      "Reasonable adjustments remove barriers so the person can do the job. They never mean lowering standards of safe care."),
                    q("True or false: The Public Sector Equality Duty requires public authorities to have due regard to equality when making decisions.",
                      ["True", "False"], [0],
                      "The PSED requires public authorities to have due regard to eliminating discrimination, advancing equality of opportunity and fostering good relations."),
                ],
            },
        ],
        "final": [
            q("Which law protects people from discrimination in care services and employment in Great Britain?",
              ["The Equality Act 2010", "The Data Protection Act 2018", "The Care Act 2014", "The Health and Safety at Work etc. Act 1974"], [0],
              "The Equality Act 2010 consolidates discrimination law and defines the protected characteristics."),
            q("Which of these are protected characteristics under the Equality Act 2010? Select all that apply.",
              ["Age", "Race", "Sex", "Having a disability"], [0, 1, 2, 3],
              "Age, race, sex and disability are all protected characteristics."),
            q("What is indirect discrimination?",
              ["A rule or practice that applies to everyone but disadvantages people with a particular protected characteristic, without objective justification",
               "Treating someone less favourably because of their age", "Making reasonable adjustments", "Calling someone a disrespectful name"], [0],
              "Indirect discrimination arises from neutral rules or practices that disproportionately disadvantage a group and cannot be justified."),
            q("What is the duty to make reasonable adjustments?",
              ["A duty to remove or reduce barriers for disabled people", "A duty to treat everyone exactly the same",
               "A duty to lower care standards for disabled people", "A duty that only applies to public authorities"], [0],
              "Reasonable adjustments remove barriers so disabled people can access services and employment. They are required of employers and service providers."),
            q("Which Article of the Human Rights Act 1998 protects private and family life?",
              ["Article 8", "Article 2", "Article 5", "Article 10"], [0],
              "Article 8 protects the right to respect for private and family life, home and correspondence."),
            q("True or false: An older person living in a care home can make their own decisions about their care if they have capacity.",
              ["True", "False"], [0],
              "Age does not remove the right to make decisions. Under the Mental Capacity Act 2005, a person is assumed to have capacity unless proved otherwise."),
            q("A resident's cultural needs are not being met at mealtimes. What should staff do?",
              ["Discuss the person's needs with them, involve the manager and catering team, and adjust the care plan where possible",
               "Tell the person to eat what is provided", "Ask the family to bring food without recording anything",
               "Do nothing because it is not a care task"], [0],
              "Respect for culture and belief is part of inclusive, person-centred care. Adjustments should be discussed, planned and recorded."),
            q("Which of these are examples of inclusive communication? Select all that apply.",
              ["Providing easy read information when it helps", "Using a professional interpreter",
                       "Using the Accessible Information Standard to record needs", "Shouting at older people because they may have hearing loss"], [0, 1, 2],
              "Easy read, interpreters and the Accessible Information Standard support inclusive communication. Shouting is not an appropriate response to hearing loss."),
            q("What is the best response if you witness a colleague excluding a resident from an activity because of their disability?",
              ["Challenge it appropriately, support the resident to be included and report the concern",
               "Ignore it because it keeps the activity calm", "Agree with the colleague", "Tell the resident to accept it"], [0],
              "Excluding someone because of disability is discriminatory. Support inclusion and raise the concern through the proper route."),
            q("Which statement about the Public Sector Equality Duty is correct?",
              ["Public authorities must have due regard to equality when making decisions", "It applies only to private care homes",
               "It requires quotas for every job", "It replaces the Equality Act 2010"], [0],
              "The PSED is a duty on public authorities to consider equality in decision-making. It sits alongside the Equality Act 2010."),
        ],
    },
    {
        "slug": "fire-safety-awareness",
        "image": "/files/firefighter.jpg",
        "title": "Fire Safety Awareness in Care Settings",
        "short": "Fire prevention, alarms, evacuation and personal emergency evacuation plans for care staff. Theory only; practical drills and local fire plan required.",
        "overview": "This course gives care staff the knowledge to prevent fires and respond safely if one starts. It covers common fire hazards in care settings, the emergency action plan, helping residents with evacuation and using fire equipment only if trained. It does not replace fire drills or practical training.",
        "audience": "All staff, volunteers and students working in care homes, supported living, domiciliary care and other health and social care settings.",
        "prerequisites": "None. Complete your employer's local fire safety induction, fire drill and practical extinguisher training where required.",
        "jurisdiction": "England and Wales (Regulatory Reform (Fire Safety) Order 2005 as amended by the Fire Safety Act 2021). Scotland and Northern Ireland have separate fire safety law.",
        "duration": 40,
        "tags": "fire safety, fire awareness, evacuation, care homes, non-accredited",
        "course_type": "Theory only, non-accredited; practical drill and local emergency plan required",
        "review_date": "18 December 2026",
        "limitations": "This course does not make you a fire warden or competent to use firefighting equipment. It does not replace the employer's fire risk assessment, local emergency plan, personal emergency evacuation plans (PEEPs), fire drills or practical training. Never fight a fire unless you are trained and it is safe to do so. Follow your local fire plan and the fire and rescue service's instructions. Fire safety law differs in Scotland and Northern Ireland.",
        "objectives": [
            "Identify common fire hazards in care settings and actions to prevent fires.",
            "Describe the correct emergency response when a fire is discovered or the alarm sounds.",
            "Explain how personal emergency evacuation plans and safe evacuation support residents, and when not to use firefighting equipment.",
        ],
        "sources": ["fire_safety_order", "fire_safety_guides", "fire_residential_care", "fire_duties_guide", "fire_safety_act"],
        "modules": [
            {
                "title": "Module 1 Fire risks and prevention",
                "image": "/files/fire_ext1.jpg",
                "lesson_title": "How fires start and how to stop them",
                "body": """
<h2>How fire starts</h2>
<p>A fire needs three things: fuel, heat and oxygen. Remove any one and the fire cannot start or continue. In care settings, fires are often caused by:</p>
<ul>
<li>cooking equipment left unattended or built-up fat and grease.</li>
<li>smoking or vaping in bedrooms or near oxygen.</li>
<li>faulty electrical equipment, overloaded sockets and damaged cables.</li>
<li>heaters, electric blankets and candles placed near bedding or clothing.</li>
<li>laundry drying near heat sources or on radiators.</li>
<li>cluttered corridors and fire doors wedged open.</li>
<li>deliberate fire setting, which may be a safeguarding concern.</li>
</ul>
<h2>What the law requires</h2>
<p>In England and Wales, the Regulatory Reform (Fire Safety) Order 2005, as amended by the Fire Safety Act 2021, requires the responsible person for premises to make a suitable and sufficient fire risk assessment, reduce risks, put in place fire precautions, provide information and training, and plan for emergencies. The Home Office and government guidance set out what is expected for residential care premises. Fire and rescue authorities enforce the Order.</p>
<h2>Prevention in everyday work</h2>
<ul>
<li>Keep fire doors closed and never wedge them open.</li>
<li>Keep corridors, exits and stairways clear.</li>
<li>Only use electrical equipment that has been checked and is in good condition.</li>
<li>Report faults such as sparking sockets, damaged plugs or faulty appliances.</li>
<li>Follow local rules on smoking, vaping, candles, heaters and cooking.</li>
<li>Know where the fire alarm call points and extinguishers are in your area.</li>
</ul>
<p><strong>Scenario:</strong> You find a fire door propped open with a bin bag. Move the obstruction, close the door and report it to the manager. Wedged fire doors allow smoke and fire to spread rapidly and are a serious hazard.</p>
""",
                "check": [
                    q("Which of these is a fire prevention action in a care setting?",
                      ["Keeping fire doors closed and escape routes clear", "Wedge open doors so residents can move around easily",
                       "Overload sockets with heaters", "Leave cooking unattended briefly"], [0],
                      "Fire doors contain smoke and fire, and clear escape routes save lives. Keep doors closed and report hazards."),
                    q("Which of these are common fire risks in care settings? Select all that apply.",
                      ["Unattended cooking", "Overloaded electrical sockets", "Laundry drying close to heaters", "Fire doors that are properly closed"], [0, 1, 2],
                      "Cooking, overloaded sockets and laundry near heat are risks. Properly closed fire doors reduce risk."),
                    q("You see a fire door wedged open with a bin. What should you do?",
                      ["Remove the obstruction, close the door and report it", "Leave it open because it is convenient", "Prop it open wider", "Ignore it unless there is a fire"], [0],
                      "Fire doors must be kept closed. Remove the obstruction and report it so the hazard is corrected."),
                ],
            },
            {
                "title": "Module 2 Emergency action and evacuation",
                "image": "/files/extinguisher.jpg",
                "lesson_title": "If fire starts or the alarm sounds",
                "body": """
<h2>Discovering a fire</h2>
<p>If you discover a fire:</p>
<ol>
<li><strong>Raise the alarm</strong> using the nearest call point or by shouting "fire" and following the local procedure.</li>
<li><strong>Call 999</strong> or make sure someone has called. Give the full address and the nature of the incident.</li>
<li><strong>Help people to safety</strong> using the local fire plan. Close doors behind you if it is safe to do so.</li>
<li><strong>Do not re-enter</strong> the building until the fire and rescue service says it is safe.</li>
</ol>
<p>Do not spend time investigating the fire, collecting belongings or finishing tasks. Life safety comes first. If the route is smoky, stay low and feel doors before opening them. Do not use lifts unless the fire plan specifically directs and the lift is designed for evacuation.</p>
<h2>Fire alarms and evacuation</h2>
<p>Care settings use different alarm systems. Some have a "stay put" or "defend in place" policy for residents in protected bedrooms, while staff investigate and the fire service is called. Others require full evacuation. You must follow the plan for your building and your role, which will be covered in your local training and drills.</p>
<h2>Personal emergency evacuation plans (PEEPs)</h2>
<p>A PEEP records how a particular person will be evacuated or supported if there is a fire. It should be agreed with the person, their family and the staff team, shared with relevant staff and updated when their needs change. It may include help with mobility, communication, oxygen, specialist equipment, a refuge and who assists them. The fire risk assessment should take account of people who cannot quickly evacuate themselves.</p>
<p><strong>Scenario:</strong> Smoke is coming from the laundry room. You raise the alarm, make sure the fire service is called, and follow the local plan to move residents away from the area to the assembly point, closing doors behind you. You do not stay to fight the fire because you are not trained or equipped.</p>
""",
                "check": [
                    q("What should you do first if you discover a fire?",
                      ["Raise the alarm, call 999 and follow the local emergency plan", "Try to put it out with water",
                       "Collect residents' belongings", "Open all the windows and doors to let smoke out"], [0],
                      "Raise the alarm, ensure the fire service is called and follow the local plan. Do not delay evacuation to fight the fire."),
                    q("True or false: You should re-enter a building that is on fire to collect personal belongings.",
                      ["True", "False"], [1],
                      "Never re-enter a building on fire. Only the fire and rescue service can decide when it is safe."),
                    q("What is a PEEP?",
                      ["A personal emergency evacuation plan that records how a person will be safely evacuated or supported in a fire",
                       "A type of fire extinguisher", "A fire alarm test record", "A resident's meal plan"], [0],
                      "A PEEP is an individual plan for evacuation, agreed with the person and staff and kept up to date."),
                ],
            },
            {
                "title": "Module 3 Extinguishers, drills and after the event",
                "image": "/files/fire_training.jpg",
                "lesson_title": "Practical limits, drills and review",
                "body": """
<h2>Firefighting equipment</h2>
<p>Fire extinguishers and fire blankets are there to help trained people escape or tackle a very small fire. Only use them if you have been trained, the fire is small, you have a clear escape route behind you and it is safe to do so. Otherwise, raise the alarm, evacuate and call 999.</p>
<ul>
<li><strong>Water:</strong> paper, wood, textiles. Never use on electrical fires or burning fat or oil.</li>
<li><strong>Foam:</strong> flammable liquids.</li>
<li><strong>Carbon dioxide (CO2):</strong> electrical fires and flammable liquids. Hold the horn carefully as it gets very cold.</li>
<li><strong>Dry powder:</strong> multi-purpose, but the powder can reduce visibility and damage equipment.</li>
<li><strong>Wet chemical:</strong> cooking oils and fats in kitchens.</li>
<li><strong>Fire blanket:</strong> smothering a small pan fire or wrapping around a person whose clothes are alight.</li>
</ul>
<p>Never use water on an electrical fire or a fat/oil fire. Never turn away from a fire; keep your back to the escape route.</p>
<h2>Drills, alarm tests and records</h2>
<p>Fire drills should be carried out regularly in line with the fire risk assessment and local policy. They test the alarm, evacuation routes, PEEPs and staff roles. Alarm tests are usually weekly and recorded. Any issues, such as blocked exits, faulty alarms or residents not accounted for, must be reported and fixed. Training records and drill records should be kept.</p>
<h2>After a fire or false alarm</h2>
<p>Follow the local procedure: account for everyone, give the fire service clear information, support distressed residents and staff, and do not re-enter until authorised. Report the incident and record what happened. A fire or near miss should prompt a review of the risk assessment and lessons learned. Community and domiciliary staff should follow their lone-working and emergency procedures.</p>
<p><strong>Reflection:</strong> Find your nearest fire exit and call point, and check you know your assembly point.</p>
""",
                "check": [
                    q("Which extinguisher is suitable for an electrical fire?",
                      ["Carbon dioxide (CO2)", "Water", "Foam", "Wet chemical"], [0],
                      "CO2 extinguishers are safe for electrical fires. Water can conduct electricity, and foam and wet chemical are not first choices for electrical equipment."),
                    q("When should you not try to fight a small fire yourself? Select all that apply.",
                      ["If you are not trained", "If the fire is spreading or there is smoke or heat", "If you do not have a clear escape route",
                       "If you have the correct extinguisher and a clear escape route"], [0, 1, 2],
                      "Only tackle a very small fire if trained, safe and with a clear escape route. Otherwise raise the alarm, evacuate and call 999."),
                    q("You used an extinguisher to put out a small fire in a bin. What should you do next?",
                      ["Follow your emergency plan, make sure 999 has been called if required and report the incident",
                       "Go back to work and tell nobody", "Put the extinguisher back and forget about it", "Re-enter rooms to check for belongings"], [0],
                      "Always raise and report the incident, ensure the emergency services are informed as required, and replace or recharge equipment."),
                ],
            },
        ],
        "final": [
            q("Which law is the main fire safety legislation for care premises in England and Wales?",
              ["The Regulatory Reform (Fire Safety) Order 2005", "The Health and Safety at Work etc. Act 1974",
               "The Care Act 2014", "The Fire Safety (Scotland) Regulations 2006"], [0],
              "The Regulatory Reform (Fire Safety) Order 2005, as amended by the Fire Safety Act 2021, is the main fire safety law in England and Wales."),
            q("Which three things are needed for a fire to start and continue?",
              ["Fuel, heat and oxygen", "Water, fuel and smoke", "Heat, water and electricity", "Oxygen, water and chemicals"], [0],
              "The fire triangle is fuel, heat and oxygen. Removing any one prevents or stops the fire."),
            q("Which of these help prevent fire and smoke spreading in a care home? Select all that apply.",
              ["Keeping fire doors closed", "Keeping corridors and exits clear", "Reporting faulty electrical equipment",
                       "Storing boxes in stairwells"], [0, 1, 2],
              "Closed fire doors, clear routes and electrical safety reduce risk. Obstructions in stairwells are dangerous."),
            q("What does RACE stand for in fire emergency response?",
              ["Remove people, Alert, Contain, Extinguish or evacuate", "Run, Alarm, Call, Escape",
               "Rescue, Act, Close, Evacuate", "Report, Assist, Call, Exit"], [0],
              "A common emergency response sequence is Remove those in immediate danger, Alert the alarm and fire service, Contain the fire by closing doors if safe, and Extinguish only if trained and safe or Evacuate."),
            q("True or false: If you are not trained to use extinguishers, you should still attempt to put out any fire.",
              ["True", "False"], [1],
              "Untrained staff should raise the alarm, evacuate and call 999. Only trained staff should attempt to tackle a small fire, and only if it is safe."),
            q("What is the first priority when the fire alarm sounds?",
              ["Life safety: follow the local emergency plan and help people to safety", "Collecting residents' medication",
               "Saving the computer records", "Finishing your break"], [0],
              "Life safety always comes first. Follow the local plan for your role and the people you support."),
            q("What should a PEEP contain?",
              ["Details of how a person will be evacuated or supported in an emergency, including who helps and what equipment is needed",
               "The person's favourite meals", "The staff rota", "The fire extinguisher service date"], [0],
              "A PEEP sets out the person's evacuation needs and support, agreed with them and relevant staff and reviewed when needs change."),
            q("Which extinguisher should never be used on an electrical fire?",
              ["Water", "Carbon dioxide", "Dry powder", "Foam"], [0],
              "Water conducts electricity. CO2 extinguishers are the preferred choice for electrical fires."),
            q("You are told to evacuate a resident who cannot walk. What should guide your actions?",
              ["Their PEEP and the local emergency plan, using the equipment and assistance you are trained to use",
               "Your own judgement only", "Carrying them alone regardless of training", "Waiting for the fire service before moving anyone"], [0],
              "Follow the person's PEEP and your local emergency plan, using only equipment and techniques you are trained in."),
            q("After a fire drill, which issues should be reported? Select all that apply.",
              ["Blocked escape routes", "Staff who did not hear the alarm", "Residents not accounted for at the assembly point",
                       "That the drill was completed at the planned time"], [0, 1, 2],
              "Problems such as blockages, alarm audibility and missing people must be reported and addressed. Completing a drill is normal, not a defect."),
        ],
    },
]
