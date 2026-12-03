# LDICA Master Learning Hub

A Flask application for studying Linear and Digital IC Applications (LDICA). It combines a syllabus-based lesson library with practice, planning, calculators, virtual-lab demonstrations, and study-group features. The application stores data locally by default and does not require an external AI service.

## Features

- Browse lessons, worked examples, source notes, and bundled reference PDFs.
- Track lesson progress, bookmarks, notes, quizzes, and mastery reviews.
- Create study plans and export scheduled work to an iCalendar file.
- Use local calculators and teaching-model simulations.
- Create study groups, share revision lists, and organize peer challenges.
- Review course outcomes and practical assignments.

## Quick start

Python 3.12 is used by the project Dockerfile. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux, activate it with:

```bash
source .venv/bin/activate
```

Install the application and test dependencies:

```bash
python -m pip install -r requirements.txt pytest
```

Optionally copy `.env.example` to `.env` for local configuration. The application creates a local session key when no usable `SECRET_KEY` is configured and uses an SQLite database under Flask's `instance` directory by default.

Run the structural checks, test suite, and application:

```bash
python scripts/validate_project.py
python -m pytest -q
python app.py
```

Open <http://127.0.0.1:5000> in a browser. Set `FLASK_DEBUG=1` only for local development.

## Configuration and deployment

`DATABASE_URL` can select the database URL. `SECRET_KEY` should be set to a strong private value in deployed environments. When serving over HTTPS, set `SESSION_COOKIE_SECURE=1`. Do not commit `.env`, instance keys, databases, or backups.

The application enables CSRF protection and security response headers by default. Review [the security and reliability notes](docs/phase19-security-reliability.md) and [the extension-quality notes](docs/phase20-extension-quality.md) before deploying or adding trusted in-process plugins.

## Project layout

```text
app/
  content/       Syllabus, lessons, questions, and solved problems
  hdl/           Verilog and VHDL examples
  routes/        Flask route blueprints
  services/      Calculators, diagnostics, and learning services
  simulation/    Analog, digital, converter, timing, and memory models
  static/        CSS, JavaScript, and reference PDFs
  templates/     Jinja templates
docs/            Project notes and checklists
scripts/         Validation, deployment, backup, and generation utilities
tests/           Pytest test suite
```
