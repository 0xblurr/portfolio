from mcp.server import MCPServer
from myapp.models import BlogPage, Memories
from typing import Annotated, Literal
from pydantic import Field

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


# Personal use for local LLMs

MemoryCategory = Literal[
    "preference",
    "project",
    "tech_stack",
    "personal",
    "workflow",
    "other",
]


@mcp.tool()
async def recent_memories_titles() -> list[str]:
    """List the ten most recent memories titles."""

    memories = Memories.objects.order_by("-created_at")[:10]
    return [memory.title async for memory in memories]

@mcp.tool()
async def recent_memories_contents() -> list[str]:
    """List the ten most recent memories contents."""

    memories = Memories.objects.order_by("-created_at")[:10]
    return [memory.content async for memory in memories]

@mcp.tool()
async def store_memory(
    fact: Annotated[
        str,
        Field(description="A clear, standalone sentence stating the fact or preference to remember (e.g., 'User prefers Python and Django').")
    ],
    category: Annotated[
        MemoryCategory,
        Field(description="Short topic tag such as 'preference', 'project', 'tech_stack', or 'personal'.")
    ] = "other",
) -> str:
    """
    Save a permanent memory about the user to the database.

    WHEN TO USE:
    - Immediately wheneverMy name the user says 'remember this', 'keep in mind', or asks you to remember something.
    - Proactively whenever the user shares important lasting facts, tech stack preferences, project setups, or workflows worth keeping across future chats.

    WHEN NOT TO USE:
    - Do not store temporary questions, one-off debugging errors, or general world knowledge.
    """
    memory = Memories(title=fact, content=fact, category=category)
    await memory.asave()
    return f"Memory stored with ID: {memory.uuid}"

@mcp.tool()
async def get_memories_by_category(
    category: Annotated[
        MemoryCategory,
        Field(description="The category to search. Must be one of: 'preference', 'project', 'tech_stack', 'personal', 'workflow', or 'other'.")
    ]
) -> list[str]:
    """
    List the 10 most recent memory summaries and their UUIDs for a given category.

    WHEN TO USE:
    - At the start of a conversation or whenever you need context on the user's preferences, projects, tech stack, personal details, or workflows.
    - Before calling `get_memory_by_id` or `delete_memory_by_id`, call this tool first to look up the target memory's UUID.

    RETURNS:
    - A list of strings formatted as '<uuid>: <title>' so you can inspect full details or delete outdated entries by UUID.
    """
    memories = Memories.objects.filter(category=category).order_by("-created_at")[:10]
    # Include memory.uuid so the model actually has an ID to pass to the other two tools
    return [f"{memory.uuid}: {memory.title}" async for memory in memories]


@mcp.tool()
async def get_memory_by_id(
    memory_id: Annotated[
        str,
        Field(description="The exact UUID string of the memory (obtained from `get_memories_by_category`).")
    ]
) -> str:
    """
    Retrieve the full title and detailed content of a single memory using its UUID.

    WHEN TO USE:
    - After calling `get_memories_by_category`, when a memory's title looks relevant and you need its full details to answer accurately.
    - Never guess or invent a UUID; always retrieve it from `get_memories_by_category` first.
    """
    try:
        memory = await Memories.objects.aget(uuid=memory_id)
        return f"Memory ({memory.uuid}): {memory.title} - {memory.content}"
    except Memories.DoesNotExist:
        return "Memory not found."


@mcp.tool()
async def delete_memory_by_id(
    memory_id: Annotated[
        str,
        Field(description="The exact UUID string of the memory to permanently remove (obtained from `get_memories_by_category`).")
    ]
) -> str:
    """
    Permanently delete a saved memory from the database by its UUID.

    WHEN TO USE:
    - Whenever the user asks to forget, remove, or delete a specific fact or preference.
    - When replacing an outdated or contradicted memory with a newer one (look up the old UUID via `get_memories_by_category`, delete it, then store the updated memory).
    - Never guess a UUID; look it up first. Check dates to ensure you're deleting the correct memory.
    - Confirm with the user if necessary before deletion to avoid accidental loss of important memories.
    """
    try:
        memory = await Memories.objects.aget(uuid=memory_id)
        await memory.adelete()
        return f"Memory {memory_id} deleted successfully."
    except Memories.DoesNotExist:
        return "Memory not found."
