from html import escape
from pathlib import Path

OUTPUT_FILE = Path(__file__).resolve().with_name("index.html")

PROFILE = {
    "name": "Andrew Cheah Kim Teik",
    "title": "Computer Science Student | Cyber Security Major",
    "location": "Puchong, Selangor, Malaysia",
    "school": "INTI International College Subang · Swinburne University of Technology",
    "availability": "Open to internship opportunities",
    "email": "cheah.andrew0628@gmail.com",
    "intro": (
        "Passionate about networking, IT infrastructure, cybersecurity, software "
        "development and artificial intelligence. I enjoy exploring new technologies "
        "and applying my knowledge to solve real-world problems."
    ),
    "about_paragraphs": [
        "Hi, I'm Andrew Cheah, a Computer Science student majoring in Cyber Security "
        "at INTI International College Subang, in collaboration with Swinburne "
        "University of Technology, Australia.",
        "My primary interests are networking, IT infrastructure and cybersecurity. "
        "Through practical labs, I have gained experience configuring Cisco routers "
        "and switches, working with TCP/IP, OSPF, EIGRP, VLANs and ACLs, and "
        "troubleshooting network connectivity.",
        "Beyond networking, I enjoy exploring software development, data analytics "
        "and artificial intelligence. I have worked with Python, C++, C#, JavaScript, "
        "SQL, React.js and FastAPI across academic and practical projects.",
        "As a team leader in a university-industry collaboration project, I contributed "
        "to the development of an AI-powered Talent Profile Management System. "
        "This experience strengthened my technical, problem-solving, leadership, "
        "teamwork and communication skills.",
        "I am curious, adaptable and motivated to learn. I aspire to build a career "
        "in networking, IT infrastructure and cybersecurity while continuing to "
        "develop my skills in software development, data and AI. I look forward to "
        "gaining practical industry experience and contributing to meaningful solutions.",
    ],
    "links": {
        "Email":"mailto:cheah.andrew0628@gmail.com",
        "GitHub": "https://github.com/Drew0628-cyber",
        "LinkedIn": "https://linkedin.com/in/andrewcheahkimteik",
        "CV": "AndrewCheah_Resume.pdf",
    },
}

NAV_ITEMS = [
    ("top", "Home"),
    ("about", "About Me"),
    ("projects", "Projects"),
    ("skills", "Skills"),
    ("education", "Education"),
    ("certifications", "Certifications"),
    ("contact", "Contact"),
]

