# Dockerfile

# Use a specific Python version
FROM python:3.12-slim

# Set environment variables
ENV HF_HOME /opt/project/hf_cache
ENV PROJECT_ROOT /opt/project 

# Install system dependencies needed for compiling llama-cpp-python (and related tools)
# If you are targeting a GPU, the base image should be an NVIDIA CUDA image, 
# and you'd need to add CMAKE_ARGS for GPU acceleration.
RUN apt-get update -y && \
    apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    libgomp1 \
    vim curl && \
    rm -rf /var/lib/apt/lists/*

# Setup working directory
RUN mkdir -p $PROJECT_ROOT 
WORKDIR $PROJECT_ROOT 

# Copy application files (including main.py, route.py, and requirements.txt)
COPY ./ .

# Install Python dependencies
# We assume requirements.txt contains: llama-cpp-python, fastapi, uvicorn
RUN pip install --no-cache-dir -r requirements.txt

# Expose the port where Uvicorn will run the FastAPI app
EXPOSE 8000

# Command to run the Uvicorn server permanently
# Note: Use '0.0.0.0' for the host to allow external connections (from Docker's perspective)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]