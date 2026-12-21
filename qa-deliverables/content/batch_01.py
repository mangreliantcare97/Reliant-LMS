def q(text, opts, ans, fb):
    return {"q": text, "opts": opts, "ans": ans, "fb": fb}


COURSES = [
    {
        "slug": "care-induction",
        "image": "/files/01.jpg",
        "title": "Induction to Health and Social Care (UK)",
        "short": "A plain-English induction for new health and social care workers: values, legal duties, local policies, safe working and knowing when to escalate.",
        "overview": "This course introduces the knowledge and behaviours expected of a new worker in UK health and social care. It explains why induction matters, who is responsible, the main laws and regulators, and how to work safely within your role and your employer's policies.",
        "audience": "New health and social care support workers, care assistants, personal assistants and volunteers, including workers new to the UK. It is also a useful refresher for experienced staff.",
        "prerequisites": "None. Complete your employer's local induction, statutory and mandatory training and workplace assessments alongside this course.",
        "jurisdiction": "England (with UK-wide notes where the law differs in Wales, Scotland and Northern Ireland)",
        "duration": 60,
        "tags": "induction, health and social care, England, non-accredited",
        "course_type": "Theory only, non-accredited",
        "review_date": "18 December 2026",
        "limitations": "This course supports an employer's induction but does not replace it. It does not cover everything in your local induction, statutory and mandatory training, the Care Certificate workplace assessments, DBS checks, occupational health or your employer's policies and risk assessments. Induction alone never authorises you to carry out a task you have not been trained and assessed to do safely.",
        "objectives": [
            "Explain the purpose of induction and the difference between induction, statutory training and the Care Certificate.",
            "Describe the key responsibilities of employers and workers under UK health and social care law and regulation.",
            "Find and use local policies, procedures and escalation routes.",
            "Work within your competence and raise concerns about unsafe practice.",
        ],
        "sources": ["s4c_induction", "s4c_mandatory", "cqc_reg18", "cqc_staff_training", "care_cert_faq"],
        "modules": [
            {
                "title": "Module 1 Why induction matters",
                "image": "/files/04.jpg",
                "lesson_title": "Starting safely: purpose, people and responsibilities",
                "body": """
<h2>Why induction exists</h2>
<p>Induction is the planned support that helps a new worker move from being new to being safe and effective in their role. It gives you the values, knowledge, skills and local information you need before you work with people who need care and support.</p>
<p>Induction is not a single day. It is a period of learning, supervision and assessment. Under Regulation 18 of the Health and Social Care Act 2008 (Regulated Activities) Regulations 2014, providers in England must have an induction programme that prepares staff for their role. Staff must be supported to learn, supervised until they can show competence, and receive ongoing supervision.</p>
<h2>Who is responsible</h2>
<ul>
<li><strong>Employer:</strong> provides a safe system of work, induction, training, supervision, policies and equipment. It must assess risk and make sure staff are competent for the tasks they do.</li>
<li><strong>Manager:</strong> plans your learning, checks your competence and responds to concerns.</li>
<li><strong>You:</strong> attend learning, follow policies, ask questions, work within your competence and report concerns promptly.</li>
</ul>
<h2>What induction should cover</h2>
<p>Your local induction should include the organisation's values, code of conduct, safeguarding, fire and emergency arrangements, infection prevention, moving and handling, information handling, health and safety, complaints and whistleblowing, and how to get help. It should also cover the specific needs of the people you support and the place where you work.</p>
<p><strong>Scenario:</strong> On your first shift you are asked to give medicines to a resident, but you have not yet had medication training or competency assessment. You should politely explain that you are not yet trained or assessed, ask for the task to be given to a competent colleague, and tell your manager or shift lead.</p>
<p><strong>Reflection:</strong> What are three things in your local induction that you can already find, and three that you still need to ask about?</p>
""",
                "check": [
                    q("What is the main purpose of induction for a new care worker?",
                      ["To give the values, knowledge, skills and local information needed to start work safely",
                       "To replace all future supervision and training",
                       "To award a recognised qualification in adult care",
                       "To confirm that the worker can carry out every task alone"], [0],
                      "Induction prepares a new worker to start safely and to know their limits. It does not replace ongoing supervision, statutory training or workplace assessment."),
                    q("Which of the following should be included in a local care induction? Select all that apply.",
                      ["Fire and emergency arrangements", "Safeguarding and how to raise a concern",
                       "Local policies, procedures and escalation contacts", "Sharing your mobile phone password with colleagues"], [0, 1, 2],
                      "Induction covers safety, safeguarding, local policies and routes for help. Sharing passwords is a security risk and is never part of safe induction."),
                    q("A new support worker is asked to use a hoist without training. What is the safest response?",
                      ["Use it and learn as they go", "Refuse the task politely, explain they are not yet trained, and tell the manager or assessor",
                       "Ask another new worker to show them", "Ignore the request and say nothing"], [1],
                      "Workers must stay within their competence. The task should go to a trained person and the manager should arrange training and supervised practice."),
                ],
            },
            {
                "title": "Module 2 Law, regulation and your rights at work",
                "image": "/files/72.jpg",
                "lesson_title": "The main legal duties that shape care work",
                "body": """
<h2>The core framework</h2>
<p>Care work in England is shaped by several overlapping laws. You do not need to memorise them all, but you should recognise the main duties and know that your employer's policies exist to meet them.</p>
<ul>
<li><strong>Health and Social Care Act 2008 (Regulated Activities) Regulations 2014:</strong> the fundamental standards enforced by the Care Quality Commission (CQC). They cover safe care (Regulation 12), safeguarding (13), nutrition and hydration (14), dignity and respect (10), person-centred care (9), good governance and records (17), and staffing and training (18).</li>
<li><strong>Health and Safety at Work etc. Act 1974 and the Management of Health and Safety at Work Regulations 1999:</strong> duties to manage risk and work safely.</li>
<li><strong>Care Act 2014:</strong> wellbeing, care and support, and safeguarding adults.</li>
<li><strong>Equality Act 2010:</strong> protection from discrimination and a duty to make reasonable adjustments.</li>
<li><strong>Mental Capacity Act 2005:</strong> decision-making support and best interests when someone lacks capacity.</li>
<li><strong>Data Protection Act 2018 and UK GDPR, as amended by the Data (Use and Access) Act 2025:</strong> handling personal information lawfully and securely.</li>
</ul>
<h2>Care Certificate standards 2025</h2>
<p>In England the Care Certificate standards were updated in 2025 and now contain 16 standards. They are a recommended induction framework, not an accredited qualification. The standards cover knowledge, skills and behaviours and require workplace assessment. They do not replace your employer's induction or statutory and mandatory training.</p>
<h2>Devolution</h2>
<p>Some law differs across the UK. For example, fire safety law and some health and safety enforcement arrangements differ in Scotland and Northern Ireland, and adult safeguarding law differs in Wales and Scotland. Always check the law and guidance for the nation where you work.</p>
<p><strong>Scenario:</strong> A worker says, "We are CQC registered, so we do not need to follow the local medication policy." Explain why this is wrong. Registration sets legal standards; it does not remove the need for the employer's own policies, risk assessments and local procedures that put those standards into practice.</p>
""",
                "check": [
                    q("Which body regulates adult social care providers in England?",
                      ["The Care Quality Commission (CQC)", "The Health and Safety Executive (HSE)", "Ofqual", "The Information Commissioner's Office (ICO)"], [0],
                      "The CQC registers and regulates health and adult social care providers in England and enforces the fundamental standards."),
                    q("Which of these are protected characteristics under the Equality Act 2010? Select all that apply.",
                      ["Age", "Disability", "Religion or belief", "Having a favourite football team"], [0, 1, 2],
                      "Age, disability and religion or belief are protected characteristics. A sporting preference is not."),
                    q("True or false: CQC registration means an employer no longer needs local policies and risk assessments.",
                      ["True", "False"], [1],
                      "Registration and local policies work together. Providers must meet the regulations in their own service through policies, risk assessments, training and monitoring."),
                ],
            },
            {
                "title": "Module 3 Policies, escalation and safe working",
                "image": "/files/49.jpg",
                "lesson_title": "Knowing where to look and when to speak up",
                "body": """
<h2>Find the policy before you need it</h2>
<p>Every care setting has policies and procedures for the tasks you do. In your first week, find out where they are kept and who owns each one. Common policies include safeguarding, medication, moving and handling, infection prevention, fire, health and safety, records, complaints, whistleblowing and lone working.</p>
<h2>Escalation is a safety skill</h2>
<p>Escalation means passing a concern to someone with the authority or expertise to act. A useful escalation route is:</p>
<ol>
<li>Deal with any immediate danger using your emergency procedures (for example, call 999 or start the local fire plan).</li>
<li>Tell the shift lead or senior person on duty.</li>
<li>Inform the manager or on-call manager, and record the incident as your policy requires.</li>
<li>Use specialist routes where needed, such as the safeguarding lead, infection prevention lead, GP, NHS 111, or the local authority.</li>
<li>If nothing changes, use the whistleblowing route or contact the CQC. You should not be victimised for raising a genuine concern.</li>
</ol>
<h2>Boundaries and personal data</h2>
<p>Work within your role. Do not carry out a task you are not trained and assessed to do. Do not share passwords or let others use your login. Do not take photos or personal information on your own devices unless your employer has authorised it and the law allows it. Every scenario in this course is fictional; never enter real person-identifiable information into assessments or notes.</p>
<p><strong>Scenario:</strong> You see a colleague handling a resident roughly. The resident is safe for the moment. You should tell the shift lead immediately, make a factual record and report it through the safeguarding and incident processes. Do not discuss it in public areas or with other residents.</p>
<p><strong>Reflection:</strong> Write down your own escalation route for your workplace and check it with your manager.</p>
""",
                "check": [
                    q("You see a colleague use unsafe practice that does not put anyone in immediate danger. What should you do first?",
                      ["Wait until your annual appraisal", "Report it promptly to the shift lead or manager and follow the local reporting process",
                       "Post about it in a public social media group", "Nothing, because you are new"], [1],
                      "Unsafe practice should be reported promptly through the right route. Immediate danger needs emergency action first; afterwards, record facts and escalate."),
                    q("When you are unsure how to carry out a care task, what should you do? Select all that apply.",
                      ["Check the current policy or procedure", "Ask your supervisor or a competent colleague",
                       "Guess so that you do not look unsure", "Ask for training or supervised practice if you have not been assessed"], [0, 1, 3],
                      "Safe care requires checking the policy, asking for help and getting training when competence has not been established. Guessing puts people at risk."),
                    q("The fire alarm sounds while you are supporting a resident in a care home. What is the correct response?",
                      ["Use the lift to leave quickly", "Follow the local fire and emergency plan for your role and the person's needs",
                       "Finish the task before leaving", "Open all windows and wait for a manager"], [1],
                      "Follow the local fire plan you were trained in. Never use a lift in a fire unless the plan specifically authorises it, and do not delay evacuation."),
                ],
            },
        ],
        "final": [
            q("Why is induction important for safe care?",
              ["It gives workers the knowledge, skills, values and local information they need to work safely in their role",
               "It proves the worker needs no further training", "It is only required for registered nurses", "It replaces the employer's duty to assess risk"], [0],
              "Induction prepares staff for their role and is part of the employer's duty to provide safe care and competent staffing."),
            q("Which actions are part of an employer's induction and training responsibilities in England? Select all that apply.",
              ["Providing an induction programme that prepares staff for their role", "Supervising staff until they show competence where needed",
               "Reviewing training and development needs during employment", "Allowing staff to give medicines before any training"], [0, 1, 2],
              "Regulation 18 requires induction, support, training, supervision and review. Untrained staff must not give medicines."),
            q("True or false: You should stop carrying out a task and ask for help if you have not been trained and assessed as competent to do it.",
              ["True", "False"], [0],
              "Working within your competence is a core safety responsibility. Ask for help and arrange training or supervision."),
            q("Which set of regulations contains the fundamental standards enforced by CQC in England?",
              ["The Health and Social Care Act 2008 (Regulated Activities) Regulations 2014",
               "The Data Protection Act 2018", "The Care Certificate standards 2025", "The Equality Act 2010"], [0],
              "The 2014 Regulated Activities Regulations set out the fundamental standards, such as safe care, safeguarding, dignity and good governance."),
            q("What does whistleblowing mean in a care setting?",
              ["Sharing a resident's personal details with friends", "Raising a genuine concern about unsafe or unlawful practice through a protected route",
               "Refusing all new tasks", "Leaving a poor review online"], [1],
              "Whistleblowing is raising a genuine concern about wrongdoing or unsafe practice, usually through an internal route or a prescribed body. Workers should be protected for doing so."),
            q("A colleague asks you to skip handwashing because the shift is busy. What should you do?",
              ["Follow the infection prevention policy and explain why hand hygiene is required",
               "Skip it this once to save time", "Skip it only if the resident is asleep", "Ask the resident to decide"], [0],
              "Infection prevention procedures protect residents and staff. Busy periods are not a reason to skip them; escalate if staffing is unsafe."),
            q("How many standards are in the Care Certificate framework updated in 2025?",
              ["10", "12", "15", "16"], [3],
              "The updated 2025 Care Certificate standards contain 16 standards, including a new standard on awareness of learning disability and autism."),
            q("Which of these are protected characteristics under the Equality Act 2010? Select all that apply.",
              ["Sex", "Race", "Sexual orientation", "Being left-handed"], [0, 1, 2],
              "Sex, race and sexual orientation are protected characteristics. Left-handedness is not a listed characteristic, although disability discrimination could arise if a person's handedness were linked to a disability."),
            q("You accidentally send a resident's hospital letter to the wrong email address. What should you do?",
              ["Delete the email and say nothing", "Report it immediately through your employer's data breach procedure and follow instructions",
               "Wait to see if anyone notices", "Ask the recipient to delete it and then forget it"], [1],
              "Personal data breaches must be reported promptly so the organisation can assess risk, take action and meet its legal duties."),
            q("What should you do first if a resident collapses and is unresponsive?",
              ["Follow the emergency plan: call 999 and ask for an ambulance, and start CPR if trained and able, using an AED as directed",
               "Move the resident to another room", "Give them a drink of water", "Wait for the next shift to check"], [0],
              "The Resuscitation Council UK 2025 guidance advises calling 999 for any unresponsive person and starting chest compressions if trained, with AED use as soon as available."),
        ],
    },
    {
        "slug": "care-certificate-knowledge",
        "image": "/files/nurse_elderly.jpg",
        "title": "Care Certificate Standards 2025: Knowledge Learning Resource",
        "short": "A knowledge-only learning resource mapped to the 16 Care Certificate standards updated in 2025. It does not award the Care Certificate.",
        "overview": "This course helps new and experienced workers understand the 16 Care Certificate standards updated in March 2025 and the knowledge, skills and behaviours they describe. It supports preparation for workplace assessment and can be used as part of an employer's induction.",
        "audience": "New health and social care workers in England, experienced staff refreshing their knowledge, and employers or assessors who support Care Certificate learning.",
        "prerequisites": "None. You should also be completing your employer's induction, statutory and mandatory training and local workplace assessments.",
        "jurisdiction": "England (the Care Certificate standards are developed for use in England)",
        "duration": 90,
        "tags": "care certificate, 2025 standards, induction, England, knowledge only",
        "course_type": "Informational and knowledge-only resource mapped to the 2025 standards; not an award or completion of the Care Certificate",
        "review_date": "18 December 2026",
        "limitations": "Completing this course does not award the Care Certificate and must not be described as Care Certificate completion or an equivalent. The Care Certificate is not accredited; it is awarded by the employer after the required knowledge, skills, behaviours and workplace assessments have been evidenced and signed off by a competent assessor. This course does not include the required workplace observations. The separate Level 2 Adult Social Care Certificate is an accredited qualification and is not the same as the Care Certificate.",
        "objectives": [
            "Describe what the Care Certificate is, how it is awarded, and how it differs from the accredited Level 2 Adult Social Care Certificate.",
            "Name the 16 standards updated in 2025 and explain the main idea of each.",
            "Explain how knowledge, skills and behaviours are evidenced and assessed in the workplace.",
            "Identify what to do when you need support or when you see unsafe practice.",
        ],
        "sources": ["care_cert_2025", "care_cert_guide", "care_cert_faq", "l2_asc_cert", "cqc_reg18"],
        "modules": [
            {
                "title": "Module 1 The Care Certificate in 2025",
                "image": "/files/classroom.jpg",
                "lesson_title": "What the standards are and what they are not",
                "body": """
<h2>A framework for new starters</h2>
<p>The Care Certificate is a set of standards developed for the health and adult social care workforce in England. It sets out the knowledge, skills and behaviours expected of new workers so that they can provide safe, compassionate and high-quality care. The standards were updated in March 2025 and now contain 16 standards.</p>
<h2>It is not an accredited qualification</h2>
<p>The Care Certificate is not accredited. It is awarded by the employer when the worker has met all the standards and the required assessment has been completed. There is no single national exam. Completion requires evidence of learning and observed practice in the workplace, assessed by a competent person.</p>
<p>Do not confuse it with the Level 2 Adult Social Care Certificate. That is a separate, accredited qualification for adult social care workers, regulated by Ofqual and delivered by approved providers and awarding organisations. Employers may use the Care Certificate standards to prepare staff for that qualification, but the two are different products.</p>
<h2>Part of induction, not all of it</h2>
<p>The Care Certificate standards can form part of a structured induction. They do not replace the employer's full induction, local training on fire, moving and handling, medication and specific service user needs, or statutory and mandatory training.</p>
<p><strong>Scenario:</strong> A learner finishes an online course that says "Care Certificate complete" after a quiz. Explain why that claim is incorrect. Online knowledge learning can support preparation, but the standards require workplace assessment of skills and behaviours and sign-off by the employer's competent assessor.</p>
<p><strong>Reflection:</strong> Which standards do you already feel confident about, and which will you need to practise and evidence at work?</p>
""",
                "check": [
                    q("How many standards are in the Care Certificate framework updated in March 2025?",
                      ["12", "15", "16", "20"], [2],
                      "The 2025 update contains 16 standards. The new Standard 16 covers awareness of learning disability and autism."),
                    q("True or false: Passing this online course awards the Care Certificate.",
                      ["True", "False"], [1],
                      "This is a knowledge learning resource only. The Care Certificate is awarded by the employer after the required knowledge, skills, behaviours and workplace assessments are completed."),
                    q("Who awards the Care Certificate?",
                      ["The employer, after the required assessment and sign-off", "The learner, by printing a certificate after a quiz",
                       "CQC, on application by the worker", "Ofqual, through an awarding organisation"], [0],
                      "The employer awards the Care Certificate using the national template once all standards and assessment requirements are met."),
                ],
            },
            {
                "title": "Module 2 The 16 standards",
                "image": "/files/34.jpg",
                "lesson_title": "A guide to each standard",
                "body": """
<h2>The 16 standards (updated 2025)</h2>
<ol>
<li><strong>Understand your role:</strong> your duties, your employer's policies, working in partnership and knowing the limits of your role.</li>
<li><strong>Your personal development:</strong> agreeing a personal development plan, learning activities, supervision and feedback.</li>
<li><strong>Duty of care:</strong> promoting wellbeing, managing risk, reporting concerns and understanding duty of candour.</li>
<li><strong>Equality, diversity, inclusion and human rights:</strong> person-centred practice, inclusion and reasonable adjustments.</li>
<li><strong>Work in a person-centred way:</strong> values, beliefs, preferences, support planning and working with the person and those important to them.</li>
<li><strong>Communication:</strong> effective communication, checking understanding, accessible formats and advocacy.</li>
<li><strong>Privacy and dignity:</strong> respect, privacy, autonomy and dignity at every stage of care.</li>
<li><strong>Fluids and nutrition:</strong> supporting eating and drinking, the risks of poor nutrition and dehydration, and food safety.</li>
<li><strong>Awareness of mental health and dementia:</strong> common conditions, early indicators, distress and reasonable adjustments.</li>
<li><strong>Adult safeguarding:</strong> recognising abuse and neglect, reporting concerns and working with safeguarding processes.</li>
<li><strong>Safeguarding children:</strong> recognising possible harm, recording and reporting concerns.</li>
<li><strong>Basic life support:</strong> emergency assessment, calling for help, CPR and safe use of an AED.</li>
<li><strong>Health and safety:</strong> risk assessment, safe systems of work, incidents, infection and moving and handling.</li>
<li><strong>Handling information:</strong> confidentiality, lawful information sharing, secure records and data protection.</li>
<li><strong>Infection prevention and control:</strong> hand hygiene, personal protective equipment, cleaning and safe waste handling.</li>
<li><strong>Awareness of learning disability and autism:</strong> understanding, inclusion and the need for training in how to interact appropriately.</li>
</ol>
<p>The standards overlap. For example, dignity and communication support person-centred care, and safeguarding depends on records being clear and accurate. The assessor and employer guide explains the criteria for each standard in detail.</p>
<p><strong>Scenario:</strong> A resident repeatedly declines a shower. Which standards are relevant? Person-centred care, communication, privacy and dignity, and duty of care all apply. You should explore preferences, offer choices, record the discussion and involve the person's care plan and team.</p>
""",
                "check": [
                    q("Which topic is the new Standard 16 added in the 2025 update?",
                      ["Duty of candour", "Awareness of learning disability and autism", "Medication administration", "Lone working"], [1],
                      "Standard 16 is awareness of learning disability and autism. Learning disability content moved from Standard 9, and autism was added."),
                    q("Which of these are Care Certificate standards? Select all that apply.",
                      ["Safeguarding children", "Fluids and nutrition", "Handling information", "Prescribing medicines"], [0, 1, 2],
                      "Safeguarding children, fluids and nutrition and handling information are standards. Prescribing is not part of the Care Certificate and is outside the role of most care workers."),
                    q("True or false: Standard 12 Basic Life Support can be completed with a knowledge quiz alone.",
                      ["True", "False"], [0],
                      "The standards include practical skills and workplace assessment. A quiz can support knowledge but does not prove the practical skills required."),
                ],
            },
            {
                "title": "Module 3 Evidence, assessment and support",
                "image": "/files/33.jpg",
                "lesson_title": "How competence is assessed in the workplace",
                "body": """
<h2>Knowledge, skills and behaviours</h2>
<p>Each Care Certificate standard is made up of criteria that cover what a worker knows, what they can do and how they behave. The employer's assessor collects evidence to judge whether each criterion is met. Evidence can include:</p>
<ul>
<li>direct observation of work by a competent assessor;</li>
<li>professional discussion, questioning and reflective accounts;</li>
<li>records of supervision and feedback;</li>
<li>written work, e-learning records or certificates;</li>
<li>witness testimony from colleagues or people who use services, where appropriate.</li>
</ul>
<h2>Your part in assessment</h2>
<p>You should keep a record of your learning, ask for feedback and discuss gaps with your supervisor. Do not copy another person's work, sign in someone else's name or claim tasks you have not done. If you do not understand something or cannot complete a task safely, tell your manager.</p>
<p>Assessors must be competent for the area they assess. The employer should be able to show how the assessment was carried out, who assessed it and when it was reviewed.</p>
<h2>Raising concerns</h2>
<p>If you see unsafe practice during your assessment, your duty to the people you support comes first. Act to keep anyone safe, report through your employer's safeguarding and incident procedures, and tell your assessor or manager. You should not be prevented from raising a genuine concern.</p>
<p><strong>Scenario:</strong> You are asked to assess your own moving and handling competence by ticking a box. This is not valid assessment. You should ask for supervised practice and direct observation by a competent assessor.</p>
<p><strong>Reflection:</strong> What evidence could you collect this week for Standard 6 Communication and Standard 14 Handling information?</p>
""",
                "check": [
                    q("What is needed to complete a Care Certificate standard?",
                      ["Evidence that the criteria are met, including observed practice where required, assessed and signed off by a competent person",
                       "Just an online quiz score of 80%", "A letter from a friend", "Five years of work experience"], [0],
                      "Completion depends on the required knowledge, skills and behaviours being evidenced and assessed in the workplace, not on a single online quiz."),
                    q("Which are suitable evidence for Care Certificate assessment? Select all that apply.",
                      ["Direct observation of practice", "Reflective account discussed with the assessor",
                       "Supervision records showing feedback", "A colleague's signature on a blank form"], [0, 1, 2],
                      "Direct observation, reflective accounts and supervision records are valid evidence. Blank or pre-signed forms are not valid and could amount to falsification."),
                    q("During your assessment you see a worker leave a resident in an unsafe position. What should you do?",
                      ["Make the resident safe, report the concern through the proper procedure and tell your assessor or manager",
                       "Ignore it because it is not part of the standard", "Post about it online", "Wait for the next review meeting"], [0],
                      "Immediate safety comes first. Then report the concern promptly and factually through the safeguarding and incident routes."),
                ],
            },
        ],
        "final": [
            q("Which statement best describes the Care Certificate?",
              ["A recommended, non-accredited framework of standards for induction, awarded by the employer after assessment",
               "An accredited Level 2 qualification awarded by Ofqual", "A single online exam that replaces workplace training",
               "A qualification that authorises a worker to administer medicines"], [0],
              "The Care Certificate is a non-accredited induction framework awarded by the employer once all standards and required assessments are met."),
            q("How many standards does the Care Certificate have following the 2025 update?",
              ["15", "16", "18", "14"], [1],
              "The updated standards contain 16 standards, including Standard 16 on awareness of learning disability and autism."),
            q("How does the Level 2 Adult Social Care Certificate differ from the Care Certificate?",
              ["It is an accredited qualification, regulated by Ofqual and delivered by approved providers",
               "It is the same document with a new name", "It is awarded by the learner without assessment", "It is not for adult social care workers"], [0],
              "The Level 2 Adult Social Care Certificate is an accredited qualification. The Care Certificate standards are a non-accredited induction framework."),
            q("Which of these are Care Certificate standards? Select all that apply.",
              ["Privacy and dignity", "Adult safeguarding", "Infection prevention and control", "Trade union representation"], [0, 1, 2],
              "Privacy and dignity, adult safeguarding and infection prevention and control are standards. Trade union representation is not."),
            q("True or false: This course, on its own, is Care Certificate completion or an equivalent.",
              ["True", "False"], [1],
              "False. This is a knowledge-only learning resource. It cannot evidence the required workplace skills and behaviours or award the Care Certificate."),
            q("Who is responsible for awarding the Care Certificate?",
              ["The employer, after the required assessment", "The local authority", "The CQC", "The learner"], [0],
              "The employer awards the Care Certificate using the national template after the worker has met all the standards and required assessment."),
            q("What is direct observation in Care Certificate assessment?",
              ["A competent assessor watches the worker carry out a real work task and judges the criteria against the standard",
               "The worker watches a video about the standard", "The worker reads the standard aloud", "A friend confirms the worker is good at their job"], [0],
              "Direct observation means an assessor observes the worker's real practice and records whether the required skills and behaviours are shown."),
            q("What should you do if you do not understand an assessment task?",
              ["Ask your supervisor, assessor or manager for clarification and support", "Guess and submit it anyway",
               "Ask another learner to write it for you", "Skip the standard permanently"], [0],
              "Asking for help is expected. Submitting work written by someone else would not be your evidence and could be dishonest."),
            q("A worker is concerned that staffing levels make safe care impossible. What is the most appropriate action?",
              ["Raise the concern promptly with the manager or person in charge, record risks and follow escalation or whistleblowing routes",
               "Do nothing because it is not their job", "Share the concern with residents' families only", "Reduce safeguards without telling anyone"], [0],
              "Workers should raise concerns about unsafe staffing or systems promptly. Local escalation and whistleblowing routes protect workers and the people they support."),
            q("What does 'duty of candour' require in practice?",
              ["Being open and honest when things go wrong, apologising where appropriate, and supporting people to understand what happened",
               "Hiding errors to protect the organisation", "Only telling a manager if someone asks", "Blaming a colleague in front of the person harmed"], [0],
              "Duty of candour is a culture of openness: acknowledge what happened, apologise sincerely when appropriate, explain and learn from it."),
        ],
    },
    {
        "slug": "nvq-qcf-rqf-pathways",
        "image": "/files/36.jpg",
        "title": "NVQ, QCF and RQF: Qualifications and Career Pathways in Adult Care",
        "short": "An information course explaining NVQs, the withdrawn QCF, the current RQF, levels, degrees and care career pathways. No qualification is awarded.",
        "overview": "This course explains the confusing language of vocational qualifications in the UK, including NVQ, QCF and the Regulated Qualifications Framework (RQF). It describes how levels and qualification types relate to roles in adult care and how to check whether a course is genuine and recognised.",
        "audience": "People considering a career in adult social care, care workers planning progression, managers supporting staff development, and workers with overseas qualifications.",
        "prerequisites": "None.",
        "jurisdiction": "England (with notes on Wales, Scotland and Northern Ireland)",
        "duration": 45,
        "tags": "NVQ, QCF, RQF, qualifications, careers, information only",
        "course_type": "Informational only no qualification, credits or accredited learning are awarded",
        "review_date": "18 December 2026",
        "limitations": "Completing this course does not award an NVQ, QCF, RQF, degree or any other qualification. It does not provide careers advice tailored to you. Qualifications, funding rules, job requirements and regulatory arrangements change and differ across the UK. Confirm official details with the awarding organisation, regulator (for example Ofqual, Qualifications Wales, CCEA Regulation or SQA), college or employer before paying for or relying on any qualification.",
        "objectives": [
            "Distinguish between NVQ, QCF and RQF and explain the current position in each UK nation.",
            "Describe how RQF levels relate to qualifications and career progression in adult care.",
            "Evaluate a training advert and check whether a qualification is recognised and accepted by an employer.",
        ],
        "sources": ["ofqual_rqf", "ofqual_glossary", "gov_qual_levels", "l2_asc_cert", "care_cert_faq"],
        "modules": [
            {
                "title": "Module 1 NVQ, QCF and RQF explained",
                "image": "/files/35.jpg",
                "lesson_title": "Frameworks, qualification types and common myths",
                "body": """
<h2>Three terms people often mix up</h2>
<p><strong>NVQ</strong> stands for National Vocational Qualification. It is a type of vocational qualification traditionally assessed by evidence of competence at work. The term is still used in everyday speech and appears in some qualification descriptions, but it is not a framework. Always check the exact qualification title and the awarding organisation.</p>
<p><strong>QCF</strong> stands for the Qualifications and Credit Framework. It was the national framework in England, Northern Ireland and Wales until Ofqual withdrew its rules in 2015. It used credits and units and was replaced by the RQF. Any course still advertising "QCF" as the current framework is out of date.</p>
<p><strong>RQF</strong> stands for the Regulated Qualifications Framework. Ofqual launched it on 1 October 2015 as the single framework for describing regulated qualifications in England and vocational qualifications in Northern Ireland. It records the level and size of a qualification. Each qualification has a level (Entry level to Level 8) and a size based on Total Qualification Time.</p>
<h2>Other nations</h2>
<p>Scotland uses the Scottish Credit and Qualifications Framework (SCQF), regulated by the Scottish Qualifications Authority (SQA). Wales has the Credit and Qualifications Framework for Wales (CQFW), with Qualifications Wales as the regulator. Northern Ireland has its own arrangements alongside the RQF for vocational qualifications.</p>
<p><strong>Key point:</strong> A framework is a way of describing qualifications. It is not a qualification you can enrol on. You enrol on a specific qualification with a recognised awarding organisation.</p>
<p><strong>Scenario:</strong> A website offers "NVQ Level 3 Adult Care" with no awarding organisation named. What questions should you ask before paying? Which regulator recognises the awarding organisation? What is the exact qualification title? Is it on the regulated register? What does a local employer accept?</p>
""",
                "check": [
                    q("Which framework replaced the QCF in England from October 2015?",
                      ["The Regulated Qualifications Framework (RQF)", "The Scottish Credit and Qualifications Framework (SCQF)",
                       "The National Vocational Qualification (NVQ)", "The Care Certificate"], [0],
                      "Ofqual launched the RQF on 1 October 2015 and withdrew the QCF rules. The RQF replaced the QCF."),
                    q("True or false: The RQF is a qualification you can enrol on directly.",
                      ["True", "False"], [1],
                      "The RQF is a framework for describing regulated qualifications. You enrol on a specific qualification delivered by an awarding organisation."),
                    q("What is an NVQ best described as?",
                      ["A competence-based vocational qualification type", "A UK-wide regulator", "A type of degree", "A funding scheme"], [0],
                      "NVQ means National Vocational Qualification. It describes a type of vocational qualification, usually assessed through evidence of competence at work."),
                ],
            },
            {
                "title": "Module 2 Levels, degrees and care pathways",
                "image": "/files/33.jpg",
                "lesson_title": "How qualifications map to roles and progression",
                "body": """
<h2>Understanding levels</h2>
<p>The RQF has nine levels: Entry level and Levels 1 to 8. Level indicates the challenge or demand of the qualification, not how long it takes or whether it is better than another type of learning. Common reference points are:</p>
<ul>
<li><strong>Entry level and Level 1:</strong> basic skills and introductory learning.</li>
<li><strong>Level 2:</strong> comparable to GCSE grades 9 to 4 (A* to C).</li>
<li><strong>Level 3:</strong> comparable to A level or advanced vocational study.</li>
<li><strong>Levels 4 and 5:</strong> higher education below degree level, such as foundation degrees or higher national qualifications.</li>
<li><strong>Level 6:</strong> bachelor's degree level.</li>
<li><strong>Level 7:</strong> master's degree level.</li>
<li><strong>Level 8:</strong> doctoral level.</li>
</ul>
<p>Vocational qualifications exist at several of these levels, including in adult care. The Level 2 Adult Social Care Certificate is an accredited qualification for new adult social care workers. Higher-level vocational qualifications and apprenticeships can support progression to senior care worker, team leader, supervisor, deputy manager and registered manager roles. Registered professional roles such as nursing and social work require approved degree-level education and professional registration.</p>
<h2>How this differs from the Care Certificate</h2>
<p>The Care Certificate is a non-accredited induction framework, not a qualification. The Level 2 Adult Social Care Certificate is an accredited qualification. They are separate products and should not be described as equivalent.</p>
<p><strong>Scenario:</strong> An employer advertises a support worker role. The advert says "Level 2 or 3 qualification desirable" but also offers training. Ask whether the training is an accredited qualification or employer training, whether it is funded, and how the role supports you to complete it.</p>
<p><strong>Reflection:</strong> Where do you want to be in two years, and what knowledge, experience or qualification does that role require?</p>
""",
                "check": [
                    q("RQF Level 6 is broadly comparable to which level of study?",
                      ["GCSE", "A level", "Bachelor's degree", "Doctorate"], [2],
                      "Level 6 is bachelor's degree level. Levels 4 and 5 are below degree level, Level 7 is master's level and Level 8 is doctoral level."),
                    q("Which of these are valid ways to develop a career pathway in adult social care? Select all that apply.",
                      ["Completing an accredited qualification", "An apprenticeship", "Building experience with employer training and supervision",
                       "Claiming a qualification you have not achieved"], [0, 1, 2],
                      "Accredited qualifications, apprenticeships and supervised experience are valid routes. Claiming a qualification you have not achieved is dishonest and unsafe."),
                    q("An advert says 'NVQ Level 3 required'. What should you check first?",
                      ["The exact qualification title, awarding organisation, RQF level and whether it is recognised as regulated",
                       "Whether the job pays the most", "Whether you can start tomorrow", "Whether the employer uses the word NVQ"], [0],
                      "The exact title and awarding organisation matter. Check that the qualification is regulated and accepted for the role."),
                ],
            },
            {
                "title": "Module 3 Checking qualifications and avoiding misleading claims",
                "image": "/files/34.jpg",
                "lesson_title": "How to recognise regulated, accredited and non-accredited learning",
                "body": """
<h2>Accredited means regulated</h2>
<p>An accredited qualification is offered by an awarding organisation recognised by a regulator such as Ofqual, CCEA Regulation or Qualifications Wales, or by SQA in Scotland. Regulated qualifications are published with a qualification number and can be checked with the awarding organisation or regulator. They include formal assessment and quality assurance.</p>
<p>Non-accredited courses, such as this one or the Care Certificate knowledge learning, can still be useful. They support continuing professional development and induction, but they do not carry credits, a regulated qualification number or a formal qualification title. Describe them accurately on your CV.</p>
<h2>Warning signs in adverts</h2>
<ul>
<li>"Level 3 equivalent" with no regulated qualification number or awarding organisation.</li>
<li>"Accredited by" a body that is not a recognised regulator.</li>
<li>Guaranteed qualification or guaranteed job in a very short time.</li>
<li>Pressure to pay quickly or to recruit friends.</li>
<li>No clear assessment or appeals process.</li>
</ul>
<h2>Overseas qualifications and right to work</h2>
<p>If you trained overseas, your qualification may need to be compared with UK levels or assessed by a professional body. Right to work checks are separate from qualifications. Your employer and, for regulated professions, the relevant professional regulator can advise.</p>
<p><strong>Scenario:</strong> A one-day online course advertises "Level 3 NVQ Equivalent in Care accredited". You check and find no recognised awarding organisation or regulator. Treat the claim as doubtful. Ask for the awarding organisation and qualification number, and check with the regulator. Do not pay until you are satisfied.</p>
<p><strong>Reflection:</strong> Find one course you are considering and check who regulates its qualification. Record what you find.</p>
""",
                "check": [
                    q("How can you check whether a qualification is regulated and recognised?",
                      ["Check the awarding organisation and regulator (for example Ofqual, Qualifications Wales, CCEA Regulation or SQA) and the qualification number",
                       "Ask the course's own marketing page only", "Assume any course over 10 hours is regulated", "Ask a friend who did a similar course"], [0],
                      "Regulated qualifications are offered by recognised awarding organisations and can be verified with them or the regulator using the qualification details."),
                    q("True or false: Any short course can describe itself as an RQF Level 3 qualification.",
                      ["True", "False"], [1],
                      "Only a regulated qualification offered by a recognised awarding organisation can be described as an RQF qualification at that level."),
                    q("Which should you check before paying for a care qualification? Select all that apply.",
                      ["The exact qualification title and level", "The awarding organisation and its regulator status",
                       "Whether your employer accepts it for the role or progression you want", "Whether the seller uses urgent countdown timers"], [0, 1, 2],
                      "Check the title, level, awarding organisation, regulation status and employer recognition. Urgency tactics are a warning sign, not useful information."),
                ],
            },
        ],
        "final": [
            q("What does NVQ stand for?",
              ["National Vocational Qualification", "National Validation of Qualifications", "New Vocational Quality award", "Nursing Vocational Qualification"], [0],
              "NVQ means National Vocational Qualification, a type of vocational qualification traditionally assessed in the workplace."),
            q("Which statement about the QCF is correct?",
              ["It was replaced by the RQF when Ofqual withdrew its rules in 2015", "It is the current framework for all UK qualifications",
               "It is an accredited qualification in adult care", "It applies only to degrees"], [0],
              "The Qualifications and Credit Framework was withdrawn in 2015 and replaced by the Regulated Qualifications Framework."),
            q("What does RQF stand for?",
              ["Regulated Qualifications Framework", "Registered Quality Framework", "Regional Qualification File", "Royal Qualifications Federation"], [0],
              "RQF means Regulated Qualifications Framework. It describes the level and size of regulated qualifications in England and vocational qualifications in Northern Ireland."),
            q("Which nation uses the SCQF and SQA?",
              ["Scotland", "England", "Wales", "Northern Ireland"], [0],
              "Scotland uses the Scottish Credit and Qualifications Framework (SCQF), with SQA as the qualifications body."),
            q("True or false: Completing this course gives you an NVQ Level 2 in adult care.",
              ["True", "False"], [1],
              "This is an information-only course. It awards no qualification, credits or accredited learning."),
            q("Which statement about RQF Level 2 is generally correct?",
              ["It is comparable to GCSE grades 9 to 4 (A* to C)", "It is comparable to a master's degree",
               "It is only available in Scotland", "It is the highest level in the RQF"], [0],
              "Level 2 is broadly comparable to GCSE grades 9 to 4 (A* to C). Bachelor's degrees are Level 6 and master's degrees are Level 7."),
            q("Which is an accredited qualification for new adult social care workers?",
              ["The Level 2 Adult Social Care Certificate", "The Care Certificate standards", "This course", "A first aid awareness certificate"], [0],
              "The Level 2 Adult Social Care Certificate is an accredited qualification regulated by Ofqual. The Care Certificate is a non-accredited induction framework."),
            q("Which of these are warning signs in a qualification advert? Select all that apply.",
              ["A guaranteed Level 3 qualification with no awarding organisation named", "Pressure to pay immediately",
               "No clear assessment process", "A named regulated awarding organisation and qualification number"], [0, 1, 2],
              "Missing awarding organisation details, high-pressure sales and unclear assessment are warning signs. A named regulated awarding organisation and qualification number are positive signs."),
            q("A job asks for an 'NVQ Level 3 or equivalent'. What is the best way to show you meet it?",
              ["Provide your actual regulated qualification certificate or transcript and explain any relevant experience accurately",
               "Say you have it even if you do not", "Send a screenshot of an unregulated course advert", "Ignore the requirement"], [0],
              "Give accurate evidence of the qualification you hold and discuss relevant experience. Never claim a qualification you do not have."),
            q("Where can you check an overseas qualification's comparability to UK levels?",
              ["With the awarding organisation, a professional body, UK ENIC or the employer as appropriate",
               "Only with the person selling you a course", "Nobody can check overseas qualifications", "By assuming it is Level 6"], [0],
              "Comparability and professional recognition depend on the qualification and role. Use official sources such as UK ENIC for statements of comparability and the relevant professional body for regulated professions."),
        ],
    },
]