PROJECTS = [
    {
        "number": "01",
        "preview": "A recruitment platform that helps hiring teams search résumés and compare candidates.",
        "role": "I led a four-member team, coordinated with the industry client and worked on the AI and backend features.",
        "skills": "I practised turning hiring criteria into scoring rules and explaining how each candidate matched a role.",
        "name": "Talent Profile Management System",
        "type": "Final Year Project · Team Leader · AI / Backend",
        "status": "Completed",
        "summary": (
            "An industry-based talent management platform designed to support "
            "recruitment workflows, from candidate applications and resume processing "
            "to talent discovery, interview coordination and hiring approvals."
        ),
        "contribution": [
            (
                "Leading a four-member university team and coordinating development "
                "work with industry-client stakeholders."
            ),
            (
                "Developing an AI-assisted recruitment experience with natural-language "
                "candidate search, candidate comparison and explainable recommendations."
            ),
            (
                "Designing a deterministic competency-scoring approach using weighted "
                "skills, experience, domain knowledge, education and tools, with "
                "required/preferred-skill handling and evidence-based explanations."
            ),
            (
                "Working on a resume-processing pipeline that combines document "
                "extraction/OCR and language-model fallback approaches."
            ),
            (
                "Integrating language-model services for query interpretation and "
                "explanations while keeping candidate ranking logic deterministic."
            ),
        ],
        "stack": [
            "Python", "FastAPI", "React", "Supabase",
            "Gemini API", "Groq", "TF-IDF", "Cosine Similarity",
        ],
        "links": {},
    },
    {
        "number": "02",
        "preview": "An adaptive traffic light that responds to road conditions and reports activity to a SmartCity dashboard.",
        "role": "I led the SmartCity architecture and helped connect the traffic-light subsystem to the wider platform.",
        "skills": "I practised tracing sensor data from the device to the dashboard and using edge analytics to evaluate signal timing.",
        "name": "Smart Traffic Light System & SmartCity",
        "type": "IoT · Architecture Lead",
        "status": "Academic project",
        "summary": (
            "A sensor-driven traffic management concept that supports adaptive "
            "traffic-light behaviour, emergency handling and dashboard-based monitoring "
            "as part of a wider SmartCity system."
        ),
        "contribution": [
            (
                "Led the architecture of a four-subsystem SmartCity solution connected "
                "through MQTT and ThingsBoard."
            ),
            (
                "Worked on edge analytics using Raspberry Pi, including a "
                "Gap-Out Efficiency Score calculated at five-minute intervals."
            ),
            (
                "Designed distinct alert patterns and response modes for emergency "
                "vehicles, earthquakes and floods."
            ),
            (
                "Contributed to the integration of embedded devices, backend services "
                "and dashboard monitoring."
            ),
        ],
        "stack": [
            "Arduino", "Raspberry Pi", "Python", "Flask",
            "MariaDB", "MQTT", "ThingsBoard",
        ],
        "links": {},
    },
    {
        "number": "03",
        "preview": "A route planner that uses predicted traffic to recommend three alternative routes.",
        "role": "My coursework focused on traffic prediction, route-search algorithms and visualising how those algorithms explore a map.",
        "skills": "I learned to connect traffic forecasts to route selection and compare how search algorithms behave across different maps.",
        "name": "TBRGS: Traffic-Based Route Guidance System",
        "type": "AI / Algorithms · Coursework",
        "status": "Academic project",
        "summary": (
            "A traffic-aware route guidance project that predicts traffic flow on the "
            "Boroondara SCATS network and uses the predictions to recommend alternative "
            "routes."
        ),
        "contribution": [
            (
                "Explored LSTM, GRU and SimpleRNN models for traffic-flow prediction."
            ),
            (
                "Connected traffic predictions with A* and Yen's algorithm to identify "
                "and recommend the top three routes."
            ),
            (
                "Implemented and compared six search algorithms across ten maps."
            ),
            (
                "Built a graphical visualiser to help inspect route-search behaviour."
            ),
        ],
        "stack": ["Python", "TensorFlow", "Keras", "LSTM", "GRU", "A*", "Yen's Algorithm"],
        "links": {},
    },
]

SKILL_GROUPS = [
    {
        "name": "Programming",
        "description": "Languages and core development",
        "items": ["Python", "JavaScript", "C++", "C#", "Java", "SQL", "HTML5", "CSS3"],
    },
    {
        "name": "AI & Data",
        "description": "Applied AI, language models and data processing",
        "items": [
            "Gemini API", "Groq / LLM integration", "Ollama",
            "TF-IDF", "Cosine Similarity", "LSTM / GRU",
            "Resume parsing", "Prompt engineering",
        ],
    },
    {
        "name": "Backend & Web",
        "description": "APIs, services and application integration",
        "items": ["FastAPI", "Flask", "React", "Supabase", "MariaDB", "REST APIs"],
    },
    {
        "name": "Networking & Cybersecurity",
        "description": "Networking fundamentals and security lab experience",
        "items": [
            "TCP/IP", "Cisco routers & switches", "OSPF", "EIGRP", "VLANs",
            "Network troubleshooting",
            "ACLs", "SSH", "AAA / RADIUS", "Wireshark", "Nmap",
            "Linux / Ubuntu", "VMware Workstation",
        ],
    },
    {
        "name": "IoT & Tools",
        "description": "Hardware, integration and collaboration tools",
        "items": [
            "Arduino", "Raspberry Pi", "Sensors & actuators",
            "MQTT", "ThingsBoard", "Git", "GitHub", "VS Code", "Figma",
        ],
    },
]

SKILL_GROUPS.sort(key=lambda group: group["name"] != "Networking & Cybersecurity")

EDUCATION = [
    {
        "period": "Mar 2024 – Present",
        "qualification": "Bachelor of Computer Science",
        "institution": "INTI International College Subang",
        "detail": (
            "Major in Cyber Security · 3+0 programme in collaboration with "
            "Swinburne University of Technology, Australia."
        ),
        "result": "GPA: 2.85 (Malaysia CGPA equivalent: 3.50)",
    },
    {
        "period": "Aug 2022 – Aug 2023",
        "qualification": "Foundation in Information Technology",
        "institution": "INTI International College Subang",
        "detail": "Foundation studies in information technology.",
        "result": "",
    },
]

CERTIFICATIONS = [
    {
        "name": "Cisco Networking Academy",
        "detail": (
            "CCNA: Enterprise Networking, Security, and Automation (ENSA) "
            "coursework / training."
        ),
        "note": (
            "Cisco Networking Academy coursework / training."
        ),
    },
]

