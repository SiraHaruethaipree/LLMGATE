# LLMGate

LLMGate is a project designed to simplify the process of running and interacting with local Large Language Models (LLMs) through a user-friendly FastAPI interface.

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

*   [Docker](https://docs.docker.com/get-docker/)
*   [Docker Compose](https://docs.docker.com/compose/install/)

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/LLMGate.git
    cd LLMGate
    ```

2.  **Run the application:**

    ```bash
    docker-compose up -d
    ```

3.  **Download a model from Hugging Face:**
    *   Go to the [Hugging Face](https://huggingface.co/) website and find a model you want to use.
    *   Go to the "Files and versions" page of the model.
    *   Clone the model repository and place it in the `hf_model` directory.

## Testing with Interactive API Docs

You can test the API endpoints using the interactive documentation available at [http://localhost:8000/docs#/](http://localhost:8000/docs#/).

![API Docs](api_image.png)

**Note:** For the image to display correctly, you need to have an `api_image.png` file in the root of your repository.

## API Reference

### Model Management (`/api/model`)

#### List available models

*   **Endpoint:** `GET /api/model/list`
*   **Description:** Get a list of all available models in the `hf_model` directory.
*   **Response:**
    ```json
    {
      "available_models": ["model1", "model2"]
    }
    ```

#### Change the active model

*   **Endpoint:** `POST /api/model/change`
*   **Description:** Change the active model.
*   **Request Body:**
    ```json
    {
      "model_path": "your-model-name",
      "context_size": 512
    }
    ```
*   **Response:**
    ```json
    {
      "status": "success",
      "message": "Model reloaded successfully.",
      "new_model": {
        "model_path": "your-model-name",
        "context_size": 512
      }
    }
    ```

#### Get current model information

*   **Endpoint:** `GET /api/model/current`
*   **Description:** Get information about the currently loaded model.
*   **Response:**
    ```json
    {
      "current_model": {
        "model_path": "your-model-name",
        "context_size": 512
      }
    }
    ```

### Text Generation (`/api/generate`)

*   **Endpoint:** `POST /api/generate`
*   **Description:** Generate a response from the active model.
*   **Request Body:**
    ```json
    {
      "text": "Your prompt here"
    }
    ```
*   **Response:**
    ```json
    {
      "response": "The model's response"
    }
    ```

### System Prompt (`/api/prompt`)

#### Get the system prompt

*   **Endpoint:** `GET /api/prompt/system_prompt`
*   **Description:** Get the current system prompt.
*   **Response:**
    ```json
    {
      "system_prompt": "The current system prompt"
    }
    ```

#### Set the system prompt

*   **Endpoint:** `POST /api/prompt/system_prompt`
*   **Description:** Set a new system prompt.
*   **Request Body:**
    ```json
    {
      "prompt": "Your new system prompt"
    }
    ```
*   **Response:**
    ```json
    {
      "status": "success",
      "message": "System prompt updated successfully.",
      "new_system_prompt_length": 42
    }
    ```

### Cloud Provider Configuration (`/api/config`)

**Note:** Currently, only the `gemini` provider is supported.

#### Add or update provider credentials

*   **Endpoint:** `POST /api/config`
*   **Description:** Add or update the credentials for a cloud LLM provider.
*   **Request Body:**
    ```json
    {
      "provider_name": "gemini",
      "credentials": {
        "api_key": "YOUR_API_KEY"
      }
    }
    ```
*   **Response:**
    ```json
    {
      "status": "success",
      "provider": "gemini",
      "configured_fields": ["api_key"]
    }
    ```

#### List configured providers

*   **Endpoint:** `GET /api/config`
*   **Description:** Lists all currently configured provider names.
*   **Response:**
    ```json
    {
      "providers": ["gemini", "azure_openai"]
    }
    ```

#### Get provider details

*   **Endpoint:** `GET /api/config/{provider_name}`
*   **Description:** Gets safe, masked details for a single provider. This endpoint WILL NOT return the full API key.
*   **Response:**
    ```json
    {
      "provider": "gemini",
      "details": {
        "api_key": "********"
      }
    }
    ```

#### Delete a provider

*   **Endpoint:** `DELETE /api/config/{provider_name}`
*   **Description:** Deletes all credentials for a specific provider.
*   **Response:**
    ```json
    {
      "status": "success",
      "message": "Provider 'gemini' deleted."
    }
    ```

### Gemini (`/api/chat`)

#### Generate a response from Gemini

*   **Endpoint:** `POST /api/chat/gemini`
*   **Description:** Generate a response using the Gemini model.
*   **Request Body:**
    ```json
    {
      "prompt": "Your prompt here"
    }
    ```
*   **Response:**
    ```json
    {
      "response": "The model's response"
    }
    ```