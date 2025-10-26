"""Updated guests model with/without event_id

Revision ID: 6c8c5ac671ad
Revises: d726e530053a
Create Date: 2025-09-17 14:25:24.712386

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6c8c5ac671ad'
down_revision: Union[str, Sequence[str], None] = 'd726e530053a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.alter_column("visit_date", existing_type=sa.String(length=50), nullable=False)

def downgrade():
    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.alter_column("visit_date", existing_type=sa.String(length=50), nullable=True)
