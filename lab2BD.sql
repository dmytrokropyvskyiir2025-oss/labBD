USE Labor_SQL;

SELECT model, type, price
FROM Printer
WHERE price < 300
ORDER BY type DESC;

SELECT name
FROM Battles
WHERE name LIKE '% %'
  AND name NOT LIKE '% % %'
  AND name NOT LIKE '% %c';

SELECT s.name, c.country
FROM Ships s
JOIN Classes c ON c.class = s.class;

SELECT DISTINCT maker
FROM Product
WHERE type = 'PC'
  AND NOT maker = SOME (SELECT maker FROM Product WHERE type = 'Laptop');

SELECT s.name, s.launched, c.displacement
FROM Ships s
JOIN Classes c ON c.class = s.class
WHERE c.type = 'bb'
  AND s.launched >= 1922
  AND c.displacement > 35000;

SELECT CONCAT('код: ', code)                                   AS code,
       CONCAT('модель: ', model)                               AS model,
       CONCAT('швидкість: ', speed)                            AS speed,
       CONCAT('RAM: ', ram)                                    AS ram,
       CONCAT('HD: ', hd)                                      AS hd,
       CONCAT('CD: ', cd)                                      AS cd,
       CONCAT('ціна: ', REPLACE(CAST(price AS CHAR), '.', ',')) AS price
FROM PC;

SELECT o.battle, c.country, COUNT(*) AS ships_count
FROM Outcomes o
JOIN Ships   s ON s.name  = o.ship
JOIN Classes c ON c.class = s.class
GROUP BY o.battle, c.country
HAVING COUNT(*) >= 2;

SELECT DISTINCT p.maker,
       (SELECT AVG(l.screen)
          FROM Laptop l
          JOIN Product p2 ON p2.model = l.model
         WHERE p2.maker = p.maker) AS avg_screen
FROM Product p
WHERE p.type = 'Laptop';

SELECT name, numGuns, bore, displacement, type, country, launched, class
FROM (
  SELECT s.name, c.numGuns, c.bore, c.displacement, c.type, c.country, s.launched, s.class,
         ( CASE WHEN c.numGuns      = 9       THEN 1 ELSE 0 END
         + CASE WHEN c.bore         = 16      THEN 1 ELSE 0 END
         + CASE WHEN c.displacement = 46000   THEN 1 ELSE 0 END
         + CASE WHEN c.type         = 'bb'    THEN 1 ELSE 0 END
         + CASE WHEN c.country      = 'Japan' THEN 1 ELSE 0 END
         + CASE WHEN s.launched     = 1916    THEN 1 ELSE 0 END
         + CASE WHEN s.class        = 'Revenge' THEN 1 ELSE 0 END ) AS matched
  FROM Ships s
  JOIN Classes c ON c.class = s.class
) t
WHERE matched >= 3;

SELECT class
FROM (
  SELECT c.class, s.name AS ship
  FROM Classes c
  JOIN Ships s ON s.class = c.class
  UNION
  SELECT c.class, o.ship
  FROM Classes c
  JOIN Outcomes o ON o.ship = c.class
  WHERE NOT EXISTS (SELECT 1 FROM Ships s WHERE s.name = o.ship)
) t
GROUP BY class
HAVING COUNT(*) = 1;

USE airbnb;

SELECT br.request_id, p.title, br.check_in, br.check_out,
       br.guests_count, br.status
FROM booking_requests br
JOIN properties p ON p.property_id = br.property_id
WHERE br.guest_id = 7
ORDER BY br.created_at DESC;

SELECT ROUND(AVG(p.price_per_night), 2) AS avg_price_per_night
FROM properties p
JOIN cities c ON c.city_id = p.city_id
WHERE c.country_id = 3;

SELECT c.name AS city,
       COUNT(DISTINCT br.property_id) AS listings_with_requests
FROM booking_requests br
JOIN properties p ON p.property_id = br.property_id
JOIN cities c     ON c.city_id     = p.city_id
GROUP BY c.city_id, c.name
HAVING COUNT(DISTINCT br.property_id) >= 2
ORDER BY listings_with_requests DESC, city;

SELECT p.title,
       CONCAT(u.first_name, ' ', u.last_name) AS host,
       p.price_per_night,
       ROUND(AVG(r.rating), 2) AS avg_rating
FROM properties p
JOIN users u                 ON u.user_id      = p.host_id
LEFT JOIN booking_requests br ON br.property_id = p.property_id
LEFT JOIN reviews r           ON r.request_id   = br.request_id
GROUP BY p.property_id, p.title, u.first_name, u.last_name, p.price_per_night
ORDER BY p.property_id;

SELECT c.name AS city, co.name AS country, t.avg_price
FROM (
  SELECT city_id, ROUND(AVG(price_per_night), 2) AS avg_price
  FROM properties
  GROUP BY city_id
) t
JOIN cities c     ON c.city_id    = t.city_id
JOIN countries co ON co.country_id = c.country_id
ORDER BY t.avg_price DESC
LIMIT 3;
