-- COMBINING WHERE,ORDER BY and LIMIT
-- mencari 3 top produk termahal di kategori elektonik yang tersedia di inventori stock
SELECT
p.id,
p.sku,
p.name AS product_name,
c.name AS category_name,
p.price,
p.stock_quantity
FROM products p
JOIN categories c ON p.category_id = c.id
WHERE p.is_active = TRUE
AND c.name = 'Electronics' AND p.stock_quantity > 0
ORDER BY p.price DESC
LIMIT 3;