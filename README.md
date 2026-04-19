# Containerized Blog Post Management System

A Flask, SQLite, SQLAlchemy, pytest, Docker, and GitHub Actions project for managing blog posts with complete CRUD functionality.

## Features

- Create blog posts with a title and content
- View all blog posts on the homepage
- Edit existing blog posts
- Delete blog posts
- Auto-create SQLite database on first run
- Automated route tests with pytest
- Dockerized application runtime
- GitHub Actions CI workflow for tests and image build

## Project Structure

```text
.
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   ├── static/
│   │   └── css/
│   │       └── styles.css
│   └── templates/
│       ├── base.html
│       ├── index.html
│       └── post_form.html
├── tests/
│   └── test_routes.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── .dockerignore
├── .gitignore
├── config.py
├── Dockerfile
├── README.md
├── requirements.txt
└── run.py
```

## Run Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Open `http://localhost:5000`.

## Run Tests

```bash
pytest
```

## Run With Docker

```bash
docker build -t blog-post-management-system .
docker run -p 5000:5000 blog-post-management-system
```

Open `http://localhost:5000`.

## CI/CD Workflow

The workflow in `.github/workflows/ci.yml` runs on every push and pull request. It checks out the repository, installs Python 3.10 dependencies, runs the pytest suite, and builds the Docker image to confirm the container configuration is valid.
