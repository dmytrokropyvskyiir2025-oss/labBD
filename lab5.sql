USE airbnb;

DROP TABLE IF EXISTS inspections;

CREATE TABLE inspections (
  inspection_id  INT UNSIGNED NOT NULL AUTO_INCREMENT,
  property_id    INT UNSIGNED NOT NULL,
  inspector_name VARCHAR(100) NOT NULL,
  code           VARCHAR(8)   NOT NULL,
  score          TINYINT UNSIGNED NOT NULL,
  inspected_at   DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (inspection_id),
  KEY idx_inspections_property (property_id),
  CONSTRAINT chk_inspections_score CHECK (score BETWEEN 1 AND 10)
) ENGINE=InnoDB;

DROP TRIGGER IF EXISTS trg_inspections_bi;
DROP TRIGGER IF EXISTS trg_inspections_bu;
DROP TRIGGER IF EXISTS trg_properties_bd;
DROP TRIGGER IF EXISTS trg_users_phone_bi;
DROP TRIGGER IF EXISTS trg_users_phone_bu;
DROP TRIGGER IF EXISTS trg_payouts_bd;
DROP TRIGGER IF EXISTS trg_inspections_code_bi;
DROP TRIGGER IF EXISTS trg_inspections_code_bu;

DROP PROCEDURE IF EXISTS sp_insert_amenity;
DROP PROCEDURE IF EXISTS sp_link_property_amenity;
DROP PROCEDURE IF EXISTS sp_insert_noname_amenities;
DROP PROCEDURE IF EXISTS sp_property_price_stat;
DROP PROCEDURE IF EXISTS sp_split_amenities_random;
DROP FUNCTION IF EXISTS fn_property_price_stat;

DELIMITER $$

CREATE TRIGGER trg_inspections_bi BEFORE INSERT ON inspections
FOR EACH ROW
BEGIN
  IF NOT EXISTS (SELECT 1 FROM properties WHERE property_id = NEW.property_id) THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Integrity error: property does not exist';
  END IF;
END$$

CREATE TRIGGER trg_inspections_bu BEFORE UPDATE ON inspections
FOR EACH ROW
BEGIN
  IF NEW.property_id <> OLD.property_id
     AND NOT EXISTS (SELECT 1 FROM properties WHERE property_id = NEW.property_id) THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Integrity error: property does not exist';
  END IF;
END$$

CREATE TRIGGER trg_properties_bd BEFORE DELETE ON properties
FOR EACH ROW
BEGIN
  IF EXISTS (SELECT 1 FROM inspections WHERE property_id = OLD.property_id) THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Integrity error: property has inspections and cannot be deleted';
  END IF;
END$$

CREATE TRIGGER trg_users_phone_bi BEFORE INSERT ON users
FOR EACH ROW
BEGIN
  IF NEW.phone IS NOT NULL AND NEW.phone LIKE '%00' THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Phone number cannot end with two zeros';
  END IF;
END$$

CREATE TRIGGER trg_users_phone_bu BEFORE UPDATE ON users
FOR EACH ROW
BEGIN
  IF NEW.phone IS NOT NULL AND NEW.phone LIKE '%00' THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Phone number cannot end with two zeros';
  END IF;
END$$

CREATE TRIGGER trg_payouts_bd BEFORE DELETE ON payouts
FOR EACH ROW
BEGIN
  SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'Deleting rows from payouts is forbidden';
END$$

CREATE TRIGGER trg_inspections_code_bi BEFORE INSERT ON inspections
FOR EACH ROW
BEGIN
  IF NOT (NEW.code COLLATE utf8mb4_bin REGEXP '^[AMZ][0-9]{5}[A-Za-z]{2}$') THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Invalid code format: expected A/M/Z + 5 digits + 2 letters';
  END IF;
END$$

CREATE TRIGGER trg_inspections_code_bu BEFORE UPDATE ON inspections
FOR EACH ROW
BEGIN
  IF NOT (NEW.code COLLATE utf8mb4_bin REGEXP '^[AMZ][0-9]{5}[A-Za-z]{2}$') THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Invalid code format: expected A/M/Z + 5 digits + 2 letters';
  END IF;
END$$

CREATE PROCEDURE sp_insert_amenity(IN p_name VARCHAR(80))
BEGIN
  IF p_name IS NULL OR TRIM(p_name) = '' THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Amenity name must not be empty';
  END IF;
  INSERT INTO amenities (name) VALUES (TRIM(p_name));
  SELECT amenity_id, name FROM amenities WHERE amenity_id = LAST_INSERT_ID();
END$$

CREATE PROCEDURE sp_link_property_amenity(IN p_property_title VARCHAR(150), IN p_amenity_name VARCHAR(80))
BEGIN
  DECLARE v_property_id INT UNSIGNED;
  DECLARE v_amenity_id INT UNSIGNED;
  DECLARE v_count INT;

  SELECT COUNT(*) INTO v_count FROM properties WHERE title = p_property_title;
  IF v_count = 0 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Property with this title not found';
  ELSEIF v_count > 1 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Several properties have this title';
  END IF;
  SELECT property_id INTO v_property_id FROM properties WHERE title = p_property_title;

  SELECT COUNT(*) INTO v_count FROM amenities WHERE name = p_amenity_name;
  IF v_count = 0 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Amenity with this name not found';
  END IF;
  SELECT amenity_id INTO v_amenity_id FROM amenities WHERE name = p_amenity_name;

  INSERT INTO property_amenities (property_id, amenity_id) VALUES (v_property_id, v_amenity_id);

  SELECT v_property_id AS property_id, p_property_title AS property_title,
         v_amenity_id AS amenity_id, p_amenity_name AS amenity_name;
