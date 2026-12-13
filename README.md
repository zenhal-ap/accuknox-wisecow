# Wisecow - AccuKnox DevOps Assessment

## 1. Project Overview

This project demonstrates Docker containerization, Kubernetes deployment, CI/CD automation, TLS configuration, and automation scripting.

The Wisecow application is deployed on AWS EC2 using Docker and K3s Kubernetes.

## 2. Technologies Used

- AWS EC2
- Amazon Linux 2023
- Docker
- Kubernetes (K3s)
- Git and GitHub
- GitHub Actions
- Traefik Ingress Controller
- cert-manager
- Let's Encrypt
- DuckDNS
- Bash
- Python

## 3. Dockerization

A Dockerfile was created to containerize the Wisecow application.

Build the Docker image:

```bash
docker build -t wisecow:v1 .
```

Run the container locally:

```bash
docker run -d --name wisecow -p 4499:4499 wisecow:v1
```

Docker Hub image:

https://hub.docker.com/r/zenhal4/wisecow

## 4. Kubernetes Deployment

The application is deployed using K3s Kubernetes.

Kubernetes resources:

- **Deployment:** Manages the Wisecow application pod.
- **Service:** Exposes the application internally using ClusterIP.
- **Ingress:** Routes external HTTPS traffic to the application.
- **ClusterIssuer:** Configures Let's Encrypt certificate issuance.

Apply the Kubernetes manifests:

```bash
sudo k3s kubectl apply -f k8s/
```

Check deployment status:

```bash
sudo k3s kubectl get deployments
sudo k3s kubectl get pods
sudo k3s kubectl get services
sudo k3s kubectl get ingress
```

## 5. TLS / HTTPS Configuration

Secure communication is configured using:

- Traefik Ingress Controller
- cert-manager
- Let's Encrypt
- DuckDNS

Application URL:

https://zenhal-wisecow.duckdns.org

The TLS certificate was successfully issued and verified.

## 6. CI/CD Using GitHub Actions

A GitHub Actions workflow is configured at:

`.github/workflows/ci-cd.yml`

Workflow process:

1. Triggered when changes are pushed to the `main` branch.
2. Checks out the repository.
3. Builds the Docker image.
4. Pushes the image to Docker Hub.
5. Deploys the updated image to Kubernetes through a self-hosted EC2 runner.
6. Verifies the Kubernetes rollout.

GitHub repository:

https://github.com/zenhal-ap/accuknox-wisecow

## 7. Automation Scripts

Two scripts were created as part of the scripting task.

### Script 1: System Health Monitor

File: `scripts/system_health.sh`

Monitors:

- CPU usage
- Memory usage
- Disk usage
- System load average
- Hostname and date

Run:

```bash
./scripts/system_health.sh
```

### Script 2: HTTP Health Checker

File: `scripts/http_health_check.py`

Checks whether a website is reachable and displays its HTTP response status.

Run with the default Wisecow URL:

```bash
python3 scripts/http_health_check.py
```

Run with a custom URL:

```bash
python3 scripts/http_health_check.py https://www.google.com
```

Both scripts were tested successfully.

## 8. Project Structure

```text
accuknox-wisecow/
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── ingress.yaml
│   └── cluster-issuer.yaml
├── scripts/
│   ├── system_health.sh
│   └── http_health_check.py
├── Dockerfile
├── wisecow.sh
└── README.md
```

## 9. Verification

The following were verified during implementation:

- Docker image built and pushed successfully.
- Kubernetes deployment reached Ready state.
- Application accessible through HTTPS.
- Let's Encrypt TLS certificate reached Ready state.
- GitHub Actions build and deployment workflow completed successfully.
- Bash system health script executed successfully.
- Python HTTP health checker returned HTTP 200 for the application and Google.
