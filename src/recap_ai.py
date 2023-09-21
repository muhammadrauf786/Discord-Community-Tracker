import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class RecapAI:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate_recap(self, messages):
        if not messages:
            return "No messages to recap today."
            
        if not self.client.api_key:
            return "**Mock Daily Recap:**\n- People said GM.\n- Discussed AI tools.\n- No unresolved questions."
            
        # Compile messages. Limit to save tokens.
        text_block = ""
        for m in messages[-200:]: # Max 200 recent messages
            text_block += f"{m['author']}: {m['content']}\n"
            
        prompt = f"""
        You are a community manager. Based on the following chat logs, generate a "Daily Recap".
        Group similar messages (like "gm") and summarize them briefly.
        Format your response as a clean Markdown message with the following sections:
        
        **Highlights:** (Major discussions)
        **Active Members:** (Who talked the most/provided value)
        **Unresolved Questions:** (Questions that no one answered)
        
        Chat Logs:
        {text_block}
        """
        
        try:
            print("Generating recap via LLM...")
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo-16k",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error generating recap: {e}"
