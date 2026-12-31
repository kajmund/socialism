"""Owner-backed TextUnit reads for bounded read paths."""

from __future__ import annotations

import asyncio

from app.services.overgraph.catalogs import require_knowledge
from app.services.overgraph.labels import TEXT_UNIT
from app.services.overgraph.model import GraphRecord, TextUnitView
from app.services.overgraph.owner import OwnerClient
from app.services.overgraph.owner_runtime import get_owner_runtime
from app.services.overgraph.research_owner import load_text_units_via_owner
from app.services.overgraph.views import text_unit_view

PAGE_LIMIT = 1000


def _record(row: dict) -> GraphRecord:
    return GraphRecord(
        key=str(row["key"]), labels=tuple(row.get("labels") or (TEXT_UNIT,)),
        props=dict(row.get("props") or {}), engine_id=row.get("id"),
    )


def _sort_key(row: GraphRecord) -> tuple[int, int, str]:
    return (
        int(row.props.get("section_ordinal") or -1),
        int(row.props.get("ordinal") or 0),
        row.key,
    )


async def load_version_units(
    client: OwnerClient, document_version_id: str,
) -> list[TextUnitView]:
    rows: list[GraphRecord] = []
    cursor: int | None = None
    while True:
        page = await client.query_nodes(
            TEXT_UNIT, props={"document_version_id": document_version_id},
            limit=PAGE_LIMIT, after=cursor,
        )
        rows.extend(_record(row) for row in page["nodes"])
        cursor = page.get("next_cursor")
        if cursor is None:
            break
    rows.sort(key=_sort_key)
    return [text_unit_view(row) for row in rows]


async def load_version_vectors(
    client: OwnerClient, document_version_id: str,
) -> dict[str, list[float]]:
    vectors: dict[str, list[float]] = {}
    cursor: int | None = None
    while True:
        page = await client.query_nodes(
            TEXT_UNIT, props={"document_version_id": document_version_id},
            include_vectors=True, limit=PAGE_LIMIT, after=cursor,
        )
        for row in page["nodes"]:
            vector = row.get("dense_vector")
            if vector:
                vectors[str(row["key"])] = list(vector)
        cursor = page.get("next_cursor")
        if cursor is None:
            break
    return vectors


async def resolve_unit(unit_id: str) -> TextUnitView | None:
    """Load one TextUnit via the Owner or the embedded knowledge catalog."""
    owner = get_owner_runtime().client
    if owner is not None:
        return await get_unit(owner, unit_id)

    def _from_catalog() -> TextUnitView | None:
        row = require_knowledge().get_by_key(TEXT_UNIT, unit_id)
        return text_unit_view(row) if row is not None else None

    return await asyncio.to_thread(_from_catalog)


async def resolve_text_units_by_ids(
    unit_ids: list[str],
) -> list[TextUnitView | None]:
    """Load TextUnits via the Owner or the embedded knowledge catalog."""
    if not unit_ids:
        return []
    owner = get_owner_runtime().client
    if owner is not None:
        return await load_text_units_via_owner(owner, unit_ids)

    def _from_catalog() -> list[TextUnitView | None]:
        catalog = require_knowledge()
        return [
            text_unit_view(row) if (row := catalog.get_by_key(TEXT_UNIT, key)) is not None else None
            for key in unit_ids
        ]

    return await asyncio.to_thread(_from_catalog)


async def get_unit(client: OwnerClient, unit_id: str) -> TextUnitView | None:
    response = await client.read(
        [{"label": TEXT_UNIT, "key": unit_id}], include_vectors=True,
    )
    props = response.get("values", {}).get(f"{TEXT_UNIT}:{unit_id}")
    if props is None:
        return None
    return text_unit_view(GraphRecord(
        key=unit_id, labels=(TEXT_UNIT,), props=dict(props),
        engine_id=response.get("ids", {}).get(f"{TEXT_UNIT}:{unit_id}"),
    ))


async def get_unit_vector(
    client: OwnerClient, unit_id: str,
) -> list[float] | None:
    response = await client.read(
        [{"label": TEXT_UNIT, "key": unit_id}], include_vectors=True,
    )
    return response.get("vectors", {}).get(f"{TEXT_UNIT}:{unit_id}")
