"""updated the guest model 

Revision ID: d726e530053a
Revises: 5107cbe739e3
Create Date: 2025-09-17 14:12:16.547286

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic
revision: str = 'd726e530053a'
down_revision: Union[str, None] = '5107cbe739e3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # First drop old columns
    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.drop_column("event_id")
        batch_op.drop_column("full_name")

    # Add new columns one by one (to avoid SQLite circular dependency issue)
    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.add_column(sa.Column("name", sa.String(length=120), nullable=False))

    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.add_column(sa.Column("email", sa.String(length=120), nullable=True))

    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.add_column(sa.Column("visit_date", sa.Date(), nullable=True))

    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.add_column(sa.Column("notes", sa.String(length=255), nullable=True))


def downgrade():
    # Drop the new columns in reverse order
    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.drop_column("notes")

    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.drop_column("visit_date")

    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.drop_column("email")

    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.drop_column("name")

    # Re-add the old columns
    with op.batch_alter_table("guests", schema=None) as batch_op:
        batch_op.add_column(sa.Column("event_id", sa.Integer(), nullable=False))
        batch_op.add_column(sa.Column("full_name", sa.String(length=120), nullable=False))
