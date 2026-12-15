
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
                bat '''
                    python -m venv .ci-venv
                    .ci-venv\\Scripts\\python -m pip install --upgrade pip
                    .ci-venv\\Scripts\\python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Lint') {
            steps {
                bat '.ci-venv\\Scripts\\flake8 app tests --max-line-length=120'
            }
        }

        stage('Test') {
            steps {
                bat '.ci-venv\\Scripts\\pytest tests/ -v --cov=app --cov-fail-under=80'
            }
        }

        stage('Docker Build') {
            steps {
                bat 'docker build -t smart-canteen:latest .'
            }
        }

        stage('Docker Run') {
            steps {
                bat 'docker rm -f smart-canteen 2>NUL || exit /b 0'
                bat 'docker run -d --name smart-canteen -p 5001:5000 smart-canteen:latest'
            }
        }
    }

    post {
        always {
            bat 'if exist .ci-venv rmdir /s /q .ci-venv'
        }
        success {
            echo 'Smart Canteen CI/CD completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}
