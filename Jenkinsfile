pipeline {

    agent any

    environment {
        DOCKER_IMAGE = "03ayesha/todo-app"
        PYTHON_PATH = "C:\\Users\\Lenovo\\AppData\\Local\\Python\\pythoncore-3.14-64\\python.exe"
        DOCKER_PATH = "C:\\Program Files\\Docker\\Docker\\resources\\bin\\docker.exe"
        KUBECTL_PATH = "C:\\Program Files\\Docker\\Docker\\resources\\bin\\kubectl.exe"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat "\"${PYTHON_PATH}\" -m pip install -r requirements.txt"
            }
        }

        stage('Run Tests') {
            steps {
                bat "\"${PYTHON_PATH}\" -m pytest -v"
            }
        }

        stage('Build Docker Image') {
            steps {
                bat "\"${DOCKER_PATH}\" build --provenance=false -t %DOCKER_IMAGE%:%BUILD_NUMBER% ."
            }
        }

        stage('Docker Login') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'docker-hub',
                        usernameVariable: 'DOCKER_USERNAME',
                        passwordVariable: 'DOCKER_PASSWORD'
                    )
                ]) {
                    bat """
                        echo %DOCKER_PASSWORD% | "${DOCKER_PATH}" login -u "%DOCKER_USERNAME%" --password-stdin
                    """
                }
            }
        }

        stage('Push Docker Image') {
            steps {
                bat "\"${DOCKER_PATH}\" push %DOCKER_IMAGE%:%BUILD_NUMBER%"
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                bat '''
                    "%KUBECTL_PATH%" apply -f k8s/configmap.yaml --insecure-skip-tls-verify
                    "%KUBECTL_PATH%" apply -f k8s/secret.yaml --insecure-skip-tls-verify
                    "%KUBECTL_PATH%" set image deployment/todo-app todo-app=%DOCKER_IMAGE%:%BUILD_NUMBER% --insecure-skip-tls-verify
                    "%KUBECTL_PATH%" apply -f k8s/service.yaml --insecure-skip-tls-verify
                    "%KUBECTL_PATH%" apply -f k8s/ingress.yaml --insecure-skip-tls-verify
                    "%KUBECTL_PATH%" rollout status deployment/todo-app --insecure-skip-tls-verify
                '''
            }
        }
    }
}