"""remove bill discount

Revision ID: f51d759546c8
Revises: de91360f11b7
Create Date: 2026-08-02 16:31:37.999031
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "f51d759546c8"
down_revision: Union[str, Sequence[str], None] = "de91360f11b7"
branch_labels = None
depends_on = None


def upgrade() -> None:

    with op.batch_alter_table("bills") as batch_op:

        batch_op.drop_column("discount")


def downgrade() -> None:

    with op.batch_alter_table("bills") as batch_op:

        batch_op.add_column(
            sa.Column(
                "discount",
                sa.Numeric(10, 2),
                nullable=False,
                server_default="0",
            )
        )