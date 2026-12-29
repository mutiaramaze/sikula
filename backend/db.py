import psycopg
import streamlit as st
from psycopg.rows import dict_row


def get_conn():
    """Buka koneksi ke PostgreSQL. Alamatnya ada di .streamlit/secrets.toml."""
    return psycopg.connect(st.secrets["database_url"], row_factory=dict_row)
