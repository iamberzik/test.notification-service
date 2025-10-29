"""Init

Revision ID: 00ad6e44e0a3
Revises: 
Create Date: 2025-10-29 01:13:51.721855

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '00ad6e44e0a3'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('notifications',
        sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
        sa.Column('type', sa.Enum('EMAIL', 'SMS', 'PUSH', name='notificationtype'), nullable=False),
        sa.Column('message', sa.Text(), nullable=False),
        sa.Column('destination', sa.String(length=255), nullable=False),
        sa.Column('sent_at', sa.DateTime(timezone=True), server_default=sa.text('now()')),
        sa.Column('is_failed', sa.Boolean(), server_default=sa.text('false')),
        sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('notifications')
