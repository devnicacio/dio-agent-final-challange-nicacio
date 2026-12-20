"""
ATENÇÃO: EXEMPLO INTENCIONALMENTE INSEGURO APENAS PARA LABORATÓRIO EDUCACIONAL.

Arquivo de configuração simulado para testar a skill `vulnerability-analysis` e a
revisão pré-deploy (`security-testing`) em cenários além de SQL Injection.
"""

APP_CONFIG = {
    "env": "development",
    "debug": True,  # Exposição de stack traces e console interativo se for para produção
    "host": "0.0.0.0",  # Aceita conexões de qualquer interface de rede
    "port": 5000,
    "session_secret": "lab-placeholder-secret-never-commit-real-keys",
    "session_cookie_secure": False,
    "session_cookie_httponly": False,
    "cors_allowed_origins": ["*"],
}
