import os
import functools
from datetime import datetime

def capture_screenshot_on_fail(test_func):

    @functools.wraps(test_func)
    def wrapper(self, driver, *args, **kwargs):
        try:
            return test_func(self, driver, *args, **kwargs)
        except Exception as e:
            os.makedirs("output/screenshots", exist_ok=True)
            file_name = f"output/screenshots/{test_func.__name__}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            driver.save_screenshot(file_name)
            raise e

    return wrapper