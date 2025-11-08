"""add user table

Revision ID: 7093e90c38dc
Revises: 6031a009e8db
Create Date: 2025-11-08 12:25:58.018944

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7093e90c38dc'
down_revision: Union[str, Sequence[str], None] = '6031a009e8db'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() :
    op.create_table(
        'users',
        sa.Column('id', sa.Integer, primary_key=True, nullable=False),
        sa.Column('email', sa.String, nullable=False, unique=True),
        sa.Column('password', sa.String, nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), nullable=False, server_default=sa.text('now()'))
    )   
    pass


def downgrade():
    op.drop_table('users')
    pass
