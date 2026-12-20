import os

from django.core.asgi import get_asgi_application
from mcp.server.transport_security import TransportSecuritySettings

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "portfolio.settings")
django_app = get_asgi_application()

from myapp.mcp.tools import mcp

security = TransportSecuritySettings(
    allowed_hosts=[
        "zheidemann.dev",
        "www.zheidemann.dev",
        "portfolio-xm03.onrender.com",
        "portfolio-pr-9-uq8m.onrender.com",
        "localhost:*",
        "127.0.0.1:*",
    ],
    allowed_origins=[],
)
mcp_app = mcp.streamable_http_app(
    transport_security=security,
    stateless_http=True,
)

async def application(scope, receive, send):
    if scope["type"] == "lifespan":
        await mcp_app(scope, receive, send)
    elif scope["type"] == "http" and scope["path"] == "/mcp":
        await mcp_app(scope, receive, send)
    else:
        await django_app(scope, receive, send)