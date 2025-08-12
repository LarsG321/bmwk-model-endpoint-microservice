# Base image with Python
ARG PYTHON_VERSION=3.12
ARG PORT=80
ARG WD=/classification-endpoint

# the following image is based on debian
FROM python:${PYTHON_VERSION}-slim

LABEL version="1.0"
LABEL description="Dockerfile for FastAPI application for a document classification model endpoint."
LABEL maintainer="Lars Grönberg"

# Prevents Python from writing pyc files.
# Keeps Python from buffering stdout and stderr to avoid situations where
# the application crashes without emitting any logs due to buffering.
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONIOENCODING=utf-8

## Workdir used as a default for any RUN, CMD, ENTRYPOINT, COPY and ADD instructions
## For paths: remember ./ starts from the current workdir, / starts from the root directory
WORKDIR ${WD}

## COPY requirements file
COPY ./requirements.txt ./requirements.txt

## docker uses its own cache, so we don't need a cache directory. speeds up build time, since requirements.txt is copied before the rest of the files and cached by docker
RUN pip install --no-cache-dir --upgrade -r ./requirements.txt

## copy app files here, because everything is cached until this point
COPY ./service/ ./service


EXPOSE ${PORT}
# Start the FastAPI server. Note: Due to Workdir, the main.py file is in the service directory and CMD starts from Workdir
CMD ["fastapi", "run", "main.py", "--port", "${PORT}"]
