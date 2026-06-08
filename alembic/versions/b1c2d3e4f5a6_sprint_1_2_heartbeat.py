"""sprint 1.2 heartbeat tables

Revision ID: b1c2d3e4f5a6
Revises: ed340c2d0896
Create Date: 2026-06-08
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import UUID, JSONB

revision = 'b1c2d3e4f5a6'
down_revision = 'ed340c2d0896'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        'heartbeat_runs',
        sa.Column('id', UUID(as_uuid=True), primary_key=True),
        sa.Column('agent_id', UUID(as_uuid=True), sa.ForeignKey('agents.id'), nullable=False),
        sa.Column('issue_id', UUID(as_uuid=True), sa.ForeignKey('issues.id'), nullable=True),
        sa.Column('status', sa.String(20), nullable=False, server_default='pending'),
        sa.Column('output', sa.String(50), nullable=True),
        sa.Column('total_cost_cents', sa.Integer, nullable=False, server_default='0'),
        sa.Column('error', sa.Text, nullable=True),
        sa.Column('started_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column('completed_at', sa.DateTime(timezone=True), nullable=True),
    )

    op.create_table(
        'agent_wakeup_requests',
        sa.Column('id', UUID(as_uuid=True), primary_key=True),
        sa.Column('agent_id', UUID(as_uuid=True), sa.ForeignKey('agents.id'), nullable=False),
        sa.Column('reason', sa.String(50), nullable=False),
        sa.Column('status', sa.String(20), nullable=False, server_default='queued'),
        sa.Column('scheduled_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column('picked_up_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('run_id', UUID(as_uuid=True), sa.ForeignKey('heartbeat_runs.id'), nullable=True),
    )

    op.create_table(
        'agent_runtime_state',
        sa.Column('agent_id', UUID(as_uuid=True), sa.ForeignKey('agents.id'), primary_key=True),
        sa.Column('last_run_id', UUID(as_uuid=True), sa.ForeignKey('heartbeat_runs.id'), nullable=True),
        sa.Column('last_heartbeat_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('session_blob', JSONB, nullable=False, server_default='{}'),
    )

    op.create_table(
        'activity_log',
        sa.Column('id', UUID(as_uuid=True), primary_key=True),
        sa.Column('actor_type', sa.String(20), nullable=False),
        sa.Column('actor_id', UUID(as_uuid=True), nullable=True),
        sa.Column('action', sa.String(100), nullable=False),
        sa.Column('target_type', sa.String(50), nullable=True),
        sa.Column('target_id', UUID(as_uuid=True), nullable=True),
        sa.Column('payload', JSONB, nullable=False, server_default='{}'),
        sa.Column('occurred_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
    )


def downgrade() -> None:
    op.drop_table('activity_log')
    op.drop_table('agent_runtime_state')
    op.drop_table('agent_wakeup_requests')
    op.drop_table('heartbeat_runs')
