"""Site data for hirehybryd.com 2.0. Edit this file, then run: python3 _build.py
Every page is generated from here. Never hand-edit the generated HTML.
"""

SITE = "https://www.hirehybryd.com"
BOOK = "https://api.leadconnectorhq.com/widget/booking/mN3F1LEz2Q5n6eoMMfK2"
APPLY = "https://api.leadconnectorhq.com/widget/form/KA7YSkWtQ4UqEyZ6D2mk"
EMAIL = "team@hirehybryd.com"
LINKEDIN = "https://www.linkedin.com/company/hire-hybryd/"
INSTAGRAM = "https://www.instagram.com/hirehybryd/"
FACEBOOK = "https://www.facebook.com/profile.php?id=61556228158531"
DENTERRA = "https://www.hiredenterra.com/"

# Pricing (Russell, Dec 2026): $13/hour flat, full-time 40 hours a week, everything included.
RATE_HOUR = 13
RATE_WEEK = RATE_HOUR * 40          # 520
RATE_MONTH = round(RATE_WEEK * 52 / 12 / 10) * 10   # about 2,250
RATE_MONTH_TXT = f"${RATE_MONTH:,}"

# Where delivered MP4s live. Posters live in the repo under /videos/posters/.
VIDEO_BASE = "https://iaewokothwwiwaqjrrwo.supabase.co/storage/v1/object/public/videos/"

COUNTRIES_LINE = "the Philippines, Mexico, Nigeria, and across Latin America, Africa, and Asia"

# ---------------------------------------------------------------- people (name cards)
PEOPLE = {
    "hayden":  {"name": "Hayden Smith",    "title": "Owner",               "company": "Precision Garage Works",       "logo": "client-precision-garage.png", "industry": "home-services"},
    "joe":     {"name": "Joe Mangum",      "title": "Co-founder",          "company": "Rent Kit",                     "logo": None, "industry": "software-saas"},
    "josh":    {"name": "Josh",            "title": "Production Manager",  "company": "HAVN Roofing",                 "logo": None, "industry": "roofing-construction"},
    "paul":    {"name": "Paul Wright",     "title": "CEO",                 "company": "Sign Value",                   "logo": "client-signvalue.svg", "industry": "professional-services"},
    "trevor":  {"name": "Trevor McMullin", "title": "Director of Finance", "company": "Five Guys Roofing",            "logo": None, "industry": "roofing-construction"},
    "michael": {"name": "Michael Hunt",    "title": "Owner",               "company": "Mount Vista Dental",           "logo": "client-mountain-vista.svg", "industry": "dental"},
    "jp":      {"name": "JP Valiulis",     "title": "President",           "company": "Metal Supermarkets Phoenix",   "logo": "client-metal-supermarkets.png", "industry": "professional-services"},
    "corwin":  {"name": "Corwin Smith",    "title": "Owner",               "company": "Hood Hero",                    "logo": "client-hood-hero.svg", "industry": "home-services"},
    "dan":     {"name": "Dan Stav",        "title": "President",           "company": "VATS Consulting",              "logo": None, "industry": "professional-services"},
    "sign-value": {"name": "Paul Wright", "title": "CEO", "company": "Sign Value", "logo": "client-signvalue.svg", "industry": "professional-services"},
    "roofing": {"name": "Josh and Trevor McMullin", "title": "HAVN Roofing and Five Guys Roofing", "company": "", "logo": None, "industry": "roofing-construction"},
    "owners":  {"name": "Six Hybryd partners", "title": "Owners and operators", "company": "", "logo": None, "industry": None},
}

