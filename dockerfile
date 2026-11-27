FROM python:3.12-slim
WORKDIR ~/backendservices/haosweetservices
COPY pyproject.toml .
COPY src/ ./
RUN pip install --no-cache-dir -r pyproject.toml
EXPOSE 8000
CMD ["fastapi", "run", "haosweetservices.py"]