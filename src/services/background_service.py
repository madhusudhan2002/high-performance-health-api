from concurrent.futures import ThreadPoolExecutor
import time

executor = ThreadPoolExecutor(max_workers=5)


class BackgroundService:

    @staticmethod
    def heavy_task(task_id: int):
        time.sleep(5)

        return {
            "task_id": task_id,
            "status": "completed"
        }