# ---------------------------------------------------------------- video slots
# key = slot id from the handoff; file = clip id (the MP4 is <file>.mp4); quote = fallback text shown until the file is in videos/manifest.json
VIDEOS = {
    # home
    "H1":  {"file": "OW-3",       "who": "hayden",  "sec": 33,  "quote": "I was the guy who said there's no way in heck I'm ever doing that. Two weeks in, I'm 100 percent sold on this.", "title": "Hayden Smith on going from skeptic to sold on Hybryd"},
    "H2":  {"file": "ST-1",       "who": "corwin",  "sec": 14,  "quote": "The biggest impact has been cost savings, for sure.", "title": "Corwin Smith on the biggest impact of Hybryd"},
    "H3":  {"file": "ST-2",       "who": "hayden",  "sec": 24,  "quote": "You do weekly meetings with them and help them set goals, which is reflected in the things she's doing.", "title": "Hayden Smith on weekly goal setting with his Hybryd team member"},
    "H4":  {"file": "OW-4",       "who": "jp",      "sec": 16,  "quote": "I'm getting a higher quality of employee in terms of education or just the desire to learn than I would otherwise.", "title": "JP Valiulis on the quality of Hybryd team members"},
    "H5":  {"file": "ST-3",       "who": "joe",     "sec": 18,  "quote": "They show up, they work, we pay Hybryd, and they take care of all the rest.", "title": "Joe Mangum on how simple Hybryd is to work with"},
    "H6":  {"file": "ST-4",       "who": "hayden",  "sec": 36,  "quote": "Having worked with her now for three years... I hope it's forever.", "title": "Hayden Smith on three years with his Hybryd team member"},
    "H7":  {"file": "SV-4",       "who": "paul",    "sec": 23,  "quote": "John has just taken the initiative to teach himself how to be a data analyst, pretty much from scratch.", "title": "Paul Wright on a Hybryd team member who became a data analyst"},
    "H8":  {"file": "SV-5",       "who": "paul",    "sec": 36,  "quote": "Maureen is always thinking about ways to build the culture of the company.", "title": "Paul Wright on culture and his Hybryd team members"},
    "H9":  {"file": "sign-value", "who": "sign-value", "sec": 75, "quote": "We have five Hybryd team members. There's 16 of us today, so they're a third of our group.", "title": "Sign Value and Hybryd: five team members, a third of the company"},
    "H10": {"file": "roofing",    "who": "roofing", "sec": 105, "quote": "We like to call them remote employees.", "attr": "Trevor McMullin", "title": "HAVN Roofing and Five Guys Roofing on remote employees from Hybryd"},
    "H11": {"file": "owners-reel","who": "owners",  "sec": 105, "quote": "For us, we can't think of doing it any other way.", "attr": "Dan Stav", "title": "Six business owners on working with Hybryd"},
    "H12": {"file": "ST-5",       "who": "hayden",  "sec": 44,  "quote": "Some people notice it, but far less people than I expected.", "title": "Hayden Smith on whether customers notice an accent"},
    "H13": {"file": "ST-6",       "who": "joe",     "sec": 80,  "quote": "I would caution against doing it yourself. Hybryd lets us not worry about the legal, payroll, or HR details.", "title": "Joe Mangum on why not to hire overseas on your own"},
    "H14": {"file": "ST-8",       "who": "michael", "sec": 27,  "quote": "It's great to have somebody they can actually talk to.", "title": "Michael Hunt on why a person and not AI"},
    "H15": {"file": "OW-8",       "who": "dan",     "sec": 14,  "quote": "For us, we can't think of doing it any other way.", "title": "Dan Stav on working with Hybryd"},
    # for businesses
    "B1":  {"file": "ST-9",  "who": "dan",    "sec": 12, "quote": "We really love how you focus in on what we need, and the quality of the candidates you bring to us.", "title": "Dan Stav on Hybryd's candidate quality"},
    "B2":  {"file": "ST-16", "who": "hayden", "sec": 17, "quote": "My goal for her is to keep working on bigger-picture things so I can keep paying her more.", "title": "Hayden Smith on growing his Hybryd team member's role"},
    "B3":  {"file": "ST-10", "who": "joe",    "sec": 20, "quote": "We didn't have the revenue to support a full-time employee hired in the States, but we wanted someone there full time.", "title": "Joe Mangum on hiring full time within budget"},
    "B4":  {"file": "ST-12", "who": "jp",     "sec": 20, "quote": "Hybryd takes the hassle out of the administrative side, whether it's payroll or paperwork.", "title": "JP Valiulis on Hybryd handling payroll and paperwork"},
    "B5":  {"file": "RF-6",  "who": "trevor", "sec": 18, "quote": "We like to call them remote employees. Including them as another employee is good for morale and connection.", "title": "Trevor McMullin on integrating remote employees"},
    "B6":  {"file": "OW-1",  "who": "hayden", "sec": 33, "quote": "I was answering the phone while I was out on sales calls. There were a lot of things not getting done.", "title": "Hayden Smith on running a home services office before Hybryd"},
    "B7":  {"file": "ST-17", "who": "josh",   "sec": 44, "quote": "If you need the help but don't want to hire in the office, this is a great alternative.", "title": "Josh of HAVN Roofing on remote staff for a roofing company"},
    "B8":  {"file": "OW-6",  "who": "michael","sec": 36, "quote": "We completely changed the insurance we're on, and she got every patient moved over ahead of time.", "title": "Michael Hunt on his Hybryd team member handling a dental insurance change"},
    "B9":  {"file": "ST-18", "who": "joe",    "sec": 18, "quote": "We have over 150 companies using our software, and the support was more than we could handle on our own.", "title": "Joe Mangum on SaaS customer support with Hybryd"},
    "B10": {"file": "SV-3",  "who": "paul",   "sec": 11, "quote": "We have five Hybryd team members. There's 16 of us today, so they're a third of our group.", "title": "Paul Wright on Hybryd team members at Sign Value"},
    # other pages
    "O1":  {"file": "ST-13", "who": "jp",     "sec": 21, "quote": "I really like the opportunity to work with people overseas that may not have had opportunities in their own country.", "title": "JP Valiulis on the mission behind hiring internationally"},
    "O2":  {"file": "ST-14", "who": "josh",   "sec": 11, "quote": "It's going to help you, plus you get to help these people. It's a win-win all the way around.", "title": "Josh of HAVN Roofing on why Hybryd is a win-win"},
    "P1":  {"file": "ST-15", "who": "josh",   "sec": 19, "quote": "We went from helping fill gaps to full-time positions, and in some cases managing other team members.", "title": "Josh of HAVN Roofing on how Hybryd professionals grow into bigger roles"},
    "P2":  {"file": "OW-5",  "who": "joe",    "sec": 17, "quote": "He acts like he's part of the core team, which he really is.", "title": "Joe Mangum on his Hybryd team member being part of the core team"},
    "P3":  {"file": "ST-16", "who": "hayden", "sec": 17, "quote": "I know she's capable of bigger-picture things, and that's what I want her to do.", "title": "Hayden Smith on pay and growth for his Hybryd team member"},
    "G1":  {"file": "ST-20", "who": "michael","sec": 10, "quote": "It's a much more affordable option than hiring somebody locally, and you don't have to have the space.", "title": "Michael Hunt on cost compared to a local hire"},
    "G2":  {"file": "RF-4",  "who": "trevor", "sec": 57, "quote": "They've already worked remotely with the technology, so they step into the role quickly.", "title": "Trevor McMullin on how quickly Hybryd team members ramp up"},
    "G3":  {"file": "ST-19", "who": "corwin", "sec": 15, "quote": "Just like hiring any employee, you have to be willing to train.", "title": "Corwin Smith on training a new Hybryd team member"},
}

