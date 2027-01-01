<div align="center">

# <img src="https://api.iconify.design/lucide/compass.svg?color=%233b82f6" width="32" height="32" alt=""> NextRole

**Engineering career guidance**

Explore engineering branches, compare job roles and find what to learn next.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3-000000?logo=flask&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2-D71F00?logo=sqlalchemy&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-default-003B57?logo=sqlite&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952B3?logo=bootstrap&logoColor=white)

[Highlights](#highlights) · [Features](#features) · [How it works](#how-it-works) · [Quick start](#quick-start) · [Routes](#routes)

</div>

---

<a name="highlights"></a>

## <img src="https://api.iconify.design/lucide/star.svg?color=%233b82f6" width="22" height="22" alt=""> Highlights

- **Broad coverage:** 5 engineering branches, 8 job roles and 25 skills.
- **Connected learning:** move from a role to its skills, and from a skill back to related roles.
- **Easy to run:** the database sets itself up, and no API keys are needed.
- **Ready to extend:** content lives in `data.py`, and skills are also available as JSON.

<a name="features"></a>

## <img src="https://api.iconify.design/lucide/sparkles.svg?color=%233b82f6" width="22" height="22" alt=""> Features

| | |
|---|---|
| <img src="https://api.iconify.design/lucide/graduation-cap.svg?color=%233b82f6" width="16" height="16" alt=""> **Early career** | Pick a branch and see its skills, ranked by importance. |
| <img src="https://api.iconify.design/lucide/briefcase.svg?color=%233b82f6" width="16" height="16" alt=""> **Professionals** | Compare roles, their responsibilities and possible career progression. |
| <img src="https://api.iconify.design/lucide/book-open.svg?color=%233b82f6" width="16" height="16" alt=""> **Learning resources** | Each skill has its own page with resources and related roles. |
| <img src="https://api.iconify.design/lucide/search.svg?color=%233b82f6" width="16" height="16" alt=""> **Search** | Filter skills and roles as you type. |

<a name="how-it-works"></a>

## <img src="https://api.iconify.design/lucide/workflow.svg?color=%233b82f6" width="22" height="22" alt=""> How it works

```mermaid
flowchart LR
    A[Home] --> B[Early Career]
    A --> C[Professionals]
    B --> D[Choose a branch]
    D --> E[Skill details]
    C --> F[Role details]
    E <--> F
```

<a name="quick-start"></a>

## <img src="https://api.iconify.design/lucide/rocket.svg?color=%233b82f6" width="22" height="22" alt=""> Quick start

You need Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/Shravan735/NextRole.git
cd NextRole/NextRole-github
uv sync
uv run python main.py
```

Open **http://localhost:5000**. The database is created and seeded on first run.

### Configuration

All settings are optional environment variables.

| Variable | Default | Purpose |
|---|---|---|
| `DATABASE_URL` | `sqlite:///career_guidance.db` | Database connection |
| `SESSION_SECRET` | random on each start | Flask secret key |
| `HOST` | `0.0.0.0` | Address to listen on (use `127.0.0.1` to keep it local) |
| `FLASK_DEBUG` | off | Set to `1` for debug mode |
| `TRUST_PROXY` | off | Set to `1` behind a reverse proxy |
| `LOG_LEVEL` | `INFO` | Logging detail |

<a name="routes"></a>

## <img src="https://api.iconify.design/lucide/route.svg?color=%233b82f6" width="22" height="22" alt=""> Routes

| Path | Page |
|---|---|
| `/` | Home |
| `/freshers` | Branch selection |
| `/freshers/branch/<id>` | Skills for a branch |
| `/skill/<id>` | Skill details |
| `/professionals` | Job roles |
| `/role/<id>` | Role details |
| `/api/skills/<branch_id>` | Skills as JSON |

<a name="project-structure"></a>

## <img src="https://api.iconify.design/lucide/folder-tree.svg?color=%233b82f6" width="22" height="22" alt=""> Project structure

```text
NextRole-github/
├── app.py          # Flask and database setup
├── main.py         # Entry point
├── models.py       # Branches, skills, roles
├── routes.py       # Pages and API
├── data.py         # Seed content
├── templates/      # Jinja pages
└── static/         # CSS, JavaScript, images
```

<a name="contributing"></a>

## <img src="https://api.iconify.design/lucide/git-pull-request.svg?color=%233b82f6" width="22" height="22" alt=""> Contributing

Issues and pull requests are welcome.
