# app/core/middleware.py

import uuid
import logging
from typing import Callable

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response


logger = logging.getLogger("request_middleware")


class RequestContextMiddleware(BaseHTTPMiddleware):
    """
    Middleware that injects request tracing context.

    Adds:
        - request_id
        - trace_id
    """

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        request_id = str(uuid.uuid4())
        trace_id = request.headers.get("x-trace-id", request_id)

        # Store in request state
        request.state.request_id = request_id
        request.state.trace_id = trace_id

        logger.info(
            "request_started",
            extra={
                "request_id": request_id,
                "trace_id": trace_id,
                "path": request.url.path,
                "method": request.method,
            },
        )

        try:
            response = await call_next(request)

        except Exception as exc:
            logger.exception(
                "request_failed",
                extra={
                    "request_id": request_id,
                    "trace_id": trace_id,
                    "error": str(exc),
                },
            )
            raise

        response.headers["X-Request-ID"] = request_id

        logger.info(
            "request_completed",
            extra={
                "request_id": request_id,
                "trace_id": trace_id,
                "status_code": response.status_code,
            },
        )

        return response