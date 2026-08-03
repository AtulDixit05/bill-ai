"""make customer fields nullable

Revision ID: 9563b98003c2
Revises: 8e950518514e
Create Date: 2026-08-02 15:36:51.797045

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "9563b98003c2"
down_revision: Union[str, Sequence[str], None] = "8e950518514e"
branch_labels = None
depends_on = None


def upgrade() -> None:

    with op.batch_alter_table("customers") as batch_op:

        batch_op.alter_column(
            "name",
            existing_type=sa.String(100),
            nullable=True,
        )

        batch_op.alter_column(
            "mobile_number",
            existing_type=sa.String(15),
            nullable=True,
        )


def downgrade() -> None:

    with op.batch_alter_table("customers") as batch_op:

        batch_op.alter_column(
            "mobile_number",
            existing_type=sa.String(15),
            nullable=False,
        )

        batch_op.alter_column(
            "name",
            existing_type=sa.String(100),
            nullable=False,
        )