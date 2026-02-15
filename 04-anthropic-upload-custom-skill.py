import anthropic
import dotenv
import os

dotenv.load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# Upload files with directory structure (top-level dir + SKILL.md at root)
skill = client.beta.skills.create(
    display_title="Spell Checker",
    files=[
        (
            "spell-checker/SKILL.md",
            open("spell-checker/SKILL.md", "rb"),
            "text/markdown",
        ),
        (
            "spell-checker/scripts/checker.py",
            open("spell-checker/scripts/checker.py", "rb"),
            "text/x-python",
        ),
    ],
    betas=["skills-2025-10-02"],
)

print(f"Created skill: {skill.id}")
print(f"Latest version: {skill.latest_version}")
