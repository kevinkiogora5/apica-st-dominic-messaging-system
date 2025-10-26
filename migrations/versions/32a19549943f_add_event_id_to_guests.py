"""Add event_id to guests

Revision ID: 32a19549943f
Revises: b423edf29a00
Create Date: 2025-09-19 13:41:32.647630
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '32a19549943f'
down_revision: Union[str, Sequence[str], None] = 'b423edf29a00'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Create new table
    op.create_table(
        'message_templates',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=150), nullable=False),
        sa.Column('subject', sa.String(length=255), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('category', sa.String(length=100), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )

    # Use batch mode for guests table
    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.add_column(sa.Column("event_id", sa.Integer(), nullable=True))
        batch_op.create_foreign_key("fk_guests_event", "events", ["event_id"], ["id"])


def downgrade() -> None:
    """Downgrade schema."""
    # Drop FK and column in batch mode
    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.drop_constraint("fk_guests_event", type_="foreignkey")
        batch_op.drop_column("event_id")

    op.drop_table('message_templates')
