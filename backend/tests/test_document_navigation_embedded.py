"""Embedded-catalog document navigation when no Knowledge Owner client is bound."""

from __future__ import annotations

import pytest

from app.database.models import Kund, StoredObject
from app.services.document_navigation import source_scope_index
from app.services.knowledge.extractors import ExtractedBlock, ExtractedDocument
from app.services.knowledge.models import KnowledgeDocument, KnowledgeScope
from app.services.knowledge.persistence import persist_segmented_document
from app.services.knowledge.scope import customer_scope
from app.services.knowledge.segmentation import DocumentSegmenter
from app.services.overgraph.owner_runtime import get_owner_runtime
from app.services.overgraph.owner_text_units import resolve_unit
from tests.clause_ssr_fakes import seed_units, unit_vector


@pytest.mark.asyncio
async def test_resolve_unit_reads_embedded_catalog_without_owner_client(
    research_overgraph,
) -> None:
    seed_units(research_overgraph, customer_scope(1), [
        ("tu-embedded", "Embedded passage text.", unit_vector(0), "doc-1", 0),
    ])
    runtime = get_owner_runtime()
    previous = runtime.client
    runtime.client = None
    try:
        unit = await resolve_unit("tu-embedded")
    finally:
        runtime.client = previous
    assert unit is not None
    assert unit.id == "tu-embedded"
    assert "Embedded passage" in unit.text


@pytest.mark.asyncio
async def test_source_scope_index_loads_units_without_owner_client(client_db) -> None:
    _client, factory = client_db
    async with factory() as session:
        kund = Kund(name="scope", slug="scope-embedded", available_modules=["dd"])
        session.add(kund)
        await session.flush()
        session.add(
            StoredObject(
                id="src-embedded",
                customer_id=kund.id,
                workspace_id=None,
                module="dd",
                kind="underlag",
                bucket="scope",
                object_key="file.txt",
                filename="file.txt",
                content_type="text/plain",
                size_bytes=16,
            )
        )
        await session.flush()
        segmented = DocumentSegmenter().segment(
            ExtractedDocument(blocks=[ExtractedBlock(text="First.", locator="page:1")]),
            KnowledgeDocument(
                document_id="doc-embedded",
                provider="supabase",
                external_id="scope/file.txt",
                title="File",
                mime_type="text/plain",
                scope=KnowledgeScope(customer_id=kund.id, module="dd"),
                source_type="uploaded_file",
                canonical_uri="scope/file.txt",
            ),
            content_hash="hash-embedded",
        )
        await persist_segmented_document(
            session,
            customer_id=kund.id,
            source_object_id="src-embedded",
            segmented=segmented,
        )
        await session.commit()
    runtime = get_owner_runtime()
    previous = runtime.client
    runtime.client = None
    try:
        async with factory() as session:
            index = await source_scope_index(session, "src-embedded")
    finally:
        runtime.client = previous
    assert len(index.passages) == len(segmented.text_units)
    assert any("First." in text for _sid, _uid, text in index.passages)