# Stories page: three long videos first, then one card per person with their strongest clip.
STORIES = [
    ("sign-value", "H9"), ("roofing", "H10"), ("owners", "H11"),
    ("hayden", "H1"), ("joe", "H13"), ("michael", "B8"), ("jp", "H4"), ("corwin", "H2"), ("dan", "H15"),
]

# ---------------------------------------------------------------- clients (logo band)
CLIENTS = [
    ("Dream Vacations", "client-dream-vacations.png"), ("The Roofing Company", "client-the-roofing-company.svg"),
    ("Metal Supermarkets", "client-metal-supermarkets.png"), ("Mountain Vista Dental", "client-mountain-vista.svg"),
    ("Hood Hero", "client-hood-hero.svg"), ("SignValue", "client-signvalue.svg"), ("Open Door Family Dentistry", "client-open-door.png"),
    ("Precision Garage Works", "client-precision-garage.png"), ("PSR Events", "client-psr-events.png"),
]

# ---------------------------------------------------------------- flags (inline SVG, 26x18)
FLAGS = {
    "Philippines": '<svg class="flag" viewBox="0 0 26 18" role="img" aria-label="Philippines"><rect width="26" height="9" fill="#0038a8"/><rect y="9" width="26" height="9" fill="#ce1126"/><path d="M0 0 11 9 0 18z" fill="#fff"/><circle cx="3.6" cy="9" r="1.7" fill="#fcd116"/></svg>',
    "Mexico": '<svg class="flag" viewBox="0 0 26 18" role="img" aria-label="Mexico"><rect width="26" height="18" fill="#fff"/><rect width="8.7" height="18" fill="#006847"/><rect x="17.3" width="8.7" height="18" fill="#ce1126"/><circle cx="13" cy="9" r="2" fill="#a0742e"/></svg>',
    "Nigeria": '<svg class="flag" viewBox="0 0 26 18" role="img" aria-label="Nigeria"><rect width="26" height="18" fill="#fff"/><rect width="8.7" height="18" fill="#008751"/><rect x="17.3" width="8.7" height="18" fill="#008751"/></svg>',
    "Colombia": '<svg class="flag" viewBox="0 0 26 18" role="img" aria-label="Colombia"><rect width="26" height="9" fill="#fcd116"/><rect y="9" width="26" height="4.5" fill="#003893"/><rect y="13.5" width="26" height="4.5" fill="#ce1126"/></svg>',
    "Brazil": '<svg class="flag" viewBox="0 0 26 18" role="img" aria-label="Brazil"><rect width="26" height="18" fill="#009c3b"/><path d="M13 2.2 23 9l-10 6.8L3 9z" fill="#ffdf00"/><circle cx="13" cy="9" r="3.4" fill="#002776"/></svg>',
    "Kenya": '<svg class="flag" viewBox="0 0 26 18" role="img" aria-label="Kenya"><rect width="26" height="18" fill="#fff"/><rect width="26" height="5.4" fill="#000"/><rect y="6.3" width="26" height="5.4" fill="#bb0000"/><rect y="12.6" width="26" height="5.4" fill="#006600"/><ellipse cx="13" cy="9" rx="2.2" ry="4.6" fill="#bb0000" stroke="#fff" stroke-width=".8"/></svg>',
}

