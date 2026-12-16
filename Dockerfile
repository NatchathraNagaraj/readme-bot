FROM python:3.12-slim
WORKDIR /app
COPY updated_readme.py .
CMD ["python", "updated_readme.py"]