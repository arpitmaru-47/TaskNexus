# TaskNexus — End-to-End DevOps Project

TaskNexus is a Flask-based task management REST API built as a hands-on End-to-End DevOps learning project. It integrates application development, containerization, CI/CD, Infrastructure as Code, configuration management, reverse proxy, and monitoring.

The project demonstrates how different DevOps tools work together in a practical application workflow.

## Project Objectives

- Build a REST API using Flask and MongoDB.
- Manage source code using Git and GitHub.
- Containerize the application using Docker.
- Orchestrate services using Docker Compose.
- Automate CI/CD using GitHub Actions and Jenkins.
- Provision a local Docker resource using Terraform.
- Configure Nginx using Ansible.
- Monitor application metrics using Prometheus and Grafana.

## Technology Stack

| Category | Technology |
|---|---|
| Backend | Python, Flask |
| Database | MongoDB |
| Version Control | Git, GitHub |
| Containerization | Docker |
| Container Orchestration | Docker Compose |
| CI/CD | GitHub Actions, Jenkins |
| Infrastructure as Code | Terraform |
| Configuration Management | Ansible |
| Reverse Proxy | Nginx |
| Monitoring | Prometheus, Grafana |
| Testing | Pytest |

## Architecture

```text
                 Developer
                     |
                     v
                Git / GitHub
                     |
          +----------+----------+
          |                     |
          v                     v
    GitHub Actions            Jenkins
          |                     |
          +----------+----------+
                     |
                     v
              Docker Image
                     |
                     v
              Docker Compose
                     |
          +----------+----------+
          |                     |
          v                     v
     Flask Backend           MongoDB
          |
          v
       Nginx
    Reverse Proxy
          |
          v
    Client Requests

     Monitoring Layer
          |
          v
      Prometheus
          |
          v
       Grafana
```

Terraform manages a separate local Docker resource, while Ansible installs and configures Nginx on the local environment.

## Project Structure

```text
TaskNexus/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── metrics.py
│   └── routes.py
│
├── ansible/
│   ├── inventory.ini
│   ├── nginx.conf
│   └── playbook.yml
│
├── prometheus/
│   └── prometheus.yml
│
├── terraform/
│   ├── main.tf
│   └── .terraform.lock.hcl
│
├── tests/
│   └── test_api.py
│
├── Dockerfile
├── Dockerfile.jenkins
├── Jenkinsfile
├── docker-compose.yml
├── requirements.txt
├── run.py
└── .gitignore
```

## Application Features

TaskNexus provides the following REST API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Application health check |
| POST | `/tasks` | Create a task |
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks/<task_id>` | Retrieve a specific task |
| PUT | `/tasks/<task_id>` | Update a task |
| DELETE | `/tasks/<task_id>` | Delete a task |
| GET | `/metrics` | Prometheus metrics |

## Run the Project with Docker Compose

### Prerequisites

- Git
- Docker Desktop or Docker Engine
- Docker Compose

### 1. Clone the repository

```bash
git clone https://github.com/arpitmaru-47/TaskNexus.git
cd TaskNexus
```

### 2. Build and start services

```bash
docker compose up -d --build
```

### 3. Check running containers

```bash
docker compose ps
```

### 4. Check application health

```bash
curl http://localhost:5000/health
```

Expected response:

```json
{
  "status": "healthy"
}
```

## Test the API

### Create a task

```bash
curl -X POST http://localhost:5000/tasks \
-H "Content-Type: application/json" \
-d '{"title":"Learn DevOps","description":"Complete TaskNexus"}'
```

### Retrieve tasks

```bash
curl http://localhost:5000/tasks
```

## CI/CD Pipeline

### GitHub Actions

The GitHub Actions workflow automates the application validation process:

- Checkout source code.
- Set up Python.
- Install dependencies.
- Start MongoDB as a CI service.
- Run Pytest tests.
- Build the Docker image.

Workflow location: `.github/workflows/ci.yml`

### Jenkins

The Jenkins pipeline uses a `Jenkinsfile` to automate:

- Source code checkout.
- Python virtual environment setup.
- Dependency installation.
- Automated testing.
- Docker image build.

## Infrastructure as Code — Terraform

Terraform uses the Docker provider to manage a local MongoDB container.

Main configuration:

`terraform/main.tf`

Commands:

```bash
cd terraform

terraform init
terraform validate
terraform plan
terraform apply
```

This is a local Docker-based exercise. It does not require AWS infrastructure.

## Configuration Management — Ansible

Ansible automates Nginx installation and configuration.

Files:

- `ansible/inventory.ini` — Target inventory.
- `ansible/playbook.yml` — Configuration tasks.
- `ansible/nginx.conf` — Reverse proxy configuration.

Run:

```bash
ansible-playbook -i inventory.ini playbook.yml
```

Run the command from the `ansible` directory.

## Monitoring — Prometheus and Grafana

Prometheus collects application metrics exposed by Flask.

Metrics include:

- Total HTTP requests.
- Request counts by endpoint.
- HTTP request duration.
- Request duration histogram.

Grafana visualizes these metrics through the TaskNexus Application Monitoring dashboard.

### Monitoring URLs

| Service | URL |
|---|---|
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| Backend Metrics | http://localhost:5000/metrics |

## Run Tests

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the test suite:

```bash
pytest -v
```

The application tests require a reachable MongoDB instance for database-backed CRUD tests.

## Environment Variables

The application uses the following configuration:

| Variable | Purpose |
|---|---|
| `SECRET_KEY` | Flask application secret |
| `MONGO_URI` | MongoDB connection URI |
| `DATABASE_NAME` | Database name |

Create a local `.env` file when running outside Docker. Never commit real credentials or secrets to GitHub.

## Learning Outcomes

Through this project, I practiced:

- Building and testing a Flask REST API.
- Connecting an application to MongoDB.
- Creating Docker images and multi-container environments.
- Automating CI/CD with GitHub Actions and Jenkins.
- Managing local infrastructure with Terraform.
- Automating server configuration with Ansible.
- Configuring Nginx as a reverse proxy.
- Collecting and visualizing application metrics with Prometheus and Grafana.
- Integrating multiple DevOps tools into one project.

## Author

**Arpit Maru**

GitHub: https://github.com/arpitmaru-47

Project Repository: https://github.com/arpitmaru-47/TaskNexus

---

*TaskNexus is a learning project created to practice practical DevOps tools and workflows through an integrated application.*
