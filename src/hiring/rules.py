"""Deterministic text measurements. Never infer requirements from a missing match."""

import re
from html import unescape

from bs4 import BeautifulSoup

TAXONOMY = {
    "Programming": "Python|R|SQL|C|C++|Java|JavaScript|TypeScript|Rust|MATLAB|Julia|Scala|Go",
    "Mathematics": "Calculus|Linear algebra|Probability|Mathematical statistics|Optimisation|Numerical analysis|Stochastic processes|Time series|Bayesian inference|Experimental design|Causal inference|Econometrics|Simulation|Monte Carlo",
    "Data and infrastructure": "Excel|Power BI|Tableau|PostgreSQL|MySQL|Snowflake|Databricks|Apache Spark|Airflow|Kafka|Docker|Kubernetes|AWS|Azure|Google Cloud|Git",
    "Machine learning": "NumPy|pandas|SciPy|scikit-learn|PyTorch|TensorFlow|XGBoost|LightGBM|Deep learning|Natural language processing|Computer vision|Reinforcement learning|Large language models|Retrieval-augmented generation|Model evaluation|Model monitoring|AI|ML",
    "Engineering": "Embedded programming|PLC|SCADA|CAD|Signal processing|Sensor integration|Industrial communication|Robotics|Reliability analysis|Statistical process control",
    "Professional": "Technical writing|Business communication|Stakeholder management|Presentation|Problem formulation|Commercial awareness|Project management|Critical thinking|Research design|Domain expertise",
}
ALIASES = {
    "C": r"(?<!Objective-)(?-i:C)(?![+#])",
    "C++": r"(?-i:C\+\+)\d*",
    "R": r"(?-i:R)",
    "Go": r"(?-i:Go|GO)|golang",
    "AI": r"(?-i:AI)|artificial intelligence|GenAI",
    "ML": r"(?-i:ML)(?!\s*/\s*(?:TF|FT)\b)|machine learning",
    "Excel": r"(?-i:Excel|EXCEL)(?! (?:in|at|as)\b)",
    "Optimisation": r"optimi[sz]ation",
    "Time series": r"time[- ]series",
    "Simulation": r"simulations?",
    "Large language models": r"large language models?|LLMs?",
    "Natural language processing": r"natural language processing|NLP",
    "Retrieval-augmented generation": r"retrieval[- ]augmented generation|(?-i:RAG)",
    "Google Cloud": r"google cloud|GCP",
    "AWS": r"AWS|Amazon Web Services",
    "scikit-learn": r"scikit[- ]learn|sklearn",
    "Apache Spark": r"Apache Spark|PySpark|(?-i:Spark)",
    "PostgreSQL": r"postgres(?:ql)?",
    "Kubernetes": r"Kubernetes|K8s",
    "Presentation": r"presentations?",
}
SKILLS = {s: group for group, names in TAXONOMY.items() for s in names.split("|")}
PATTERNS = {
    s: re.compile(r"(?<!\w)(?:" + ALIASES.get(s, re.escape(s)) + r")(?!\w)", re.I) for s in SKILLS
}
CONTEXT = re.compile(
    r"\b(?:python|java|golang|rust|programming|languages?|SQL|C\+\+|coding|Scala|MATLAB|Julia|statistical software|statistics|SAS|TypeScript)\b",
    re.I,
)


def valid_short(name, m, line):
    if name not in {"R", "C", "Go"} or m.group().lower() == "golang":
        return True
    after = line[m.end() :]
    if name == "C" and after.startswith("/C++"):
        return True
    if re.match(
        r"\s*(?:&\s*D\b|and D\b|-?(?:suite|level|to|live|getter|market)\b|to\b)", after, re.I
    ):
        return False
    return bool(CONTEXT.search(line[max(0, m.start() - 60) : m.end() + 60]))


def skills(line):
    return {
        s for s, rx in PATTERNS.items() if any(valid_short(s, m, line) for m in rx.finditer(line))
    }


HEADINGS = {
    "preferred": r"nice[ -]to[ -]haves?|preferred (?:qualifications|requirements|skills)|good to have|bonus points(?: if)?|desirable",
    "minimum": r"minimum (?:requirements|qualifications)|required (?:skills(?: and experience)?|qualifications)|must[ -]haves?",
    "candidate": r"(?:job )?requirements|qualifications|who you are|what we look for in you|what you(?:'ll)? (?:bring|need)|what we(?:'re| are) looking for|your (?:skills|experience|profile|qualifications)|skills and experience|about you|what you need to succeed",
    "other": r"perks.*|.*benefits|responsibilities|what you.*do(?:ing)?|who we are|about (?:us|the team|the role)|our (?:mission|team|offer)|why .*|compensation.*|#LI.*|what we offer|what.*next\??|diversity.*|pay transparency.*|we offer.*|equal opportunity.*",
}


