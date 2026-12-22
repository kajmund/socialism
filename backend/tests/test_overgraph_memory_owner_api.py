"""Admin overgraph routes when the memory catalog is owner-owned."""

from __future__ import annotations

import tempfile
from pathlib import Path
from types import SimpleNamespace

import pytest

from app.api import overgraph as overgraph_api
from app.services.overgraph.catalogs import open_catalog, set_runtime
from app.services.overgraph.owner import OvergraphOwner, OwnerClient
from app.services.overgraph.owner_registry import OwnerRegistry, OwnerRoute


@pytest.fixture
async def memory_owner_overgraph_env(monkeypatch):
    import app.services.overgraph.owner_registry as owner_registry_module
    import app.services.overgraph.owner_runtime as owner_runtime_module

    root = Path(tempfile.mkdtemp(prefix="memory-owner-api-"))
    dimension = 4
    knowledge_catalog = open_catalog(root / "knowledge", kind="knowledge", dimension=dimension)
    mem_catalog = open_catalog(root / "memory", kind="memory", dimension=dimension)
    mem_owner = OvergraphOwner(
        root / "memory-owner",
        dimension=dimension,
        socket_path=root / "memory.sock",
        catalog=mem_catalog,
    )
    await mem_owner.start()
    knowledge_owner = OvergraphOwner(
        root / "knowledge-owner",
        dimension=dimension,
        socket_path=root / "knowledge.sock",
        catalog=knowledge_catalog,
    )
    await knowledge_owner.start()
    registry = OwnerRegistry()
    monkeypatch.setattr(owner_registry_module, "_registry", registry)
    await registry.connect([OwnerRoute(kind="memory", socket_path=mem_owner.socket_path)])
    set_runtime(SimpleNamespace(knowledge=knowledge_catalog, memory=None))
    knowledge_client = OwnerClient(knowledge_owner.socket_path)
    await knowledge_client.health()
    monkeypatch.setattr(
        owner_runtime_module,
        "_runtime",
        SimpleNamespace(client=knowledge_client, status={"connected": True}),
    )
    try:
        yield
    finally:
        await knowledge_owner.close()
        await mem_owner.close()
        knowledge_catalog.close()


async def test_catalog_list_with_memory_owner_does_not_crash(memory_owner_overgraph_env):
    result = await overgraph_api.overgraph_catalogs()
    kinds = {item["kind"]: item for item in result["catalogs"]}
    assert kinds["knowledge"]["access"] == "owner"
    assert kinds["memory"]["access"] == "owner"