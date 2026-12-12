# Historical source artifact
# Source: extracted_chats/PEIS Implementation Questions_69dc32c7-52b4-83e8-a9aa-04ba78538c79.md, lines 5954-6066
# Full gateway main replacement.

from __future__ import annotations

import sys

import uvicorn

from peis.runtime.gateway.api import app
from peis.runtime.gateway.config import (
    GatewayConfigError,
    build_gateway_startup_error_message,
    load_gateway_config,
)


def run() -> None:
    """
    Canonical gateway service entrypoint.

    This is the only runtime launcher for the PEIS gateway.
    It loads authoritative config and starts the FastAPI app.
    """
    try:
        config = load_gateway_config()
    except GatewayConfigError as exc:
        raise SystemExit(build_gateway_startup_error_message(exc)) from exc

    uvicorn.run(
        app,
        host=config.host,
        port=config.port,
        log_level="info",
    )


if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        raise SystemExit(130)
