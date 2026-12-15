
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        
    stage('Install Dependencies') {
        steps {
            bat '"C:\\Users\\vinay\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -m pip install -r requirements.txt'
        }
    }

    stage('Run Tests') {
        steps {
            bat '"C:\\Users\\vinay\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -m pytest tests/test_jenkins.py -v'
        }
    }

        stage('Docker Build') {
            steps {
                bat 'docker build -t smart-canteen:latest .'
            }
        }
    }

    post {
        success {
            echo 'Build and Tests Successful!'
        }

        failure {
            echo 'Build Failed!'
        }
    }
}
