pipeline {
    agent any 

    environment {
        IMAGE_NAME = "tasknexus"
        IMAGE_TAG = "latest"

        SECRET_KEY = "tasknexus-ci-secret"
        MONGO_URI = "mongodb://tasknexus-mongodb:27017/"
        DATABASE_NAME = "tasknexus_test"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv 
                    . venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    . venv/bin/activate
                    python -m pytest -v 
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                    -t ${IMAGE_NAME}:${IMAGE_TAG} .
                '''
            }
        }
    }

    post {
        success {
            echo 'TaskNexus pipeline completed siccessfully!'
        }

        failure {
            echo 'TaskNexus pipeline failed!'
        }

        always {
            echo 'Pipeline execution finished.'
        }
    }
}