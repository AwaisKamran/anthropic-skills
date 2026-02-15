from anthropic import Anthropic
import dotenv
import os

dotenv.load_dotenv()

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

response = client.beta.messages.create(
    model="claude-sonnet-4-5-20250929",
    max_tokens=4096,
    betas=["code-execution-2025-08-25", "skills-2025-10-02"],
    container={
        "skills": [
            {
                "type": "custom",
                "skill_id": "skill_013M1X6enBC4YCdHP5red7xZ",
                "version": "latest"
            }
        ]
    },
    messages=[
        {
            "role": "user",
            "content": "Please fix the grammar in this sentence:\n\nThs sentnce has erors."
        }
    ],
    tools=[{"type": "code_execution_20250825", "name": "code_execution"}]
)

print(response.content)
