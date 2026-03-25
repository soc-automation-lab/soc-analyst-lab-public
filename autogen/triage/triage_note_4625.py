import asyncio
from autogen_core.models import UserMessage
from autogen_ext.models.ollama import OllamaChatCompletionClient

PROMPT = """
Create a short SOC analyst triage note for this event:

- Event ID: 4625
- Agent: vm-sa-win
- Category: Authentication failure
- Test account: soclab-test
- Environment: Hyper-V SOC analyst lab with Wazuh

Output exactly in this structure:

Summary:
<2 short sentences>

Severity:
<Low/Medium/High> - <1 short reason>

What to verify first:
- <bullet 1>
- <bullet 2>
- <bullet 3>

Possible benign explanation:
- <1 short bullet>

Possible suspicious explanation:
- <1 short bullet>

Recommended next steps:
- <bullet 1>
- <bullet 2>
- <bullet 3>

Be concise. Do not include chain-of-thought.
""".strip()

async def main() -> None:
    client = OllamaChatCompletionClient(model="phi3:mini")
    try:
        response = await client.create(
            [UserMessage(content=PROMPT, source="user")]
        )
        print(response.content)
    finally:
        await client.close()

if __name__ == "__main__":
    asyncio.run(main())