def sections(content):
    html = BeautifulSoup(unescape(content), "html.parser")
    for tag in html.find_all(["br", "p", "li", "div", "h1", "h2", "h3", "h4", "h5"]):
        tag.insert_before("\n")
        tag.insert_after("\n")
    section = "other"
    for raw in html.get_text(" ").splitlines():
        line = " ".join(raw.split())
        if not line:
            continue
        key = line.lower().replace("’", "'").strip(": *-")
        if len(key) < 70:
            for name, rx in HEADINGS.items():
                if re.fullmatch(rx, key):
                    section = name
                    break
        yield section, line


YEARS = re.compile(
    r"(?<![\d.])(\d{1,2})\s*(?:\+|(?:to|[-–—])\s*(\d{1,2}))?\s*(?:years?|yrs?)\b['’]?(?:\s+(?:of|[a-z/-]+)){0,6}\s+experience\b",
    re.I,
)
DEGREES = {
    "bachelor": r"\b(?:bachelor(?:['’]?s)?|BSc|B\.Sc\.|BS degree)\b",
    "master": r"\b(?:master(?:['’]?s)(?: degree)?|MSc|MBA|MS degree)\b",
    "doctoral": r"\b(?:ph\.?d|doctorate|doctoral)\b",
}
PAY = re.compile(
    r"annual base salary range[^:]{0,65}:\s*\$([\d,]+)\s*[-—–]\s*\$([\d,]+)\s+SGD\b", re.I
)


def joined(names):
    return "|".join(sorted(names))


def features(lines):
    all_skills, minimum, preferred, degree, pref_degree, certs = (
        set(),
        set(),
        set(),
        set(),
        set(),
        set(),
    )
    years = []
    flags = set()
    for sec, line in lines:
        tokens = skills(line)
        all_skills.update(tokens)
        if sec == "other":
            continue
        flags.add(sec)
        if sec == "preferred" or re.search(
            r"\b(preferred|bonus|plus|nice to have|desirable|advantage)\b", line, re.I
        ):
            preferred.update(tokens)
            target = pref_degree
        else:
            if sec == "minimum":
                minimum.update(tokens)
            target = degree
            years.extend(
                (int(a), int(b) if b else None)
                for a, b in YEARS.findall(line)
                if int(a) <= 40 and (not b or int(a) <= int(b) <= 40)
            )
        target.update(name for name, rx in DEGREES.items() if re.search(rx, line, re.I))
        certs.update(re.findall(r"\b(?:CFA|FRM|CISSP|CISA|CPA|PMP|CCNA|CCNP|CAMS)\b", line))
    text = " ".join(line for _, line in lines)
    # A narrow, post hoc test for repeated hiring-process disclaimers.
    filtered_ai = any(
        PATTERNS["AI"].search(line)
        and not re.search(r"artificial intelligence \(AI\).{0,50}hiring process", line, re.I)
        for _, line in lines
    )
    pay = PAY.search(text)
    low, high = min(years, key=lambda pair: pair[0]) if years else (None, None)
    return dict(
        skills=joined(all_skills),
        ai_outside_notice=int(filtered_ai),
        minimum_section_skills=joined(minimum),
        preferred_hint_skills=joined(preferred),
        sections=joined(flags),
        degree_mentions=joined(degree),
        preferred_degree_mentions=joined(pref_degree),
        certification_mentions=joined(certs),
        experience_floor_mention=low,
        experience_upper_mention=high,
        salary_min=int(pay[1].replace(",", "")) if pay else None,
        salary_max=int(pay[2].replace(",", "")) if pay else None,
        currency="SGD" if pay else "",
        frequency="annual" if pay else "",
        pay_basis="base" if pay else "",
        work_eligibility_mention=int(
            bool(
                re.search(
                    r"\b(?:work (?:pass|permit|authori[sz]ation)|visa sponsorship|right to work|authori[sz]ed to work|employment pass)\b",
                    text,
                    re.I,
                )
            )
        ),
    )


