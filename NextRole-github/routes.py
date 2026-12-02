from flask import render_template, jsonify
from app import app
from models import EngineeringBranch, Skill, JobRole, JobSkill
from sqlalchemy import desc

# Ensure the database is populated with initial data
# Note: before_first_request is deprecated in newer Flask versions
# We'll initialize the database in app.py instead

# Home page
@app.route('/')
def index():
    return render_template('index.html')

# Freshers route - shows branches
@app.route('/freshers')
def freshers():
    branches = EngineeringBranch.query.all()
    return render_template('freshers.html', branches=branches)

# Branch skills route - shows skills for a specific branch
@app.route('/freshers/branch/<int:branch_id>')
def branch_skills(branch_id):
    branch = EngineeringBranch.query.get_or_404(branch_id)
    skills = Skill.query.filter_by(branch_id=branch_id).order_by(desc(Skill.importance)).all()
    return render_template('freshers.html', branch=branch, skills=skills, branches=EngineeringBranch.query.all())

# Skill details route
@app.route('/skill/<int:skill_id>')
def skill_details(skill_id):
    skill = Skill.query.get_or_404(skill_id)
    # Find job roles that require this skill
    job_skills = JobSkill.query.filter_by(skill_id=skill_id).order_by(desc(JobSkill.importance)).all()
    related_jobs = [(job_skill.job, job_skill.importance) for job_skill in job_skills if job_skill.job]
    
    return render_template('skill_details.html', skill=skill, related_jobs=related_jobs)

# Professionals route - shows job roles
@app.route('/professionals')
def professionals():
    job_roles = JobRole.query.all()
    return render_template('professionals.html', job_roles=job_roles)

# Job role details route
@app.route('/role/<int:role_id>')
def role_details(role_id):
    role = JobRole.query.get_or_404(role_id)
    # Find skills required for this job role
    job_skills = JobSkill.query.filter_by(job_id=role_id).order_by(desc(JobSkill.importance)).all()
    required_skills = [(job_skill.skill, job_skill.importance) for job_skill in job_skills if job_skill.skill]
    
    # Find branches most relevant to this role based on required skills
    branches = {}
    for skill, _ in required_skills:
        branch = skill.branch
        if branch is None:
            continue
        if branch.id in branches:
            branches[branch.id]["count"] += 1
        else:
            branches[branch.id] = {"branch": branch, "count": 1}
    
    relevant_branches = sorted(branches.values(), key=lambda x: x["count"], reverse=True)
    
    return render_template('role_details.html', role=role, required_skills=required_skills, relevant_branches=relevant_branches)

# API route to get skills by branch
@app.route('/api/skills/<int:branch_id>')
def get_skills_by_branch(branch_id):
    EngineeringBranch.query.get_or_404(branch_id)
    skills = Skill.query.filter_by(branch_id=branch_id).all()
    return jsonify([{
        'id': skill.id,
        'name': skill.name,
        'description': skill.description,
        'importance': skill.importance
    } for skill in skills])

# Error handler for 404
@app.errorhandler(404)
def page_not_found(e):
    return render_template('error.html', error="Page not found"), 404

# Error handler for 500
@app.errorhandler(500)
def server_error(e):
    return render_template('error.html', error="Server error"), 500
