from models import EngineeringBranch, Skill, JobRole, JobSkill
from app import db

ROLE_CONTENT = {
    "Software Developer": {
        "description": "Builds, tests, and maintains software applications.",
        "responsibilities": "Designing and implementing features, testing and debugging code, reviewing changes, and collaborating with a team.",
        "career_path": "Junior Developer → Software Developer → Senior Developer → Staff Engineer or Engineering Manager",
    },
    "Data Scientist": {
        "description": "Uses statistical and computational methods to analyze data and answer questions.",
        "responsibilities": "Preparing data, selecting appropriate analytical methods, evaluating results, and communicating findings.",
        "career_path": "Data Analyst or Associate Data Scientist → Data Scientist → Senior Data Scientist → Staff Data Scientist or Data Science Manager",
    },
    "Electronics Engineer": {
        "description": "Designs, tests, or improves electronic circuits, components, and systems.",
        "responsibilities": "Circuit design, prototyping, measurement, troubleshooting, and technical documentation.",
        "career_path": "Graduate Engineer → Electronics Engineer → Senior Electronics Engineer → Technical Lead or Engineering Manager",
    },
    "Electrical Engineer": {
        "description": "Designs, tests, or maintains electrical equipment and systems.",
        "responsibilities": "Power system or circuit analysis, equipment testing, troubleshooting, safety checks, and documentation.",
        "career_path": "Graduate Engineer → Electrical Engineer → Senior Electrical Engineer → Technical Lead or Engineering Manager",
    },
    "Mechanical Engineer": {
        "description": "Designs and evaluates mechanical components, products, and systems.",
        "responsibilities": "CAD modeling, calculations, material selection, prototyping, testing, and manufacturing collaboration.",
        "career_path": "Graduate Engineer → Mechanical Engineer → Senior Mechanical Engineer → Technical Lead or Engineering Manager",
    },
    "Civil Engineer": {
        "description": "Plans, designs, or oversees construction and infrastructure projects.",
        "responsibilities": "Design calculations, site review, coordination, safety and code checks, and project documentation.",
        "career_path": "Graduate Civil Engineer → Civil Engineer → Senior Civil Engineer → Technical Lead or Project Manager",
    },
    "DevOps Engineer": {
        "description": "Supports software delivery by automating builds, releases, infrastructure, and monitoring.",
        "responsibilities": "Maintaining delivery pipelines, automating infrastructure, monitoring reliability, and coordinating with software teams.",
        "career_path": "DevOps Engineer → Senior DevOps Engineer → Staff Platform Engineer or Site Reliability Engineer → Engineering Manager",
    },
    "Network Engineer": {
        "description": "Designs, configures, and maintains data communication networks.",
        "responsibilities": "Configuring network equipment, monitoring performance and security, troubleshooting, and planning capacity.",
        "career_path": "Network Engineer → Senior Network Engineer → Network Architect or Network Engineering Manager",
    },
}

ADDITIONAL_CSE_SKILLS = [
    {
        "name": "Statistics and Data Analysis",
        "description": "Uses statistical reasoning and exploratory analysis to identify patterns and assess evidence in data.",
        "importance": 8,
        "learning_resources": "OpenIntro Statistics, Khan Academy, pandas documentation",
    },
    {
        "name": "Linux and Operating Systems",
        "description": "Uses command-line tools and understands processes, permissions, filesystems, and system services.",
        "importance": 8,
        "learning_resources": "Linux Journey, Ubuntu documentation, operating systems textbooks",
    },
    {
        "name": "Version Control and CI/CD",
        "description": "Tracks code changes and automates build, test, and delivery workflows.",
        "importance": 8,
        "learning_resources": "Git documentation, GitHub Actions documentation, GitLab CI/CD documentation",
    },
    {
        "name": "Cloud Infrastructure",
        "description": "Deploys and operates applications using cloud computing, storage, and networking services.",
        "importance": 7,
        "learning_resources": "AWS Skill Builder, Microsoft Learn, Google Cloud Skills Boost",
    },
    {
        "name": "Computer Networking",
        "description": "Understands IP addressing, routing, DNS, transport protocols, and network troubleshooting.",
        "importance": 8,
        "learning_resources": "Cisco Networking Academy, Cloudflare Learning Center, networking textbooks",
    },
    {
        "name": "Network Security Fundamentals",
        "description": "Applies secure configuration, access controls, monitoring, and basic network defense practices.",
        "importance": 7,
        "learning_resources": "Cisco Networking Academy, NIST Cybersecurity Framework, security textbooks",
    },
]

