
"""Adicionar coluna url à tabela fotos_relatorio

Revision ID: add_url_to_fotos
Revises: fe8e8e8ec755
Create Date: 2025-11-02 03:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'add_url_to_fotos'
down_revision = 'fe8e8e8ec755'
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Adicionar coluna url à tabela fotos_relatorio se não existir
    conn = op.get_bind()
    inspector = sa.inspect(conn)
    fotos_columns = [col['name'] for col in inspector.get_columns('fotos_relatorio')]
    
    with op.batch_alter_table('fotos_relatorio', schema=None) as batch_op:
        if 'url' not in fotos_columns:
            batch_op.add_column(sa.Column('url', sa.Text(), nullable=True))


def downgrade() -> None:
    # Remover coluna url da tabela fotos_relatorio
    with op.batch_alter_table('fotos_relatorio', schema=None) as batch_op:
        batch_op.drop_column('url')