# ---------------------------------------------------------------- FAQ (home)
FAQ_HOME = [
    ("What time zones and work schedules do Hybryd teammates follow?", "All Hybryd teammates work within the same time zone and schedule as your in-person hires, ensuring seamless integration into your team.", None),
    ("Can I hire a Hybryd teammate just for projects or part-time work?", "At Hybryd, we prioritize full-time placements to align with our vision of empowering industrious people and building teams capable of delivering exceptional results. Project-based or part-time placements often lead to less favorable experiences for both the individual and the business.", None),
    ("Does Hybryd handle in-person hiring?", f"Hybryd specializes in remote international teammates. Our professionals are based in {COUNTRIES_LINE}, and work your business hours as full-time members of your team.", None),
    ("How much does a Hybryd team member cost?", f"${RATE_HOUR} an hour, flat, for a full-time 40-hour week. That is ${RATE_WEEK} a week or about {RATE_MONTH_TXT} a month, and it includes recruiting, vetting, employer-of-record duties, international payroll, HR, and ongoing support. There is no separate payroll tax, benefits, or equipment line.", None),
    ("Will my customers notice an accent?", "Every Hybryd team member is a fluent English speaker who passes a live interview with your team before placement. Our partners report that very few customers notice, and fewer still mind.", "H12"),
    ("Why not hire overseas on my own?", "You can, but you take on foreign employment law, payroll, contracts, time-zone management, and replacement risk alone. Hybryd is the employer of record, so you get the team member without the legal, payroll, and HR details.", "H13"),
    ("Why a person and not AI?", "AI handles the repeatable parts. A Hybryd team member answers the phone, makes judgment calls, builds relationships with your customers, and learns your business. Most of our partners use both.", "H14"),
    ("How can I know if working with Hybryd is a good fit for my business?", "If you're considering Hybryd but are unsure if it's the right fit, schedule an alignment meeting with us. We'll answer your questions and provide feedback on whether it's a good match and the right timing for your company.", None),
]

FAQ_PRICING = [
    ("Is there a setup fee or long contract?", "No setup fee. We walk through pricing and terms on the first call so there are no surprises, and you see the flat rate before you commit to anything."),
    ("Does the $13 an hour include payroll taxes and benefits?", "Yes. Hybryd is the employer of record. The rate covers the team member's full-time wage, our recruiting and vetting, international payroll, HR, and the ongoing support and development we provide. There is no separate payroll tax, benefits, or equipment line."),
    ("What does a comparable local hire cost?", "Take the local wage and add 20 to 30 percent for employer taxes, insurance, and benefits, then equipment, software, and workspace. For an office manager or customer support rep in most U.S. markets that lands between $4,000 and $5,500 a month before turnover costs, which is why most partners find Hybryd is about half."),
    ("Do I pay the team member directly?", "No. You pay Hybryd one flat rate. We pay the team member a strong wage for their market and handle everything else."),
    ("What if the match does not work out?", "Your talent manager finds a replacement. Retention is the whole model, so we stay involved after placement with weekly check-ins and goal setting rather than disappearing once the contract is signed."),
    ("Can I hire part time or for a project?", "No. Hybryd places full-time team members only. Part-time and project work leads to worse outcomes for the business and the professional."),
]

