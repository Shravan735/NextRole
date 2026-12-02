from app import db

# Define Engineering Branch model
class EngineeringBranch(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    skills = db.relationship('Skill', backref='branch', lazy=True)

# Define Technical Skill model
class Skill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    importance = db.Column(db.Integer, default=5)  # Scale of 1-10
    learning_resources = db.Column(db.Text, nullable=True)
    branch_id = db.Column(db.Integer, db.ForeignKey('engineering_branch.id'), nullable=False)
    job_roles = db.relationship('JobSkill', backref='skill', lazy=True)

# Define Job Role model
class JobRole(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    responsibilities = db.Column(db.Text, nullable=True)
    career_path = db.Column(db.Text, nullable=True)
    skills = db.relationship('JobSkill', backref='job', lazy=True)

# Many-to-Many relationship between JobRole and Skill
class JobSkill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    job_id = db.Column(db.Integer, db.ForeignKey('job_role.id'), nullable=False)
    skill_id = db.Column(db.Integer, db.ForeignKey('skill.id'), nullable=False)
    importance = db.Column(db.Integer, default=5)  # Scale of 1-10
