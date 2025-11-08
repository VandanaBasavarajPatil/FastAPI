"""add content column to posts table

Revision ID: 6031a009e8db
Revises: 77f291bec66b
Create Date: 2025-11-08 12:19:23.068181

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6031a009e8db'
down_revision: Union[str, Sequence[str], None] = '77f291bec66b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() :
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))    
    pass


def downgrade() :
    op.drop_column('posts', 'content')
    pass
