"""Kund document purge must remove tenant Knowledge Owner catalogs too."""

from __future__ import annotations

from app.services.document_qa.labels import CANONICAL_DOCUMENT
from app.services.document_qa.owner_ingest import persist_document_units
from app.services.knowledge.scope import customer_scope
from app.services.kund_dokument import _purge_tenant_owner_documents
from app.services.overgraph.model import TextUnitWrite
from app.services.overgraph.owner_graph import read_nodes


def _unit(document_id: str) -> TextUnitWrite:
    return TextUnitWrite(
        unit_id=f"{document_id}-unit",
        scope=customer_scope(1),
        document_id=document_id,
        document_version_id=f"{document_id}-ver",
        text="sekretess",
        content_hash="hash",
        ordinal=0,
        embedding=(1.0, 0.0, 0.0, 0.0),
    )


async def test_purge_removes_documents_from_tenant_owner_catalog(tenant_owners):
    client = await tenant_owners(1)
    await persist_document_units(client, document_id="doc-purge", units=(_unit("doc-purge"),))
    response = await read_nodes(client, [(CANONICAL_DOCUMENT, "doc-purge")])
    assert response["values"][f"{CANONICAL_DOCUMENT}:doc-purge"] is not None

    await _purge_tenant_owner_documents(1, ["doc-purge"])

    response = await read_nodes(client, [(CANONICAL_DOCUMENT, "doc-purge")])
    assert response["values"].get(f"{CANONICAL_DOCUMENT}:doc-purge") is None