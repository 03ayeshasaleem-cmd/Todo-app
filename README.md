# 📝 Todo App — DevOps Project

A simple Python Flask Todo application deployed using a complete DevOps workflow with **Git, Jenkins, Docker, Docker Hub, and Kubernetes**.

## 🚀 Project Workflow

```text
Developer
    ↓
Git
    ↓
Jenkins
    ↓
Run Tests
    ↓
Docker Build
    ↓
Docker Hub
    ↓
Kubernetes
    ↓
Deployment
    ↓
Pods
    ↓
Service
    ↓
Todo Application
```

---

## 🛠️ Technologies Used

* Python
* Flask
* Git & GitHub
* Jenkins
* Docker
* Docker Hub
* Kubernetes
* Kubernetes Deployment
* Kubernetes Service
* Kubernetes ConfigMap
* Kubernetes Secret
* Kubernetes Ingress

---

# 📁 Project Structure

```text
todo-devops/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── Jenkinsfile
│
├── templates/
│   └── index.html
│
├── tests/
│   └── test_app.py
│
└── k8s/
    ├── deployment.yaml
    ├── service.yaml
    ├── configmap.yaml
    ├── secret.yaml
    └── ingress.yaml
```

---

# 1️⃣ Create the Python Todo Application

Create the project:

```bash
mkdir todo-devops
cd todo-devops
```

Create required directories:

```bash
mkdir templates
mkdir tests
mkdir k8s
```

Create the Flask application:

```bash
nano app.py
```

The application provides:

* Todo creation
* Todo deletion
* Home page
* Health check endpoint

Health endpoint:

```text
/health
```

---

# 2️⃣ Create HTML Template

Create:

```bash
nano templates/index.html
```

The HTML provides the Todo application UI.

Users can:

* Add a Todo
* View Todos
* Delete Todos

---

# 3️⃣ Create Python Dependencies

Create:

```bash
nano requirements.txt
```

Add:

```text
Flask
pytest
```

---

# 4️⃣ Test the Application Locally

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open:

```text
http://localhost:5000
```

Test health:

```text
http://localhost:5000/health
```

---

# 5️⃣ Add Automated Tests

Create:

```bash
nano tests/test_app.py
```

Add tests for:

* Home page
* Health endpoint
* Adding a Todo
* Deleting a Todo

Run tests:

```bash
pytest -v
```

Expected:

```text
4 passed
```

---

# 6️⃣ Initialize Git Repository

Initialize Git:

```bash
git init
```

Create `.gitignore`:

```bash
nano .gitignore
```

Add:

```text
venv/
__pycache__/
.pytest_cache/
*.pyc
.env
```

Add files:

```bash
git add .
```

Commit:

```bash
git commit -m "Initial Todo application"
```

Connect the project to GitHub and push:

```bash
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git branch -M main
git push -u origin main
```

---

# 7️⃣ Create Dockerfile

Create:

```bash
nano Dockerfile
```

Dockerfile:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

---

# 8️⃣ Create `.dockerignore`

Create:

```bash
nano .dockerignore
```

Add:

```text
venv/
__pycache__/
.pytest_cache/
.git/
.gitignore
*.pyc
```

---

# 9️⃣ Build Docker Image

Build the image:

```bash
docker build -t todo-app:1.0 .
```

Check:

```bash
docker images
```

---

# 🔟 Run Docker Container

Run:

```bash
docker run -d \
  --name todo-container \
  -p 5000:5000 \
  todo-app:1.0
```

Check:

```bash
docker ps
```

Open:

```text
http://localhost:5000
```

Test:

```text
http://localhost:5000/health
```

Check logs:

```bash
docker logs todo-container
```

---

# 1️⃣1️⃣ Create Docker Hub Repository

Create a repository on Docker Hub:

```text
todo-app
```

Login:

```bash
docker login
```

Tag the image:

```bash
docker tag todo-app:1.0 YOUR_DOCKERHUB_USERNAME/todo-app:1.0
```

Push:

```bash
docker push YOUR_DOCKERHUB_USERNAME/todo-app:1.0
```

Verify the image on Docker Hub.

---

# 1️⃣2️⃣ Create Jenkins Pipeline

Create a file:

```bash
nano Jenkinsfile
```

The Jenkins pipeline performs:

```text
Checkout
   ↓
Install Dependencies
   ↓
Run Tests
   ↓
Build Docker Image
   ↓
Docker Login
   ↓
Push Docker Image
```

Jenkins is configured to use Docker Hub credentials securely through Jenkins Credentials.

Credential ID example:

```text
dockerhub-creds
```

---

# 1️⃣3️⃣ Configure Jenkins Job

Open Jenkins:

```text
http://localhost:8080
```

Create:

```text
New Item
   ↓
Pipeline
```

Configure:

```text
Definition:
Pipeline script from SCM

SCM:
Git

Repository URL:
YOUR_GITHUB_REPOSITORY_URL

Branch:
*/main

Script Path:
Jenkinsfile
```

Click:

```text
Save
```

Run:

```text
Build Now
```

---

# 1️⃣4️⃣ Verify Jenkins Pipeline

The Jenkins pipeline should perform:

```text
Git Checkout
      ↓
Install Dependencies
      ↓
Run pytest
      ↓
Docker Build
      ↓
Docker Login
      ↓
Docker Push
```

If tests fail:

```text
pytest ❌
   ↓
Pipeline stops
```

If tests pass:

```text
pytest ✅
   ↓
Docker Build
   ↓
Docker Push
```

---

# 1️⃣5️⃣ Enable Kubernetes

Make sure Docker Desktop Kubernetes is enabled.

Check:

```bash
kubectl get nodes
```

Expected:

```text
NAME             STATUS   ROLES
docker-desktop   Ready    control-plane
```

