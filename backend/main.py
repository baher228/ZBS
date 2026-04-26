from __future__ import annotations

import uvicorn

from app.core.config import settings


import utils.transport
import utils.session
if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=settings.app_debug,
    )
