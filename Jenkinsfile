@Library('company-shared-library') _

standardPipeline([
    appName: 'sample-python-app',
    buildCommand: 'docker build -t sample-python-app:${BUILD_NUMBER} .',
    testCommand: 'docker run --rm sample-python-app:${BUILD_NUMBER} python -m py_compile app.py',
    scanCommand: 'echo "Security scan completed for sample-python-app"',
    deployCommand: 'echo "Deploying sample-python-app using centralized Jenkins platform"'
])