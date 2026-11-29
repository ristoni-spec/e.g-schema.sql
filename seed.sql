-- RevoShop Realistic Sample Dataset

-- Clear existing data
TRUNCATE TABLE order_items, orders, products, categories, users RESTART IDENTITY CASCADE;

-- Categories
INSERT INTO categories (name, slug, description) VALUES
('Electronics', 'electronics', 'Smartphones, laptops, monitors, and modern gadgets'),
('Fashion & Apparel', 'fashion-apparel', 'Men and women wear, activewear, and accessories'),
('Home & Kitchen', 'home-kitchen', 'Cookware, appliances, and home decoration items'),
('Audio & Acoustics', 'audio-acoustics', 'Headphones, earbuds, DACs, and home theater gear'),
('Fitness & Outdoor', 'fitness-outdoor', 'Camping equipment, resistance gear, and travel accessories');

-- Users
INSERT INTO users (full_name, password_hash, email, phone) VALUES
('Budi Santoso', '$2a$12$e8Y1xPzH51XmYqDk6sL2E.3YhJbF10Q9X8aZ4C7K0mP9L2M5O7Q8a', 'budi@mail.com', '+62811223344'),
('Siti Rahma',  '$2a$12$k8Y1xPzH51XmYqDk6sL2E.4YhJbF10Q9X8aZ4C7K0mP9L2M5O7Q8b','siti.rahma@example.com', '+62812345678'),
('Michael Chen',  '$2a$12$m8Y1xPzH51XmYqDk6sL2E.5YhJbF10Q9X8aZ4C7K0mP9L2M5O7Q8c','michael.chen@example.com', '+62813987654'),
('Dewi Lestari', '$2a$12$n8Y1xPzH51XmYqDk6sL2E.6YhJbF10Q9X8aZ4C7K0mP9L2M5O7Q8d','dewi.lestari@example.com',  '+62815556677'),
('Yana Marlina', '$2a$12$o8Y1xPzH51XmYqDk6sL2E.7YhJbF10Q9X8aZ4C7K0mP9L2M5O7Q8e','yana.marlina@example.com',  '+62810000001');

-- Products
INSERT INTO products (category_id, name, sku, description, price, stock_quantity, is_active) VALUES
(1, 'UltraBook Pro 14"', 'ELEC-LPT-001', '14-inch OLED display, 16GB RAM, 512GB NVMe SSD', 14500000.00, 15, TRUE),
(1, 'Wireless Ergonomic Mouse', 'ELEC-MOU-002', 'Dual-mode Bluetooth/2.4G ergonomic vertical mouse', 350000.00, 80, TRUE),
(1, 'Curved Gaming Monitor 27"', 'ELEC-MON-003', '165Hz QHD 1ms FreeSync IPS display panel', 3890000.00, 12, TRUE),
(2, 'Oversized Heavyweight Tee', 'FASH-TEE-001', '240 GSM combed cotton casual relaxed fit shirt', 185000.00, 150, TRUE),
(2, 'Waterproof Commuter Backpack', 'FASH-BAG-002', '20L roll-top water-resistant laptop backpack', 540000.00, 45, TRUE),
(3, 'Pour-Over Gooseneck Kettle', 'HOME-KTL-001', 'Precision 800ml stainless steel electric kettle', 420000.00, 25, TRUE),
(3, 'Cast Iron Skillet 26cm', 'HOME-PAN-002', 'Pre-seasoned heavy-duty cast iron frying skillet', 280000.00, 30, TRUE),
(4, 'Active Noise Cancelling Headphones', 'AUD-ANC-001', 'Over-ear hybrid ANC with 40h battery playback', 1899000.00, 22, TRUE),
(4, 'True Wireless Earbuds Pro', 'AUD-TWS-002', 'IPX5 water-resistant compact in-ear headphones', 650000.00, 60, TRUE),
(5, 'Ultra-Light Trekking Pole Pair', 'FIT-TRK-001', 'Carbon fiber adjustable height hiking poles', 320000.00, 18, TRUE),
(5, 'Gym Duffle Bag 35L', 'FIT-BAG-002', 'Shoe compartment separate gym travel carrier', 295000.00, 5, TRUE),
(1, 'Legacy VGA to HDMI Adapter', 'ELEC-ADP-004', 'Passive converter adapter dongle', 45000.00, 0, FALSE);

-- Orders
INSERT INTO orders (user_id, status, total_amount, payment_method) VALUES
(1, 'paid', 15200000.00,  'Bank Transfer'),
(2,  'paid', 725000.00,  'E-Wallet'),
(3,  'cancelled', 4540000.00,  'Credit Card'),
(4,  'pending', 1899000.00, 'Virtual Account'),
(1,  'pending', 350000.00, 'Virtual Account'),
(2,  'cancelled', 280000.00, 'Credit Card');

-- Order Items
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
-- Order 1: 1 UltraBook + 2 Mice
(1, 1, 1, 14500000.00),
(1, 2, 2, 350000.00),

-- Order 2: 1 Tee + 1 Backpack
(2, 4, 1, 185000.00),
(2, 5, 1, 540000.00),

-- Order 3: 1 Gaming Monitor + 1 TWS
(3, 3, 1, 3890000.00),
(3, 9, 1, 650000.00),

-- Order 4: 1 ANC Headphone
(4, 8, 1, 1899000.00),

-- Order 5: 1 Mouse
(5, 2, 1, 350000.00),

-- Order 6: 1 Cast Iron Skillet
(6, 7, 1, 280000.00);

SELECT * FROM orders ;
SELECT * FROM users ;
SELECT * FROM categories ;
SELECT * FROM products ;