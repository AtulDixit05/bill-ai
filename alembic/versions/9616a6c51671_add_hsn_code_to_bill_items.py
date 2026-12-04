
"""add hsn_code to bill_items

Revision ID: 9616a6c51671
Revises: 447658f6d1d9
Create Date: 2026-11-21 10:34:38.728398
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "9616a6c51671"
down_revision: Union[str, Sequence[str], None] = "447658f6d1d9"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add HSN code to bill items."""
    op.add_column(
        "bill_items",
        sa.Column("hsn_code", sa.String(length=30), nullable=True),
    )


def downgrade() -> None:
    """Remove HSN code from bill items."""
    op.drop_column("bill_items", "hsn_code")
