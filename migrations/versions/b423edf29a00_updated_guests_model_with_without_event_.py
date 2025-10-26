"""Updated guests model with/without event_id

Revision ID: b423edf29a00
Revises: 6c8c5ac671ad
Create Date: 2025-09-17 14:37:05.132969

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b423edf29a00'
down_revision: Union[str, Sequence[str], None] = '6c8c5ac671ad'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    with op.batch_alter_table("guests") as batch_op:
        batch_op.drop_column("notes")
        batch_op.add_column(sa.Column("notes", sa.Text(), nullable=True))

def downgrade():
    with op.batch_alter_table("guests") as batch_op:
        batch_op.drop_column("notes")
        batch_op.add_column(sa.Column("notes", sa.String(length=255), nullable=True))