END$$

CREATE PROCEDURE sp_insert_noname_amenities()
BEGIN
  DECLARE v_start INT DEFAULT 0;
  DECLARE v_i INT DEFAULT 1;

  SELECT COALESCE(MAX(CAST(SUBSTRING(name, 7) AS UNSIGNED)), 0) INTO v_start
  FROM amenities
  WHERE name REGEXP '^Noname[0-9]+$';

  WHILE v_i <= 10 DO
    INSERT INTO amenities (name) VALUES (CONCAT('Noname', v_start + v_i));
    SET v_i = v_i + 1;
  END WHILE;

  SELECT amenity_id, name
  FROM amenities
  WHERE name REGEXP '^Noname[0-9]+$' AND CAST(SUBSTRING(name, 7) AS UNSIGNED) > v_start
  ORDER BY amenity_id;
END$$

CREATE FUNCTION fn_property_price_stat(p_kind VARCHAR(3))
RETURNS DECIMAL(12,2)
READS SQL DATA
BEGIN
  DECLARE v_result DECIMAL(12,2);
  SET p_kind = UPPER(p_kind);
  IF p_kind = 'MAX' THEN
    SELECT MAX(price_per_night) INTO v_result FROM properties;
  ELSEIF p_kind = 'MIN' THEN
    SELECT MIN(price_per_night) INTO v_result FROM properties;
  ELSEIF p_kind = 'SUM' THEN
    SELECT SUM(price_per_night) INTO v_result FROM properties;
  ELSEIF p_kind = 'AVG' THEN
    SELECT AVG(price_per_night) INTO v_result FROM properties;
  ELSE
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Unknown kind: use MAX, MIN, SUM or AVG';
  END IF;
  RETURN v_result;
END$$

CREATE PROCEDURE sp_property_price_stat(IN p_kind VARCHAR(3))
BEGIN
  SELECT UPPER(p_kind) AS kind, fn_property_price_stat(p_kind) AS value;
END$$

CREATE PROCEDURE sp_split_amenities_random()
BEGIN
  DECLARE v_done INT DEFAULT 0;
  DECLARE v_id INT UNSIGNED;
  DECLARE v_name VARCHAR(80);
  DECLARE v_stamp VARCHAR(40);
  DECLARE v_rows_a INT DEFAULT 0;
  DECLARE v_rows_b INT DEFAULT 0;
  DECLARE cur CURSOR FOR SELECT amenity_id, name FROM amenities ORDER BY amenity_id;
  DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_done = 1;

  SET v_stamp = DATE_FORMAT(NOW(6), '%Y%m%d_%H%i%s_%f');
  SET @tbl_a = CONCAT('amenities_', v_stamp, '_a');
  SET @tbl_b = CONCAT('amenities_', v_stamp, '_b');

  SET @sql_create = CONCAT('CREATE TABLE `', @tbl_a, '` LIKE amenities');
  PREPARE stmt_create FROM @sql_create;
  EXECUTE stmt_create;
  DEALLOCATE PREPARE stmt_create;

  SET @sql_create = CONCAT('CREATE TABLE `', @tbl_b, '` LIKE amenities');
  PREPARE stmt_create FROM @sql_create;
  EXECUTE stmt_create;
  DEALLOCATE PREPARE stmt_create;

  SET @sql_insert_a = CONCAT('INSERT INTO `', @tbl_a, '` (amenity_id, name) VALUES (?, ?)');
  SET @sql_insert_b = CONCAT('INSERT INTO `', @tbl_b, '` (amenity_id, name) VALUES (?, ?)');
  PREPARE stmt_a FROM @sql_insert_a;
  PREPARE stmt_b FROM @sql_insert_b;

  OPEN cur;
  read_loop: LOOP
    FETCH cur INTO v_id, v_name;
    IF v_done = 1 THEN
      LEAVE read_loop;
    END IF;
    SET @p_id = v_id;
    SET @p_name = v_name;
    IF RAND() < 0.5 THEN
      EXECUTE stmt_a USING @p_id, @p_name;
      SET v_rows_a = v_rows_a + 1;
    ELSE
      EXECUTE stmt_b USING @p_id, @p_name;
      SET v_rows_b = v_rows_b + 1;
    END IF;
  END LOOP;
  CLOSE cur;

  DEALLOCATE PREPARE stmt_a;
  DEALLOCATE PREPARE stmt_b;

  SELECT @tbl_a AS table_a, v_rows_a AS rows_a, @tbl_b AS table_b, v_rows_b AS rows_b;
END$$

DELIMITER ;

INSERT INTO inspections (property_id, inspector_name, code, score) VALUES
  (1, 'Ivan Petrenko', 'A12345XY', 8),
  (5, 'Olga Melnyk', 'M54321AB', 9),
  (5, 'Taras Koval', 'Z00001QQ', 7);
