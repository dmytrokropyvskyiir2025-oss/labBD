CREATE DATABASE IF NOT EXISTS airbnb
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_unicode_ci;
USE airbnb;

DROP TABLE IF EXISTS reviews;
DROP TABLE IF EXISTS payouts;
DROP TABLE IF EXISTS payments;
DROP TABLE IF EXISTS booking_requests;
DROP TABLE IF EXISTS property_photos;
DROP TABLE IF EXISTS property_amenities;
DROP TABLE IF EXISTS properties;
DROP TABLE IF EXISTS amenities;
DROP TABLE IF EXISTS property_types;
DROP TABLE IF EXISTS user_accounts;
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS cities;
DROP TABLE IF EXISTS countries;

CREATE TABLE countries (
  country_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
  iso_code   CHAR(2)      NOT NULL,
  name       VARCHAR(100) NOT NULL,
  PRIMARY KEY (country_id),
  UNIQUE KEY uq_countries_iso  (iso_code),
  UNIQUE KEY uq_countries_name (name)
) ENGINE=InnoDB;

CREATE TABLE cities (
  city_id    INT UNSIGNED NOT NULL AUTO_INCREMENT,
  country_id INT UNSIGNED NOT NULL,
  name       VARCHAR(100) NOT NULL,
  PRIMARY KEY (city_id),
  UNIQUE KEY uq_cities_country_name (country_id, name),
  CONSTRAINT fk_cities_country FOREIGN KEY (country_id)
    REFERENCES countries (country_id) ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

CREATE TABLE users (
  user_id       INT UNSIGNED NOT NULL AUTO_INCREMENT,
  email         VARCHAR(255) NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  first_name    VARCHAR(100) NOT NULL,
  last_name     VARCHAR(100) NOT NULL,
  phone         VARCHAR(20)  NULL,
  date_of_birth DATE         NULL,
  country_id    INT UNSIGNED NULL,
  created_at    DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (user_id),
  UNIQUE KEY uq_users_email (email),
  KEY idx_users_name (last_name, first_name),
  CONSTRAINT fk_users_country FOREIGN KEY (country_id)
    REFERENCES countries (country_id) ON UPDATE CASCADE ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE user_accounts (
  account_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id    INT UNSIGNED NOT NULL,
  iban       VARCHAR(34)  NOT NULL,
  bank_name  VARCHAR(100) NOT NULL,
  currency   CHAR(3)      NOT NULL DEFAULT 'USD',
  PRIMARY KEY (account_id),
  UNIQUE KEY uq_user_accounts_iban (iban),
  CONSTRAINT fk_user_accounts_user FOREIGN KEY (user_id)
    REFERENCES users (user_id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE property_types (
  type_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
  name    VARCHAR(50)  NOT NULL,
  PRIMARY KEY (type_id),
  UNIQUE KEY uq_property_types_name (name)
) ENGINE=InnoDB;

CREATE TABLE amenities (
  amenity_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
  name       VARCHAR(80)  NOT NULL,
  PRIMARY KEY (amenity_id),
  UNIQUE KEY uq_amenities_name (name)
) ENGINE=InnoDB;

CREATE TABLE properties (
  property_id     INT UNSIGNED  NOT NULL AUTO_INCREMENT,
  host_id         INT UNSIGNED  NOT NULL,
  type_id         INT UNSIGNED  NOT NULL,
  city_id         INT UNSIGNED  NOT NULL,
  title           VARCHAR(150)  NOT NULL,
  description     TEXT          NULL,
  address         VARCHAR(200)  NOT NULL,
  price_per_night DECIMAL(10,2) NOT NULL,
  max_guests      TINYINT UNSIGNED NOT NULL,
  bedrooms        TINYINT UNSIGNED NOT NULL DEFAULT 1,
  bathrooms       TINYINT UNSIGNED NOT NULL DEFAULT 1,
  is_active       BOOLEAN       NOT NULL DEFAULT TRUE,
  created_at      DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (property_id),
  UNIQUE KEY uq_properties_host_title (host_id, title),
  KEY idx_properties_city_price (city_id, price_per_night),
  KEY idx_properties_type (type_id),
  CONSTRAINT fk_properties_host FOREIGN KEY (host_id)
    REFERENCES users (user_id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_properties_type FOREIGN KEY (type_id)
    REFERENCES property_types (type_id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_properties_city FOREIGN KEY (city_id)
    REFERENCES cities (city_id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT chk_properties_price  CHECK (price_per_night > 0),
  CONSTRAINT chk_properties_guests CHECK (max_guests > 0)
) ENGINE=InnoDB;

CREATE TABLE property_amenities (
  property_id INT UNSIGNED NOT NULL,
  amenity_id  INT UNSIGNED NOT NULL,
  PRIMARY KEY (property_id, amenity_id),
  CONSTRAINT fk_pa_property FOREIGN KEY (property_id)
    REFERENCES properties (property_id) ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT fk_pa_amenity FOREIGN KEY (amenity_id)
    REFERENCES amenities (amenity_id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE property_photos (
  photo_id    INT UNSIGNED NOT NULL AUTO_INCREMENT,
  property_id INT UNSIGNED NOT NULL,
  url         VARCHAR(255) NOT NULL,
  caption     VARCHAR(150) NULL,
  sort_order  TINYINT UNSIGNED NOT NULL DEFAULT 1,
  is_cover    BOOLEAN      NOT NULL DEFAULT FALSE,
  PRIMARY KEY (photo_id),
  KEY idx_photos_property (property_id, sort_order),
  CONSTRAINT fk_photos_property FOREIGN KEY (property_id)
    REFERENCES properties (property_id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE booking_requests (
  request_id    INT UNSIGNED  NOT NULL AUTO_INCREMENT,
  property_id   INT UNSIGNED  NOT NULL,
  guest_id      INT UNSIGNED  NOT NULL,
  check_in      DATE          NOT NULL,
  check_out     DATE          NOT NULL,
  guests_count  TINYINT UNSIGNED NOT NULL,
  nightly_price DECIMAL(10,2) NOT NULL,
  status        ENUM('PENDING','ACCEPTED','DECLINED','CANCELLED','COMPLETED') NOT NULL DEFAULT 'PENDING',
  created_at    DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
  responded_at  DATETIME      NULL,
  PRIMARY KEY (request_id),
  KEY idx_requests_property_dates (property_id, check_in, check_out),
  KEY idx_requests_guest_created (guest_id, created_at),
  CONSTRAINT fk_requests_property FOREIGN KEY (property_id)
    REFERENCES properties (property_id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_requests_guest FOREIGN KEY (guest_id)
    REFERENCES users (user_id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT chk_requests_dates  CHECK (check_out > check_in),
  CONSTRAINT chk_requests_guests CHECK (guests_count > 0),
  CONSTRAINT chk_requests_price  CHECK (nightly_price >= 0)
) ENGINE=InnoDB;

CREATE TABLE payments (
  payment_id       INT UNSIGNED  NOT NULL AUTO_INCREMENT,
  request_id       INT UNSIGNED  NOT NULL,
  from_account_id  INT UNSIGNED  NOT NULL,
  amount           DECIMAL(10,2) NOT NULL,
  status           ENUM('PENDING','SUCCEEDED','FAILED','REFUNDED') NOT NULL DEFAULT 'PENDING',
  transaction_ref  VARCHAR(40)   NOT NULL,
  paid_at          DATETIME      NULL,
  PRIMARY KEY (payment_id),
  UNIQUE KEY uq_payments_ref (transaction_ref),
  KEY idx_payments_status (status),
  KEY idx_payments_request (request_id),
  CONSTRAINT fk_payments_request FOREIGN KEY (request_id)
    REFERENCES booking_requests (request_id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_payments_account FOREIGN KEY (from_account_id)
    REFERENCES user_accounts (account_id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT chk_payments_amount CHECK (amount > 0)
) ENGINE=InnoDB;

CREATE TABLE payouts (
  payout_id     INT UNSIGNED  NOT NULL AUTO_INCREMENT,
  request_id    INT UNSIGNED  NOT NULL,
  to_account_id INT UNSIGNED  NOT NULL,
  amount        DECIMAL(10,2) NOT NULL,
  service_fee   DECIMAL(10,2) NOT NULL,
  status        ENUM('SCHEDULED','PAID','FAILED') NOT NULL DEFAULT 'SCHEDULED',
  paid_at       DATETIME      NULL,
  PRIMARY KEY (payout_id),
  UNIQUE KEY uq_payouts_request (request_id),
  CONSTRAINT fk_payouts_request FOREIGN KEY (request_id)
    REFERENCES booking_requests (request_id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_payouts_account FOREIGN KEY (to_account_id)
    REFERENCES user_accounts (account_id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT chk_payouts_amounts CHECK (amount >= 0 AND service_fee >= 0)
) ENGINE=InnoDB;

CREATE TABLE reviews (
  review_id  INT UNSIGNED NOT NULL AUTO_INCREMENT,
  request_id INT UNSIGNED NOT NULL,
  rating     TINYINT UNSIGNED NOT NULL,
  comment    TEXT         NULL,
  created_at DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (review_id),
  UNIQUE KEY uq_reviews_request (request_id),
  KEY idx_reviews_rating (rating),
  CONSTRAINT fk_reviews_request FOREIGN KEY (request_id)
    REFERENCES booking_requests (request_id) ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT chk_reviews_rating CHECK (rating BETWEEN 1 AND 5)
) ENGINE=InnoDB;

CREATE INDEX idx_properties_active_created ON properties (is_active, created_at);
CREATE INDEX idx_requests_status ON booking_requests (status);
CREATE INDEX idx_photos_cover ON property_photos (property_id, is_cover);

INSERT INTO countries (country_id, iso_code, name) VALUES
  (1, 'UA', 'Ukraine'),
  (2, 'PL', 'Poland'),
  (3, 'IT', 'Italy'),
  (4, 'ES', 'Spain'),
  (5, 'FR', 'France'),
  (6, 'DE', 'Germany'),
  (7, 'PT', 'Portugal'),
  (8, 'CZ', 'Czechia'),
  (9, 'GR', 'Greece'),
  (10, 'AT', 'Austria');

INSERT INTO cities (city_id, country_id, name) VALUES
  (1, 1, 'Lviv'),
  (2, 1, 'Kyiv'),
  (3, 1, 'Odesa'),
  (4, 2, 'Krakow'),
  (5, 2, 'Warsaw'),
  (6, 3, 'Rome'),
  (7, 3, 'Venice'),
  (8, 3, 'Milan'),
  (9, 4, 'Barcelona'),
  (10, 4, 'Madrid'),
  (11, 5, 'Paris'),
  (12, 6, 'Berlin');

INSERT INTO users (user_id, email, password_hash, first_name, last_name, phone, date_of_birth, country_id, created_at) VALUES
  (1, 'olena.kovalenko@example.com', 'hash_olena_01', 'Olena', 'Kovalenko', '+380501110001', '1985-03-12', 1, '2025-01-10 10:00:00'),
  (2, 'andrii.melnyk@example.com', 'hash_andrii_02', 'Andrii', 'Melnyk', '+380501110002', '1980-07-25', 1, '2025-01-15 11:30:00'),
  (3, 'marco.rossi@example.com', 'hash_marco_03', 'Marco', 'Rossi', '+390611110003', '1978-11-02', 3, '2025-02-01 09:15:00'),
  (4, 'giulia.bianchi@example.com', 'hash_giulia_04', 'Giulia', 'Bianchi', '+390611110004', '1983-05-30', 3, '2025-02-05 14:20:00'),
  (5, 'carlos.garcia@example.com', 'hash_carlos_05', 'Carlos', 'Garcia', '+34911110005', '1975-09-17', 4, '2025-02-20 16:45:00'),
  (6, 'sophie.dubois@example.com', 'hash_sophie_06', 'Sophie', 'Dubois', '+33111110006', '1988-01-19', 5, '2025-03-03 12:00:00'),
  (7, 'ivan.shevchenko@example.com', 'hash_ivan_07', 'Ivan', 'Shevchenko', '+380671110007', '1995-06-05', 1, '2025-03-15 08:40:00'),
  (8, 'maria.kovalchuk@example.com', 'hash_maria_08', 'Maria', 'Kovalchuk', '+380671110008', '1992-12-01', 1, '2025-04-01 19:10:00'),
  (9, 'piotr.nowak@example.com', 'hash_piotr_09', 'Piotr', 'Nowak', '+48221110009', '1990-04-16', 2, '2025-04-12 13:25:00'),
  (10, 'anna.schmidt@example.com', 'hash_anna_10', 'Anna', 'Schmidt', '+49301110010', '1993-09-08', 6, '2025-05-02 17:50:00'),
  (11, 'taras.bondar@example.com', 'hash_taras_11', 'Taras', 'Bondar', '+380931110011', '1999-01-19', 1, '2025-05-20 10:05:00'),
  (12, 'emma.johnson@example.com', 'hash_emma_12', 'Emma', 'Johnson', '+43121110012', '1997-08-23', 10, '2025-06-01 15:35:00');

INSERT INTO user_accounts (account_id, user_id, iban, bank_name, currency) VALUES
  (1, 1, 'UA213223130000026007233566001', 'PrivatBank', 'USD'),
  (2, 2, 'UA213223130000026007233566002', 'PrivatBank', 'USD'),
  (3, 3, 'IT60X0542811101000000123456', 'Intesa Sanpaolo', 'USD'),
  (4, 4, 'IT60X0542811101000000654321', 'UniCredit', 'USD'),
  (5, 5, 'ES9121000418450200051332', 'CaixaBank', 'USD'),
  (6, 6, 'FR1420041010050500013M02606', 'BNP Paribas', 'USD'),
  (7, 7, 'UA213223130000026007233566007', 'Monobank', 'USD'),
  (8, 8, 'UA213223130000026007233566008', 'Monobank', 'USD'),
  (9, 9, 'PL61109010140000071219812874', 'PKO BP', 'USD'),
  (10, 10, 'DE89370400440532013000', 'Commerzbank', 'USD'),
  (11, 11, 'UA213223130000026007233566011', 'PrivatBank', 'USD'),
  (12, 12, 'AT611904300234573201', 'Erste Bank', 'USD'),
  (13, 7, 'UA213223130000026007233566013', 'PrivatBank', 'USD');

INSERT INTO property_types (type_id, name) VALUES
  (1, 'Apartment'),
  (2, 'House'),
  (3, 'Villa'),
  (4, 'Studio'),
  (5, 'Cabin'),
  (6, 'Loft'),
  (7, 'Townhouse'),
  (8, 'Guesthouse'),
  (9, 'Penthouse'),
  (10, 'Cottage');

INSERT INTO amenities (amenity_id, name) VALUES
  (1, 'Wi-Fi'),
  (2, 'Kitchen'),
  (3, 'Air conditioning'),
  (4, 'Washer'),
  (5, 'Free parking'),
  (6, 'Pool'),
  (7, 'TV'),
  (8, 'Heating'),
  (9, 'Balcony'),
  (10, 'Pet friendly'),
  (11, 'Workspace'),
  (12, 'Gym');

INSERT INTO properties (property_id, host_id, type_id, city_id, title, description, address, price_per_night, max_guests, bedrooms, bathrooms, is_active, created_at) VALUES
  (1, 1, 1, 1, 'Cozy flat near Rynok Square', 'Bright one-bedroom flat in the historic centre of Lviv.', 'Virmenska St, 12', 55.0, 3, 1, 1, 1, '2025-02-01 10:00:00'),
  (2, 1, 4, 1, 'Modern studio in city centre', 'Compact studio with everything you need for a short stay.', 'Doroshenka St, 8', 45.0, 2, 1, 1, 1, '2025-02-10 10:00:00'),
  (3, 2, 2, 2, 'Spacious house with garden', 'Family house with a large garden and a barbecue area.', 'Lisova St, 27', 120.0, 6, 3, 2, 1, '2025-02-15 12:00:00'),
  (4, 2, 6, 2, 'Loft on Khreshchatyk', 'Stylish loft with panoramic windows above the main street.', 'Khreshchatyk St, 34', 90.0, 3, 1, 1, 1, '2025-03-01 12:00:00'),
  (5, 3, 1, 6, 'Colosseum view apartment', 'Elegant apartment with a view of the Colosseum.', 'Via Capo d''Africa, 5', 180.0, 4, 2, 1, 1, '2025-03-10 09:00:00'),
  (6, 3, 3, 7, 'Canal-side villa', 'Historic villa on a quiet canal with a private terrace.', 'Fondamenta Nani, 14', 260.0, 8, 4, 3, 1, '2025-03-20 09:00:00'),
  (7, 4, 9, 8, 'Duomo penthouse', 'Luxury penthouse with a rooftop terrace near the Duomo.', 'Via Dante, 2', 320.0, 4, 2, 2, 1, '2025-04-01 14:00:00'),
  (8, 4, 4, 6, 'Trastevere studio', 'Charming studio in the heart of Trastevere.', 'Via della Lungaretta, 31', 95.0, 2, 1, 1, 1, '2025-04-10 14:00:00'),
  (9, 5, 1, 9, 'Beach apartment', 'Sunny apartment 100 m from the beach in Barceloneta.', 'Carrer del Mar, 18', 140.0, 4, 2, 1, 1, '2025-04-20 11:00:00'),
  (10, 5, 7, 10, 'Townhouse in Salamanca', 'Three-storey townhouse in the Salamanca district.', 'Calle de Serrano, 90', 160.0, 6, 3, 2, 1, '2025-05-01 11:00:00'),
  (11, 6, 1, 11, 'Montmartre apartment', 'Romantic apartment with a view of Sacre-Coeur.', 'Rue Lepic, 44', 200.0, 3, 1, 1, 1, '2025-05-10 15:00:00'),
  (12, 6, 6, 12, 'Industrial loft in Kreuzberg', 'Spacious loft in a renovated factory building.', 'Oranienstrasse, 19', 110.0, 4, 2, 1, 1, '2025-05-20 15:00:00');

INSERT INTO property_amenities (property_id, amenity_id) VALUES
  (1, 1),
  (1, 2),
  (1, 8),
  (2, 1),
  (2, 7),
  (3, 1),
  (3, 2),
  (3, 5),
  (3, 10),
  (5, 1),
  (5, 3),
  (6, 6),
  (7, 3),
  (9, 9),
  (11, 1);

INSERT INTO property_photos (photo_id, property_id, url, caption, sort_order, is_cover) VALUES
  (1, 1, 'https://img.example.com/p1_1.jpg', 'Living room', 1, 1),
  (2, 1, 'https://img.example.com/p1_2.jpg', 'Bedroom', 2, 0),
  (3, 2, 'https://img.example.com/p2_1.jpg', 'Studio overview', 1, 1),
  (4, 3, 'https://img.example.com/p3_1.jpg', 'House front', 1, 1),
  (5, 3, 'https://img.example.com/p3_2.jpg', 'Garden', 2, 0),
  (6, 4, 'https://img.example.com/p4_1.jpg', 'Loft interior', 1, 1),
  (7, 5, 'https://img.example.com/p5_1.jpg', 'View of the Colosseum', 1, 1),
  (8, 6, 'https://img.example.com/p6_1.jpg', 'Villa terrace', 1, 1),
  (9, 7, 'https://img.example.com/p7_1.jpg', 'Rooftop terrace', 1, 1),
  (10, 8, 'https://img.example.com/p8_1.jpg', 'Studio interior', 1, 1),
  (11, 9, 'https://img.example.com/p9_1.jpg', 'Balcony view', 1, 1),
  (12, 10, 'https://img.example.com/p10_1.jpg', 'Townhouse facade', 1, 1),
  (13, 11, 'https://img.example.com/p11_1.jpg', 'Living room', 1, 1),
  (14, 12, 'https://img.example.com/p12_1.jpg', 'Loft space', 1, 1),
  (15, 5, 'https://img.example.com/p5_2.jpg', 'Bedroom', 2, 0);

INSERT INTO booking_requests (request_id, property_id, guest_id, check_in, check_out, guests_count, nightly_price, status, created_at, responded_at) VALUES
  (1, 5, 7, '2026-06-10', '2026-06-15', 2, 180.0, 'COMPLETED', '2026-05-01 10:00:00', '2026-05-01 12:00:00'),
  (2, 5, 8, '2026-07-01', '2026-07-04', 2, 180.0, 'COMPLETED', '2026-05-20 11:00:00', '2026-05-20 15:00:00'),
  (3, 6, 9, '2026-07-10', '2026-07-14', 4, 260.0, 'COMPLETED', '2026-06-01 09:30:00', '2026-06-01 13:00:00'),
  (4, 7, 10, '2026-08-02', '2026-08-05', 2, 320.0, 'COMPLETED', '2026-06-20 18:00:00', '2026-06-21 09:00:00'),
  (5, 1, 7, '2026-08-15', '2026-08-18', 2, 55.0, 'COMPLETED', '2026-07-10 14:00:00', '2026-07-10 16:00:00'),
  (6, 1, 11, '2026-09-01', '2026-09-03', 1, 55.0, 'COMPLETED', '2026-08-01 08:00:00', '2026-08-01 10:00:00'),
  (7, 3, 8, '2026-09-10', '2026-09-15', 5, 120.0, 'COMPLETED', '2026-08-05 20:00:00', '2026-08-06 08:00:00'),
  (8, 9, 12, '2026-09-20', '2026-09-25', 3, 140.0, 'COMPLETED', '2026-08-15 12:00:00', '2026-08-15 18:00:00'),
  (9, 11, 9, '2026-10-05', '2026-10-09', 2, 200.0, 'COMPLETED', '2026-09-01 10:30:00', '2026-09-01 14:00:00'),
  (10, 8, 10, '2026-10-12', '2026-10-15', 2, 95.0, 'COMPLETED', '2026-09-10 16:00:00', '2026-09-10 19:00:00'),
  (11, 5, 11, '2026-12-20', '2026-12-27', 2, 180.0, 'ACCEPTED', '2026-10-15 09:00:00', '2026-10-15 11:00:00'),
  (12, 2, 7, '2026-12-28', '2027-01-03', 2, 45.0, 'PENDING', '2026-11-20 21:00:00', NULL),
  (13, 10, 8, '2027-01-10', '2027-01-14', 3, 160.0, 'DECLINED', '2026-11-01 13:00:00', '2026-11-02 09:00:00'),
  (14, 12, 12, '2026-12-05', '2026-12-08', 2, 110.0, 'CANCELLED', '2026-10-20 17:00:00', '2026-10-21 08:00:00'),
  (15, 4, 9, '2027-02-01', '2027-02-05', 2, 90.0, 'PENDING', '2026-11-24 19:30:00', NULL);

INSERT INTO payments (payment_id, request_id, from_account_id, amount, status, transaction_ref, paid_at) VALUES
  (1, 1, 7, 900.0, 'SUCCEEDED', 'TXN-20260501-0001', '2026-05-01 12:05:00'),
  (2, 2, 8, 540.0, 'SUCCEEDED', 'TXN-20260520-0002', '2026-05-20 15:05:00'),
  (3, 3, 9, 1040.0, 'SUCCEEDED', 'TXN-20260601-0003', '2026-06-01 13:05:00'),
  (4, 4, 10, 960.0, 'SUCCEEDED', 'TXN-20260621-0004', '2026-06-21 09:05:00'),
  (5, 5, 7, 165.0, 'SUCCEEDED', 'TXN-20260710-0005', '2026-07-10 16:05:00'),
  (6, 6, 11, 110.0, 'SUCCEEDED', 'TXN-20260801-0006', '2026-08-01 10:05:00'),
  (7, 7, 8, 600.0, 'FAILED', 'TXN-20260806-0007', '2026-08-06 08:05:00'),
  (8, 7, 8, 600.0, 'SUCCEEDED', 'TXN-20260806-0008', '2026-08-06 08:20:00'),
  (9, 8, 12, 700.0, 'SUCCEEDED', 'TXN-20260815-0009', '2026-08-15 18:05:00'),
  (10, 9, 9, 800.0, 'SUCCEEDED', 'TXN-20260901-0010', '2026-09-01 14:05:00'),
  (11, 10, 10, 285.0, 'SUCCEEDED', 'TXN-20260910-0011', '2026-09-10 19:05:00'),
  (12, 11, 11, 1260.0, 'SUCCEEDED', 'TXN-20261015-0012', '2026-10-15 11:05:00'),
  (13, 14, 12, 330.0, 'REFUNDED', 'TXN-20261021-0013', '2026-10-21 08:05:00');

INSERT INTO payouts (payout_id, request_id, to_account_id, amount, service_fee, status, paid_at) VALUES
  (1, 1, 3, 810.0, 90.0, 'PAID', '2026-06-11 10:00:00'),
  (2, 2, 3, 486.0, 54.0, 'PAID', '2026-07-02 10:00:00'),
  (3, 3, 3, 936.0, 104.0, 'PAID', '2026-07-11 10:00:00'),
  (4, 4, 4, 864.0, 96.0, 'PAID', '2026-08-03 10:00:00'),
  (5, 5, 1, 148.5, 16.5, 'PAID', '2026-08-16 10:00:00'),
  (6, 6, 1, 99.0, 11.0, 'PAID', '2026-09-02 10:00:00'),
  (7, 7, 2, 540.0, 60.0, 'PAID', '2026-09-11 10:00:00'),
  (8, 8, 5, 630.0, 70.0, 'PAID', '2026-09-21 10:00:00'),
  (9, 9, 6, 720.0, 80.0, 'PAID', '2026-10-06 10:00:00'),
  (10, 10, 4, 256.5, 28.5, 'PAID', '2026-10-13 10:00:00'),
  (11, 11, 3, 1134.0, 126.0, 'SCHEDULED', NULL);

INSERT INTO reviews (review_id, request_id, rating, comment, created_at) VALUES
  (1, 1, 5, 'Amazing view and a very friendly host.', '2026-06-16 10:00:00'),
  (2, 2, 4, 'Great location, a bit noisy at night.', '2026-07-05 10:00:00'),
  (3, 3, 5, 'The villa is stunning, would come again.', '2026-07-15 10:00:00'),
  (4, 4, 4, 'Luxury place, slightly overpriced.', '2026-08-06 10:00:00'),
  (5, 5, 5, 'Perfect flat in the centre of Lviv.', '2026-08-19 10:00:00'),
  (6, 6, 4, 'Clean and cozy, good value.', '2026-09-04 10:00:00'),
  (7, 7, 3, 'The house is nice but the Wi-Fi was unstable.', '2026-09-16 10:00:00'),
  (8, 8, 5, 'Beach is steps away, loved it.', '2026-09-26 10:00:00'),
  (9, 9, 4, 'Beautiful neighbourhood, steep stairs.', '2026-10-10 10:00:00'),
  (10, 10, 5, 'Cute studio, exactly as in the photos.', '2026-10-16 10:00:00');
