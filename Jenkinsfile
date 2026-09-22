pipeline {

    agent any

    environment {
        DOCKER_IMAGE = '03ayesha/todo-app'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python3 -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                sh 'python3 -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh "docker build --provenance=false -t ${DOCKER_IMAGE}:${BUILD_NUMBER} ."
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
                    sh '''
                        echo "$DOCKER_PASSWORD" | docker login -u "$DOCKER_USERNAME" --password-stdin
                    '''
                }
            }
        }

        stage('Push Docker Image') {
            steps {
                sh "docker push ${DOCKER_IMAGE}:${BUILD_NUMBER}"
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                withCredentials([file(credentialsId: 'kubeconfig-file', variable: 'KUBECONFIG')]) {
                    sh '''
                        kubectl apply -f k8s/configmap.yaml --validate=false
                        kubectl apply -f k8s/secret.yaml --validate=false
                        kubectl set image deployment/todo-app todo-app=${DOCKER_IMAGE}:${BUILD_NUMBER}
                        kubectl apply -f k8s/service.yaml --validate=false
                        kubectl apply -f k8s/ingress.yaml --validate=false
                        kubectl rollout status deployment/todo-app
                    '''
                }
            }
        }
    }
}