ROLE_SKILL_MAPPINGS = {
    "Software Developer": [
        ("Programming Languages", 9),
        ("Data Structures & Algorithms", 8),
        ("Web Development", 7),
        ("Database Management", 6),
        ("Version Control and CI/CD", 7),
    ],
    "Data Scientist": [
        ("Programming Languages", 8),
        ("Machine Learning", 9),
        ("Database Management", 7),
        ("Statistics and Data Analysis", 9),
    ],
    "Electronics Engineer": [
        ("Circuit Design", 9),
        ("Signal Processing", 8),
        ("Embedded Systems", 7),
        ("PCB Design", 8),
    ],
    "Electrical Engineer": [
        ("Power Systems", 9),
        ("Control Systems", 8),
        ("Electrical Machines", 8),
        ("Power Electronics", 7),
    ],
    "Mechanical Engineer": [
        ("CAD/CAM", 9),
        ("Mechanical Design", 9),
        ("Thermodynamics", 7),
        ("Manufacturing Processes", 7),
        ("Fluid Mechanics", 6),
    ],
    "Civil Engineer": [
        ("Structural Analysis", 9),
        ("Construction Management", 8),
        ("Geotechnical Engineering", 7),
        ("Surveying", 7),
    ],
    "DevOps Engineer": [
        ("Programming Languages", 7),
        ("Linux and Operating Systems", 9),
        ("Version Control and CI/CD", 9),
        ("Cloud Infrastructure", 8),
        ("Computer Networking", 6),
    ],
    "Network Engineer": [
        ("Computer Networking", 9),
        ("Network Security Fundamentals", 8),
        ("Linux and Operating Systems", 6),
    ],
}

