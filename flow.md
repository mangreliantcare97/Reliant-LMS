# Frappe Learning — Complete System and Feature Flows

> **What this document is.** One map of how the whole project works, then a separate
> flow for every feature, each with the technology that powers it.
> All diagrams are [Mermaid](https://mermaid.js.org/) flowcharts with explicit colours,
> so they render like a Lucidchart board in GitHub, GitLab, Obsidian, VS Code
> (Markdown Preview Mermaid Support) and can also be imported straight into Lucidchart
> (`Import > Mermaid`).

---

## How to read the diagrams

| Colour | Meaning |
|---|---|
| 🟦 Blue | Browser / client tier (Vue SPA, PWA) |
| 🟩 Green | Server tier (Frappe whitelisted methods, controllers, hooks) |
| 🟨 Amber | Data tier (MariaDB/Postgres documents, files, cache) |
| 🟪 Purple | Async tier (background jobs, scheduler, realtime, webhooks) |
| 🩷 Pink | External service (payments, AI providers, Google, MCP gateway) |
| 🟧 Orange | Decision / gate (permission or validation) |
| 🟥 Red | Refusal / failure path |
| 🟦 Teal | Terminal state (done, issued, delivered) |

Each feature section ends with a **Technology used** table naming the exact layers and
files, so a reader can jump from the picture to the code.

**Wide maps.** The three architecture maps (sections 1–3) are poster-sized on purpose: a
preview shrinks them to fit its column, so zoom in (`Ctrl` + in any viewer) or import the
block into Lucidchart to read them at full size.

**Repository anchors used throughout**

| Layer | Path |
|---|---|
| SPA shell | `lms/www/_lms.html` (build output of `frontend/index.html`) |
| Routes | `frontend/src/routes.js` |
| Pages / components | `frontend/src/pages/`, `frontend/src/components/` |
| HTTP API | `lms/lms/api.py` (189 whitelisted methods) |
| Reads for pages and lists | `lms/lms/utils.py` (219 methods) |
| Permissions | `lms/lms/permissions.py`, `has_permission` / `permission_query_conditions` hooks |
| DocTypes | `lms/lms/doctype/` (70 doctypes) |
| Hooks | `lms/hooks.py` |
| AI (Lumi) | `lms/lms/ai/` |

---

## 1. Master flow — the whole system at a glance

```mermaid
flowchart TD
  subgraph USERS["Who uses it"]
    U1["Learner<br/>LMS Student"]
    U2["Course Creator"]
    U3["Batch Evaluator"]
    U4["Admin / Moderator"]
    U5["AI assistant<br/>via MCP"]
  end

  subgraph CLIENT["Client tier · Vue 3 in the browser or installed PWA"]
    C1["Vue 3 SPA<br/>served at /lms"]
    C2["Vue Router + Pinia<br/>routes, session, settings"]
    C3["frappe-ui + Tailwind<br/>the component layer"]
    C4["Editors and media<br/>Editor.js, CodeMirror, Plyr, pdf.js, ECharts"]
    C5["Realtime socket<br/>+ PWA service worker"]
  end

  subgraph SERVER["Server tier · Frappe Framework v17 on Python 3.14"]
    S1["Website route rule<br/>/lms/&lt;path&gt; renders _lms"]
    S2["Whitelisted methods<br/>api.py, utils.py, ai/api.py"]
    S3["Permission layer<br/>has_permission + query conditions"]
    S4["DocType controllers<br/>validate, on_update, after_insert"]
    S5["doc_events<br/>telemetry, badges, realtime, AI sync"]
    S6["Jinja pages and renderers<br/>certificates, SCORM player"]
  end

  subgraph DATA["Data tier"]
    D1["MariaDB / PostgreSQL<br/>70 LMS DocTypes + core"]
    D2["File store<br/>media, submissions, SCORM"]
    D3["Redis<br/>cache, sessions, queues"]
    D4["Search index<br/>sqlite_search"]
  end

  subgraph ASYNC["Async tier"]
    A1["Scheduler<br/>hourly + daily jobs"]
    A2["Background jobs<br/>frappe.enqueue"]
    A3["Realtime server<br/>socket.io"]
    A4["Telemetry<br/>Pulse events"]
  end

  subgraph EXTERNAL["External services"]
    E1["Payments<br/>frappe/payments"]
    E2["AI providers<br/>Gemini, OpenAI, Anthropic, Groq"]
    E3["Speech<br/>Whisper, TTS voices"]
    E4["Google Calendar"]
    E5["MCP gateway"]
    E6["Raven + SMTP"]
  end

  U1 --> C1
  U2 --> C1
  U3 --> C1
  U4 --> C1
  U5 --> E5

  C1 --> C2
  C1 --> C3
  C1 --> C4
  C1 --> C5
  C5 <--> A3

  C2 -->|"navigation / first load"| S1
  C3 -->|"REST calls"| S2
  C4 -->|"uploads"| D2

  S1 --> S6
  S2 --> S3
  S3 -->|"allowed"| S4
  S3 -->|"refused"| S2
  S4 --> S5
  S5 --> A4
  S4 --> D1
  S2 --> D3
  S2 --> D4
  S6 --> D1

  S4 -.->|"enqueue"| A2
  A1 --> S4
  A2 --> D1
  A4 --> E5
  S2 --> E1
  S2 --> E2
  S2 --> E3
  S2 --> E4
  S5 --> E6
  A2 --> E6

  classDef actor fill:#E0F2FE,stroke:#0369A1,color:#0C4A6E,stroke-width:2px
  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef data fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px
  classDef async fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px
  classDef external fill:#FCE7F3,stroke:#BE185D,color:#831843,stroke-width:2px

  class U1,U2,U3,U4,U5 actor
  class C1,C2,C3,C4,C5 client
  class S1,S2,S3,S4,S5,S6 server
  class D1,D2,D3,D4 data
  class A1,A2,A3,A4 async
  class E1,E2,E3,E4,E5,E6 external
```

### The end-to-end story in one line each

1. A request for `/lms/...` hits the website route rule and is answered with the pre-built
   SPA shell; Vue Router then renders the right page.
2. Every page reads and writes through whitelisted Python methods, which first ask
   `lms.lms.permissions` whether the caller may do this.
3. Business rules live in DocType controllers, which save to the database and fire
   `doc_events` (badges, telemetry, realtime, AI lesson material sync).
4. Anything slow — AI drafting, certificate batches, emails, transcript reading — is pushed
   to a background job; the scheduler runs hourly and daily maintenance.
5. Money and AI are delegated to external services, and each outcome is recorded back as an
   `LMS Payment`, `LMS Certificate`, `Flow Session` or telemetry event.

---

## 2. Request lifecycle — how one click becomes a database row

```mermaid
flowchart TD
  subgraph REQ["1 · The request leaves the browser"]
    direction LR
    A["Click in the SPA"] --> B["Pinia store or<br/>frappe-ui resource"] --> C{"GET or POST?"}
    C -->|"GET"| D["frappe-ui call<br/>read method"]
    C -->|"POST"| E["frappe-ui call<br/>write method"]
    D --> F["/api/method/lms.lms..."]
    E --> F
    F --> G["CSRF + session check"]
  end

  subgraph GATE["2 · The server decides whether to run it"]
    direction LR
    H{"Whitelisted?<br/>rate limited?"}
    H -->|"no"| X["403 / 429<br/>refused"]
    H -->|"yes"| I["Permission helper<br/>has_permission / query condition"]
    I --> J{"Allowed?"}
    J -->|"no"| X
    J -->|"yes"| K["Whitelisted function<br/>api.py / utils.py / ai/api.py"]
  end

  subgraph WRITE["3 · The write lands and the answer comes back"]
    direction LR
    L["frappe.get_doc / get_all / new_doc"] --> M["DocType controller<br/>validate, before_save"]
    M --> N{"Passes rules?"}
    N -->|"no"| Y["frappe.throw<br/>ValidationError"]
    N -->|"yes"| O["db_insert / db_update"]
    O --> P["doc_events fire<br/>telemetry, badges, realtime, AI sync"]
    P --> Q["Response JSON to the SPA"]
    Q --> R["Store updates, reactive re-render"]
    Y --> Q
  end

  G --> H
  K --> L

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef data fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px

  class A,B,R client
  class C,D,E,F,G,I,K,L,M,O,P,Q server
  class N,J decide
  class X,Y fail
```

**Technology used**

| Layer | Technology | Where |
|---|---|---|
| Transport | REST over `/api/method/*`, JSON | `frappe-ui` resources in pages |
| Session | Frappe cookie session; CSRF token on POST | framework |
| Guard | `allow_guest`, `methods=["POST"]`, `frappe.rate_limiter.rate_limit` | `lms/lms/api.py`, `lms/lms/ai/api.py` |
| Authorisation | `has_permission`, `permission_query_conditions`, `has_website_permission` | `lms/lms/permissions.py`, `lms/hooks.py` |
| Validation | DocType controller hooks | `lms/lms/doctype/*/` |
| Side effects | `doc_events`, `scheduler_events`, `after_migrate` | `lms/hooks.py` |

---

## 3. Core data model map

```mermaid
flowchart LR
  COURSE["LMS Course"] --> CHAP["Course Chapter"]
  CHAP --> LES["Course Lesson"]
  LES -->|"content blocks"| QUIZ["LMS Quiz"]
  LES -->|"content blocks"| ASSN["LMS Assignment"]
  QUIZ --> Q["LMS Question"]
  ASSN --> ASSUB["LMS Assignment Submission"]
  QUIZ --> QSUB["LMS Quiz Submission"]
  COURSE --> ENR["LMS Enrollment"]
  ENR --> PROG["LMS Course Progress"]
  ENR --> CERT["LMS Certificate"]
  ENR --> PAY["LMS Payment"]
  COURSE --> REV["LMS Course Review"]
  COURSE --> CHAPREF["Chapter Reference"]
  CHAP --> LESREF["Lesson Reference"]
  BATCH["LMS Batch"] --> BENR["LMS Batch Enrollment"]
  BATCH --> BCOURSE["Batch Course"]
  BATCH --> TBL["LMS Batch Timetable"]
  BATCH --> FB["LMS Batch Feedback"]
  BATCH --> CERT
  PROG2["LMS Program"] --> PCOURSE["LMS Program Course"]
  PROG2 --> PMEM["LMS Program Member"]
  CERT --> CEVAL["LMS Certificate Evaluation"]
  CREQ["LMS Certificate Request"] --> CEVAL
  COUPON["LMS Coupon"] --> PAY
  PRICE["LMS Price"] --> COURSE
  BADGE["LMS Badge"] --> BADGEASSIGN["LMS Badge Assignment"]

  classDef core fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef assess fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px
  classDef learner fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef money fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px

  class COURSE,CHAP,LES,CHAPREF,LESREF,BATCH,BCOURSE,TBL,FB,PROG2,PCOURSE core
  class QUIZ,ASSN,Q,ASSUB,QSUB assess
  class ENR,PROG,CERT,CEVAL,CREQ,BENR,PMEM learner
  class PAY,COUPON,PRICE,BADGE,BADGEASSIGN money
```

---

## 4. Feature flows

### 4.1 Onboarding, sign-up, sign-in and role assignment

A new learner meets this section twice: once at **sign-up**, which creates a disabled account
that waits for a staff member, and once at **sign-in**, which turns a password into a session
and a landing page. The role branches are the same in both.

#### 4.1a Sign-up and staff activation

```mermaid
flowchart TD
  A["Visitor opens /login"] --> B{"Signed in already?"}
  B -->|"yes"| Z["Role landing · see 4.1b"]
  B -->|"no"| C["LMS sign-up form<br/>lms/templates/signup-form.html"]
  C --> D["Browser side checks<br/>name, valid email, 8+ characters,<br/>passwords match, category, terms"]
  D -->|"invalid"| C
  D -->|"valid"| E["POST lms.lms.user.sign_up<br/>guest · POST only · rate limited"]
  E --> F{"Sign-up switched off,<br/>or over the hourly cap?"}
  F -->|"yes"| X["Banner · Sign Up is disabled<br/>or 429 Temporarily Disabled"]
  F -->|"no"| G{"Password shorter<br/>than 8 characters?"}
  G -->|"yes"| Y["(0, message)<br/>shown in the error banner"]
  G -->|"no"| H{"A User with that<br/>email already exists?"}
  H -->|"yes"| W["The same reply as a new sign-up<br/>so no account is revealed"]
  H -->|"no"| I["create_pending_user<br/>enabled = 0 · signup_pending = 1<br/>LMS Student role · country from IP"]
  I --> J["Staff list it with<br/>get_pending_signups"]
  J --> K{"Staff decision"}
  K -->|"approve_signup"| L["enabled = 1 · signup_pending = 0<br/>LMS Student role ensured"]
  K -->|"reject_signup"| M["User and its __Auth row deleted"]
  L --> N["Learner can now sign in · 4.1b"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px

  class A,C,Z client
  class D,E,I,J server
  class B,F,G,H,K decide
  class X,Y,W,M fail
  class L,N done
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Sign-up form | Custom Jinja signup template, always LMS's own | `signup_form_template = lms.plugins.show_custom_signup` → `lms/templates/signup-form.html` |
| Sign-up endpoint | `allow_guest=True`, POST only, `rate_limit(get_signup_limit, 60)` | `lms/lms/user.py::sign_up` |
| Framework sign-up redirect | `override_whitelisted_methods` | `frappe.core.doctype.user.user.sign_up` → `lms/lms/user.py::framework_sign_up` |
| Account made disabled | `enabled = 0`, `signup_pending = 1`, role from `signup_role()` | `lms/lms/user.py::create_pending_user` |
| Sitewide cap | `System Settings.max_signups_allowed_per_hour` (300 default) over `frappe.db.get_creation_count` | `lms/lms/user.py::over_signup_limit` |
| Approval list | `get_pending_signups` for staff roles, `password_set` read from `__Auth` | `lms/lms/user.py` |
| Approve / reject | `approve_signup`, `reject_signup` (deletes the `__Auth` row too) | `lms/lms/user.py` |
| Approval UI | Members → Pending Approvals in the Settings dialog | `frontend/src/components/Settings/Members/PendingApprovals.vue` |

#### 4.1b Sign-in, session and where you land

```mermaid
flowchart TD
  A["Visitor opens /lms<br/>or a protected action"] --> B{"Session cookie valid?"}
  B -->|"yes"| S["SPA boots with bootinfo<br/>user, roles, settings, sidebar"]
  B -->|"no"| C["redirectToLogin<br/>/login?redirect-to=…"]
  C --> D{"How do they sign in?"}
  D -->|"email + password"| E["POST /api/method/login<br/>Frappe Session.login"]
  D -->|"social login"| F["login_via_google, github,<br/>frappe, office365, keycloak …"]
  D -->|"emailed link"| G["reset or confirmation link<br/>reset_password"]
  E --> H{"Enabled, credentials match,<br/>2FA if the site asks for it?"}
  F --> H
  G --> H
  H -->|"no"| I["Login page error<br/>a pending or disabled account stops here"]
  I --> D
  H -->|"yes"| J["on_login hook<br/>normalise user · country from IP<br/>default_app = lms → home page /lms"]
  J --> K["Session cookie issued"]
  K --> S
  S --> L{"Persona captured?"}
  L -->|"no"| M["/setup persona picker"]
  L -->|"yes"| N{"Role held"}
  M --> N
  N -->|"LMS Student"| O["Learner home"]
  N -->|"Course Creator"| P["Instructor dashboard + courses"]
  N -->|"Batch Evaluator"| Q["Batches + evaluations"]
  N -->|"Moderator / Admin"| R["Everything + Settings"]
  O --> T["Sidebar built from<br/>LMS Sidebar Item rows"]
  P --> T
  Q --> T
  R --> T

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px

  class A,C,M,O,P,Q,R,T client
  class E,F,G,J,K,S server
  class B,D,H,L,N decide
  class I fail
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Login page | Frappe's `/login` page with LMS's signup markup and branding | `frappe/www/login.html`, `lms/templates/signup-form.html` |
| Login redirect | `loginUrl()` / `redirectToLogin()` → `/login?redirect-to=…` | `frontend/src/utils/login.ts` |
| Credentials endpoint | `POST /api/method/login` (Frappe `Session.login`), kept in the endpoint allow-list | `lms/auth.py` (`ALLOWED_PATHS`) |
| Social and emailed sign-in | `frappe.www.login.login_via_*`, `reset_password` | `lms/auth.py`, Frappe social login doctypes |
| Post-login hook | `on_login` normalises the user, sets country, sets `home_page` when `default_app = lms` | `lms/hooks.py` → `lms/lms/user.py::on_login` |
| Session and boot data | Frappe session cookie, `extend_bootinfo` adds roles, persona, sidebar | `lms/lms/utils.py::extend_bootinfo` |
| Roles | Moderator, Course Creator, Batch Evaluator, LMS Student | `lms/lms/people.py`, `lms/lms/user.py` |
| Persona | `capture_user_persona`, `/setup` route | `lms/lms/api.py`, `frontend/src/pages/Setup.vue` |
| Sidebar | Seeded `LMS Sidebar Item` rows + `standard_sidebar_items` hook | `lms/lms/sidebar.py` |
| First password | Overridden `set_first_password` (asks on Frappe Cloud and email-link sites) | `lms/lms/onboarding.py` |

---

### 4.2 Setup wizard, demo content and "make it mine"

```mermaid
flowchart TD
  A["Site installed"] --> B["after_install<br/>lms.install.after_install"]
  B --> C["after_sync + after_migrate jobs"]
  C --> D["seed sidebar items<br/>ensure OAuth gateway client<br/>refresh AI agents"]
  A --> E["setup_wizard_auto_complete"]
  E --> F["setup_wizard_success<br/>lms.demo.demo_data.create_demo_data"]
  F --> G["Demo course + demo batch<br/>built as an AI course"]
  G --> H["/setup · persona picker"]
  H --> I{"Admin wants to start from the example?"}
  I -->|"yes"| J["make_example_mine<br/>or make_example_batch_mine"]
  J --> K["Background job copies the example<br/>and rewrites it around the goal"]
  I -->|"no"| L["/courses/new blank course"]
  K --> M["Draft course owned by the admin"]
  L --> M
  M --> N["Plan tab for AI courses<br/>editor for classic courses"]

  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef async fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px
  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px

  class B,C,D,E,F server
  class G,J,K async
  class A,H,L,N client
  class M done
  class I decide
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Install / upgrade | Frappe hooks `after_install`, `after_sync`, `after_migrate` | `lms/hooks.py`, `lms/install.py` |
| Demo data | Python builders, guarded by `frappe.flags.in_lms_demo` | `lms/demo/demo_data.py` |
| Clear demo | `clear_demo_data` | `lms/lms/api.py` |
| Example copy | AI example module + enqueued job | `lms/lms/ai/example.py`, `lms/lms/ai/course_plan.py` |
| Setup UI | Vue page, persona tool icons | `frontend/src/pages/Setup.vue`, `PersonaToolIcon.vue` |

---

### 4.3 Course authoring — chapters, lessons, content

```mermaid
flowchart TD
  A["/courses/new"] --> B["Create LMS Course<br/>title, introduction, description"]
  B --> C["Course Detail page<br/>editor mode for instructors"]
  C --> D["Add chapter<br/>upsert_chapter"]
  D --> E["Course Chapter saved<br/>index kept in Chapter Reference rows"]
  E --> F["Add lesson<br/>create_lesson"]
  F --> G["Lesson editor<br/>BlockEditor"]
  G --> H["Content blocks<br/>text, headers, lists, tables, images, uploads, embeds, code, markdown"]
  H --> I["Sanitise on save<br/>sanitize_editorjs / drop_unsafe_embeds"]
  I --> J{"Block names a quiz or assignment?"}
  J -->|"no"| K["Course Lesson saved"]
  J -->|"yes"| L{"Assessment exists and is editable by author?"}
  L -->|"no"| X["Save refused"]
  L -->|"yes"| K
  K --> M["Reorder<br/>update_chapter_index / update_lesson_index"]
  M --> N["Publish course<br/>published = 1, published_on set"]
  N --> O["Daily job emails subscribers<br/>send_notification_for_published_courses"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef data fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px
  classDef async fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px

  class A,C,G client
  class B,D,E,F,I,K,M,N server
  class H,J,L decide
  class O async
  class X fail
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Block editor | Editor.js 2.29 + plugins (header, list, table, embed, image, code) | `frontend/src/components/BlockEditor.vue` |
| Rich text | Custom Tiptap-style editor components, DOMPurify | `RichTextEditor.vue`, `lms/lms/html_sanitizer.py` |
| Code blocks | CodeMirror 6 (HTML/JS/Python) | `frontend/package.json` |
| Ordering | Child tables `Chapter Reference`, `Lesson Reference` | `lms/lms/api.py::update_*_index` |
| Structure checks | `validate` hooks, `after_insert` telemetry | `lms/lms/doctype/course_lesson/` |
| Media | Frappe `File` with private-media rewriting | `lms/lms/utils.py::rewrite_private_media` |
| Markdown | `markdown-it`, macro renderers for Video/YouTube/Audio/PDF/Embed | `lms/lms/md.py`, `lms/plugins.py` |

---

### 4.4 AI-assisted course building (Lumi as author)

```mermaid
flowchart TD
  A["Course Creator opens a course<br/>built_with_ai"] --> B["Plan tab<br/>get_ai_course"]
  B --> C["Admin connects a provider once<br/>connect_ai"]
  C --> D["Flow stores provider + key<br/>chat model and embedding model chosen"]
  D --> E{"Teach from what?"}
  E -->|"file"| F["add_source · PDF/DOCX/TXT/MD"]
  E -->|"web page"| G["add_url"]
  E -->|"another course"| H["add_course · reads lessons"]
  E -->|"nothing"| I["write the goal yourself"]
  F --> J["Material indexed with embeddings"]
  G --> J
  H --> J
  I --> J
  J --> K["suggest_outcome<br/>what learners should be able to do"]
  K --> L["draft_plan<br/>background job writes lessons"]
  L --> M{"Drafting status"}
  M -->|"Drafting"| N["Poll get_ai_course"]
  N --> M
  M -->|"Ready"| O["Chapters and lessons created<br/>Lumi lesson, role-play, scenario, quiz checks"]
  M -->|"Failed"| P["draft_error shown<br/>ai_course_draft_failed telemetry"]
  O --> Q["Author edits Plan tab<br/>save_ai_lesson, save_ai_check, remove_ai_lesson"]
  Q --> R["publish_ai_course"]
  R --> S["Learners get Lumi lessons<br/>lesson_changed keeps copies fresh"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef async fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px
  classDef external fill:#FCE7F3,stroke:#BE185D,color:#831843,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px

  class A,B client
  class C,K,O,Q,R,S server
  class L,N async
  class E,M decide
  class D,F,G,H,J external
  class P fail
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Provider setup | One key, checked and stored by **Frappe Flow** | `lms/lms/ai/connect.py` |
| Models | Gemini 3.x Flash, GPT-5.x mini, Claude Sonnet, Groq OSS; embeddings for search | `ai/connect.py` model preference lists |
| Planning | Prompt + tool calling, `Flow Session` doctype | `ai/course_plan.py`, `ai/prompts.py`, `ai/tools.py` |
| Material | PDF/DOCX/TXT/MD parsing, URL fetch, course-to-course sync | `ai/material.py`, `ai/course_material.py` |
| Background work | `frappe.enqueue` with dedupe job ids | `ai/course_plan.py`, `ai/course_material.py` |
| Product events | Pulse telemetry, no titles or learner words | `lms/lms/telemetry.py` |

---

### 4.5 Course discovery and enrollment

```mermaid
flowchart TD
  A["/courses"] --> B["get_courses<br/>filters, search, category, tags"]
  B --> C["permission_query_conditions<br/>published + guest rules"]
  C --> D["Course cards · rating · instructors · price"]
  D --> E["Course Detail<br/>get_course_details, outline, reviews"]
  E --> F{"Course free or paid?"}
  F -->|"free"| G["Enroll button"]
  F -->|"paid"| H{"Already enrolled?"}
  H -->|"yes"| G
  H -->|"no"| I["/billing/LMS Course/&lt;name&gt;<br/>order summary + coupon + VAT"]
  I --> J["Payment gateway"]
  J --> K["Payment verified<br/>LMS Payment saved"]
  K --> L["enroll_in_course"]
  G --> L
  L --> M["LMS Enrollment created<br/>enrolled_in_course telemetry"]
  M --> N["First unlocked lesson<br/>/courses/&lt;c&gt;/learn/1-1"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef money fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px
  classDef external fill:#FCE7F3,stroke:#BE185D,color:#831843,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px

  class A,D,E,G,N client
  class B,C,L,M server
  class I,J,K money
  class F,H decide
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Catalogue reads | `get_courses`, `get_course_card_details`, `get_course_or_filters` | `lms/lms/utils.py` |
| Visibility | `permission_query_conditions` + `can_view_course` | `lms/lms/permissions.py`, `utils.py` |
| Reviews / rating | `LMS Course Review`, average rating helper | `utils.py::get_average_rating` |
| Enrollment | `LMS Enrollment` doc, `enroll_in_course` | `lms/lms/utils.py` |
| Self-enrollment rules | `enrollment_constraints.py` | `lms/lms/enrollment_constraints.py` |
| Bulk enroll | `enroll_students_in_course`, preview | `lms/lms/api.py`, `lms/lms/bulk_enrollment.py` |

---

### 4.6 Lesson learning experience

```mermaid
flowchart TD
  A["/courses/&lt;c&gt;/learn/1-2"] --> B["get_lesson<br/>content, video, neighbours"]
  B --> C{"Access gate"}
  C -->|"not enrolled, guest blocked"| X["Redirect to course page"]
  C -->|"instructor preview"| Y["Student view bar<br/>staff_member_type"]
  C -->|"enrolled"| D["Locked-lesson check<br/>compute_locked_lessons"]
  D --> E{"Lesson locked?"}
  E -->|"yes"| F["LockedLessonNotice"]
  E -->|"no"| G["Render blocks"]
  G --> H["Text, image, PDF, embed, code"]
  G --> I["Video player<br/>Plyr or YouTube"]
  I --> J["track_video_watch_duration<br/>LMS Video Watch Duration"]
  J --> K["Completion attained?"]
  K -->|"yes"| L["mark_lesson_progress"]
  G --> M["Quiz / assignment block<br/>inline assessment"]
  M --> L
  L --> N["LMS Course Progress row<br/>recalculate_course_progress"]
  N --> O["Next lesson or certificate"]
  G --> P["Notes · discussions · Lumi help"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef data fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px

  class A,G,H,I,M,P client
  class B,D,J,L,N server
  class K,O done
  class C,E decide
  class F,Y fail
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Lesson read | `get_lesson`, `get_video_details`, `get_neighbour_lesson` | `lms/lms/utils.py` |
| Video | Plyr 3.7, YouTube iframe; watch time tracked per second | `frontend/src/components/VideoBlock.vue`, `utils.py::track_video_watch_duration` |
| PDF | pdf.js 4 | `PdfBlock.vue` |
| Audio | `AudioBlock.vue` + Plyr | `frontend/src/components/` |
| Progress | `LMS Course Progress`, `recalculate_course_progress` | `lms/lms/doctype/lms_course_progress/` |
| Locking | Index-based gating in `get_outline` / `compute_locked_lessons` | `lms/lms/utils.py` |
| SEO / sharing | Meta tags via `update_meta_info` | `lms/lms/api.py` |

---

### 4.7 Discussions, notes and mentorship

```mermaid
flowchart TD
  A["Lesson or batch page"] --> B["Discussions component"]
  B --> C["get_discussion_topics<br/>can_access_topic"]
  C --> D{"Has access?"}
  D -->|"no"| X["NoPermission"]
  D -->|"yes"| E["Topic list<br/>lesson, batch, course"]
  E --> F["Open topic<br/>get_discussion_replies"]
  F --> G["Write a reply"]
  G --> H["validate_discussion_reply<br/>sanitises HTML"]
  H --> I["Discussion Reply saved"]
  I --> J["handle_notifications<br/>mentions via notify_mentions_on_portal"]
  J --> K["Notification Log<br/>publish_notifications"]
  K --> L["Realtime toast<br/>socket.io"]
  G --> M["Notes tab<br/>LMS Lesson Note"]
  M --> N["Private note per lesson and member"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef async fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px

  class A,B,E,F,G,M,N client
  class C,H,I,J server
  class K,L async
  class D decide
  class X fail
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Threads | `Discussion Topic`, `Discussion Reply` (Raven-compatible) | `lms/lms/doctype/` |
| Sanitising | `html_sanitizer.py`, `frappe.utils` | `lms/lms/utils.py::validate_discussion_reply` |
| Mentions | `mentioned_users`, email + portal notifications | `utils.py::notify_mentions_via_email` |
| Notes | `LMS Lesson Note` with query conditions | `permissions.lesson_note_query_conditions` |
| Realtime | Socket.IO push on `Notification Log` change | `utils.py::publish_notifications` |

---

### 4.8 Quizzes — authoring, attempting, scoring

```mermaid
flowchart TD
  A["Instructor: /quizzes"] --> B["Create LMS Question<br/>Choices · User Input · Open Ended"]
  B --> C["Create LMS Quiz<br/>questions table with marks"]
  C --> D["total_marks computed on save"]
  D --> E["Add quiz block to a lesson"]
  E --> F["Learner opens /quiz/&lt;id&gt;"]
  F --> G{"Max attempts left?"}
  G -->|"no"| X["Refused · attempts exhausted"]
  G -->|"yes"| H["Render questions<br/>answers hidden"]
  H --> I["Submit answers<br/>LMS Quiz Submission"]
  I --> J["Score computed in Python"]
  J --> K{"Open-ended answers?"}
  K -->|"yes"| L["Queued for a person to grade"]
  K -->|"no"| M["Result Pass / Fail"]
  L --> M
  M --> N["Submission shown in /quizzes/submissions"]
  N --> O["Progress and grade roll-up<br/>get_my_grades"]
  H --> P["Optional proctoring<br/>ProctoringMonitor"]
  P --> Q["LMS Quiz Violation Log"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px

  class A,C,E,F,H,N,O,P client
  class B,D,I,J,L,M server
  class G,K decide
  class Q done
  class X fail
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Question types | `Choices`, `User Input`, `Open Ended` fields | `lms/lms/doctype/lms_question/` |
| Scoring | Server-side Python, one attempt row per submission | `lms/lms/doctype/lms_quiz_submission/` |
| Attempt limits | `max_attempts`, `passing_percentage` | `lms/lms/doctype/lms_quiz/` |
| Anti-cheat | `ProctoringMonitor.vue` with face-api.js; `LMS Quiz Violation Log` | `frontend/src/components/ProctoringMonitor.vue` |
| Lists | `QuizSubmissions.vue`, filters by quiz or member | `frontend/src/pages/QuizSubmissions.vue` |
| Grading API | `lms.lms.api`, permission-scoped reads | `permissions.quiz_submission_query_conditions` |

---

### 4.9 Assignments and evaluation of submissions

```mermaid
flowchart TD
  A["Instructor creates LMS Assignment<br/>type Text · URL · PDF · Document · Image"]
  A --> B["Add assignment block to lesson"]
  B --> C["Learner opens the lesson"]
  C --> D{"Submission window open?"}
  D -->|"no"| X["Scheduling notice"]
  D -->|"yes"| E["Fill answer or upload file"]
  E --> F["Validate by type<br/>URL must be http(s), PDF must be .pdf"]
  F --> G["LMS Assignment Submission"]
  G --> H["Evaluator opens /assignments/submissions"]
  H --> I["Read answer, set status<br/>Pass · Fail · Not Graded · Not Applicable"]
  I --> J["Comments recorded"]
  J --> K["Learner sees result and model answer<br/>if show_answer is on"]
  G --> L["show answer on submit when enabled"]
  K --> M["Course grade roll-up"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px

  class A,C,E,H,K,L client
  class B,F,G,I,J server
  class D decide
  class M done
  class X fail
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Submission types | Field validation per `type` in the controller | `lms/lms/doctype/lms_assignment/` |
| Uploads | Frappe `File`, executable-extension refusal | `permissions.refuse_executable_upload` |
| Grading UI | `AssignmentSubmission.vue`, `Submissions/` components | `frontend/src/pages/` |
| Access | `get_own_assignment_submission`, `assessment_submission_has_permission` | `lms/lms/api.py`, `permissions.py` |
| Bulk review | `AssignmentSubmissions.vue` with assignment filter | `frontend/src/pages/AssignmentSubmissions.vue` |

---

### 4.10 Programs

```mermaid
flowchart TD
  A["/programs"] --> B["Create LMS Program<br/>title is the docname"]
  B --> C["Add courses<br/>LMS Program Course rows"]
  C --> D{"enforce_course_order?"}
  D -->|"yes"| E["Learners must finish course 1 before 2"]
  D -->|"no"| F["Any order"]
  E --> G["Publish program"]
  F --> G
  G --> H["Learner opens /programs/&lt;name&gt;"]
  H --> I["get_program_details<br/>progress per course"]
  I --> J["enroll_in_program<br/>validate_program_enrollment"]
  J --> K["LMS Program Member row"]
  K --> L["Enroll separately in each course"]
  L --> M["Certificate per finished course<br/>program completion shown"]


  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px

  class A,E,F,H,K,L client
  class B,C,G,I,J server
  class D decide
  class M done
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Model | `LMS Program`, `LMS Program Course`, `LMS Program Member` | `lms/lms/doctype/lms_program*/` |
| Reads | `get_programs`, `get_program_details` | `lms/lms/utils.py` |
| Enrollment | `enroll_in_program` with order validation | `lms/lms/utils.py` |
| Permissions | `has_permission`, `get_permission_query_conditions` on the doctype | `lms/lms/doctype/lms_program/` |
| Forms | Nested routes `:programName/edit`, `:programName/enroll` | `frontend/src/routes.js` |

---

### 4.11 Batches — a cohort running courses together

```mermaid
flowchart TD
  A["/batches/new"] --> B["Create LMS Batch<br/>dates, timezone, seats, instructors"]
  B --> C["Add courses with optional evaluator"]
  C --> D["Validation<br/>end before start, duplicates, seat count"]
  D --> E{"Paid batch?"}
  E -->|"yes"| F["Set amount, currency, coupon"]
  E -->|"no"| G["Publish batch"]
  F --> G
  G --> H["Batch Detail<br/>/batches/&lt;name&gt;"]
  H --> I["Students tab"]
  I --> J["add_students_to_batch"]
  J --> K["Seat check"]
  K --> L["LMS Batch Enrollment row"]
  L --> M["Enroll in every batch course<br/>LMS Enrollment"]
  M --> N["Confirmation email"]
  H --> O["Courses, timetable, announcements,<br/>assessments, feedback, certificates tabs"]
  O --> P["send_batch_announcement<br/>BCC to students"]
  O --> Q["BulkCertificatesForm<br/>generate_batch_certificates"]
  O --> R["get_batch_student_progress<br/>get_batch_chart_data"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef money fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef async fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px

  class A,H,I,O,Q,R client
  class B,C,D,G,J,K,L,M,P server
  class F money
  class E decide
  class N async
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Model | `LMS Batch`, `LMS Batch Enrollment`, `Batch Course`, `LMS Batch Timetable`, feedback | `lms/lms/doctype/lms_batch*/` |
| Enrollment | `add_students_to_batch`, per-student payment overrides | `lms/lms/api.py` |
| Reads | `get_batch_details`, `get_batch_chart_data`, `get_batch_student_progress` | `lms/lms/utils.py` |
| Announcements | HTML email with BCC, `reply_to` | `api.py::send_batch_announcement` |
| Reminders | Daily job `send_batch_start_reminder` | `lms/lms/doctype/lms_batch/lms_batch.py` |
| Forms | Child routes for students, courses, assessments, email templates | `frontend/src/routes.js` |

---

### 4.12 Evaluations and evaluator slots (Google Calendar)

```mermaid
flowchart TD
  A["Batch Evaluator role granted"] --> B["Course Evaluator record created"]
  B --> C["/user/&lt;me&gt;/slots"]
  C --> D{"Google Calendar connected?"}
  D -->|"no"| E["OAuth consent<br/>authorize_evaluator_calendar"]
  E --> F["google_calendar_callback<br/>tokens saved"]
  D -->|"yes"| G["Read busy times"]
  F --> G
  G --> H["Add slot<br/>add_evaluator_slot"]
  H --> I["Validate time and unavailability"]
  I --> J["Evaluator Schedule row"]
  J --> K["Learner requests a certificate<br/>LMS Certificate Request"]
  K --> L["schedule_evals hourly job<br/>assigns an evaluator"]
  L --> M["Evaluation recorded<br/>save_evaluation_details"]
  M --> N{"Status"}
  N -->|"Pass"| O["Certificate can be issued"]
  N -->|"Fail"| P["Learner sees feedback"]
  N -->|"In Progress"| M
  L --> Q["mark_eval_as_completed<br/>after schedule window"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef external fill:#FCE7F3,stroke:#BE185D,color:#831843,stroke-width:2px
  classDef async fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px

  class C,H,K,P client
  class A,B,I,J,L,M,O server
  class D,E,F,G external
  class Q async
  class N decide
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Slots | `Course Evaluator`, `Evaluator Schedule` doctypes | `lms/lms/doctype/course_evaluator/`, `evaluator_schedule/` |
| Calendar sync | Google Calendar OAuth2 + token refresh | `lms/lms/api.py` (`authorize_evaluator_calendar`, `google_calendar_callback`) |
| Scheduling | Hourly `schedule_evals`, `mark_eval_as_completed` | `lms/hooks.py` |
| Timezone maths | `lms/lms/schedule_utils.py` | `lms/lms/schedule_utils.py` |
| Evaluation | `LMS Certificate Evaluation`, `save_evaluation_details` | `lms/lms/doctype/lms_certificate_evaluation/` |
| Time off | `clear_expired_time_off` daily job | `lms/lms/doctype/course_evaluator/` |

---

### 4.13 Certificates

```mermaid
flowchart TD
  A{"Certificate for what?"} -->|"course"| B["Learner or staff opens<br/>/courses/&lt;c&gt;/certification"]
  A -->|"batch"| C["Batch detail → Certificates tab"]
  B --> D["save_certificate_details<br/>member, issue_date, template"]
  C --> E["generate_batch_certificates<br/>details + skipped list"]
  D --> F{"Permission: Moderator or the course evaluator?"}
  E --> F
  F -->|"no"| X["PermissionError"]
  F -->|"yes"| G{"Course certified and learner enrolled?"}
  G -->|"no"| Y["Refused with reason"]
  G -->|"yes"| H["LMS Certificate row<br/>unique per member and course or batch"]
  H --> I["Print format rendered"]
  I --> J["Public page /courses/&lt;c&gt;/&lt;certificate_id&gt;"]
  J --> K["Email to the learner<br/>certificate_issued telemetry"]
  H --> L["Badge and profile certificate list<br/>get_user_certificates"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px
  classDef external fill:#FCE7F3,stroke:#BE185D,color:#831843,stroke-width:2px

  class B,C,J,L client
  class D,E,H,I server
  class A,F,G decide
  class X,Y fail
  class K external
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Model | `LMS Certificate`, unique constraint per member and target | `lms/lms/doctype/lms_certificate/` |
| Rendering | Frappe **Print Format** + Jinja `certificate.html` | `lms/www/certificate.html`, `lms/lms/print_format/` |
| Public link | Website route rule `/courses/<c>/<certificate_id>` | `lms/hooks.py` |
| Access | `has_website_permission`, `get_permission_query_conditions` | `lms/lms/doctype/lms_certificate/` |
| Delivery | Email + `notification` module | `lms/lms/notification/` |
| Bulk issue | `generate_batch_certificates`, `_insert_batch_certificate` | `lms/lms/api.py` |

---

### 4.14 Payments, coupons and country pricing

```mermaid
flowchart TD
  A["Paid course or batch"] --> B["/billing/&lt;type&gt;/&lt;name&gt;"]
  B --> C["get_order_summary<br/>price, country price, VAT"]
  C --> D{"Coupon entered?"}
  D -->|"yes"| E["validate_coupon<br/>applicability, expiry, usage limit"]
  E --> F{"Valid?"}
  F -->|"no"| X["Coupon error shown"]
  F -->|"yes"| G["adjust_amount_for_coupon"]
  D -->|"no"| G
  G --> H["Billing address collected<br/>billing country decides VAT"]
  H --> I["get_payment_link<br/>gateway controller"]
  I --> J["External checkout"]
  J --> K["Callback / webhook"]
  K --> L["verify_gateway_request<br/>signature, amount, currency"]
  L --> M{"Already recorded?"}
  M -->|"yes"| N["Idempotent: ignore duplicate"]
  M -->|"no"| O["LMS Payment saved<br/>payment_received = 1"]
  O --> P["complete_enrollment"]
  P --> Q["Enrollment created<br/>coupon redemption counted"]
  O --> R["payment_received telemetry"]
  L --> S["Razorpay mismatch check<br/>refuse_payment"]
  S --> T["Queued recheck<br/>recheck_payment"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef money fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px
  classDef external fill:#FCE7F3,stroke:#BE185D,color:#831843,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px
  classDef async fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px

  class A,B,H client
  class C,E,G,I,L,O,P server
  class D,F,M decide
  class K money
  class J,S external
  class N,Q,R,T async
  class X fail
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Gateways | **frappe/payments** app controllers (Razorpay, Stripe, PayPal…) | `lms/lms/payments.py` |
| Signature check | Razorpay verification helpers in Python | `lms/lms/utils.py::verify_razorpay_payment` |
| Idempotency | `payment_already_recorded`, unique `payment_id` constraint | `lms/lms/doctype/lms_payment/` |
| Coupons | `LMS Coupon`, `LMS Coupon Item`, redemption counting | `lms/lms/utils.py::apply_coupon` |
| Country pricing | `LMS Price` rows, `enable_country_prices` | `lms/lms/pricing.py` |
| VAT | `apply_vat`, `get_billing_country` | `lms/lms/utils.py` |
| Reminders | Daily `send_payment_reminder` | `lms/lms/doctype/lms_payment/lms_payment.py` |

---

### 4.15 Members, roles and the Settings dialog

```mermaid
flowchart TD
  A["Settings dialog<br/>no route of its own"] --> B{"Caller role"}
  B -->|"Moderator"| C["Members tab<br/>get_members, search, roles"]
  B -->|"not Moderator"| D["Members reads blocked<br/>settings surfaces hidden"]
  C --> E["Add member<br/>add_member"]
  E --> F["User created with LMS Student"]
  F --> G["Confirm email / invite"]
  C --> H["Change role<br/>save_role"]
  H --> I{"Role added or removed?"}
  I -->|"Batch Evaluator added"| J["Course Evaluator record created"]
  I -->|"Batch Evaluator removed"| K["Evaluator record and slots deleted"]
  I -->|"other"| L["Role Assignment row"]
  C --> M["Other tabs<br/>branding · payment gateway · integrations · sidebar"]
  M --> N["get_branding, get_payment_gateway_details"]
  M --> O["Raven integration<br/>raven_integration_manager_roles = Moderator"]
  M --> P["Sidebar editor<br/>save_sidebar_items"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px
  classDef external fill:#FCE7F3,stroke:#BE185D,color:#831843,stroke-width:2px

  class A,C,E,H,M,P client
  class F,G,J,K,L,N server
  class B,I decide
  class D fail
  class O external
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Members API | `add_member`, `update_member`, `delete_member`, `save_role` | `lms/lms/api.py` |
| Guard | `check_can_manage_member` | `lms/lms/api.py` |
| Roles | Frappe Roles + `LMS Role Assignment` rows | `lms/lms/doctype/lms_role_assignment/` |
| Settings UI | `frontend/src/components/Settings/` in a modal, not routed | `frontend/src/components/Settings/` |
| Invitations | `user_invitation` hook limited to staff roles | `lms/hooks.py` |
| Privilege fields | `keep_privilege_fields_to_staff` on User validate | `lms/lms/user.py` |
| Branding | `get_branding`, logo upload, palette | `lms/lms/api.py::get_branding` |

---

### 4.16 Notifications and announcements

```mermaid
flowchart TD
  A["Event happens"] --> B{"Source"}
  B -->|"course published"| C["Daily job<br/>send_notification_for_published_courses"]
  B -->|"batch published"| D["Immediate send on publish"]
  B -->|"mention or reply"| E["handle_notifications"]
  B -->|"batch announcement"| F["send_batch_announcement"]
  B -->|"payment pending"| G["Daily send_payment_reminder"]
  C --> H["Notification Log"]
  D --> H
  E --> H
  F --> I["BCC email to students"]
  G --> I
  H --> J["publish_notifications<br/>realtime push"]
  J --> K["Bell in the SPA<br/>socket.io"]
  H --> L{"Site notification setting"}
  L -->|"Email"| M["SMTP send"]
  L -->|"In-app"| K
  I --> M

  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef async fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px
  classDef external fill:#FCE7F3,stroke:#BE185D,color:#831843,stroke-width:2px
  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px

  class A,C,D,E,F,G,H,J server
  class I async
  class K client
  class M external
  class B,L decide
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| In-app | `Notification Log` + realtime, `get_notifications` | `lms/lms/utils.py::publish_notifications` |
| Email | Frappe email queue + `Email Account` setup | `lms/lms/email_account.py` |
| Mentions | Portal and email mention notifications | `utils.py::notify_mentions_*` |
| Announcements | HTML email, BCC list | `api.py::send_batch_announcement` |
| Day-1 email | Hourly `send_day1_email` | `lms/lms/day1_email.py` |
| Templates | Email Template doctype, `EmailTemplateForm.vue` | `frontend/src/pages/Forms/EmailTemplateForm.vue` |

---

### 4.17 Statistics, dashboards, streaks and grades

```mermaid
flowchart TD
  A["/statistics"] --> B{"Scope"}
  B -->|"course"| C["Course dashboard<br/>lms/lms/dashboard/course.py"]
  B -->|"batch"| D["Batch dashboard<br/>dashboard/batch.py"]
  B -->|"learner"| E["get_learner_statistics<br/>streaks and heatmap"]
  C --> F["get_course_completion_stats<br/>quiz and assignment pass stats"]
  D --> G["get_batch_chart_data<br/>per-student progress"]
  E --> H["get_streak_info<br/>fetch_activity_dates"]
  F --> I["ECharts series"]
  G --> I
  H --> J["Heatmap calendar"]
  I --> K["Statistics.vue charts"]
  J --> L["Profile and home widgets"]
  A --> M["/grades<br/>get_my_grades"]
  M --> N["Per-course quiz and assignment results"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef data fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px

  class A,K,L,M,N client
  class C,D,E,F,G,H,I,J server
  class B decide
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Charts | **ECharts 6** wrapped in `NumberChartGraph.vue` | `frontend/src/components/NumberChartGraph.vue` |
| Aggregates | SQL `frappe.get_all` + Python grouping | `lms/lms/dashboard/`, `lms/lms/utils.py` |
| Heatmap | Activity date counting and streak maths | `api.py::get_heatmap_data`, `calculate_streaks` |
| Grades | `get_my_grades`, `get_course_assessment_progress` | `lms/lms/api.py` |
| Course statistics | Hourly `update_course_statistics` | `lms/lms/doctype/lms_course/lms_course.py` |

---

### 4.18 Search, command palette and notifications bell

```mermaid
flowchart TD
  A["Cmd/Ctrl + K"] --> B["CommandPalette.vue"]
  B --> C["Search courses<br/>get_courses with search text"]
  B --> D["Quick navigation<br/>routes and settings"]
  C --> E["sqlite_search hook<br/>lms.sqlite.LearningSearch"]
  E --> F["Ranked results<br/>title, description, category"]
  F --> G["Open course or lesson"]
  D --> G
  H["Search page /search"] --> C
  I["Notification bell"] --> J["get_notifications"]
  J --> K["Mark read / open target"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef data fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px

  class A,B,D,H,I,K client
  class C,J server
  class E,F,G data
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Palette | Headless UI dialog + keyboard shortcuts | `CommandPalette.vue`, `ShortcutTooltip.vue` |
| Index | Frappe `sqlite_search` hook, SQLite FTS | `lms/sqlite.py` |
| Filters | Course categories, languages, tags, price | `utils.py::update_course_filters` |
| Notifications | `Notification` components + `get_notifications` | `frontend/src/components/Notifications/` |

---

### 4.19 Data import, course export and import

```mermaid
flowchart TD
  A["/data-import"] --> B["Choose a doctype"]
  B --> C["Upload CSV or XLSX"]
  C --> D["Map columns to fields"]
  D --> E["Preview with row-level errors"]
  E --> F{"Errors?"}
  F -->|"yes"| G["Fix mapping or file, retry"]
  G --> E
  F -->|"no"| H["Frappe Data Import runs<br/>insert or update per row"]
  H --> I["Row statuses and log"]
  A --> J["Course export<br/>export_course_as_zip"]
  J --> K["Private ZIP download<br/>only for the caller"]
  K --> L["Course import<br/>/courses/import"]
  L --> M["upload_zip → import_course_from_zip"]
  M --> N["New course with chapters,<br/>lessons, quizzes, assignments"]
  M --> O["Malicious-code and manifest checks<br/>for SCORM packages"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef fail fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px

  class A,C,D,E,G,J,K,L client
  class B,H,I,M,N,O server
  class F decide
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Bulk import | Frappe **Data Import** doctype and background job | `frontend/src/pages/DataImport.vue` |
| Course archive | ZIP built server-side, private file | `lms/lms/course_import_export.py` |
| Endpoints | `export_course_as_file`, `export_course_as_zip`, `upload_zip`, `import_course_from_zip` | `lms/lms/api.py` |
| Safety | `check_for_malicious_code`, manifest validation | `lms/lms/api.py`, `lms/lms/scorm_player.py` |

---

### 4.20 SCORM packages

```mermaid
flowchart TD
  A["Instructor uploads a SCORM zip"] --> B["extract_package<br/>safe path handling"]
  B --> C["Read imsmanifest.xml<br/>get_manifest_file"]
  C --> D["Find launch file<br/>get_launch_file"]
  D --> E["Chapter marked is_scorm_package"]
  E --> F["Learner opens<br/>/courses/&lt;c&gt;/learn/&lt;chapter&gt;"]
  F --> G["SCORMChapter.vue"]
  G --> H["SCORM player iframe<br/>page_renderer SCORMRenderer"]
  H --> I["scorm_bridge.js<br/>postMessage API"]
  I --> J["Commit, completion, score"]
  J --> K["mark_lesson_progress<br/>progress written back"]
  A --> L["delete_scorm_package<br/>removes extracted dirs"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef data fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px

  class F,G,H,I client
  class A,B,C,D,E,J,K,L server
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Parsing | Python `zipfile` + XML manifest reader | `lms/lms/scorm_player.py` |
| Rendering | Custom page renderer registered in `page_renderer` | `lms/page_renderers.py` |
| LMS bridge | JavaScript SCORM 1.2 API shim over `postMessage` | `lms/lms/scorm_bridge.js` |
| Security | Path traversal and malicious-code checks | `api.py::check_for_malicious_code`, `test_scorm_security.py` |

---

### 4.21 Mobile experience and PWA

```mermaid
flowchart TD
  A["Phone browser opens /lms"] --> B["Mobile layout<br/>one column, bottom bar"]
  B --> C["/you tab<br/>MobileYou.vue"]
  C --> D["Profile, certificates, grades,<br/>notifications, settings shortcuts"]
  A --> E{"Installable?"}
  E -->|"yes"| F["InstallPrompt<br/>beforeinstallprompt"]
  F --> G["Service worker caches the shell"]
  G --> H["Standalone launch<br/>get_pwa_manifest"]
  B --> I["Bottom sheets instead of dialogs<br/>reka-ui + BottomSheet.vue"]
  B --> J["Touch targets, safe-area insets"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px

  class A,B,C,D,F,I,J client
  class G,H server
  class E decide
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| PWA | `vite-plugin-pwa`, manifest endpoint | `frontend/vite.config.js`, `api.py::get_pwa_manifest` |
| Install prompt | `InstallPrompt.vue` | `frontend/src/components/InstallPrompt.vue` |
| Mobile shell | `MobilePage.vue`, `MobileYou.vue`, bottom bar | `frontend/src/components/Layouts/` |
| Overlays | reka-ui primitives + `BottomSheet.vue` | `frontend/src/components/BottomSheet.vue` |

---

### 4.22 The AI learner experience — Lumi lessons, role-play, scenarios, voice

```mermaid
flowchart TD
  A["Learner opens an AI lesson"] --> B["ai_lesson_state"]
  B --> C{"Lesson kind"}
  C -->|"Lumi teaches"| D["start_lesson_teaching"]
  C -->|"Scenario"| E["Scenario with choices<br/>submit_scenario"]
  C -->|"Role-play"| F["start_lesson_roleplay"]
  D --> G["Lesson conversation<br/>lesson_reply"]
  F --> H["Role-play reply<br/>roleplay_reply"]
  G --> I["Turn checked<br/>checked_turn"]
  H --> I
  E --> J["Choice scored"]
  I --> K["Moment recorded against key idea<br/>record_lesson_moment"]
  J --> K
  K --> L["LMS Lesson Evidence updated"]
  L --> M{"Passed?"}
  M -->|"yes"| N["Lesson finished<br/>ai_lesson_finished telemetry"]
  M -->|"no"| G
  A --> O["Voice input<br/>transcribe · Whisper"]
  O --> G
  G --> P["Voice reply<br/>speech · TTS provider"]
  P --> Q["Browser voice fallback"]
  A --> R["Course tutor<br/>course_tutor_session"]
  A --> S["Citations<br/>source_file · source_excerpt"]

  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef external fill:#FCE7F3,stroke:#BE185D,color:#831843,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef async fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px
  classDef done fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px

  class A,D,E,F,G,H,J,O,P,Q,R client
  class B,I,K,L,S server
  class C,M decide
  class N done
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Conversation | Flow `Flow Session` documents, tool calling | `lms/lms/ai/conversation.py` |
| Lesson evidence | `LMS Lesson Evidence`, key ideas | `ai/ideas.py`, `lms/lms/doctype/lms_lesson_evidence/` |
| Character voices | TTS provider abstraction (OpenAI, Gemini, DeepInfra) | `ai/tts.py` |
| Transcription | Local Whisper sidecar or DeepInfra Whisper, `ffmpeg` | `ai/transcripts.py` |
| Video captions | `youtube-transcript-api` for lessons without captions | `pyproject.toml`, `ai/transcripts.py` |
| Citations | Material excerpts, permission-checked file serving | `ai/material.py`, `ai/api.py` |
| Rate limits | `frappe.rate_limiter` on speech and transcription | `ai/api.py` |

---

### 4.23 Integrations — MCP gateway, Raven, telemetry

```mermaid
flowchart LR
  A["Admin migrates or installs"] --> B["ensure_gateway_client"]
  B --> C["OAuth Client 'mcp-gateway'<br/>scope all, redirect to gateway"]
  D["User in ChatGPT or Claude"] --> E["MCP gateway<br/>mcp.bom.frappe.cloud"]
  E --> F["OAuth consent on the site"]
  F --> G["return_to_connector<br/>site address handed back"]
  G --> H["MCP tools read and write<br/>via lms.lms.api"]
  I["Raven chat app"] --> J["raven_membership_providers<br/>lms.raven_provider.get_provider"]
  J --> K["Membership rules from batches"]
  L["Any LMS action"] --> M["telemetry.send<br/>Pulse events"]
  M --> N{"tracking disabled?"}
  N -->|"install, migrate, demo"| O["skipped"]
  N -->|"enabled"| P["captured with flags only"]

  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef external fill:#FCE7F3,stroke:#BE185D,color:#831843,stroke-width:2px
  classDef async fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px
  classDef decide fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px
  classDef client fill:#DBEAFE,stroke:#1D4ED8,color:#1E3A8A,stroke-width:2px

  class A,B,C,F,G,H,J,L server
  class D,E,I client
  class M,P async
  class K,N decide
  class O async
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| MCP / OAuth | OAuth Client seeded on install and migrate | `lms/lms/connector.py` |
| MCP tools | `lms.lms.api` whitelisted methods | `lms/hooks.py` |
| Raven | Membership provider hook contract | `lms/raven_provider.py` |
| Telemetry | Frappe Pulse `capture`, `is_first` milestones | `lms/lms/telemetry.py` |
| Health check | `test_connector.py`, `test_raven_provider.py` | `lms/lms/` |

---

### 4.24 Background jobs and scheduler

```mermaid
flowchart TD
  subgraph HOURLY["Every hour"]
    H1["schedule_evals<br/>assign evaluators"]
    H2["update_course_statistics"]
    H3["mark_eval_as_completed"]
    H4["send_day1_email"]
  end
  subgraph DAILY["Every day"]
    D1["send_payment_reminder"]
    D2["send_batch_start_reminder"]
    D3["send_notification_for_published_courses"]
    D4["rename_settled_untitled_lessons"]
    D5["clear_expired_time_off"]
  end
  subgraph JOBS["On demand · frappe.enqueue"]
    J1["AI course drafting"]
    J2["Course material sync"]
    J3["Batch certificates"]
    J4["Bulk enrollment"]
    J5["Search setup from an existing key"]
    J6["Payment recheck"]
  end
  subgraph MIGRATE["On install / migrate"]
    M1["ensure_gateway_client"]
    M2["ensure_learner_access + refresh_agents"]
    M3["seed_sidebar_items"]
    M4["unique payment id constraint"]
    M5["warn about shadowed permlevels"]
  end
  HOURLY --> P1["DocType controllers"]
  DAILY --> P1
  JOBS --> P1
  MIGRATE --> P2["Site configuration rows"]
  P1 --> P3["Database + email + realtime"]

  classDef async fill:#EDE9FE,stroke:#6D28D9,color:#4C1D95,stroke-width:2px
  classDef server fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px
  classDef data fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px

  class H1,H2,H3,H4,D1,D2,D3,D4,D5,J1,J2,J3,J4,J5,J6,M1,M2,M3,M4,M5 async
  class P1,P2 server
  class P3 data
```

**Technology used**

| Concern | Technology | Where |
|---|---|---|
| Scheduler | Frappe `scheduler_events` (hourly, daily) | `lms/hooks.py` |
| Workers | Redis-backed RQ workers, `short` and `long` queues | `frappe.enqueue` calls |
| Idempotency | `job_id` + `deduplicate=True` | `ai/connect.py`, `ai/course_material.py` |
| Escape hatches | `frappe.flags.in_lms_demo`, `in_install`, `in_migrate` | `lms/lms/telemetry.py` |

---

## 5. Technology stack matrix

| Layer | Technology | Version / note |
|---|---|---|
| Backend framework | Frappe Framework | `>=17.0.0-dev,<18` |
| Language (server) | Python | `>=3.14,<3.15` |
| Database | MariaDB or PostgreSQL | via Frappe, 70 LMS DocTypes |
| Cache / queue | Redis | cache, sessions, RQ |
| Realtime | Frappe Socket.IO server | `socket.io-client` 4.7 in the SPA |
| Frontend framework | Vue | 3.5 |
| Build tool | Vite | 8.3 |
| Routing | Vue Router | 4.6 |
| State | Pinia | 2.0 |
| UI system | frappe-ui | `1.0.0-rc.1` |
| Styling | Tailwind CSS | 3.4 with container queries |
| Icons | lucide-vue-next / lucide-static | 0.383 |
| Block editing | Editor.js | 2.29 + 10 plugins |
| Code editing | CodeMirror | 6 |
| Video | Plyr | 3.7 |
| PDF | pdf.js | 4.10 |
| Charts | ECharts | 6.1 |
| Markdown | markdown-it | 14 |
| Sanitising | DOMPurify / Python sanitiser | client and server |
| Drag and drop | vuedraggable | 4.1 |
| Proctoring | face-api.js | 0.22 |
| PWA | vite-plugin-pwa | 1.3 |
| Frontend tests | Vitest + @vue/test-utils + jsdom | `yarn test` |
| UI tests | Playwright | 1.56, `yarn test-local` |
| Payments | frappe/payments app | required app |
| AI | Frappe Flow + Gemini / OpenAI / Anthropic / Groq | `lms/lms/ai/` |
| Speech | Whisper sidecar or DeepInfra; TTS providers | `ai/transcripts.py`, `ai/tts.py` |
| Calendar | Google Calendar OAuth2 | evaluator slots |
| Connector | MCP gateway OAuth client | `lms/lms/connector.py` |
| Telemetry | Frappe Pulse | `lms/lms/telemetry.py` |

---

## 6. Route to feature map

| Route | Page | Backing feature |
|---|---|---|
| `/` | `Home.vue` | Home feed, continue learning, streaks |
| `/courses` | `Courses.vue` | Catalogue, filters, search |
| `/courses/new` | `NewCoursePage.vue` | Create a course |
| `/courses/:courseName` | `CourseDetail.vue` | Outline, reviews, enrollment, editor |
| `/courses/:courseName/learn/:chapter-:lesson` | `Lesson.vue` | Lesson player and progress |
| `/courses/:courseName/certification` | `CourseCertification.vue` | Certificate issue and view |
| `/courses/:courseName/learn/:chapterName` | `SCORMChapter.vue` | SCORM player |
| `/courses/import` | `CourseImportForm.vue` | Import a course ZIP |
| `/batches` · `/batches/:batchName` | `Batches.vue`, `BatchDetail.vue` | Cohorts, students, timetable, certificates |
| `/billing/:type/:name` | `Billing.vue` | Checkout, coupon, VAT |
| `/programs` · `/programs/:programName` | `Programs/` | Program of courses |
| `/quizzes` · `/quiz/:quizID` | `Quizzes.vue`, `QuizPage.vue` | Quiz authoring and attempt |
| `/quizzes/submissions` | `QuizSubmissions.vue` | Review attempts |
| `/assignments` · `/assignment-submission/...` | `Assignments.vue`, `AssignmentSubmission.vue` | Submit and grade |
| `/statistics` | `Statistics.vue` | Course and batch analytics |
| `/grades` | `MyGrades.vue` | Learner results |
| `/certified-participants` | `CertifiedParticipants.vue` | Certificate registry |
| `/user/:username` (+ tabs) | `Profile*.vue` | Profile, certificates, roles, slots, schedule |
| `/setup` | `Setup.vue` | Persona and first-run |
| `/data-import` | `DataImport*.vue` | Frappe Data Import |
| `/you` | `MobileYou.vue` | Mobile-only hub |
| `/settings/users/:memberID` | `MemberForm.vue` | Member edit from the Settings dialog |
| `/:pathMatch(.*)*` | `NotFound.vue` | Fallback |

---

## 7. Where to look first when a flow breaks

| Symptom | First file to read |
|---|---|
| A page loads but data is empty | the page's `createResource` call, then `lms/lms/utils.py` |
| "Not permitted" from an API | `lms/lms/permissions.py` and the doctype's `has_permission` |
| A save silently drops data | the doctype controller `validate`, then `html_sanitizer.py` |
| Lesson content does not render | `sanitize_editorjs` and the stored `content` JSON |
| Certificate refuses to issue | `LMS Certificate` controller eligibility checks |
| Payment recorded twice | `payment_already_recorded` and the unique `payment_id` patch |
| AI never finishes drafting | `Flow Session` status, `ai/course_plan.py`, worker logs |
| Notifications never arrive | `publish_notifications`, site notification setting, SMTP |
| Scheduler job did nothing | `scheduler_events` in `lms/hooks.py`, then worker logs |
