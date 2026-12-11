CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS fragmentos (
  id bigserial PRIMARY KEY,
  contenido text NOT NULL,
  especie text,
  tema text,
  fuente text NOT NULL,
  embedding vector(1024) NOT NULL,
  creado_en timestamptz NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS ix_fragmentos_hnsw
  ON fragmentos USING hnsw (embedding vector_cosine_ops);

CREATE TABLE IF NOT EXISTS usuarios (
  id serial PRIMARY KEY,
  correo text NOT NULL UNIQUE,
  password_hash text NOT NULL,
  rol text NOT NULL CHECK (rol IN ('usuario', 'admin'))
);
