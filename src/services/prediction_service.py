from src.utils.metrics import metrics
import time

async def predict(self, data, mode="fast"):
    start = time.time()

    try:
        cache_key = f"pred:{json.dumps(data)}"

        cached = redis_client.get(cache_key)
        if cached:
            latency = time.time() - start
            metrics.record_request(latency)
            return json.loads(cached)

        strategy = StrategyFactory.get(mode)
        result = await strategy.process(data)

        loop = asyncio.get_event_loop()
        await loop.run_in_executor(self.executor, self._save, data, result)

        redis_client.set(cache_key, json.dumps(result), ex=60)

        latency = time.time() - start
        metrics.record_request(latency)

        return result

    except Exception:
        metrics.record_request(time.time() - start, error=True)
        raise