def seed_database():
    """Seed the database with initial data if empty"""
    if EngineeringBranch.query.count() == 0:
        # Engineering Branches
        branches = [
            {
                "name": "Computer Science Engineering (CSE)",
                "description": "Focuses on computer programming, software development, and computing systems."
            },
            {
                "name": "Electronics and Communication Engineering (ECE)",
                "description": "Focuses on electronic devices, circuits, communication equipment, and systems."
            },
            {
                "name": "Electrical Engineering (EE)",
                "description": "Focuses on electrical systems, power generation, transmission, and electrical machines."
            },
            {
                "name": "Mechanical Engineering (ME)",
                "description": "Focuses on design, manufacturing, and maintenance of mechanical systems."
            },
            {
                "name": "Civil Engineering (CE)",
                "description": "Focuses on design, construction, and maintenance of infrastructure."
            }
        ]
        
        branch_objects = {}
        for branch_data in branches:
            branch = EngineeringBranch()
            branch.name = branch_data["name"]
            branch.description = branch_data["description"]
            db.session.add(branch)
            db.session.flush()
            branch_objects[branch.name] = branch
        
        # Skills by branch
        skills = {
            "Computer Science Engineering (CSE)": [
                {
                    "name": "Programming Languages",
                    "description": "Knowledge of languages like Python, Java, JavaScript, C++",
                    "importance": 9,
                    "learning_resources": "Coursera, Udemy, freeCodeCamp, LeetCode"
                },
                {
                    "name": "Data Structures & Algorithms",
                    "description": "Understanding of basic data structures and algorithm design",
                    "importance": 9,
                    "learning_resources": "GeeksforGeeks, Coursera, LeetCode, HackerRank"
                },
                {
                    "name": "Web Development",
                    "description": "Skills in HTML, CSS, JavaScript, and web frameworks",
                    "importance": 8,
                    "learning_resources": "MDN Web Docs, freeCodeCamp, Udemy, Frontend Masters"
                },
                {
                    "name": "Database Management",
                    "description": "Understanding of SQL, NoSQL databases, and data modeling",
                    "importance": 7,
                    "learning_resources": "W3Schools, MongoDB University, SQLZoo"
                },
                {
                    "name": "Machine Learning",
                    "description": "Knowledge of ML algorithms, frameworks like TensorFlow, PyTorch",
                    "importance": 7,
                    "learning_resources": "Coursera, Kaggle, fast.ai, TensorFlow tutorials"
                }
            ],
            "Electronics and Communication Engineering (ECE)": [
                {
                    "name": "Circuit Design",
                    "description": "Ability to design and analyze electronic circuits",
                    "importance": 8,
                    "learning_resources": "AllAboutCircuits, Coursera, MIT OpenCourseWare"
                },
                {
                    "name": "Signal Processing",
                    "description": "Understanding of signal theory and digital signal processing",
                    "importance": 8,
                    "learning_resources": "DSP First, Coursera, edX courses"
                },
                {
                    "name": "Embedded Systems",
                    "description": "Programming microcontrollers and embedded hardware",
                    "importance": 7,
                    "learning_resources": "Arduino tutorials, Udemy, Sparkfun tutorials"
                },
                {
                    "name": "Communication Systems",
                    "description": "Knowledge of wireless, optical, and network communications",
                    "importance": 7,
                    "learning_resources": "Coursera, edX, IEEE resources"
                },
                {
                    "name": "PCB Design",
                    "description": "Creating and testing printed circuit board layouts",
                    "importance": 6,
                    "learning_resources": "KiCad tutorials, PCB Design Lab, Autodesk tutorials"
                }
            ],
            "Electrical Engineering (EE)": [
                {
                    "name": "Power Systems",
                    "description": "Understanding of electrical power generation and distribution",
                    "importance": 8,
                    "learning_resources": "Coursera, edX, Engineering books"
                },
                {
                    "name": "Control Systems",
                    "description": "Knowledge of feedback controls and system stability",
                    "importance": 7,
                    "learning_resources": "Control Tutorials, Coursera, MATLAB tutorials"
                },
                {
                    "name": "Electrical Machines",
                    "description": "Understanding of motors, generators, and transformers",
                    "importance": 7,
                    "learning_resources": "Engineering books, YouTube channels, university notes"
                },
                {
                    "name": "Power Electronics",
                    "description": "Knowledge of converters, inverters, and solid-state circuits",
                    "importance": 7,
                    "learning_resources": "Power Electronics tutorials, Coursera, edX"
                },
                {
                    "name": "High Voltage Engineering",
                    "description": "Design and testing of high voltage equipment",
                    "importance": 6,
                    "learning_resources": "IEEE resources, university courses, specialized books"
                }
            ],
            "Mechanical Engineering (ME)": [
                {
                    "name": "CAD/CAM",
                    "description": "Proficiency in Computer-Aided Design and Manufacturing",
                    "importance": 8,
                    "learning_resources": "Autodesk tutorials, Udemy, LinkedIn Learning"
                },
                {
                    "name": "Thermodynamics",
                    "description": "Understanding of energy, heat transfer, and thermal systems",
                    "importance": 7,
                    "learning_resources": "Engineering textbooks, MIT OpenCourseWare, Khan Academy"
                },
                {
                    "name": "Mechanical Design",
                    "description": "Ability to design mechanical components and systems",
                    "importance": 8,
                    "learning_resources": "Autodesk tutorials, engineering handbooks, Coursera"
                },
                {
                    "name": "Manufacturing Processes",
                    "description": "Knowledge of machining, forming, and advanced manufacturing",
                    "importance": 7,
                    "learning_resources": "SME resources, manufacturing textbooks, YouTube channels"
                },
                {
                    "name": "Fluid Mechanics",
                    "description": "Understanding of fluid behavior and hydraulic systems",
                    "importance": 6,
                    "learning_resources": "Engineering textbooks, CFD tutorials, Khan Academy"
                }
            ],
            "Civil Engineering (CE)": [
                {
                    "name": "Structural Analysis",
                    "description": "Ability to analyze forces and stresses in structures",
                    "importance": 9,
                    "learning_resources": "Civil engineering textbooks, Coursera, YouTube channels"
                },
                {
                    "name": "Construction Management",
                    "description": "Skills in project planning, scheduling, and supervision",
                    "importance": 8,
                    "learning_resources": "Coursera, PMI resources, construction management books"
                },
                {
                    "name": "Geotechnical Engineering",
                    "description": "Understanding of soil mechanics and foundation design",
                    "importance": 7,
                    "learning_resources": "Geotechnical textbooks, university courses, journals"
                },
                {
                    "name": "Surveying",
                    "description": "Ability to measure and map land surfaces",
                    "importance": 7,
                    "learning_resources": "Surveying textbooks, equipment manuals, YouTube tutorials"
                },
                {
                    "name": "Transportation Engineering",
                    "description": "Design of transportation systems and infrastructure",
                    "importance": 6,
                    "learning_resources": "Transportation engineering textbooks, ITE resources"
                }
            ]
        }
        
        for branch_name, skill_list in skills.items():
            branch = branch_objects[branch_name]
            for skill_data in skill_list:
                skill = Skill()
                skill.name = skill_data["name"]
                skill.description = skill_data["description"]
                skill.importance = skill_data["importance"]
                skill.learning_resources = skill_data["learning_resources"]
                skill.branch_id = branch.id
                db.session.add(skill)
        
        # Job Roles
        job_roles = [{"title": title, **content} for title, content in ROLE_CONTENT.items()]
        
        job_objects = {}
        for job_data in job_roles:
            job = JobRole()
            job.title = job_data["title"]
            job.description = job_data["description"]
            job.responsibilities = job_data["responsibilities"]
            job.career_path = job_data["career_path"]
            db.session.add(job)
            db.session.flush()
            job_objects[job.title] = job
        
        # Link roles to their related skills.
        for job_title, skills in ROLE_SKILL_MAPPINGS.items():
            job = job_objects[job_title]
            for skill_name, importance in skills:
                skill = Skill.query.filter_by(name=skill_name).first()
                if skill:
                    job_skill = JobSkill()
                    job_skill.job_id = job.id
                    job_skill.skill_id = skill.id
                    job_skill.importance = importance
                    db.session.add(job_skill)
        
        db.session.commit()
        print("Database seeded successfully!")


