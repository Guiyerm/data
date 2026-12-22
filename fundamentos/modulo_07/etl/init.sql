-- Se ejecuta solo al inicializar un volumen nuevo.
CREATE TABLE IF NOT EXISTS pedidos (
    id_pedido TEXT PRIMARY KEY,
    fecha TEXT NOT NULL,
    centavos BIGINT NOT NULL CHECK (centavos > 0)
);