# ---------------------------------------------------------------- industries
INDUSTRIES = [
    {"slug": "home-services", "name": "Home services", "short": "Home services",
     "title": "Remote Staff for Home Services Companies | Hybryd",
     "desc": f"Full-time remote dispatchers, CSRs, schedulers, and bookkeepers for plumbing, HVAC, electrical, garage door, and landscaping companies. ${RATE_HOUR}/hr flat, HR and payroll included.",
     "h1": "Remote office staff for home services companies",
     "lede": "Plumbing, HVAC, electrical, garage doors, landscaping. The phones never stop, the techs are in the field, and the office is where jobs get booked, dispatched, and billed. Hybryd team members take the dispatch board, customer calls, scheduling, and invoicing follow-up so your techs stay on jobs and your owner stops answering the phone at dinner.",
     "roles": ["Customer service representative", "Dispatcher", "Scheduler", "Bookkeeper / AR clerk", "Office manager", "Marketing coordinator"],
     "video": "B6", "extra_video": "H1", "logos": ["client-precision-garage.png", "client-hood-hero.svg"],
     "clients": "Precision Garage Works and Hood Hero are two of our home services partners.",
     "faq": [("Can a remote team member really run dispatch?", "Yes. Dispatch is phone, text, and software work. Hybryd dispatchers learn ServiceTitan, Housecall Pro, Jobber, or whatever you run, and work your hours so the board is covered from the first call to the last."),
             ("Will customers know they are talking to someone overseas?", "They are talking to a full-time member of your team who answers as your company. Fluent English, your scripts, your hours. Hayden at Precision Garage Works says far fewer customers notice than he expected."),
             ("What does it cost compared to a local CSR?", f"${RATE_HOUR} an hour flat, about {RATE_MONTH_TXT} a month, with HR and payroll included. A local CSR in most markets runs $4,000 to $5,500 a month once taxes, benefits, and equipment are added.")],
     "related": ["pest-control", "roofing-construction", "cleaning"], "blog": "remote-staffing-for-home-services-plumbing-hvac-pest-control-roofing"},
    {"slug": "roofing-construction", "name": "Roofing and construction", "short": "Roofing",
     "title": "Remote Office Staff for Roofing and Construction | Hybryd",
     "desc": f"Full-time remote estimators' assistants, permit coordinators, AR/AP clerks, and customer coordinators for roofing and construction companies. ${RATE_HOUR}/hr flat, HR and payroll included.",
     "h1": "Remote office staff for roofing and construction companies",
     "lede": "Estimates, permits, supplier orders, subcontractor paperwork, and customer updates between crews. A Hybryd operations support team member or AR/AP clerk keeps the office side moving while your project managers stay on site. The Roofing Company, HAVN Roofing, and Five Guys Roofing are three of our partners here.",
     "roles": ["Operations support", "Permit and compliance coordinator", "AR/AP clerk", "Customer coordinator", "Estimating assistant", "Office manager"],
     "video": "B7", "extra_video": "B5", "logos": ["client-the-roofing-company.svg"],
     "clients": "The Roofing Company, HAVN Roofing, and Five Guys Roofing work with Hybryd team members today.",
     "faq": [("Can a remote hire handle permits and supplier orders?", "Yes. Permit portals, supplier ordering, and subcontractor paperwork are all online. Your Hybryd team member owns the follow-up so nothing sits in an inbox while a crew waits."),
             ("How do roofing companies integrate a remote employee?", "Trevor McMullin at Five Guys Roofing calls them remote employees and includes them like any other hire: Slack, the morning huddle, the team chat. That is what makes it work."),
             ("What is the cost?", f"${RATE_HOUR} an hour flat for a full-time 40-hour week, about {RATE_MONTH_TXT} a month, with HR and payroll handled by Hybryd.")],
     "related": ["home-services", "real-estate", "professional-services"], "blog": "remote-staffing-for-home-services-plumbing-hvac-pest-control-roofing"},
    {"slug": "dental", "name": "Dental offices", "short": "Dental",
     "title": "Remote Dental Admin and Insurance Coordinators | Hybryd",
     "desc": f"Full-time remote dental front desk, insurance verification, recall scheduling, and patient follow-up team members who work your office hours. ${RATE_HOUR}/hr flat, HR and payroll included.",
     "h1": "Remote admin and insurance coordinators for dental offices",
     "lede": f"Front desk overflow, insurance verification, recall scheduling, and patient follow-up. Remote dental admins work your office hours, answer in English, and clear the backlog that in-office staff never get to between patients. If you run a dental practice, our sister company Denterra focuses on this full time at <a href=\"{DENTERRA}\">hiredenterra.com</a>.",
     "roles": ["Insurance coordinator", "Remote front desk", "Recall and scheduling coordinator", "Treatment coordinator support", "Billing and AR", "Patient follow-up"],
     "video": "B8", "extra_video": "H14", "logos": ["client-mountain-vista.svg", "client-open-door.png"],
     "clients": "Mount Vista Dental and Open Door Family Dentistry are two of our dental partners.",
     "faq": [("Can a remote team member handle insurance verification?", "Yes. Michael Hunt at Mount Vista Dental changed insurance carriers and his Hybryd team member moved every patient over ahead of time. Verification, claims follow-up, and eligibility checks are all remote work."),
             ("Is the team member HIPAA aware?", "Hybryd team members in dental roles are trained on HIPAA basics and work inside your practice management software under your access controls."),
             ("What is the cost?", f"${RATE_HOUR} an hour flat, about {RATE_MONTH_TXT} a month, HR and payroll included. Compare that with a local front desk hire at $3,800 to $5,000 a month fully loaded.")],
     "related": ["professional-services", "home-services", "real-estate"], "blog": "what-a-remote-office-manager-does"},
    {"slug": "software-saas", "name": "Software and SaaS", "short": "Software",
     "title": "Remote Customer Support and Ops for SaaS Companies | Hybryd",
     "desc": f"Full-time remote customer support, onboarding, QA, and internal ops team members for software companies. ${RATE_HOUR}/hr flat, HR and payroll included.",
     "h1": "Remote customer support and ops for software companies",
     "lede": "Customer support, onboarding, QA, and the internal ops tasks that pile up as you grow. Rent Kit has relied on Hybryd for customer support and training talent for over a year. We find people who can learn your product and talk to your customers like they work there, because they do.",
     "roles": ["Customer support specialist", "Onboarding specialist", "QA tester", "Technical support", "Operations support", "Content and documentation"],
     "video": "B9", "extra_video": "H5", "logos": [],
     "clients": "Rent Kit, a property management software company with over 150 customers, runs support with Hybryd team members.",
     "faq": [("Can a remote support rep learn a technical product?", "Yes. Joe Mangum at Rent Kit had more support than the founders could handle across 150 customer companies. His Hybryd team member learned the product and now acts like part of the core team."),
             ("Do you place engineers?", "Our focus is support, onboarding, QA, and ops. For a senior engineering hire we will tell you on the call whether we are the right fit."),
             ("What is the cost?", f"${RATE_HOUR} an hour flat, about {RATE_MONTH_TXT} a month, HR and payroll included.")],
     "related": ["professional-services", "real-estate", "home-services"], "blog": "onboarding-a-remote-international-team-member-first-30-days"},
    {"slug": "professional-services", "name": "Professional services", "short": "Professional services",
     "title": "Remote Admin and Office Staff for Professional Services | Hybryd",
     "desc": f"Full-time remote office managers, admins, bookkeepers, and client intake coordinators for consulting, accounting, insurance, signage, and other professional services firms. ${RATE_HOUR}/hr flat.",
     "h1": "Remote office staff for professional services firms",
     "lede": "Law, accounting, insurance, consulting, signage. Client intake, document prep, calendar management, billing, and the admin work that pulls billable people off billable work. A full-time remote office manager or admin from Hybryd costs a fraction of a local hire and sticks around.",
     "roles": ["Office manager", "Executive assistant", "Bookkeeper", "Client intake coordinator", "Marketing coordinator", "Data and reporting analyst"],
     "video": "B10", "extra_video": "B1", "logos": ["client-signvalue.svg", "client-metal-supermarkets.png"],
     "clients": "Sign Value has five Hybryd team members on a team of sixteen. VATS Consulting and Metal Supermarkets Phoenix are partners too.",
     "faq": [("Can a remote hire grow beyond admin work?", "Yes. At Sign Value one Hybryd team member taught himself data analysis and now runs reporting for the company. Weekly goal setting with your talent manager is built for exactly this."),
             ("How many team members can one firm have?", "As many as the work supports. Sign Value has five on a team of sixteen."),
             ("What is the cost?", f"${RATE_HOUR} an hour flat per team member, about {RATE_MONTH_TXT} a month, HR and payroll included.")],
     "related": ["software-saas", "dental", "real-estate"], "blog": "what-a-remote-office-manager-does"},
    {"slug": "pest-control", "name": "Pest control", "short": "Pest control",
     "title": "Remote CSRs and Route Coordinators for Pest Control | Hybryd",
     "desc": f"Full-time remote customer support reps, route managers, and office coordinators for pest control companies. ${RATE_HOUR}/hr flat, HR and payroll included.",
     "h1": "Remote office staff for pest control companies",
     "lede": "Seasonal spikes, recurring service routes, and a lot of inbound calls. We place customer support reps, route managers, and office coordinators who handle scheduling, renewals, and payment follow-up. Ecoguard Pest Control has been working with Hybryd team members on exactly this.",
     "roles": ["Customer service representative", "Route manager", "Office coordinator", "Renewals and retention", "AR clerk", "Scheduler"],
     "video": None, "extra_video": "H3", "logos": [],
     "clients": "Ecoguard Pest Control works with Hybryd team members.",
     "faq": [("Can a remote team member manage routes?", "Yes. Route planning, technician scheduling, and customer confirmations are software and phone work, and a Hybryd route manager works your hours in PestPac, FieldRoutes, or whatever you run."),
             ("What about seasonal volume?", "Full-time team members cover the busy season without the hiring and training scramble, and handle renewals and collections in the slow months."),
             ("What is the cost?", f"${RATE_HOUR} an hour flat, about {RATE_MONTH_TXT} a month, HR and payroll included.")],
     "related": ["home-services", "cleaning", "roofing-construction"], "blog": "remote-staffing-for-home-services-plumbing-hvac-pest-control-roofing"},
    {"slug": "real-estate", "name": "Real estate", "short": "Real estate",
     "title": "Remote Transaction Coordinators and Admins for Real Estate | Hybryd",
     "desc": f"Full-time remote transaction coordinators, listing admins, and lead follow-up team members for real estate brokerages and property managers. ${RATE_HOUR}/hr flat.",
     "h1": "Remote transaction coordinators and admins for real estate",
     "lede": "Transaction coordination, listing admin, lead follow-up, and showing scheduling. We place coordinators and admins who keep every file moving and every lead answered the same day, so agents spend their time with clients instead of paperwork.",
     "roles": ["Transaction coordinator", "Listing admin", "Lead follow-up / ISA", "Showing coordinator", "Property management admin", "Marketing coordinator"],
     "video": None, "extra_video": "H6", "logos": [],
     "clients": "",
     "faq": [("Can a remote hire coordinate transactions?", "Yes. Transaction coordination is documents, deadlines, and follow-up, all of which happen in your CRM and email. Your Hybryd team member works your hours and keeps every file on schedule."),
             ("What about lead follow-up?", "Same-day response is the whole game. A full-time team member on your hours answers every lead while agents are showing."),
             ("What is the cost?", f"${RATE_HOUR} an hour flat, about {RATE_MONTH_TXT} a month, HR and payroll included.")],
     "related": ["professional-services", "home-services", "cleaning"], "blog": "what-a-remote-office-manager-does"},
    {"slug": "cleaning", "name": "Cleaning companies", "short": "Cleaning",
     "title": "Remote Office Staff for Cleaning Companies | Hybryd",
     "desc": f"Full-time remote schedulers, quoting and customer coordinators, and office managers for residential and commercial cleaning companies. ${RATE_HOUR}/hr flat, HR and payroll included.",
     "h1": "Remote office staff for cleaning companies",
     "lede": "Quotes, recurring schedules, crew coordination, and customer check-ins. A Hybryd team member manages the calendar, confirms jobs, handles reschedules, and follows up on reviews and payments, so the owner can focus on crews and growth.",
     "roles": ["Scheduler", "Quoting and sales coordinator", "Customer service representative", "Crew coordinator", "Office manager", "AR clerk"],
     "video": None, "extra_video": "H2", "logos": [],
     "clients": "",
     "faq": [("Can a remote hire coordinate crews?", "Yes. Crew schedules, confirmations, and reschedules happen by phone, text, and software. Your Hybryd team member runs the calendar on your hours."),
             ("Will they handle quotes?", "They can take inbound quote requests, gather details, and send estimates from your templates, then follow up until it books."),
             ("What is the cost?", f"${RATE_HOUR} an hour flat, about {RATE_MONTH_TXT} a month, HR and payroll included.")],
     "related": ["home-services", "pest-control", "real-estate"], "blog": "remote-staffing-for-home-services-plumbing-hvac-pest-control-roofing"},
]

