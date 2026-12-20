from mcp.server import MCPServer
from myapp.models import BlogPage

mcp = MCPServer("Portfolio")

@mcp.tool()
async def recent_post_titles() -> list[str]:
    """List the ten most recent blog post titles."""

    posts = BlogPage.objects.order_by("-created_at")[:10]
    return [post.title async for post in posts]

@mcp.tool()
async def recent_post_contents() -> list[str]:
    """List the ten most recent blog post contents."""
    
    posts = BlogPage.objects.order_by("-created_at")[:10]
    return [post.content async for post in posts]