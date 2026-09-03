FROM python:3.13-slim


# Corrige o espaçamento e desativa a criação do ambiente virtual
ENV UV_VIRTUALENVS_CREATE=false

# É recomendável usar caminhos absolutos no WORKDIR
WORKDIR /app

# Instala o uv sem guardar cache da instalação para economizar espaço
RUN pip install --no-cache-dir uv

# 2º Passo do Cache: Copia o restante do código
COPY . .


EXPOSE 8000

# Executa a aplicação via Uvicorn (ajuste o caminho "src.fastapicourse.main:app" se necessário)
CMD ["uv", "run", "uvicorn", "src.fastapicourse.main:app", "--host", "0.0.0.0", "--port", "8000"]