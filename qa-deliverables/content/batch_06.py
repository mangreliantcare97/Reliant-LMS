def q(text, opts, ans, fb):
    return {"q": text, "opts": opts, "ans": ans, "fb": fb}


COURSES = [
    {
        "slug": "gdpr-data-protection",
        "image": "/files/18.jpg",
        "title": "UK GDPR and Data Protection in Care",
        "short": "The principles, lawful bases, individual rights, accountability and breach duties of UK data protection law, updated for the Data (Use and Access) Act 2025.",
        "overview": "This course explains the UK data protection framework as it applies in care settings. It covers the principles of the UK GDPR, lawful bases for processing, special category data, individual rights, accountability and security, breach reporting and the changes introduced by the Data (Use and Access) Act 2025.",
        "audience": "All health and social care staff, managers and volunteers who handle personal or special category data, and anyone who wants a foundation in UK data protection.",
        "prerequisites": "None.",
        "jurisdiction": "United Kingdom (UK GDPR, Data Protection Act 2018 and Data (Use and Access) Act 2025)",
        "duration": 45,
        "tags": "GDPR, data protection, Data Use and Access Act 2025, care, non-accredited",
        "course_type": "Theory only, non-accredited; not legal advice",
        "review_date": "18 December 2026",
        "limitations": "This course is general awareness training, not legal advice. It does not cover every provision of the UK GDPR, Data Protection Act 2018 or Data (Use and Access) Act 2025, or every sector rule. The Information Commissioner's Office updated its guidance during 2026 following the Act. Always follow your employer's current policies and consult your data protection lead for specific decisions. This course does not make you a data protection officer.",
        "objectives": [
            "Explain the UK GDPR principles and identify a lawful basis and special category condition for common care processing.",
            "Describe individual rights and apply data minimisation, accuracy, retention and security in everyday work.",
            "Explain accountability, breach reporting and the main changes brought by the Data (Use and Access) Act 2025.",
        ],
        "sources": ["gdpr_ico", "duaa_ico", "duaa_act", "dpa_2018", "ico_security"],
        "modules": [
            {
                "title": "Module 1 Principles and lawful bases",
                "image": "/files/49.jpg",
                "lesson_title": "The rules for using personal data",
                "body": """
<h2>The UK data protection framework</h2>
<p>Data protection in the UK comes from the UK GDPR, the Data Protection Act 2018 and the Data (Use and Access) Act 2025. The Data (Use and Access) Act 2025 amended parts of the UK GDPR and the 2018 Act. The Information Commissioner's Office (ICO) updated its guidance through 2026. The ICO is the independent regulator.</p>
<h2>The seven principles</h2>
<ol>
<li><strong>Lawfulness, fairness and transparency:</strong> have a lawful reason, be fair and tell people clearly what you do with their data.</li>
<li><strong>Purpose limitation:</strong> collect for specified, explicit and legitimate purposes and do not use it for incompatible new purposes.</li>
<li><strong>Data minimisation:</strong> collect only what is adequate, relevant and necessary.</li>
<li><strong>Accuracy:</strong> keep data accurate and up to date, and correct or erase inaccurate data without delay.</li>
<li><strong>Storage limitation:</strong> keep identifiable data only as long as needed.</li>
<li><strong>Integrity and confidentiality:</strong> keep data secure using appropriate technical and organisational measures.</li>
<li><strong>Accountability:</strong> show how you comply and take responsibility for your data.</li>
</ol>
<h2>Lawful bases</h2>
<p>Processing personal data must have a lawful basis. In care, common bases include:</p>
<ul>
<li><strong>Consent:</strong> the person gives clear, freely given, specific and informed permission, which they can withdraw.</li>
<li><strong>Contract:</strong> processing is needed to provide care or employment under a contract.</li>
<li><strong>Legal obligation:</strong> the law requires processing, for example safeguarding or regulatory duties.</li>
<li><strong>Vital interests:</strong> protecting someone's life or health in an emergency.</li>
<li><strong>Public task:</strong> performing a task in the public interest or exercising official authority.</li>
<li><strong>Legitimate interests:</strong> a legitimate interest that is not overridden by the person's rights.</li>
</ul>
<h2>Special category data</h2>
<p>Health data, race, ethnicity, religion, political opinions, sexual orientation, genetic and biometric data and some other categories are special category data. You need a lawful basis and an additional condition, such as the provision of health or social care or explicit consent. In care, most health and safeguarding processing relies on legal bases and conditions for care and public protection rather than consent alone.</p>
<p><strong>Scenario:</strong> A manager suggests collecting residents' hobbies and dietary preferences "in case it is useful later". You should ask whether the information is necessary for a clear purpose and proportionate. Collect only what is needed for care and explain why.</p>
""",
                "check": [
                    q("Which principle means you should collect only the personal data you need for a clear purpose?",
                      ["Data minimisation", "Storage limitation", "Accountability", "Transparency"], [0],
                      "Data minimisation requires data to be adequate, relevant and limited to what is necessary for the purpose."),
                    q("Which of these are lawful bases for processing personal data? Select all that apply.",
                      ["Consent", "Legal obligation", "Vital interests", "Collecting it because it might be useful one day"], [0, 1, 2],
                      "Consent, legal obligation and vital interests are lawful bases. Speculative collection has no lawful basis."),
                    q("A care team wants to collect data about residents' hobbies for no defined purpose. What is the main problem?",
                      ["It breaches data minimisation and purpose limitation because there is no clear need", "Nothing, because hobbies are harmless",
                       "It is allowed because the residents live in the home", "It is required by the ICO"], [0],
                      "Personal data should only be collected for specified, explicit and legitimate purposes and limited to what is necessary."),
                ],
            },
            {
                "title": "Module 2 Individual rights and good practice",
                "image": "/files/15.jpg",
                "lesson_title": "Respecting people's rights over their information",
                "body": """
<h2>Rights under the UK GDPR</h2>
<p>People have rights over their personal data. In a care setting, these rights belong to the person, not their relatives. They include:</p>
<ul>
<li><strong>The right to be informed</strong> about how their data is used, usually through a privacy notice.</li>
<li><strong>The right of access</strong> to a copy of their personal data and information about how it is processed (a subject access request).</li>
<li><strong>The right to rectification</strong> of inaccurate or incomplete data.</li>
<li><strong>The right to erasure</strong> in certain circumstances, often called the right to be forgotten.</li>
<li><strong>The right to restrict processing</strong> in certain circumstances.</li>
<li><strong>The right to data portability</strong> in certain circumstances.</li>
<li><strong>The right to object</strong> to certain processing.</li>
<li><strong>Rights relating to automated decision-making and profiling.</strong></li>
</ul>
<h2>Rights are not absolute</h2>
<p>The right to erasure and other rights are not absolute. Health and care records may need to be kept because of legal obligations, safeguarding, complaints, or the need to provide safe care. A person cannot demand that a genuine safeguarding concern be deleted. Each request must be considered on its facts, with exemptions applied where the law allows. Do not alter or delete records when someone makes a request.</p>
<h2>Good practice in the care setting</h2>
<ul>
<li>Tell people how their data will be used and who it may be shared with.</li>
<li>Keep records accurate and factual, and correct mistakes properly (do not overwrite history unless policy requires).</li>
<li>Follow retention schedules; do not keep records forever.</li>
<li>Give the person a copy of their data when they ask, through the proper process.</li>
<li>Respect privacy notices and transparency, including accessible formats.</li>
</ul>
<p><strong>Scenario:</strong> A resident asks for a copy of their care records. You should take the request, confirm their identity, pass it to your data protection lead and explain the process. You should not photocopy the record yourself or refuse because the care home owns the paper.</p>
""",
                "check": [
                    q("A resident asks for a copy of their personal data. Which right is this?",
                      ["The right of access (subject access request)", "The right to erasure", "The right to data portability", "The right to object"], [0],
                      "The right of access allows a person to obtain a copy of their personal data and information about how it is processed."),
                    q("Which of these are UK GDPR rights? Select all that apply.",
                      ["Right to rectification", "Right to erasure in certain circumstances", "Right to be informed",
                       "Right to delete all safeguarding records immediately"], [0, 1, 2],
                      "Rectification, erasure in certain circumstances and the right to be informed are rights. Safeguarding records may need to be retained."),
                    q("True or false: The right to erasure is absolute and applies to all care records in every situation.",
                      ["True", "False"], [1],
                      "The right to erasure is qualified. Legal obligations, safeguarding, complaints and care needs may mean records must be kept."),
                ],
            },
            {
                "title": "Module 3 Accountability, security and the DUAA 2025",
                "image": "/files/38.jpg",
                "lesson_title": "Staying compliant and handling breaches",
                "body": """
<h2>Accountability</h2>
<p>Organisations must be able to show how they comply. This includes data protection policies, staff training, privacy notices, records of processing, data protection impact assessments for high-risk processing, contracts with suppliers, access controls, retention schedules and a breach log. Data protection should be built into new services and technology from the start (data protection by design and default).</p>
<h2>Security</h2>
<p>The UK GDPR requires appropriate technical and organisational measures to protect personal data, considering the risks. Examples include access controls, encryption where appropriate, secure disposal, staff training, physical security, backup and business continuity. The ICO's data security advice and security outcomes explain what good practice looks like.</p>
<h2>Personal data breaches</h2>
<p>A breach is a security incident affecting personal data. Report it immediately to your data protection lead. The organisation must assess the risk and, where required, notify the ICO within 72 hours of becoming aware. If the breach is likely to result in a high risk to people's rights and freedoms, the individuals affected must be told without undue delay. Keep a record of all breaches, even those that do not need to be reported.</p>
<h2>The Data (Use and Access) Act 2025</h2>
<p>The Data (Use and Access) Act 2025 made significant changes to UK data protection law. The ICO has published a summary of the changes and updated guidance; all data protection provisions of the Act were in force by 2026. Because the detail is changing, follow your organisation's current policies and the ICO's up-to-date guidance rather than relying on old training materials.</p>
<p><strong>Scenario:</strong> You find a memory stick containing care records in the car park. Do not plug it into a work computer, as it could contain malware. Hand it in to your manager, note when and where it was found and report it as a potential data breach.</p>
""",
                "check": [
                    q("You discover a personal data breach. What should you do?",
                      ["Report it immediately to your data protection lead so the organisation can assess risk and notify the ICO within 72 hours if required",
                       "Delete the evidence and say nothing", "Wait until the next staff meeting", "Tell the affected people before reporting it internally"], [0],
                      "Prompt internal reporting allows the organisation to meet the 72-hour ICO notification deadline where required."),
                    q("Which of these are appropriate security measures for personal data? Select all that apply.",
                      ["Access controls so staff see only what they need", "Encryption where appropriate", "Staff training",
                       "Sharing login passwords across the team"], [0, 1, 2],
                      "Access control, encryption and training are appropriate measures. Sharing passwords increases risk."),
                    q("What is the role of a data protection impact assessment (DPIA)?",
                      ["To identify and reduce high risks to people's data before starting a project or new processing",
                       "To replace data protection training", "To allow personal data to be shared publicly", "To report a data breach to the ICO"], [0],
                      "A DPIA helps identify and mitigate risks from new or high-risk processing before it starts."),
                ],
            },
        ],
        "final": [
            q("Which laws make up the main UK data protection framework?",
              ["The UK GDPR, the Data Protection Act 2018 and the Data (Use and Access) Act 2025",
               "The Care Act 2014 and the Mental Capacity Act 2005", "The Freedom of Information Act 2000 only",
               "The Human Rights Act 1998 only"], [0],
              "The UK GDPR, DPA 2018 and DUAA 2025 form the main data protection framework, with the DUAA amending the earlier rules."),
            q("Which of these are principles of the UK GDPR? Select all that apply.",
              ["Lawfulness, fairness and transparency", "Data minimisation", "Storage limitation", "Collecting as much data as possible"], [0, 1, 2],
              "The principles include lawfulness, fairness and transparency, purpose limitation, data minimisation, accuracy, storage limitation, integrity and confidentiality, and accountability."),
            q("What is data minimisation?",
              ["Collecting only the personal data that is adequate, relevant and necessary for the purpose",
               "Keeping data for as long as possible", "Collecting data without telling people", "Sharing data with everyone who asks"], [0],
              "Data minimisation means you collect and use only what you need for the stated purpose."),
            q("A care home processes health data. What does the UK GDPR require?",
              ["A lawful basis and an additional condition for processing special category data", "No lawful basis because it is care",
               "Only verbal consent from a relative", "Publicly posting a privacy notice"], [0],
              "Health data is special category data, so it needs both a lawful basis and an additional condition, such as the provision of health or social care."),
            q("True or false: Consent is the only lawful basis for processing care records.",
              ["True", "False"], [1],
              "There are several lawful bases, such as legal obligation, public task, vital interests and contract. Care often relies on bases other than consent, alongside an additional condition for health data."),
            q("Which rights do people have under the UK GDPR? Select all that apply.",
              ["The right to be informed", "The right of access", "The right to rectification", "The right to demand immediate deletion of all safeguarding records"], [0, 1, 2],
              "People have the right to be informed, access and rectification, among other rights. Erasure is not absolute and safeguarding records may need to be kept."),
            q("Which statement best describes accountability under the UK GDPR?",
              ["The organisation must be able to show how it complies, with policies, training, records and security measures",
               "Only the IT team is responsible for data protection", "Accountability means never sharing data",
               "Accountability applies only to public bodies"], [0],
              "Accountability requires organisations to take responsibility and demonstrate compliance through policies, training and records."),
            q("What should you do if a relative asks for a copy of a resident's care records?",
              ["Explain that the resident's information belongs to them and refer any request to your data protection lead, unless there is lawful authority to share",
               "Hand over the records because they are family", "Send the records by personal email", "Delete the records so nobody can see them"], [0],
              "Rights belong to the resident. Relatives can only receive information with the resident's consent or another lawful basis. Refer requests appropriately."),
            q("Within what time must an organisation notify the ICO of a reportable personal data breach?",
              ["72 hours of becoming aware of it", "7 days", "30 days", "One month"], [0],
              "Where a breach is likely to result in a risk to people's rights and freedoms, the organisation must notify the ICO within 72 hours of becoming aware."),
            q("What did the Data (Use and Access) Act 2025 do?",
              ["It amended parts of UK data protection law, and the ICO has updated its guidance during 2026",
               "It repealed the UK GDPR entirely", "It only applies to Scotland", "It removed the role of the ICO"], [0],
              "The DUAA 2025 made significant changes to data protection law. The ICO has published a summary and updated guidance, and organisations should follow current policies."),
        ],
    },
    {
        "slug": "health-and-safety-awareness",
        "image": "/files/70.jpg",
        "title": "Health and Safety Awareness in Care Settings",
        "short": "Employer and worker duties, risk assessment, common care hazards, incident reporting and RIDDOR in health and social care.",
        "overview": "This course introduces health and safety law and practice for care settings. It covers the duties of employers and workers, the five steps of risk assessment, common hazards in care, accident and incident reporting, RIDDOR, and how to build a positive safety culture.",
        "audience": "All health and social care staff, volunteers, students and managers. It is especially useful for new starters and refreshers.",
        "prerequisites": "None. Complete task-specific training such as moving and handling, COSHH, fire safety, first aid and infection prevention as required by your employer.",
        "jurisdiction": "Great Britain (England, Scotland and Wales). Northern Ireland has separate health and safety legislation.",
        "duration": 45,
        "tags": "health and safety, risk assessment, RIDDOR, care settings, non-accredited",
        "course_type": "Theory only, non-accredited; local risk assessments and practical training required",
        "review_date": "18 December 2026",
        "limitations": "This course does not replace your employer's health and safety policy, risk assessments, safe systems of work, statutory and mandatory training, or specialist training in moving and handling, COSHH, fire, first aid or infection prevention. It does not cover every hazard or every workplace. RIDDOR reporting is the employer's responsibility; staff should report incidents promptly internally.",
        "objectives": [
            "Explain employer and worker duties under health and safety law.",
            "Carry out the five steps of risk assessment for a routine care task and apply the hierarchy of control.",
            "Recognise common care hazards, report incidents and near misses, and explain when RIDDOR may apply.",
        ],
        "sources": ["hswa_1974", "mgmt_hsw_regs", "hse_risk", "riddor", "hse_hsg220", "cqc_reg12"],
        "modules": [
            {
                "title": "Module 1 Legal duties and risk assessment",
                "image": "/files/72.jpg",
                "lesson_title": "Who does what and how risks are assessed",
                "body": """
<h2>Employer and worker duties</h2>
<p>The Health and Safety at Work etc. Act 1974 (HSWA) requires employers to ensure, so far as is reasonably practicable, the health, safety and welfare of employees and of other people affected by their business, such as residents, service users, visitors and contractors. "Reasonably practicable" means balancing the risk against the time, trouble and cost of controlling it, but cost alone is rarely a good excuse for serious risks.</p>
<p>Workers also have duties under HSWA. You must take reasonable care of your own health and safety and that of others who may be affected by what you do, cooperate with your employer on health and safety, and report hazards and incidents. You must not interfere with or misuse equipment provided for safety.</p>
<h2>The Management of Health and Safety at Work Regulations 1999</h2>
<p>These regulations require employers to assess the risks to workers and others, make arrangements for planning, control, monitoring and review, appoint competent people, provide health surveillance where needed, and give information and training. CQC Regulation 12 also requires care providers in England to assess risks and provide safe care and treatment.</p>
<h2>The five steps of risk assessment</h2>
<ol>
<li><strong>Identify the hazards:</strong> anything that could cause harm.</li>
<li><strong>Decide who might be harmed and how:</strong> residents, staff, visitors, contractors, new or pregnant workers.</li>
<li><strong>Evaluate the risks and decide on precautions:</strong> how likely is harm and how serious, and what controls are needed.</li>
<li><strong>Record your significant findings:</strong> write down the hazards, who is at risk and the controls.</li>
<li><strong>Review and update:</strong> when something changes, after an incident, or at planned intervals.</li>
</ol>
<p>The hierarchy of control works alongside this: eliminate, substitute, engineer, organise and provide PPE last. A hazard is something with the potential to cause harm; a risk is the chance of that harm happening.</p>
<p><strong>Scenario:</strong> A cleaner mops a corridor. The hazard is a slippery floor; residents and staff are at risk of falls. Controls might include a wet floor sign, cleaning one side at a time, using a low-foam method and warning residents. The risk assessment should be recorded and reviewed.</p>
""",
                "check": [
                    q("What is an employer's main duty under the Health and Safety at Work etc. Act 1974?",
                      ["To ensure the health, safety and welfare of employees and others affected by the business so far as is reasonably practicable",
                       "To guarantee that no accident will ever happen", "To report every incident to the police",
                       "To provide health and safety training only to managers"], [0],
                      "HSWA requires employers to protect health, safety and welfare so far as is reasonably practicable, through risk assessment and control."),
                    q("Which of these are steps in the HSE five-step risk assessment? Select all that apply.",
                      ["Identify the hazards", "Decide who might be harmed and how", "Record significant findings and review",
                       "Copy another organisation's risk assessment without looking"], [0, 1, 2],
                      "The five steps are identify, who and how, evaluate and control, record, and review. A generic copied assessment is not suitable and sufficient."),
                    q("True or false: Workers have a duty to take reasonable care of their own health and safety and that of others.",
                      ["True", "False"], [0],
                      "HSWA places duties on workers as well as employers, including taking reasonable care and cooperating with health and safety arrangements."),
                ],
            },
            {
                "title": "Module 2 Common hazards in care settings",
                "image": "/files/65.jpg",
                "lesson_title": "Spotting and controlling everyday risks",
                "body": """
<h2>Common hazards</h2>
<ul>
<li><strong>Slips, trips and falls:</strong> wet floors, clutter, trailing cables, poor lighting, uneven surfaces, unsuitable footwear. These are common causes of injury in care workplaces.</li>
<li><strong>Manual handling:</strong> lifting, moving or supporting people and objects. This needs risk assessment and training; see your moving and handling training.</li>
<li><strong>Violence and aggression:</strong> from residents, relatives, visitors or intruders. Risk assessment, de-escalation training and reporting are essential.</li>
<li><strong>Infection:</strong> exposure to body fluids, respiratory infections and contaminated waste.</li>
<li><strong>Sharps and clinical waste:</strong> needle-stick injuries and exposure to blood-borne viruses.</li>
<li><strong>Medicines:</strong> errors, adverse effects and exposure to hazardous medicines.</li>
<li><strong>Hazardous substances:</strong> cleaning products, disinfectants and laundry chemicals, covered by COSHH.</li>
<li><strong>Fire and electricity:</strong> faulty equipment, overloaded sockets, heaters and smoking.</li>
<li><strong>Lone working:</strong> staff working alone in the community or isolated parts of a building.</li>
<li><strong>Work-related stress and fatigue:</strong> excessive workload, violence, long hours or poor support.</li>
<li><strong>Legionella and water systems:</strong> risks from poorly managed water systems, such as showers and cooling systems.</li>
</ul>
<h2>Controls in practice</h2>
<p>Clean up spills immediately and use warning signs; keep walkways clear; report faulty equipment; follow infection prevention and COSHH procedures; use approved moving and handling equipment; report violence and aggression; and tell your manager if you feel unsafe. The HSE publication HSG220 gives guidance on health and safety in care homes and covers topics such as slips, manual handling, violence, legionella, infection and stress.</p>
<p>Special consideration is needed for new and young workers, pregnant workers, workers with disabilities or health conditions, and agency staff who may not know the local risks. Risk assessments should consider them.</p>
<p><strong>Scenario:</strong> A resident becomes agitated and threatens you in the lounge. You keep a safe distance, use calm communication, call for help from colleagues and follow the person's behaviour support plan and your employer's violence prevention policy. You report the incident at the end of the shift.</p>
""",
                "check": [
                    q("Which of these is a common cause of injury in care workplaces?",
                      ["Slips, trips and falls", "Reading care plans", "Attending meetings", "Washing hands"], [0],
                      "Slips, trips and falls are common causes of injury in care workplaces, along with manual handling and violence."),
                    q("Which controls help reduce slips, trips and falls? Select all that apply.",
                      ["Cleaning spills promptly and using wet floor signs", "Keeping walkways clear of clutter", "Improving lighting",
                       "Leaving cables trailing across corridors"], [0, 1, 2],
                      "Clean spills, keep routes clear and improve lighting. Trailing cables create a trip hazard."),
                    q("A resident threatens you with a walking stick. What should you do first?",
                      ["Ensure your safety and that of others, call for help and follow the local violence and behaviour plan",
                       "Take the stick away by force", "Shout back to assert control", "Ignore it and continue what you were doing"], [0],
                      "Safety comes first. Keep distance, call for help and follow the person's plan and local policy. Report the incident."),
                ],
            },
            {
                "title": "Module 3 Incidents, RIDDOR and safety culture",
                "image": "/files/66.jpg",
                "lesson_title": "Reporting, learning and speaking up",
                "body": """
<h2>Reporting incidents and near misses</h2>
<p>Every accident, injury, violent incident, dangerous occurrence, equipment fault and near miss should be reported promptly through your employer's system. A near miss is an event that could have caused harm but did not. Reporting near misses helps the organisation fix problems before someone is hurt. Record facts without blame, and include the time, place, people involved, what happened and what you did.</p>
<h2>RIDDOR</h2>
<p>RIDDOR stands for the Reporting of Injuries, Diseases and Dangerous Occurrences Regulations 2013. Employers must report certain serious incidents to the Health and Safety Executive (or the relevant regulator) through the RIDDOR reporting system. These include:</p>
<ul>
<li>deaths of workers or other people arising from work activities;</li>
<li>specified serious injuries to workers, such as fractures (other than fingers, thumbs and toes), amputations, dislocations, loss of sight, certain burns and scalds, unconsciousness from head injury or asphyxia, and other specified injuries;</li>
<li>certain injuries to non-workers, such as residents or visitors, where they are taken to hospital for treatment;</li>
<li>certain occupational diseases;</li>
<li>certain dangerous occurrences, such as some electrical, gas or structural incidents;</li>
<li>over-seven-day incapacitation of workers.</li>
</ul>
<p>Staff do not usually report to RIDDOR themselves. Their role is to report incidents internally straight away so the employer can decide whether a report is required. Employers must also keep records and provide first aid and investigation.</p>
<h2>Safety culture and stress</h2>
<p>A positive safety culture means staff feel able to raise concerns, report near misses and suggest improvements without fear. Managers should act on reports and feedback. If you are concerned about unsafe conditions, raise it with your manager, health and safety representative or through your whistleblowing procedure. Work-related stress is a serious hazard; talk to your manager or occupational health about workload, support and practical adjustments.</p>
<p><strong>Scenario:</strong> You slip on a wet floor but do not injure yourself. You should still report it as a near miss, sign the wet floor area or make it safe, and tell the manager so the cleaning schedule and signage can be reviewed.</p>
""",
                "check": [
                    q("Why should a near miss be reported?",
                      ["It shows a risk that could cause harm next time, so controls can be improved", "It is only needed if someone complains",
                       "To get a colleague into trouble", "It is not useful and should be ignored"], [0],
                      "Near misses are free lessons. Reporting them helps the employer identify and fix hazards before an injury occurs."),
                    q("Which of these should be reported through your employer's incident system? Select all that apply.",
                      ["An accident causing a back strain", "A violent incident with a resident", "A near miss where a box fell but missed someone",
                       "A minor issue that you are too busy to record"], [0, 1, 2],
                      "Accidents, violence and near misses all need reporting. These reports help protect staff and residents."),
                    q("True or false: Staff should report a serious incident promptly so the employer can decide whether it must be reported under RIDDOR.",
                      ["True", "False"], [0],
                      "Employers are responsible for RIDDOR reporting. Staff must report incidents internally promptly so the employer can decide and meet legal deadlines."),
                ],
            },
        ],
        "final": [
            q("What is the main law setting out employer and worker health and safety duties in Great Britain?",
              ["The Health and Safety at Work etc. Act 1974", "The Care Act 2014", "The Health and Safety (First-Aid) Regulations 1981", "The Fire Safety Act 2021"], [0],
              "HSWA 1974 places broad duties on employers and workers. Other regulations add specific requirements."),
            q("What does 'so far as is reasonably practicable' mean?",
              ["Weighing the risk against the time, trouble and cost of controlling it, but not using cost as an excuse to leave serious risks",
               "Doing nothing if it costs money", "Doing only what is written in the policy", "Guaranteeing that no harm will ever occur"], [0],
              "The duty is qualified by reasonable practicability. Serious risks must be controlled even if there is cost, unless the sacrifice is grossly disproportionate."),
            q("Which of these are steps in the five-step risk assessment? Select all that apply.",
              ["Identify hazards", "Decide who might be harmed and how", "Evaluate risks and decide precautions",
                       "Ignore the risk if it is inconvenient"], [0, 1, 2],
              "The five steps are identify, who and how, evaluate and control, record, and review."),
            q("Which of these are common hazards in care settings? Select all that apply.",
              ["Slips, trips and falls", "Manual handling", "Violence and aggression", "Washing hands properly"], [0, 1, 2],
              "Slips, manual handling and violence are common hazards. Good hand hygiene is a control, not a hazard."),
            q("What is the hierarchy of control?",
              ["The order of controls from most effective to least, ending with PPE", "A list of staff grades",
               "A method for disciplining staff", "A type of fire extinguisher"], [0],
              "The hierarchy puts elimination, substitution, engineering and organisational controls before PPE, which is the last line of defence."),
            q("True or false: A worker has a duty to report hazards and accidents.",
              ["True", "False"], [0],
              "Workers must cooperate with health and safety arrangements and report hazards, accidents and near misses."),
            q("What does RIDDOR stand for?",
              ["Reporting of Injuries, Diseases and Dangerous Occurrences Regulations", "Reporting of Incidents, Damages and Occupational Risks",
               "Register of Injuries, Diseases and Other Records", "Regulations for Incident Data and Organisational Reporting"], [0],
              "RIDDOR is the Reporting of Injuries, Diseases and Dangerous Occurrences Regulations 2013."),
            q("Which incidents may need to be reported to HSE under RIDDOR by the employer? Select all that apply.",
              ["A worker's serious fracture from a fall at work", "A work-related death", "A specified dangerous occurrence",
                       "A paper cut that needs a plaster"], [0, 1, 2],
              "Deaths, specified serious injuries, occupational diseases and dangerous occurrences may be reportable. Minor first-aid cases are not."),
            q("You feel unsafe because a hoist is making a grinding noise. What should you do?",
              ["Stop using it, label it as out of use, report it immediately and use an alternative safe approach",
               "Keep using it until it breaks", "Cover your ears and carry on", "Only mention it at your annual review"], [0],
              "Report equipment faults immediately, take it out of use and follow the local procedure. Do not use faulty equipment."),
            q("What is a positive health and safety culture?",
              ["Staff feel able to raise concerns and report incidents without blame, and managers act on them",
               "Staff are punished for every report", "Incidents are hidden to protect the organisation",
               "Only managers discuss safety"], [0],
              "A positive culture encourages open reporting, learning and action. Blame and concealment make workplaces less safe."),
        ],
    },
    {
        "slug": "infection-prevention-control",
        "image": "/files/21.jpg",
        "title": "Infection Prevention and Control in Adult Social Care",
        "short": "Standard infection control precautions, hand hygiene, PPE, cleaning, waste, sharps and outbreak response for adult social care staff in England.",
        "overview": "This course explains how infections spread and how to prevent them in adult social care. It covers standard infection control precautions, hand hygiene, PPE, cleaning and waste, sharps safety, outbreak recognition and reporting, and the key national guidance for England.",
        "audience": "All staff working in adult social care in England, including care homes, home care, supported living and day services, plus ancillary, kitchen and laundry staff.",
        "prerequisites": "None. Complete your employer's practical hand hygiene and PPE training and local IPC induction alongside this course.",
        "jurisdiction": "England (Health and Social Care Act 2008 Code of Practice; National Infection Prevention and Control Manual for England; UKHSA adult social care guidance)",
        "duration": 50,
        "tags": "infection prevention and control, IPC, hand hygiene, PPE, outbreaks, adult social care",
        "course_type": "Theory only, non-accredited; practical hand hygiene, PPE and local policy training required",
        "review_date": "18 December 2026",
        "limitations": "This course does not replace practical IPC training, your employer's IPC policy and outbreak management plan, or specialist advice from an infection prevention and control team or UK Health Security Agency. It covers adult social care in England; clinical settings and other UK nations have different guidance. National guidance changes frequently, so check the latest NIPCM and UKHSA guidance before relying on particular details.",
        "objectives": [
            "Explain how infections spread and apply standard infection control precautions in everyday care.",
            "Carry out safe hand hygiene and use PPE, cleaning, waste and sharps procedures correctly.",
            "Recognise an outbreak, report it promptly and support outbreak control measures.",
        ],
        "sources": ["ipc_code", "nipcm", "ukhsa_ipc_asc", "ukhsa_standard_precautions", "ukhsa_outbreaks_asc", "ukhsa_report_ari", "ukhsa_outbreak_toolkit", "asc_guidance_collection", "cqc_reg12"],
        "modules": [
            {
                "title": "Module 1 How infections spread and standard precautions",
                "image": "/files/64.jpg",
                "lesson_title": "Breaking the chain of infection",
                "body": """
<h2>Why IPC matters in adult social care</h2>
<p>People receiving adult social care are often older, frail, living with long-term conditions or immunosuppressed. Infections can spread quickly in communal living and can be serious. Good infection prevention and control (IPC) protects residents, staff and visitors, reduces hospital admissions and keeps services running.</p>
<h2>The chain of infection</h2>
<p>An infection spreads through a chain: an infectious agent (for example a virus or bacterium), a reservoir (people, equipment, surfaces, water), a portal of exit (for example respiratory droplets, faeces, urine, wounds), a route of transmission (contact, droplets, airborne, or via food and water), a portal of entry (mouth, nose, eyes, broken skin, catheters) and a susceptible person. Breaking any link stops the spread.</p>
<h2>Standard infection control precautions</h2>
<p>UKHSA's IPC resource for adult social care, published in October 2026, sets out standard infection control precautions (SICPs) that apply to all care, every day. These include:</p>
<ul>
<li>hand hygiene at the right moments;</li>
<li>risk assessment for each task and use of personal protective equipment (PPE);</li>
<li>respiratory and cough etiquette;</li>
<li>safe management of the care environment, including cleaning and decontamination;</li>
<li>safe management of linen and waste;</li>
<li>safe handling of sharps and blood and body fluids;</li>
<li>safe disposal of waste and correct management of spills.</li>
</ul>
<h2>The legal and policy framework</h2>
<p>In England, the Health and Social Care Act 2008 Code of Practice on the prevention and control of infections and related guidance (updated December 2022) sets out ten criteria registered providers must meet. The National Infection Prevention and Control Manual (NIPCM) for England brings together national IPC guidance, and UKHSA publishes specific guidance for adult social care settings. CQC Regulation 12 also requires safe care and treatment.</p>
<p><strong>Scenario:</strong> You are about to support a resident with personal care and notice they have developed a new cough. You should assess the risk, follow respiratory and PPE guidance, and report the change to your manager or nurse. You may need to wear a mask and encourage the resident to follow respiratory etiquette.</p>
""",
                "check": [
                    q("What is the single most effective way to prevent the spread of infection in care settings?",
                      ["Hand hygiene at the right moments", "Taking antibiotics regularly", "Wearing gloves at all times", "Keeping residents in their rooms"], [0],
                      "Hand hygiene is the most effective single measure to reduce healthcare-associated infections. It should be performed at key moments."),
                    q("Which of these are standard infection control precautions in adult social care? Select all that apply.",
                      ["Hand hygiene", "Use of PPE based on risk", "Cleaning and safe waste management", "Giving antibiotics to all contacts"], [0, 1, 2],
                      "SICPs include hand hygiene, PPE, cleaning, waste and sharps safety. Antibiotics are not a routine prevention measure and should not be given indiscriminately."),
                    q("A resident has a new cough. What should you consider first?",
                      ["Assess the risk, follow respiratory and PPE guidance and report the change to your manager or nurse",
                       "Ignore it because coughs are normal", "Ask the resident to leave the building", "Stop giving them fluids"], [0],
                      "New respiratory symptoms need assessment, standard precautions, appropriate PPE and reporting so the care plan and IPC measures can be updated."),
                ],
            },
            {
                "title": "Module 2 Hand hygiene, PPE, cleaning, waste and sharps",
                "image": "/files/70.jpg",
                "lesson_title": "Everyday safe practice",
                "body": """
<h2>Hand hygiene</h2>
<p>Clean your hands with soap and water or an alcohol-based hand rub at key moments: before touching a person, before a clean or aseptic procedure, after exposure to body fluids, after touching a person and after touching their surroundings. Use soap and water when hands are visibly soiled, after using the toilet, and when caring for someone with diarrhoea and vomiting or a norovirus or Clostridioides difficile infection, because alcohol does not kill some spores. Follow local hand hygiene technique. Keep nails short, clean and unpainted, avoid artificial nails and remove wrist and hand jewellery when providing care, in line with local policy.</p>
<h2>Personal protective equipment (PPE)</h2>
<p>PPE protects you, residents and others. Gloves and aprons are used for tasks involving contact with body fluids or contaminated surfaces, and face masks or eye protection may be needed for tasks with a risk of splashes or respiratory droplets. Assess the risk for each task. Put PPE on before the task, change it between residents and between dirty and clean tasks, remove it safely and clean your hands afterwards. Gloves are not a substitute for hand hygiene. Do not wash or decontaminate disposable gloves.</p>
<h2>Cleaning, linen, waste and sharps</h2>
<ul>
<li>Clean surfaces and equipment before disinfecting. Follow the product instructions and contact times, and use COSHH controls for chemicals.</li>
<li>Clean frequently touched surfaces regularly and after spills or contamination.</li>
<li>Handle linen safely: do not shake it, bag it at the point of use, and follow local colour coding and laundry procedures.</li>
<li>Segregate waste correctly, for example general, offensive, clinical or sharps waste according to local policy. Never place sharps in general waste.</li>
<li>Handle sharps safely: never resheath needles, dispose of them immediately in an approved sharps container, and follow the local needle-stick exposure policy if injured.</li>
<li>Clean spills of blood and body fluids promptly using the correct PPE, spill kit and disinfectant.</li>
</ul>
<p><strong>Scenario:</strong> You find a used needle on the floor near a bin. Do not touch it with your hands. Alert others, use the approved sharps retrieval equipment or ask a trained colleague, place it in a sharps container and report the incident so the area can be reviewed.</p>
""",
                "check": [
                    q("When should you clean your hands with soap and water rather than alcohol gel?",
                      ["When hands are visibly soiled, after using the toilet, or when caring for someone with diarrhoea and vomiting or norovirus",
                       "Only before eating", "Only after gloves are removed", "Never; alcohol gel is always better"], [0],
                      "Soap and water is needed when hands are visibly soiled and for organisms not killed by alcohol, such as norovirus and C. difficile spores."),
                    q("True or false: Wearing disposable gloves replaces the need to clean your hands.",
                      ["True", "False"], [1],
                      "Gloves do not replace hand hygiene. Clean your hands before putting gloves on and after removing them, and change gloves between residents and tasks."),
                    q("Which of these are safe sharps practices? Select all that apply.",
                      ["Disposing of sharps immediately in an approved sharps container", "Never resheathing needles by hand",
                       "Following the local needle-stick exposure policy after an injury", "Putting used needles in a general waste bin"], [0, 1, 2],
                      "Dispose of sharps immediately in the correct container, do not resheath, and follow the exposure policy after injury. General waste is unsafe."),
                ],
            },
            {
                "title": "Module 3 Outbreaks: recognise, report, control",
                "image": "/files/65.jpg",
                "lesson_title": "When infection spreads in a service",
                "body": """
<h2>Recognising an outbreak</h2>
<p>An outbreak is usually more cases of an infection than expected in a place and time. Common examples in adult social care include diarrhoea and vomiting (often norovirus), respiratory infections such as COVID-19, influenza or RSV, scabies, and multidrug-resistant organisms. Even two linked cases of diarrhoea and vomiting might signal an outbreak in a care home. Do not wait for many cases before raising the alarm.</p>
<p>UKHSA's guidance for adult social care, including its resource published in October 2026 and its reporting routes for outbreaks of acute respiratory infection, sets out how to report and manage incidents. The Health and Social Care Act 2008 Code of Practice also requires providers to have arrangements for managing outbreaks and infections.</p>
<h2>Reporting</h2>
<p>Tell your manager, nurse or infection prevention lead immediately if you notice:</p>
<ul>
<li>more than one resident or staff member with the same symptoms;</li>
<li>a cluster of diarrhoea and vomiting, respiratory illness or unexplained rashes;</li>
<li>a serious infectious disease or a suspected outbreak;</li>
<li>any infection that could spread easily in your setting.</li>
</ul>
<p>Your organisation will decide whether to report to UKHSA and other bodies, and will follow local NHS and public health arrangements.</p>
<h2>Outbreak control measures</h2>
<ul>
<li>Reinforce hand hygiene and use soap and water for diarrhoea and vomiting.</li>
<li>Use PPE as advised and isolate or cohort affected residents where possible, with dedicated staff and equipment.</li>
<li>Stop communal activities, group dining and non-essential visits as directed by your outbreak plan.</li>
<li>Increase cleaning and disinfection of frequently touched surfaces, bathrooms and shared equipment.</li>
<li>Restrict staff movement between areas and arrange exclusion and return-to-work for unwell staff.</li>
<li>Keep records of cases and actions, and take advice from UKHSA or your IPC team.</li>
<li>Support affected residents with fluids, comfort and clinical advice, and inform families appropriately.</li>
</ul>
<p><strong>Scenario:</strong> On Monday morning, three residents in the same unit have vomited overnight and have diarrhoea. You report this immediately to the manager as a suspected outbreak, help isolate the affected residents, use soap and water for hand hygiene, wear PPE, and increase cleaning. The manager contacts UKHSA and the local health protection arrangements.</p>
""",
                "check": [
                    q("Three residents on one unit develop diarrhoea and vomiting within 24 hours. What should you do?",
                      ["Report it immediately to the manager or IPC lead as a suspected outbreak and begin outbreak control measures",
                       "Wait a week to see if it spreads", "Assume it is food poisoning and do nothing else",
                       "Move all residents to another building without telling anyone"], [0],
                      "Clusters of diarrhoea and vomiting suggest an outbreak, such as norovirus. Report promptly and start control measures."),
                    q("Which measures help control an outbreak in a care home? Select all that apply.",
                      ["Enhanced hand hygiene with soap and water", "Using PPE and isolating or cohorting affected residents where possible",
                       "Increasing cleaning of shared surfaces", "Sharing equipment between affected and unaffected residents"], [0, 1, 2],
                      "Enhanced hand hygiene, PPE, isolation or cohorting and increased cleaning help contain outbreaks. Sharing equipment spreads infection."),
                    q("A staff member develops diarrhoea and vomiting before a shift. What should they do?",
                      ["Stay off work, tell their manager and usually return only after at least 48 hours without symptoms, following policy",
                       "Come to work and wear gloves", "Take medicine to stop the symptoms and work as normal",
                       "Work only in the kitchen"], [0],
                      "Staff with diarrhoea or vomiting must stay off work and follow the exclusion policy, usually at least 48 hours after symptoms stop."),
                ],
            },
        ],
        "final": [
            q("Which national code sets out ten criteria for infection prevention and control for registered providers in England?",
              ["The Health and Social Care Act 2008 Code of Practice on the prevention and control of infections",
               "The National Infection Prevention and Control Manual for Scotland", "The Equality Act 2010",
               "The Reporting of Injuries, Diseases and Dangerous Occurrences Regulations"], [0],
              "The HSCA 2008 Code of Practice on the prevention and control of infections and related guidance applies to registered providers in England."),
            q("What is the most effective single measure for preventing the spread of infection?",
              ["Hand hygiene at key moments", "Wearing a mask all day", "Giving antibiotics to all residents", "Closing the care home to visitors"], [0],
              "Hand hygiene at the right moments is the single most effective measure, supported by PPE, cleaning and other precautions."),
            q("Which of these are routes by which infections can spread? Select all that apply.",
              ["Contact with contaminated hands or surfaces", "Respiratory droplets", "Contaminated food or water", "Reading a care plan"], [0, 1, 2],
              "Infections spread through contact, droplets, airborne particles and contaminated food, water or equipment. Reading a care plan does not spread infection."),
            q("When must you use soap and water rather than alcohol gel?",
              ["When hands are visibly soiled or after caring for someone with diarrhoea and vomiting or norovirus",
               "Only after using the toilet", "Never", "Only before handling food"], [0],
              "Soap and water is needed when hands are visibly dirty and for organisms such as norovirus and C. difficile that alcohol does not reliably kill."),
            q("True or false: Gloves can be washed and reused for the same resident.",
              ["True", "False"], [1],
              "Disposable gloves must not be washed or reused. Change them between residents and tasks and clean your hands after removal."),
            q("How should used needles be handled?",
              ["Dispose of them immediately in an approved sharps container without resheathing by hand",
               "Recap them carefully and put them in a bin", "Leave them for the cleaner", "Bend them before disposal"], [0],
              "Never resheath needles by hand. Dispose of them immediately at the point of use in an approved sharps container."),
            q("You find a spill of blood on the floor. What should you do?",
              ["Wear appropriate PPE, use the correct spill kit and disinfectant, clean up following policy and report the incident",
               "Wipe it with a paper towel and carry on", "Wash it into the nearest drain", "Ask a resident to step over it"], [0],
              "Blood spills need PPE, the correct spill kit and disinfectant, safe disposal and reporting."),
            q("What might indicate an outbreak in a care setting?",
              ["More cases of the same infection than expected in the setting and time period", "One resident with a cough",
               "A staff member with a cold", "A resident feeling tired"], [0],
              "An outbreak is usually more cases than expected. Clusters of similar symptoms should be reported promptly."),
            q("Which actions are part of outbreak management in adult social care? Select all that apply.",
              ["Isolating or cohorting affected residents where possible", "Increasing cleaning", "Reporting to the manager and following UKHSA or health protection advice",
                       "Holding a communal party to keep spirits up"], [0, 1, 2],
              "Outbreak measures include isolation or cohorting, enhanced cleaning and reporting. Communal gatherings spread infection."),
            q("Which statement about staff illness is correct?",
              ["Staff with diarrhoea or vomiting should stay off work and usually return at least 48 hours after symptoms stop, following local policy",
               "Staff should always work through vomiting and diarrhoea", "Staff should return as soon as they feel hungry",
               "Staff should not tell their manager"], [0],
              "Exclusion protects residents and colleagues. Follow your employer's policy and medical advice."),
        ],
    },
]
