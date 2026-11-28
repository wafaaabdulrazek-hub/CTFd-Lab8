pipeline {
    agent any

    // Nightly build (around 2 AM) + build on every GitHub push
    triggers {
        githubPush()
        cron('H 2 * * *')
    }

    environment {
        SCANNER_HOME = tool 'SonarScanner'   // name from Manage Jenkins -> Tools
    }

    stages {
        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                    pip install pylint bandit pytest pytest-cov pytest-xdist moto==4.2.14 Faker==4.18.0
                '''
            }
        }

        stage('Lint & Static Analysis') {
            steps {
                sh '''
                    . venv/bin/activate
                    pylint --exit-zero --output-format=parseable CTFd > pylint-report.txt
                    bandit -r CTFd -f json -o bandit-report.json || true
                '''
            }
        }

        stage('Unit Tests') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest -n auto -W ignore --cov=CTFd --cov-report=xml:coverage.xml --junitxml=test-results.xml
                '''
            }
            post {
                always {
                    junit 'test-results.xml'
                }
            }
        }

        stage('SonarQube Analysis') {
            steps {
                withSonarQubeEnv('SonarQube') {          // name from Manage Jenkins -> System
                    sh "${SCANNER_HOME}/bin/sonar-scanner"
                }
            }
        }

        stage('Quality Gate') {
            steps {
                timeout(time: 5, unit: 'MINUTES') {
                    waitForQualityGate abortPipeline: true   // gate FAIL stops the pipeline
                }
            }
        }

        stage('Package Application') {
            steps {
                sh '''
                    mkdir -p dist
                    tar --exclude=./venv --exclude=./.git --exclude=./dist \
                        -czf dist/ctfd-${BUILD_NUMBER}.tar.gz .
                '''
                archiveArtifacts artifacts: 'dist/*.tar.gz', fingerprint: true
            }
        }
    }

    post {
        success {
            slackSend(
                baseUrl: 'https://hooks.slack.com/services/',
                tokenCredentialId: 'slack-webhook',
                color: 'good',
                message: "SUCCESS: ${env.JOB_NAME} #${env.BUILD_NUMBER} (${env.BUILD_URL})"
            )
        }
        failure {
            slackSend(
                baseUrl: 'https://hooks.slack.com/services/',
                tokenCredentialId: 'slack-webhook',
                color: 'danger',
                message: "FAILED: ${env.JOB_NAME} #${env.BUILD_NUMBER} (${env.BUILD_URL})"
            )
        }
        always {
            jiraSendBuildInfo()   // links this build to Jira keys found in commits/branch (e.g. MAINT-204)
        }
    }
}