TECH = {
    "Data science": r"data scien(?:tist|ce)",
    "Data engineering": r"data engineer|analytics engineer",
    "Data analysis": r"data analy|business intelligence",
    "Quantitative research": r"quant(?:itative)? (?:researche?r?|strategist|analyst)|trader / researcher",
    "Quantitative development": r"quant(?:itative)? developer",
    "AI and machine learning": r"(?:AI|ML|machine learning|deep learning|LLM|applied) (?:engineer|research|scientist)",
    "Security engineering": r"(?:cyber)?security (?:engineer|analyst)",
    "Hardware": r"(?:hardware|FPGA|electrical|embedded|foundation IP) engineer|engineer[ ,–-]+(?:FPGA|analog|design verification)|memory lead engineer",
    "Industrial engineering": r"(?:automation|controls?|BMS service|mechanical|thermal|process|manufacturing|industrial) (?:design )?engineer",
    "Algorithm engineering": r"algorithms? engineer",
    "Engineering research": r"research engineer",
    "Deployment engineering": r"forward deployed engineer",
    "Architecture": r"(?:AI|automations?|infrastructure|devops|security|application) architect",
    "Network and facilities": r"(?:data cent[er]{2}|network|facilities) (?:facilities )?engineer",
    "Cloud and systems": r"(?:linux|cloud|systems?|infrastructure|platform|DevOps|production) engineer",
    "Reliability": r"reliability engineer|\bSRE\b",
    "Solutions architecture": r"solutions? architect",
    "Client engineering": r"(?:solutions?|sales|support|customer|implementation|field|deployment) engineer",
    "Software development": r"software (?:developer|engineer|programmer)|(?:compiler|outsystems|newgen) (?:engineer|developer)|(?:back[ -]?end|front[ -]?end|full[ -]?stack|mobile|android|iOS|Java|C\+\+|python|Rust|web) (?:developer|engineer)",
}
OTHER = {
    "Teaching": r"instructor|lecturer",
    "Economics": r"economist",
    "Product analysis": r"product analyst",
    "Business analysis": r"business analyst",
    "Logistics analysis": r"logistics analyst",
    "Investment research": r"research analyst|fundamental (?:researcher|analyst)",
    "Biotechnology": r"biotechnologist|scientist.*(?:protein|molecular biology)",
    "Database administration": r"database administrator",
    "Quality engineering": r"quality engineer|quality assurance",
    "Technology consulting": r"technical consultant|consultant.*(?:cybersecurity|data governance|technical data)",
    "Consulting": r"consultant",
    "Programme management": r"program(?:me)? manager",
    "Project management": r"project manager",
    "Account management": r"account director|customer success manager|account management",
    "Business development": r"business development",
    "Design": r"designer",
    "Financial control": r"accountant|financial controller",
    "Audit": r"auditor|internal audit",
    "Procurement": r"procurement",
    "Human resources": r"human resources|HR|talent acquisition",
    "Communications": r"communications|public relations",
    "Operations analysis": r"operations analyst",
    "Customer support": r"customer support|support specialist",
    "Public policy": r"public policy",
    "Technical operations": r"techops|IT support|desktop support",
    "Strategy": r"strategist",
    "Risk management": r"risk manager|risk officer",
    "Content": r"copywriter|content writer|editor",
    "Administration": r"executive assistant|office manager|administrative",
    "Research": r"research associate|research intern",
    "Engineering management": r"engineering (?:manager|director)|head of engineering",
    "Product management": r"product (?:manager|director|lead|management)|head of product",
    "Trading": r"trader|portfolio manager",
    "Risk analysis": r"risk analyst",
    "Compliance": r"compliance",
    "Sales": r"sales|account (?:manager|executive)",
    "Marketing": r"marketing",
    "Legal": r"counsel|legal",
    "Recruitment": r"recruit",
}


def classify(title):
    family = next(
        (s for s, rx in (TECH | OTHER).items() if re.search(r"\b(?:" + rx + r")", title, re.I)),
        "Unclassified",
    )
    if re.search(r"\binstructor\b", title, re.I):
        family = "Teaching"
    if re.search(
        r"\b(?:interns?|internship|campus|new grad|graduate(?:s)?|early career|entry[ -]level|junior)\b",
        title,
        re.I,
    ):
        level = "early"
    elif re.search(
        r"\b(?:senior|sr|staff|principal|lead|head|director|vp|vice president)\b", title, re.I
    ):
        level = "senior"
    else:
        level = "unclear"
    return dict(family=family, technical=int(family in TECH), level=level)
