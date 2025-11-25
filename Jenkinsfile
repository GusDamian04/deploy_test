pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                // Este paso lo maneja automáticamente el pipeline SCM (Source Code Management)
                echo 'Código extraído del repositorio.'
            }
        }

        stage('Preparación del Entorno') {
            steps {
                echo 'Configurando el entorno virtual y dependencias.'
                // 1. Crear entorno virtual (si el agente no es desechable)
                sh 'python3 -m venv venv'
                // 2. Activar el entorno virtual e instalar dependencias
                sh 'source venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt'
            }
        }

        stage('Compilación y Ejecución de Pruebas') {
            steps {
                script {
                    echo 'Ejecutando pruebas unitarias con Pytest y JUnit.'
                    // 3. Ejecutar Pytest y generar el reporte XML compatible con JUnit
                    // Asegúrate de tener instalado el plugin de pytest para JUnit (pytest-xunit en tu requirements.txt)
                    sh 'source venv/bin/activate && mkdir -p test-reports && python manage.py test --xml-output=test-reports/junit_report.xml'
                }
            }
        }

        stage('Publicación de Resultados') {
            steps {
                echo 'Publicando reportes de pruebas JUnit.'
                // 4. Publicar los resultados de la prueba desde el archivo XML
                // La función 'junit' es proporcionada por el plugin Pipeline: Basic Steps o el Pipeline Aggregator
                junit 'test-reports/junit_report.xml'
            }
        }
    }

    post {
        // Limpieza final
        always {
            sh 'rm -rf venv'
        }
    }
}