AWARDS = [
    "Merit Award · August 2024",
    "Merit Award · March 2025",
    "Merit Award · August 2025",
    "Merit Award · March 2026",
]

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Josefin+Sans:wght@400;500;600;700&family=Ubuntu:wght@400;500;700&display=swap');

@import url('https://api.fontshare.com/v2/css?f[]=ranade@400,500,600,700&display=swap');

:root {
  color-scheme: light;
  --bg: #FAFAFA;
  --bg-soft: #F4F4F5;
  --surface: #FFFFFF;
  --surface-2: #F4F4F5;
  --text: #18181B;
  --muted: #52525B;
  --faint: #71717A;
  --line: #E4E4E7;
  --accent: #2563EB;
  --accent-2: #1D4ED8;
  --good: #166534;
  --max: 1080px;
  --radius: 18px;
  --shadow: 0 18px 60px rgba(24, 24, 27, .06);
}

* { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: 92px; }
body {
  margin: 0;
  background:
    radial-gradient(ellipse at 80% 0%, rgba(37, 99, 235, .035), transparent 34rem),
    var(--bg);
  color: var(--text);
  font: 15px/1.75 'Ubuntu', system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}
a { color: inherit; text-decoration: none; }
a:hover { color: var(--accent-2); }
button { font: inherit; }
::selection { background: rgba(37, 99, 235, .28); }

.skip-link {
  position: absolute; left: -999px; top: 10px; z-index: 1000;
  background: var(--accent); color: #FFFFFF; padding: 8px 12px; border-radius: 8px;
}
.skip-link:focus { left: 10px; }

.wrap { width: min(var(--max), calc(100% - 44px)); margin: 0 auto; }
.site-header {
  position: sticky; top: 0; z-index: 100;
  background: rgba(250, 250, 250, .94);
  backdrop-filter: blur(18px);
  border-bottom: 1px solid var(--line);
}
.nav {
  min-height: 70px; display: flex; align-items: center;
  justify-content: space-between; gap: 22px;
}
.brand { display: inline-flex; align-items: center; gap: 11px; font-weight: 800; letter-spacing: -.04em; }
.brand-mark {
  width: 34px; height: 34px; display: grid; place-items: center;
  border: 1px solid rgba(37, 99, 235, .45); border-radius: 10px;
  color: var(--accent); font: 500 13px 'Ubuntu', sans-serif;
  background: rgba(37, 99, 235, .08);
}
.nav-links { display: flex; align-items: center; gap: 23px; }
.nav-links a { color: var(--muted); font-size: 12px; font-weight: 700; }
.nav-links a:hover { color: var(--text); }
.menu-toggle {
  display: none; border: 1px solid var(--line); background: var(--surface);
  color: var(--text); padding: 7px 11px; border-radius: 9px; cursor: pointer;
}

