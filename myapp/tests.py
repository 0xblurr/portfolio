from django.test import TransactionTestCase

from myapp.mcp.tools import store_memory
from myapp.models import Memories


class StoreMemoryTests(TransactionTestCase):
    async def test_saves_memory_from_async_context(self):
        result = await store_memory("Prefers Python", "preference")

        memory = await Memories.objects.aget(title="Prefers Python")
        self.assertEqual(memory.content, "Prefers Python")
        self.assertEqual(memory.category, "preference")
        self.assertEqual(result, f"Memory stored with ID: {memory.uuid}")

    async def test_uses_default_category(self):
        await store_memory("Uses Django")

        memory = await Memories.objects.aget(title="Uses Django")
        self.assertEqual(memory.category, "other")
