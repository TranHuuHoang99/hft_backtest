import asyncio

async def job(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"{name} done"

async def main() -> None:
    results = await asyncio.gather(
        job("A", 0.2),
        job("B", 0.1),
    )
    print(results)

if __name__ == "__main__":
    asyncio.run(main())