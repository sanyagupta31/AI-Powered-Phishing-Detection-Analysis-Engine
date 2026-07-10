import os
from google import genai


class LLMEngine:
    def __init__(self):
        self.client = None
        self.fallback_mode = False

    def load_model(self):
        """Initializes the Google GenAI Client using API Key"""
        print("Connecting to Gemini Cloud Engine...")
        # Production Best Practice: Fetch API key safely from environment variables
        api_key = os.getenv("GEMINI_API_KEY")
        
        if not api_key:
            print("API Key missing! Entering fallback mode.")
            self.fallback_mode = True
            return
            
        try:
            # Using the official standard google-genai SDK
            self.client = genai.Client(api_key=api_key)
            print("Successfully connected to Gemini Cloud API.")
        except Exception as e:
            print(f"Connection failed: {e}")
            self.fallback_mode = True

    def generate(self, prompt: str, max_new_tokens: int = 128):
        if self.client is None and not self.fallback_mode:
            self.load_model()

        if self.fallback_mode:
            return f"Fallback mode active. Unable to process prompt: {prompt[:50]}"

        system_instruction = (
            "You are a strict Cyber Security Analyst. "
            "Analyze the given email and return exactly in this format:\n"
            "Classification: [SPAM, PHISHING, or SAFE]\n"
            "Reason: (A tight 1-line explanation)"
        )

        try:
            # Calling the lightning-fast gemini-2.5-flash model
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
                config=genai.types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.1, # Keep it strictly deterministic
                    max_output_tokens=max_new_tokens
                )
            )
            return response.text.strip()
        except Exception as e:
            return f"Cloud API Execution Error: {str(e)}"

llm_engine = LLMEngine()