# ---------------------------------------------------------------- countries (talent pages)
COUNTRIES = [
    {"slug": "philippines", "name": "the Philippines", "short": "Philippines", "flag": "Philippines", "adj": "Filipino",
     "title": "Hire Full-Time Remote Staff from the Philippines | Hybryd",
     "desc": f"Full-time Filipino office, customer support, and admin professionals for U.S. small businesses, working your hours. ${RATE_HOUR}/hr flat, employer of record and payroll handled by Hybryd.",
     "h1": "Hire full-time remote team members from the Philippines",
     "why": "The Philippines has the deepest pool of English-speaking office and customer support professionals in the world. English is an official language, the education system is U.S.-modeled, and a generation of professionals has built careers supporting American companies. Hybryd team members in the Philippines work U.S. hours as a normal part of the job.",
     "tz": "Manila is 14 to 16 hours ahead of U.S. time, so a day shift for you is a night shift there. Filipino professionals routinely work this schedule; we pay a night differential and build the team member's support around it.",
     "english": "Fluent, American-accented English is standard. Every candidate passes a live interview with your team before placement.",
     "roles": ["Customer service representative", "Office manager", "Dental insurance coordinator", "Bookkeeper / AR clerk", "Dispatcher", "Executive assistant"],
     "industries": ["home-services", "dental", "software-saas", "pest-control"], "video": "B8", "photo": "pro-philippines-blazer.jpg",
     "pay": "Hybryd is the employer of record. We pay in pesos through compliant international payroll, cover the night differential, and run the weekly check-ins, community, and bonus programs that keep people for years."},
    {"slug": "nigeria", "name": "Nigeria", "short": "Nigeria", "flag": "Nigeria", "adj": "Nigerian",
     "title": "Hire Full-Time Remote Staff from Nigeria | Hybryd",
     "desc": f"Full-time Nigerian office, customer support, and operations professionals for U.S. small businesses, working your hours. ${RATE_HOUR}/hr flat, employer of record and payroll handled by Hybryd.",
     "h1": "Hire full-time remote team members from Nigeria",
     "why": "Nigeria has Africa's largest English-speaking professional workforce: university-educated, ambitious, and used to working with international companies. English is the language of business and education. Hybryd was one of the first U.S. staffing agencies to place Nigerian professionals full time with small businesses, and they are some of our longest-tenured team members.",
     "tz": "Lagos is 6 to 9 hours ahead of U.S. time zones. A U.S. morning start is an afternoon start in Nigeria, so a full U.S. business day runs into the Nigerian evening. It is a comfortable schedule, and most of our Nigerian team members prefer it.",
     "english": "English is Nigeria's official language and the language of every university. Accents are light and every candidate passes a live interview with your team before placement.",
     "roles": ["Customer service representative", "Operations support", "Data and reporting analyst", "Marketing coordinator", "AR/AP clerk", "Office manager"],
     "industries": ["professional-services", "software-saas", "home-services", "real-estate"], "video": "H7", "photo": "pro-nigeria-outdoors.jpg",
     "pay": "Hybryd is the employer of record. We pay in naira or USD through compliant international payroll, cover power and internet backup stipends where needed, and run the weekly check-ins, community, and bonus programs that keep people for years."},
    {"slug": "kenya", "name": "Kenya", "short": "Kenya", "flag": "Kenya", "adj": "Kenyan",
     "title": "Hire Full-Time Remote Staff from Kenya | Hybryd",
     "desc": f"Full-time Kenyan office managers, customer support reps, and admin professionals for U.S. small businesses, working your hours. ${RATE_HOUR}/hr flat, employer of record and payroll handled by Hybryd.",
     "h1": "Hire full-time remote team members from Kenya",
     "why": "Kenya is East Africa's business hub, with a young, university-educated workforce, excellent English, and one of the strongest remote-work infrastructures on the continent. Nairobi professionals are used to international clients and move quickly from admin work into operations and management roles.",
     "tz": "Nairobi is 7 to 10 hours ahead of U.S. time zones. A U.S. business day runs from the Kenyan afternoon into the evening, a schedule our Kenyan team members work comfortably.",
     "english": "English is an official language and the language of education. Accents are light and every candidate passes a live interview with your team before placement.",
     "roles": ["Office manager", "Customer service representative", "Executive assistant", "Bookkeeper", "Operations coordinator", "Recruiting coordinator"],
     "industries": ["professional-services", "home-services", "real-estate", "cleaning"], "video": "H4", "photo": "pro-kenya-glasses.jpg",
     "pay": "Hybryd is the employer of record. We pay in shillings or USD through compliant international payroll and run the weekly check-ins, community, and bonus programs that keep people for years."},
    {"slug": "mexico", "name": "Mexico", "short": "Mexico", "flag": "Mexico", "adj": "Mexican",
     "title": "Hire Full-Time Remote Staff from Mexico | Hybryd",
     "desc": f"Full-time bilingual Mexican customer support, dispatch, and admin professionals for U.S. small businesses, in your time zone. ${RATE_HOUR}/hr flat, employer of record and payroll handled by Hybryd.",
     "h1": "Hire full-time remote team members from Mexico",
     "why": "Mexico shares U.S. time zones, a border, and a huge bilingual professional workforce. For home services, pest control, and any business with Spanish-speaking customers, a Mexican team member answers both languages natively and works the same hours as your office.",
     "tz": "Mexico spans the same Central, Mountain, and Pacific time zones as the U.S. Your team member's day is your day.",
     "english": "Fluent, bilingual English and Spanish. Every candidate passes a live interview with your team before placement.",
     "roles": ["Bilingual customer service representative", "Dispatcher", "Scheduler", "Sales development representative", "Office coordinator", "AR clerk"],
     "industries": ["home-services", "pest-control", "roofing-construction", "cleaning"], "video": "B6", "photo": "office-2.jpg",
     "pay": "Hybryd is the employer of record. We pay in pesos through compliant international payroll and run the weekly check-ins, community, and bonus programs that keep people for years."},
    {"slug": "latin-america", "name": "Latin America", "short": "Latin America", "flag": "Colombia", "adj": "Latin American",
     "title": "Hire Full-Time Remote Staff from Latin America | Hybryd",
     "desc": f"Full-time bilingual professionals from Colombia, Brazil, Argentina, and across Latin America for U.S. small businesses, in or near your time zone. ${RATE_HOUR}/hr flat, employer of record and payroll handled by Hybryd.",
     "h1": "Hire full-time remote team members from Latin America",
     "why": "Colombia, Brazil, Argentina, Peru, and the rest of Latin America offer bilingual, university-educated professionals in U.S.-adjacent time zones. Latin American team members are a natural fit for customer-facing roles, sales development, marketing, and any role where same-day overlap with your office matters.",
     "tz": "Most of Latin America sits within one to three hours of U.S. Eastern time. Your team member works your business day with full overlap.",
     "english": "Fluent English, often with native Spanish or Portuguese. Every candidate passes a live interview with your team before placement.",
     "roles": ["Customer service representative", "Sales development representative", "Marketing coordinator", "Executive assistant", "Bookkeeper", "Project coordinator"],
     "industries": ["software-saas", "professional-services", "real-estate", "home-services"], "video": "B1", "photo": "portrait-2.jpg",
     "pay": "Hybryd is the employer of record. We pay in local currency or USD through compliant international payroll and run the weekly check-ins, community, and bonus programs that keep people for years."},
]

# ---------------------------------------------------------------- professionals page quotes
PRO_QUOTES = [
    ("Dan", "Hybryd has been a total game-changer for my career! They connected me with an incredible client who is a perfect fit for my skills and goals. Their service is top-notch, and the team is amazing. They're super supportive and genuinely want to help their employees succeed."),
    ("Melissa", "Working with Hybryd has been an incredible experience. From the application and hiring process to client matchmaking, everything has been seamless. Hybryd has not only allowed me to grow professionally but also personally, cultivating a generous and supportive workplace environment."),
    ("Vice", "From my time at Hybryd, I've realized that it's truly different from other companies. The support here is tight-knit, and there's no unnecessary red tape. The clients are exceptional, far from the usual ones offered by other agencies, and I'm fortunate to be working with a great one."),
    ("Dhale", "Hybryd has been a great boost for my career. They did an excellent job of pairing me with my client who is the perfect fit for my skills. Their support has made it easier to grow and stay motivated."),
    ("Mary", "I've been working with Hybryd for 7 months, and I absolutely love it. They go the extra mile to ensure you're matched with a client that aligns with your skills and personality. I genuinely enjoy what I'm doing and the career I am building, thanks to the thoughtful support and guidance Hybryd provides."),
]
