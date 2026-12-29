CREATE TABLE orders (
    id          bigserial PRIMARY KEY,
    customer_id bigint NOT NULL,
    state       text NOT NULL DEFAULT 'new'
);