def ensure_career_content():
    """Apply the curated role and skill guidance to both new and existing databases."""
    cse = EngineeringBranch.query.filter_by(name="Computer Science Engineering (CSE)").first()
    if cse is None:
        return

    skills_by_name = {}
    for skill_data in ADDITIONAL_CSE_SKILLS:
        skill = Skill.query.filter_by(branch_id=cse.id, name=skill_data["name"]).first()
        if skill is None:
            skill = Skill(branch_id=cse.id, **skill_data)
            db.session.add(skill)
        else:
            skill.description = skill_data["description"]
            skill.importance = skill_data["importance"]
            skill.learning_resources = skill_data["learning_resources"]
        skills_by_name[skill.name] = skill

    db.session.flush()

    for role_title, content in ROLE_CONTENT.items():
        role = JobRole.query.filter_by(title=role_title).first()
        if role is None:
            role = JobRole(title=role_title, **content)
            db.session.add(role)
            db.session.flush()
        role.description = content["description"]
        role.responsibilities = content["responsibilities"]
        role.career_path = content["career_path"]

        for skill_name, importance in ROLE_SKILL_MAPPINGS[role_title]:
            skill = skills_by_name.get(skill_name) or Skill.query.filter_by(name=skill_name).first()
            if skill is None:
                continue
            relation = JobSkill.query.filter_by(job_id=role.id, skill_id=skill.id).first()
            if relation is None:
                relation = JobSkill(job_id=role.id, skill_id=skill.id)
                db.session.add(relation)
            relation.importance = importance

    # These were incorrectly shown as core skills for a general network-engineering role.
    network_role = JobRole.query.filter_by(title="Network Engineer").first()
    if network_role:
        obsolete_links = (
            JobSkill.query.join(Skill)
            .filter(
                JobSkill.job_id == network_role.id,
                Skill.name.in_(["Communication Systems", "Signal Processing"]),
            )
            .all()
        )
        for relation in obsolete_links:
            db.session.delete(relation)

    data_role = JobRole.query.filter_by(title="Data Scientist").first()
    if data_role:
        algorithms = Skill.query.filter_by(name="Data Structures & Algorithms").first()
        if algorithms:
            relation = JobSkill.query.filter_by(job_id=data_role.id, skill_id=algorithms.id).first()
            if relation:
                db.session.delete(relation)

    db.session.commit()
