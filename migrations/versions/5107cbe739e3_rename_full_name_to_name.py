"""Rename full_name to name 

Revision ID: 5107cbe739e3
Revises: f7b6d4746ceb
Create Date: 2025-09-14 15:26:00.718663

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5107cbe739e3'
down_revision: Union[str, Sequence[str], None] = 'f7b6d4746ceb'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Add status column with default='active'
    op.add_column(
        "members",
        sa.Column("status", sa.String(length=20), nullable=False, server_default="active")
    )

def downgrade():
    op.drop_column("members", "status")

