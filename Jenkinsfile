pipeline {
    agent { label 'windows-docker' }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Docker Build') {
            steps {
                bat 'docker build -t employee-api:jenkins-%BUILD_NUMBER% .'
            }
        }
    }
}