# e.g schema.sql
--# RevoShop Database

--Production-ready relational schema, mock seed dataset, and analytical queries for **RevoShop**, an e-commerce platform.

--## Relational Architecture

--The database model tracks 5 primary entities:

--- **`users`**: Customer profiles.
--- **`categories`**: Product taxonomy and URL slugs.
--- **`products`**: Inventory records, pricing, SKUs, and category references.
--- **`orders`**: Transaction records, fulfillment statuses.
--- **`order_items`**: Transaction line items recording itemized price and quantity.

--# RevoShop Database

--Production-ready relational schema, mock seed dataset, and analytical queries for **RevoShop**, an e-commerce platform.

--## Relational Architecture

--The database model tracks 5 primary entities:

--- **`users`**: Customer profiles.
--- **`categories`**: Product taxonomy and URL slugs.
--- **`products`**: Inventory records, pricing, SKUs, and category references.
--- **`orders`**: Transaction records, fulfillment statuses.
--- **`order_items`**: Transaction line items recording itemized price and quantity.



--# RevoShop Database

--Production-ready relational schema, mock seed dataset, and analytical queries for **RevoShop**, an e-commerce platform.

--## Relational Architecture

--The database model tracks 5 primary entities:

--- **`users`**: Customer profiles.
--- **`categories`**: Product taxonomy and URL slugs.
--- **`products`**: Inventory records, pricing, SKUs, and category references.
--- **`orders`**: Transaction records, fulfillment statuses.
--- **`order_items`**: Transaction line items recording itemized price and quantity.

categories (1) ────< (N) products (1) ────< (N) order_items (N) >──── (1) orders (N) >──── (1) users

---

## Local Setup Guide

### Prerequisites
- [PostgreSQL](https://www.postgresql.org/) 18 or higher 
- Standard PostgreSQL interactive terminal (`psql`)

---

### Running with Local PostgreSQL CLI

1. **Create the database:**
   ```bash
   createdb -U postgres Revoshop

2. execute the schema migrations:
   psql -U postgres -d Revoshop -f schema.sql

3. populate the initial seed data:
   psql -U postgres -d Revoshop -f seed.sql

4. Run sample verification queries:
   psql -U postgres -d Revoshop -f queries.sql