.hero { padding: 105px 0 82px; }
.eyebrow {
  display: inline-flex; align-items: center; gap: 9px;
  color: var(--accent); font: 500 11px 'Ubuntu', sans-serif;
  text-transform: uppercase; letter-spacing: .13em;
}
.eyebrow::before { content: ""; width: 22px; height: 1px; background: var(--accent); }
.hero h1 {
  max-width: 850px; margin: 22px 0 14px;
  font-size: clamp(42px, 7vw, 76px); line-height: 1.08;
  letter-spacing: -.065em; font-weight: 800;
}
.hero h1 span { color: var(--accent); }
.hero-role { color: #3F3F46; font-size: clamp(16px, 2vw, 20px); font-weight: 600; }
.hero-copy { max-width: 690px; color: var(--muted); font-size: 16px; margin: 20px 0 28px; }
.hero-actions { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 26px; }
.btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 9px;
  min-height: 44px; padding: 10px 17px; border-radius: 10px;
  border: 1px solid var(--line); font-size: 12px; font-weight: 800;
  transition: transform .2s ease, border-color .2s ease, background .2s ease;
}
.btn:hover { transform: translateY(-2px); border-color: rgba(37,99,235,.55); }
.btn-primary { background: var(--accent); color: #FFFFFF; border-color: var(--accent); }
.btn-primary:hover { color: #FFFFFF; background: var(--accent-2); }
.btn-secondary { background: #F4F4F5; color: var(--text); }
.hero-meta { display: flex; flex-wrap: wrap; gap: 18px; margin-top: 34px; color: var(--faint); font: 11px 'Ubuntu', sans-serif; }
.hero-meta span { display: inline-flex; align-items: center; gap: 8px; }
.status-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--good); box-shadow: 0 0 0 4px rgba(22,101,52,.1); }

.section { padding: 66px 0; border-top: 1px solid var(--line); }
.section-heading { display: flex; align-items: end; justify-content: space-between; gap: 20px; margin-bottom: 28px; }
.section-kicker { color: var(--accent); font: 500 11px 'Ubuntu', sans-serif; letter-spacing: .13em; text-transform: uppercase; }
.section h2 { margin: 6px 0 0; font-size: clamp(27px, 4vw, 38px); line-height: 1.2; letter-spacing: -.05em; }
.section-intro { max-width: 570px; color: var(--muted); margin: 0; font-size: 13px; }

.about-grid { display: grid; grid-template-columns: 1.4fr .8fr; gap: 24px; }
.about-copy { color: var(--muted); }
.about-copy p { margin: 0 0 16px; }
.info-panel, .project-card, .skill-card, .timeline-card, .cert-card {
  border: 1px solid var(--line); border-radius: var(--radius);
  background: var(--surface);
  box-shadow: var(--shadow);
}
.info-panel { padding: 22px; }
.info-panel h3 { margin: 0 0 15px; font-size: 13px; }
.info-row { display: flex; justify-content: space-between; gap: 16px; padding: 9px 0; border-top: 1px solid var(--line); font-size: 11px; }
.info-row span:first-child { color: var(--faint); }
.info-row span:last-child { color: var(--text); text-align: right; }

.project-list { display: grid; gap: 18px; }
.project-card { padding: 25px; transition: border-color .2s ease, transform .2s ease; }
.project-card:hover { border-color: rgba(37,99,235,.42); transform: translateY(-2px); }
.project-top { display: flex; align-items: flex-start; justify-content: space-between; gap: 18px; }
.project-number { color: var(--accent); font: 500 12px 'Ubuntu', sans-serif; }
.project-status { color: var(--good); font: 10px 'Ubuntu', sans-serif; border: 1px solid rgba(22,101,52,.22); padding: 4px 8px; border-radius: 999px; }
.project-card h3 { margin: 8px 0 3px; font-size: 21px; letter-spacing: -.04em; }
.project-type { color: var(--faint); font: 10px 'Ubuntu', sans-serif; text-transform: uppercase; letter-spacing: .07em; }
.project-summary { max-width: 820px; color: var(--muted); margin: 15px 0; font-size: 13px; }
.project-card h4 { margin: 18px 0 7px; font-size: 11px; color: #18181B; }
.project-card ul { padding-left: 18px; margin: 0; color: var(--muted); font-size: 12px; }
.project-card li { padding: 3px 0 3px 3px; }
.chips { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 19px; }
.chip {
  display: inline-flex; border: 1px solid var(--line); border-radius: 7px;
  padding: 4px 8px; color: #3F3F46; background: #F4F4F5;
  font: 10px 'Ubuntu', sans-serif;
}
.project-links { display: flex; flex-wrap: wrap; gap: 14px; margin-top: 17px; }
.project-links a { color: var(--accent); font-size: 11px; font-weight: 800; }

.skills-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; }
.skill-card { padding: 20px; box-shadow: none; }
.skill-card h3 { margin: 0; font-size: 14px; }
.skill-card p { margin: 4px 0 12px; color: var(--faint); font-size: 11px; }

.timeline { display: grid; gap: 14px; }
.timeline-card { padding: 21px 23px; box-shadow: none; }
.timeline-period { color: var(--accent); font: 10px 'Ubuntu', sans-serif; }
.timeline-card h3 { margin: 6px 0 2px; font-size: 17px; }
.timeline-institution { color: #3F3F46; font-size: 12px; font-weight: 700; }
.timeline-card p { color: var(--muted); font-size: 12px; margin: 9px 0 0; }
.result { display: inline-block; margin-top: 11px; color: var(--good); font: 10px 'Ubuntu', sans-serif; }

.cert-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.cert-card { padding: 20px; box-shadow: none; }
.cert-card h3 { margin: 0 0 7px; font-size: 14px; }
.cert-card p { margin: 0; color: var(--muted); font-size: 12px; }
.cert-note { display: block; margin-top: 10px; color: var(--faint); font-size: 10px; }

.contact-panel {
  padding: clamp(24px, 5vw, 42px); border: 1px solid rgba(37,99,235,.25);
  border-radius: 22px; background:
    radial-gradient(circle at 100% 0%, rgba(37,99,235,.13), transparent 20rem),
    var(--surface);
}
.contact-panel h2 { margin: 8px 0 10px; }
.contact-panel p { max-width: 590px; color: var(--muted); font-size: 13px; }
.contact-links { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 22px; }
.site-footer { padding: 25px 0 38px; color: var(--faint); font: 10px 'Ubuntu', sans-serif; }
.footer-inner { display: flex; justify-content: space-between; gap: 15px; flex-wrap: wrap; }

.reveal { opacity: 0; transform: translateY(13px); transition: opacity .6s ease, transform .6s ease; }
.reveal.visible { opacity: 1; transform: translateY(0); }

a:focus-visible, button:focus-visible { outline: 2px solid var(--accent); outline-offset: 4px; }

@media (max-width: 760px) {
  .nav-links {
    display: none; position: absolute; top: 70px; left: 0; right: 0;
    padding: 18px 22px 22px; background: #FFFFFF;
    border-bottom: 1px solid var(--line); flex-direction: column; align-items: flex-start;
  }
  .nav-links.open { display: flex; }
  .menu-toggle { display: inline-flex; }
  .hero { padding: 76px 0 62px; }
  .about-grid, .skills-grid, .cert-grid { grid-template-columns: 1fr; }
  .section { padding: 52px 0; }
  .section-heading { align-items: flex-start; flex-direction: column; }
}
@media (max-width: 480px) {
  .wrap { width: min(100% - 30px, var(--max)); }
  .hero h1 { font-size: 43px; }
  .project-card { padding: 19px; }
  .project-card h3 { font-size: 18px; }
  .project-top { gap: 8px; }
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { scroll-behavior: auto !important; transition-duration: .01ms !important; animation-duration: .01ms !important; }
  .reveal { opacity: 1; transform: none; }
}

/* Light minimalist typography and navigation */
body { font-size: 16px; line-height: 1.75; }
h1, h2, h3, h4 { font-family: 'Ranade', 'Ubuntu', sans-serif; }
.brand, .brand-mark, .nav-links a, .menu-toggle { font-family: 'Josefin Sans', 'Ubuntu', sans-serif; }
.brand { font-size: 20px; font-weight: 700; letter-spacing: -.025em; white-space: nowrap; }
.nav-links { gap: 19px; }
.nav-links a { font-size: 15px; font-weight: 600; white-space: nowrap; }
.nav-links a:hover { color: var(--accent); }
.nav-links a[href="#contact"] { background: var(--accent); color: white; padding: 10px 16px; border-radius: 8px; }
.nav-links a[href="#contact"]:hover { background: var(--accent-2); }
.hero h1 { font-size: clamp(42px, 6.5vw, 72px); font-weight: 700; letter-spacing: -.045em; }
.section h2 { font-size: clamp(32px, 4vw, 40px); font-weight: 600; }
.project-card h3 { font-size: 24px; font-weight: 600; }
.skill-card h3, .cert-card h3, .info-panel h3 { font-size: 18px; }
.timeline-card h3 { font-size: 20px; }
.project-summary, .project-card ul, .section-intro, .timeline-card p, .cert-card p, .contact-panel p { font-size: 16px; }
.btn, .info-row, .timeline-institution, .skill-card p { font-size: 14px; }
.btn { font-weight: 700; }
.chip { font-size: 13px; background: #EFF6FF; color: #1D4ED8; border-color: #DBEAFE; }
.hero-meta, .section-kicker, .eyebrow, .project-number, .project-status, .project-type, .timeline-period, .result, .cert-note, .site-footer { font-size: 13px; }
.project-card h4, .project-links a { font-size: 14px; }
.reveal { opacity: 1; transform: none; }
@media (max-width: 960px) {
  .nav-links { display: none; position: absolute; top: 70px; left: 0; right: 0; padding: 18px 22px 22px; background: white; border-bottom: 1px solid var(--line); flex-direction: column; align-items: stretch; gap: 12px; }
  .nav-links.open { display: flex; }
  .menu-toggle { display: inline-flex; }
}
@media (max-width: 480px) { .hero h1 { font-size: 42px; } .project-card h3 { font-size: 21px; } .project-top { flex-wrap: wrap; } }


/* Responsive layout: fluid sizing and device-independent breakpoints */
:root { --max: 1200px; --gutter: 48px; }
.wrap { width: min(var(--max), calc(100% - 2 * var(--gutter))); }
body { overflow-wrap: anywhere; }
.hero h1 { font-size: clamp(36px, 5.5vw, 72px); line-height: 1.12; }
.section { padding: 80px 0; }
.section h2 { font-size: clamp(28px, 3vw, 40px); }
.project-card { padding: 28px; }
.project-card h3 { font-size: 24px; }
.hero-copy, .about-copy, .project-summary, .project-card ul { font-size: 16px; }
.nav-links { gap: clamp(12px, 1.4vw, 22px); }
.brand { flex-shrink: 0; }
.about-grid > *, .skills-grid > *, .cert-grid > *, .project-top > * { min-width: 0; }
img, video, svg { max-width: 100%; height: auto; }
@media (max-width: 1100px) {
  :root { --gutter: 32px; }
  .menu-toggle { display: inline-flex; align-items: center; min-height: 44px; }
  .nav-links { display: none; position: absolute; top: 70px; left: 0; right: 0; background: #fff; padding: 16px var(--gutter); flex-direction: column; align-items: stretch; gap: 4px; max-height: calc(100dvh - 70px); overflow-y: auto; border-bottom: 1px solid var(--line); }
  .nav-links.open { display: flex; }
  .nav-links a { display: flex; align-items: center; min-height: 44px; padding: 10px 12px; font-size: 16px; }
  .section { padding: 64px 0; }
  .project-card { padding: 24px; }
  .project-card h3 { font-size: 22px; }
}
@media (max-width: 767px) {
  :root { --gutter: 20px; }
  .hero { padding: 60px 0 48px; }
  .hero h1 { font-size: clamp(36px, 7vw, 48px); }
  .hero h1 br { display: none; }
  .section { padding: 48px 0; }
  .about-grid, .skills-grid, .cert-grid { grid-template-columns: minmax(0, 1fr); }
  .section-heading { flex-direction: column; align-items: flex-start; gap: 12px; }
  .project-card { padding: 20px; }
  .project-card h3 { font-size: 20px; }
  .project-top { flex-wrap: wrap; }
  .hero-meta { flex-direction: column; gap: 10px; }
  .info-row { flex-wrap: wrap; }
  .btn { min-height: 44px; }
}
@media (max-width: 374px) {
  :root { --gutter: 16px; }
  .hero h1 { font-size: 32px; }
  .brand { gap: 7px; }
  .hero-actions, .contact-links { flex-direction: column; }
  .hero-actions .btn, .contact-links .btn { width: 100%; }
  .project-card { padding: 16px; }
}

.project-list .project-card { padding: 0; }
.project-card summary { display: flex; align-items: center; justify-content: space-between; gap: 20px; padding: clamp(16px, 3vw, 28px); cursor: pointer; list-style: none; border-radius: inherit; }
.project-card summary::-webkit-details-marker { display: none; }
.project-card summary::after { content: ""; flex: none; width: 9px; height: 9px; border: solid var(--accent); border-width: 0 2px 2px 0; transform: rotate(45deg); }
.project-card[open] summary::after { transform: rotate(225deg); }
.project-card summary:focus-visible { outline: 2px solid var(--accent); outline-offset: -3px; }
.project-card summary h3 { margin: 0; }
.project-preview { display: block; margin-top: 6px; color: var(--muted); font-size: 16px; line-height: 1.5; font-weight: 400; letter-spacing: normal; }
.project-body { margin: 0 clamp(16px, 3vw, 28px); padding-bottom: 24px; border-top: 1px solid var(--line); }
.project-body p { margin: 0; color: var(--muted); }
"""


def safe_url(url):
    """Allow only local paths, mailto links, and HTTP(S) URLs."""
    url = str(url or "").strip()
    if url.startswith(("https://", "http://", "mailto:")):
        return url
    if url and not url.startswith(("//", "javascript:", "data:")):
        return url
    return ""


def link_html(label, url, css_class=""):
    url = safe_url(url)
    if not url:
        return ""
    target = ' target="_blank" rel="noopener noreferrer"' if url.startswith(("https://", "http://")) else ""
    class_attr = f' class="{escape(css_class, quote=True)}"' if css_class else ""
    return (
        f'<a{class_attr} href="{escape(url, quote=True)}"{target}>'
        f'{escape(label)}</a>'
    )


def links_html(links, css_class=""):
    return "".join(
        link_html(label, url, css_class)
        for label, url in links.items()
        if safe_url(url)
    )


def chips_html(items):
    return "".join(f'<span class="chip">{escape(item)}</span>' for item in items)


def project_html(project):
    points = "".join(f"<li>{escape(point)}</li>" for point in project["contribution"])
    project_links = links_html(project["links"], "project-link")
    return f"""
    <details class="project-card reveal" name="featured-project">
      <summary>
        <h3>{escape(project["name"])}<span class="project-preview">{escape(project["preview"])}</span></h3>
      </summary>
      <div class="project-body">
        <h4>About the project</h4>
        <p>{escape(project["summary"])}</p>
        <h4>My role</h4>
        <p>{escape(project["role"])}</p>
        <h4>What I did</h4>
        <ul>{points}</ul>
        <h4>Skills I developed</h4>
        <p>{escape(project["skills"])}</p>
        <h4>Tools and techniques I used</h4>
        <div class="chips">{chips_html(project["stack"])}</div>
        {f'<div class="project-links">{project_links}</div>' if project_links else ''}
      </div>
    </details>
    """


def skill_html(group):
    return f"""
    <article class="skill-card reveal">
      <h3>{escape(group["name"])}</h3>
      <p>{escape(group["description"])}</p>
      <div class="chips">{chips_html(group["items"])}</div>
    </article>
    """


def education_html(item):
    result = f'<span class="result">{escape(item["result"])}</span>' if item["result"] else ""
    return f"""
    <article class="timeline-card reveal">
      <div class="timeline-period">{escape(item["period"])}</div>
      <h3>{escape(item["qualification"])}</h3>
      <div class="timeline-institution">{escape(item["institution"])}</div>
      <p>{escape(item["detail"])}</p>
      {result}
    </article>
    """


def certification_html(item):
    note = f'<span class="cert-note">{escape(item["note"])}</span>' if item.get("note") else ""
    return f"""
    <article class="cert-card reveal">
      <h3>{escape(item["name"])}</h3>
      <p>{escape(item["detail"])}</p>
      {note}
    </article>
    """


def build_page():
    p = PROFILE
    about = "".join(f"<p>{escape(paragraph)}</p>" for paragraph in p["about_paragraphs"])
    projects = "".join(project_html(item) for item in PROJECTS)
    skills = "".join(skill_html(item) for item in SKILL_GROUPS)
    education = "".join(education_html(item) for item in EDUCATION)
    certifications = "".join(certification_html(item) for item in CERTIFICATIONS)
    awards = "".join(f'<span class="chip">{escape(award)}</span>' for award in AWARDS)

    hero_links = {
        "Get in touch": p["links"]["Email"],
        "View GitHub": p["links"]["GitHub"],
        "Download CV": p["links"]["CV"],
    }
    contact_links = {
        "Email": p["links"]["Email"],
        "LinkedIn": p["links"]["LinkedIn"],
        "GitHub": p["links"]["GitHub"],
    }

    nav = "".join(
        f'<a href="#{section_id}">{escape(label)}</a>'
        for section_id, label in NAV_ITEMS
    )

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#FAFAFA">
  <meta name="description" content="{escape(p["title"])}. Portfolio of {escape(p["name"])}, showcasing networking, cybersecurity, software development, AI and IoT projects.">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(p["name"])} | Portfolio">
  <meta property="og:description" content="{escape(p["title"])}">
  <title>{escape(p["name"])} | Portfolio</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <style>{CSS}</style>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>

  <header class="site-header">
    <div class="wrap nav">
      <a class="brand" href="#top" aria-label="{escape(p["name"])} home">
        <span class="brand-mark">AC</span>
        <span>Andrew Cheah</span>
      </a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav-links">
        Menu
      </button>
      <nav class="nav-links" id="nav-links" aria-label="Main navigation">
        {nav}
      </nav>
    </div>
  </header>

  <main id="main">
    <div class="wrap">
      <section class="hero" id="top">
        <div class="eyebrow">Portfolio · 2026</div>
        <h1>Hi, I'm Andrew Cheah.<br><span>Connecting technology with practical solutions.</span></h1>
        <div class="hero-role">{escape(p["title"])}</div>
        <p class="hero-copy">{escape(p["intro"])}</p>
        <div class="hero-actions">
          {link_html("Get in touch ↗", p["links"]["Email"], "btn btn-primary")}
          {link_html("View GitHub ↗", p["links"]["GitHub"], "btn btn-secondary")}
          {link_html("Download CV ↓", p["links"]["CV"], "btn btn-secondary")}
        </div>
        <div class="hero-meta">
          <span><i class="status-dot"></i>{escape(p["availability"])}</span>
          <span>⌖ {escape(p["location"])}</span>
          <span>{escape(p["school"])}</span>
        </div>
      </section>

      <section class="section" id="about">
        <div class="section-heading">
          <div>
            <div class="section-kicker">01 / Introduction</div>
            <h2>About me</h2>
          </div>
          <p class="section-intro">A little about my background, interests and the way I approach building technology.</p>
        </div>
        <div class="about-grid">
          <div class="about-copy reveal">
            {about}
          </div>
          <aside class="info-panel reveal">
            <h3>Quick profile</h3>
            <div class="info-row"><span>Study</span><span>Computer Science</span></div>
            <div class="info-row"><span>Major</span><span>Cyber Security</span></div>
            <div class="info-row"><span>Focus</span><span>Networking, Infrastructure & Cyber Security</span></div>
            <div class="info-row"><span>Team role</span><span>Project leadership</span></div>
            <div class="info-row"><span>Based in</span><span>Selangor, Malaysia</span></div>
          </aside>
        </div>
      </section>

      <section class="section" id="projects">
        <div class="section-heading">
          <div>
            <div class="section-kicker">02 / Selected work</div>
            <h2>Featured projects</h2>
          </div>
          <p class="section-intro">Selected academic and industry-collaboration projects, with an emphasis on my role and technical contributions.</p>
        </div>
        <div class="project-list">{projects}</div>
      </section>

      <section class="section" id="skills">
        <div class="section-heading">
          <div>
            <div class="section-kicker">03 / Technical toolkit</div>
            <h2>Skills & technologies</h2>
          </div>
          <p class="section-intro">A working overview of the technologies and tools I have used in coursework, projects and practical labs.</p>
        </div>
        <div class="skills-grid">{skills}</div>
      </section>

      <section class="section" id="education">
        <div class="section-heading">
          <div>
            <div class="section-kicker">04 / Academic background</div>
            <h2>Education & awards</h2>
          </div>
        </div>
        <div class="timeline">{education}</div>
        <h3 style="font-size:13px;margin:27px 0 10px;">Academic recognition</h3>
        <div class="chips">{awards}</div>
      </section>

      <section class="section" id="certifications">
        <div class="section-heading">
          <div>
            <div class="section-kicker">05 / Professional learning</div>
            <h2>Certifications & training</h2>
          </div>
          <p class="section-intro">Relevant technical learning and training.</p>
        </div>
        <div class="cert-grid">{certifications}</div>
      </section>

      <section class="section" id="contact">
        <div class="contact-panel reveal">
          <div class="section-kicker">06 / Contact</div>
          <h2>Let's connect.</h2>
          <p>
            I'm open to internship opportunities in networking, IT infrastructure,
            cybersecurity and related technology fields. Feel free to reach out.
          </p>
          <div class="contact-links">
            {links_html(contact_links, "btn btn-secondary")}
            {link_html("Email me ↗", p["links"]["Email"], "btn btn-primary")}
          </div>
        </div>
      </section>
    </div>
  </main>

  <footer class="site-footer">
    <div class="wrap footer-inner">
      <span>© <span id="year"></span> {escape(p["name"])}</span>
      <span>Designed & built with Python, HTML, CSS and JavaScript.</span>
    </div>
  </footer>

  <script>
    const menuButton = document.querySelector(".menu-toggle");
    const navLinks = document.querySelector(".nav-links");

    menuButton.addEventListener("click", () => {{
      const isOpen = navLinks.classList.toggle("open");
      menuButton.setAttribute("aria-expanded", String(isOpen));
    }});

    navLinks.querySelectorAll("a").forEach((link) => {{
      link.addEventListener("click", () => {{
        navLinks.classList.remove("open");
        menuButton.setAttribute("aria-expanded", "false");
      }});
    }});

    document.getElementById("year").textContent = new Date().getFullYear();

    const revealItems = document.querySelectorAll(".reveal");
    if ("IntersectionObserver" in window) {{
      const observer = new IntersectionObserver((entries, currentObserver) => {{
        entries.forEach((entry) => {{
          if (entry.isIntersecting) {{
            entry.target.classList.add("visible");
            currentObserver.unobserve(entry.target);
          }}
        }});
      }}, {{ threshold: 0.08 }});
      revealItems.forEach((item) => observer.observe(item));
    }} else {{
      revealItems.forEach((item) => item.classList.add("visible"));
    }}
  </script>
</body>
</html>
"""


def build():
    page = build_page()
    OUTPUT_FILE.write_text(page, encoding="utf-8")
    print(f"Portfolio generated: {OUTPUT_FILE.resolve()}")
    print("Next: open index.html in your browser to preview the portfolio.")


if __name__ == "__main__":
    build()
