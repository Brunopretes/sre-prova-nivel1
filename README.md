# Projeto SRE Nível 1

Este projeto é uma aplicação simples em Flask que demonstra conceitos básicos de SRE, incluindo monitoramento, métricas e deploy via Docker. Ele também conta com scripts de deploy, rollback e monitoramento para automação de processos.

## Funcionalidades

- Endpoint `/` retornando mensagem e versão da aplicação.
- Endpoint `/health` retornando status de saúde e uptime.
- Endpoint `/metrics` retornando métricas da aplicação, como total de requisições, taxa de sucesso e uptime.
- Scripts de monitoramento (`monitor.sh`) para verificar saúde e métricas da aplicação.
- Scripts de deploy (`deploy.sh`) e rollback (`rollback.sh`) para gerenciar versões via Docker.
- Testes automatizados com `pytest` no diretório `tests/`.

## Pré-requisitos

- Docker
- Python 3.12
- Virtualenv (opcional, recomendado)
- Git

## Instalação e Setup

1. Clone o repositório:
```bash
git clone https://github.com/Brunopretes/sre-prova-nivel1.git
cd sre-prova-nivel1

    Crie e ative o ambiente virtual (opcional):

python3 -m venv venv
source venv/bin/activate

    Instale dependências Python:

cd tests
pip install -r requirements.txt
cd ..

    Construa a imagem Docker:

docker build -t sre-app:1.0.0 app/

    Execute a aplicação localmente:

docker run -p 8080:8080 sre-app:1.0.0

Testes

Execute os testes automatizados:

cd tests
pytest -v
cd ..

Deploy e Rollback

    Torne os scripts executáveis:

chmod +x deploy.sh rollback.sh monitor.sh

    Execute o deploy:

./deploy.sh 1.0.0

    Monitore a aplicação:

./monitor.sh

    Para simular um rollback:

./rollback.sh
./monitor.sh

Estrutura do Projeto

sre-prova-nivel1/
│
├── app/                # Código da aplicação Flask
│   └── app.py
├── tests/              # Testes automatizados
│   └── test_app.py
├── monitor.sh          # Script de monitoramento
├── deploy.sh           # Script de deploy
├── rollback.sh         # Script de rollback
├── requirements.txt    # Dependências Python
└── README.md
