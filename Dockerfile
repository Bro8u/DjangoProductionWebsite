FROM python:3.12-slim

WORKDIR /lyceum
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements/ requirements/
RUN pip install --no-cache-dir -r requirements/all.txt

COPY . .
EXPOSE 8000
CMD ["python", "lyceum/manage.py", "runserver", "0.0.0.0:8000"]