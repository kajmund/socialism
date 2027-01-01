"""Question lineage SQL must commit before Owner decomposition facts."""

from __future__ import annotations

import pytest

from app.database.models import KnowledgeQuestionRow
from app.services.knowledge.scope import customer_scope
from app.services.research.question_iteration import (
    materialize_pending_lineage_edges,
    record_question_lineage,
)


@pytest.mark.asyncio
async def test_lineage_commits_sql_before_owner_write(
    client_db,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _client, factory = client_db
    order: list[str] = []
    async with factory() as session:
        scope = customer_scope(1)
        parent = KnowledgeQuestionRow(
            id="parent-order",
            namespace="customer:1",
            identity_key="parent-key",
            normalized_text="parent",
            display_text="Parent?",
            scope_type=scope.scope_type,
            scope_key=scope.scope_key,
            customer_id=1,
            visibility="tenant",
        )
        child = KnowledgeQuestionRow(
            id="child-order",
            namespace="customer:1",
            identity_key="child-key",
            normalized_text="child",
            display_text="Child?",
            scope_type=scope.scope_type,
            scope_key=scope.scope_key,
            customer_id=1,
            visibility="tenant",
        )
        session.add_all([parent, child])
        await session.flush()

        real_commit = session.commit

        async def tracked_commit() -> None:
            order.append("sql_commit")
            await real_commit()

        async def tracked_link(*_args, **_kwargs) -> None:
            order.append("owner_write")

        monkeypatch.setattr(session, "commit", tracked_commit)
        monkeypatch.setattr(
            "app.services.graph_v2.questions.link_decomposition",
            tracked_link,
        )

        pending = []
        edge = await record_question_lineage(
            session,
            parent_question_id=parent.id,
            child_question_id=child.id,
            why_needed="gap",
            pending_owner=pending,
        )
        assert edge is not None and edge.pending_owner_write
        assert order == []
        await session.commit()
        await materialize_pending_lineage_edges(session, pending)

    assert order == ["sql_commit", "owner_write"]