"""Graph workspace references when no Knowledge Owner client is bound."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.pool import StaticPool

from app.database.base import Base
from app.database.models import CanonicalDocumentRecord, DocumentVersionRecord, Kund, UserAccount
from app.database.workspace_models import VoiceWorkspace
from app.services.knowledge.scope import shared_scope
from app.services.overgraph.owner_runtime import get_owner_runtime
from app.services.workspace.service import create_workspace
from app.services.workspace.sources import citation, read_reference
from tests.clause_ssr_fakes import seed_units, unit_vector

NOW = datetime.now(UTC)


@pytest.mark.asyncio
async def test_read_graph_reference_without_owner_client(research_overgraph) -> None:
    seed_units(
        research_overgraph,
        shared_scope(),
        [("tu-ws-graph", "Workspace graph passage.", unit_vector(0), "doc-1", 0)],
    )
    engine = create_async_engine("sqlite+aiosqlite://", poolclass=StaticPool)
    factory = async_sessionmaker(engine, expire_on_commit=False)
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    async with factory() as session:
        session.add(Kund(id=1, name="Embedded", slug="ws-graph-embedded", available_modules=["dd"]))
        await session.flush()
        user = UserAccount(id="user-embedded", email="user@test", role="user", kund_id=1)
        session.add(user)
        await session.flush()
        workspace = await create_workspace(session, user, title="Canvas", module="dd")
        session.add(
            CanonicalDocumentRecord(
                id="doc-1",
                canonical_uri="https://example.test/doc",
                title="Doc",
                source_type="swedish_preparatory_works",
                scope_type="shared",
                scope_key="shared",
                customer_id=None,
            )
        )
        await session.flush()
        version = DocumentVersionRecord(
            id="ver-1",
            document_id="doc-1",
            mime_type="text/plain",
            content_hash="version-hash",
            ingested_at=NOW,
            scope_type="shared",
            scope_key="shared",
            customer_id=None,
        )
        session.add(version)
        await session.flush()
        ref = await citation(
            session,
            workspace,
            kind="graph",
            source_id=version.id,
            version=version.content_hash,
            anchor={"anchor_type": "text", "locator": "p1", "exact_text": "passage", "rects": []},
            snapshot={
                "title": "Doc",
                "excerpt": "passage",
                "supporting_text_unit_ids": ["tu-ws-graph"],
                "visibility": "shared",
            },
        )
        await session.commit()
        ref_id = ref.id

    runtime = get_owner_runtime()
    previous = runtime.client
    runtime.client = None
    try:
        async with factory() as session:
            workspace = await session.get(VoiceWorkspace, workspace.id)
            result = await read_reference(session, workspace, ref_id)
    finally:
        runtime.client = previous

    assert result["stale"] is False
    assert result["source_id"] == "ver-1"