---

# 1️⃣6️⃣ Create Kubernetes Deployment

Create:

```bash
nano k8s/deployment.yaml
```

The Deployment uses the Docker Hub image:

```yaml
image: YOUR_DOCKERHUB_USERNAME/todo-app:1.0
```

Configure:

```text
replicas: 2
containerPort: 5000
```

Apply:

```bash
kubectl apply -f k8s/deployment.yaml
```

Check:

```bash
kubectl get deployments
```

---

# 1️⃣7️⃣ Verify Kubernetes Pods

Run:

```bash
kubectl get pods
```

Expected:

```text
NAME                         READY   STATUS
todo-app-xxxxxxxxx-xxxxx     1/1     Running
todo-app-xxxxxxxxx-yyyyy     1/1     Running
```

Check deployment:

```bash
kubectl get deployment todo-app
```

Check details:

```bash
kubectl describe deployment todo-app
```

---

# 1️⃣8️⃣ Create Kubernetes Service

Create:

```bash
nano k8s/service.yaml
```

Use a NodePort Service:

```yaml
apiVersion: v1

kind: Service

metadata:
  name: todo-service

spec:
  type: NodePort

  selector:
    app: todo-app

  ports:
    - protocol: TCP
      port: 5000
      targetPort: 5000
      nodePort: 30080
```

Apply:

```bash
kubectl apply -f k8s/service.yaml
```

Check:

```bash
kubectl get services
```

---

# 1️⃣9️⃣ Access Application Through Kubernetes

Open:

```text
http://localhost:30080
```

Health check:

```text
http://localhost:30080/health
```

The traffic flow is:

```text
Browser
   ↓
NodePort :30080
   ↓
Kubernetes Service
   ↓
Pod :5000
   ↓
Flask Todo App
```

---

# 2️⃣0️⃣ Add ConfigMap

Create:

```bash
nano k8s/configmap.yaml
```

ConfigMap stores non-sensitive configuration.

Example:

```yaml
apiVersion: v1

kind: ConfigMap

metadata:
  name: todo-config

data:
  APP_NAME: "Todo App"
  APP_ENV: "production"
```

Apply:

```bash
kubectl apply -f k8s/configmap.yaml
```

---

# 2️⃣1️⃣ Add Kubernetes Secret

Create:

```bash
nano k8s/secret.yaml
```

Example:

```yaml
apiVersion: v1

kind: Secret

metadata:
  name: todo-secret

type: Opaque

stringData:
  SECRET_KEY: "change-this-secret"
```

Apply:

```bash
kubectl apply -f k8s/secret.yaml
```

---

# 2️⃣2️⃣ Add Health Probes

Configure the Deployment with:

### Liveness Probe

```yaml
livenessProbe:
  httpGet:
    path: /health
    port: 5000
  initialDelaySeconds: 10
  periodSeconds: 10
```

### Readiness Probe

```yaml
readinessProbe:
  httpGet:
    path: /health
    port: 5000
  initialDelaySeconds: 5
  periodSeconds: 5
```

Apply:

```bash
kubectl apply -f k8s/deployment.yaml
```

Check:

```bash
kubectl describe pod POD_NAME
```

---

# 2️⃣3️⃣ Add Ingress

Create:

```bash
nano k8s/ingress.yaml
```

Example:

```yaml
apiVersion: networking.k8s.io/v1

kind: Ingress

metadata:
  name: todo-ingress

spec:
  ingressClassName: nginx

  rules:
    - host: todo.local

      http:
        paths:
          - path: /
            pathType: Prefix

            backend:
              service:
                name: todo-service
                port:
                  number: 5000
```

Apply:

```bash
kubectl apply -f k8s/ingress.yaml
```

Check:

```bash
kubectl get ingress
```

---

# 2️⃣4️⃣ Configure Local Host

On Windows, open:

```text
C:\Windows\System32\drivers\etc\hosts
```

Add:

```text
127.0.0.1 todo.local
```

Then access:

```text
http://todo.local
```

---

# 2️⃣5️⃣ Final Kubernetes Verification

Check all resources:

```bash
kubectl get all
```

Check ConfigMap:

```bash
kubectl get configmap
```

Check Secret:

```bash
kubectl get secrets
```

Check Ingress:

```bash
kubectl get ingress
```

Check Pods:

```bash
kubectl get pods
```

Check Services:

```bash
kubectl get services
```

Check Deployment:

```bash
kubectl get deployment
```

---

# 🎯 Final Project Architecture

```text
                         GitHub
                           │
                           │ Git Push
                           ▼
                        Jenkins
                           │
                ┌──────────┴──────────┐
                │                     │
             Pytest              Docker Build
                │                     │
                ▼                     ▼
             Tests               Docker Image
                                      │
                                      ▼
                                  Docker Hub
                                      │
                                      │ Pull
                                      ▼
                                Kubernetes
                                      │
                              ┌───────┴───────┐
                              │               │
                         Deployment       ConfigMap
                              │               │
                         ┌────┴────┐          │
                         ▼         ▼          │
                       Pod 1     Pod 2         │
                         │         │           │
                         └────┬────┘           │
                              │                │
                              ▼                │
                           Service             │
                              │                │
                              ▼                │
                           Ingress             │
                              │                │
                              └───────┬────────┘
                                      ▼
                                Todo Application
```

## ✅ Project Completion

This project demonstrates:

* Python Flask application development
* Automated testing with Pytest
* Git version control
* Docker containerization
* Docker Hub image management
* Jenkins CI pipeline
* Jenkins credentials
* Kubernetes Deployment
* Kubernetes Pods
* Kubernetes Service
* Kubernetes ConfigMap
* Kubernetes Secret
* Liveness and Readiness Probes
* Kubernetes Ingress


