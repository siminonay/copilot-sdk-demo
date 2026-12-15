
from copilot import CopilotClient

from app.core.config import settings


async def create_copilot_session(
    prompt: str,
    model: str = "mai-code-2-flash",
    system_message: str = "You are a helpful assistant.",
    timeout_seconds: int = 120,
    streaming: bool = True
):
    """
    Create a Copilot session and send a prompt.
    """

    async with CopilotClient(
        log_level="error",
        github_token=settings.github_token or None,
    ) as client:
        session = await client.create_session(
            model=model,
            system_message={
                "mode": "replace",
                "content": system_message,
            },
            streaming=streaming,
            infinite_sessions={"enabled": False},
        )

        response = await session.send_and_wait(
            prompt,
            timeout=timeout_seconds,
        )

        return response
