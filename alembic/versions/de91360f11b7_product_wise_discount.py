"""product wise discount

Revision ID: de91360f11b7
Revises: 9563b98003c2
Create Date: 2026-08-02 16:23:35.548162
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "de91360f11b7"
down_revision: Union[str, Sequence[str], None] = "9563b98003c2"
branch_labels = None
depends_on = None


def upgrade() -> None:

    with op.batch_alter_table("bill_items") as batch_op:

        batch_op.add_column(
            sa.Column(
                "discount_percentage",
                sa.Numeric(5, 2),
                nullable=False,
                server_default="0",
            )
        )

        batch_op.add_column(
            sa.Column(
                "discount_amount",
                sa.Numeric(10, 2),
                nullable=False,
                server_default="0",
            )
        )

        batch_op.drop_column("discount")


def downgrade() -> None:

    with op.batch_alter_table("bill_items") as batch_op:

        batch_op.add_column(
            sa.Column(
                "discount",
                sa.Numeric(10, 2),
                nullable=False,
                server_default="0",
            )
        )

        batch_op.drop_column("discount_amount")

        batch_op.drop_column("discount_percentage")