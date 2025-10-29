# Example: In a new file like 'src/cloud_callers/gemini_caller.py'
from google import genai
from src.config import secure_config

class GeminiCaller:
    def __init__(self):
        self.client = None
        self.model_id = 'gemini-2.5-flash'
        # Load credentials when the class is initialized
        try:
            creds = secure_config.get_provider_config("gemini")
            api_key = creds.get("api_key")

            if not api_key or api_key == "DECRYPTION_ERROR":
                raise ValueError("API key is not configured or failed to decrypt.")
            
            self.client = genai.Client(api_key=api_key)
            
        except Exception as e:
            print(f"Failed to initialize Gemini: {e}")
            self.client = None

    def generate(self, prompt: str):
        if not self.client:
            return "Gemini model is not configured. Please set the API key via the /config endpoint."

        try:
            # 3. Use the client.models.generate_content method
            # Contents must be a list of parts (or list of strings for simple text)
            response = self.client.models.generate_content(
                model=self.model_id, 
                contents=[prompt] #
            )
            
            # 4. Handle potential blocks or empty candidates
            if not response.candidates:
                return "Error: Gemini response blocked or empty."
            
            return response.text
            
        except Exception as e:
            # Handle runtime errors during the API call (network, API server)
            # You could add logic here to catch specific genai errors for better diagnostics
            return f"Gemini API call failed at runtime: {e}"