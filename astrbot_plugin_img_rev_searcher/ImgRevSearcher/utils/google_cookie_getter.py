import asyncio
from .cookie_manager import GoogleImagesCookieExtractor

class GoogleCookieGetter:
    def __init__(self, use_remote_browser=False, remote_browser_url=None):
        self.extractor = GoogleImagesCookieExtractor(
            remote_addr=remote_browser_url if use_remote_browser else None,
            headless=True
        )

    def get_cookie(self):
        """获取 Google Cookie"""
        try:
            cookie = self.extractor.quick_run()
            if cookie:
                return {'cookie': cookie}
            return None
        except Exception:
            return None

    def close(self):
        """清理资源"""
        if hasattr(self.extractor, 'driver') and self.extractor.driver:
            try:
                self.extractor.driver.quit()
            except Exception:
                pass
