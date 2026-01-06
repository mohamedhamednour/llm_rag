"""add_embedding_index

Revision ID: 816dcc56844d
Revises: cbec2a624f26
Create Date: 2026-01-06 14:51:25.563858

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '816dcc56844d'
down_revision: Union[str, Sequence[str], None] = 'cbec2a624f26'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
