
import asyncio
import logging

from app.services.llm import create_copilot_session

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger(__name__)


async def main() -> None:
    prompt = "What is the capital of France?"

    response = await create_copilot_session(prompt)

    logger.info("Raw response: %r", response)

    data = getattr(response, "data", response)

    logger.info("Response data: %r", data)
    logger.info("Reported model: %r", getattr(data, "model", None))
    logger.info("Content: %r", getattr(data, "content", None))


if __name__ == "__main__":
    asyncio.run(main())
