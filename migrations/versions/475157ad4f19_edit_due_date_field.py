"""edit due_date field

Revision ID: 475157ad4f19
Revises: 34f38a9f3797
Create Date: 2026-12-13 16:32:43.882670

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '475157ad4f19'
down_revision: Union[str, Sequence[str], None] = '34f38a9f3797'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table("tasks") as batch_op:
        batch_op.alter_column(
            "due_date",
            existing_type=sa.String(),
            type_=sa.Date(),
            existing_nullable=True
        )


def downgrade() -> None:
    with op.batch_alter_table("tasks") as batch_op:
        batch_op.alter_column(
            "due_date",
            existing_type=sa.Date(),
            type_=sa.String(),
            existing_nullable=True
        )
