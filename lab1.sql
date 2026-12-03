-- =====================================================
-- =====================================================

DROP DATABASE IF EXISTS spotify_db;
CREATE DATABASE spotify_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE spotify_db;


CREATE TABLE country (
    country_id  INT UNSIGNED NOT NULL AUTO_INCREMENT,
    name        VARCHAR(100) NOT NULL,
    iso_code    CHAR(2)      NOT NULL,
    PRIMARY KEY (country_id),
    UNIQUE KEY uq_country_name (name),
    UNIQUE KEY uq_country_iso (iso_code)
) ENGINE=InnoDB;

CREATE TABLE genre (
    genre_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    name     VARCHAR(50)  NOT NULL,
    PRIMARY KEY (genre_id),
    UNIQUE KEY uq_genre_name (name)
) ENGINE=InnoDB;

CREATE TABLE language (
    language_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    name        VARCHAR(50)  NOT NULL,
    code        VARCHAR(5)   NOT NULL,
    PRIMARY KEY (language_id),
    UNIQUE KEY uq_language_name (name),
    UNIQUE KEY uq_language_code (code)
) ENGINE=InnoDB;


CREATE TABLE label (
    label_id     INT UNSIGNED NOT NULL AUTO_INCREMENT,
    name         VARCHAR(100) NOT NULL,
    country_id   INT UNSIGNED NOT NULL,
    founded_year SMALLINT UNSIGNED NULL,
    PRIMARY KEY (label_id),
    UNIQUE KEY uq_label_name (name),
    CONSTRAINT fk_label_country FOREIGN KEY (country_id)
        REFERENCES country (country_id)
) ENGINE=InnoDB;

CREATE TABLE artist (
    artist_id  INT UNSIGNED NOT NULL AUTO_INCREMENT,
    name       VARCHAR(150) NOT NULL,
    country_id INT UNSIGNED NOT NULL,
    bio        TEXT NULL,
    PRIMARY KEY (artist_id),
    CONSTRAINT fk_artist_country FOREIGN KEY (country_id)
        REFERENCES country (country_id)
) ENGINE=InnoDB;

CREATE TABLE album (
    album_id     INT UNSIGNED NOT NULL AUTO_INCREMENT,
    title        VARCHAR(150) NOT NULL,
    release_date DATE NOT NULL,
    album_type   ENUM('album','single','EP','compilation') NOT NULL DEFAULT 'album',
    label_id     INT UNSIGNED NOT NULL,
    PRIMARY KEY (album_id),
    CONSTRAINT fk_album_label FOREIGN KEY (label_id)
        REFERENCES label (label_id)
) ENGINE=InnoDB;

CREATE TABLE album_artist (
    album_id  INT UNSIGNED NOT NULL,
    artist_id INT UNSIGNED NOT NULL,
    PRIMARY KEY (album_id, artist_id),
    CONSTRAINT fk_aa_album  FOREIGN KEY (album_id)  REFERENCES album (album_id) ON DELETE CASCADE,
    CONSTRAINT fk_aa_artist FOREIGN KEY (artist_id) REFERENCES artist (artist_id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE song (
    song_id      INT UNSIGNED NOT NULL AUTO_INCREMENT,
    title        VARCHAR(150) NOT NULL,
    duration_sec SMALLINT UNSIGNED NOT NULL,
    album_id     INT UNSIGNED NOT NULL,
    track_number TINYINT UNSIGNED NOT NULL,
    genre_id     INT UNSIGNED NOT NULL,
    is_explicit  BOOLEAN NOT NULL DEFAULT FALSE,
    PRIMARY KEY (song_id),
    UNIQUE KEY uq_song_album_track (album_id, track_number),
    CONSTRAINT fk_song_album FOREIGN KEY (album_id) REFERENCES album (album_id),
    CONSTRAINT fk_song_genre FOREIGN KEY (genre_id) REFERENCES genre (genre_id)
) ENGINE=InnoDB;

CREATE TABLE song_artist (
    song_id   INT UNSIGNED NOT NULL,
    artist_id INT UNSIGNED NOT NULL,
    role      ENUM('main','featured') NOT NULL DEFAULT 'main',
    PRIMARY KEY (song_id, artist_id),
    CONSTRAINT fk_sa_song   FOREIGN KEY (song_id)   REFERENCES song (song_id) ON DELETE CASCADE,
    CONSTRAINT fk_sa_artist FOREIGN KEY (artist_id) REFERENCES artist (artist_id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE lyrics (
    lyrics_id   INT UNSIGNED NOT NULL AUTO_INCREMENT,
    song_id     INT UNSIGNED NOT NULL,
    language_id INT UNSIGNED NOT NULL,
    lyrics_text TEXT NOT NULL,
    PRIMARY KEY (lyrics_id),
    UNIQUE KEY uq_lyrics_song_lang (song_id, language_id),
    CONSTRAINT fk_lyrics_song FOREIGN KEY (song_id) REFERENCES song (song_id) ON DELETE CASCADE,
    CONSTRAINT fk_lyrics_lang FOREIGN KEY (language_id) REFERENCES language (language_id)
) ENGINE=InnoDB;


CREATE TABLE app_user (
    user_id       INT UNSIGNED NOT NULL AUTO_INCREMENT,
    username      VARCHAR(50)  NOT NULL,
    email         VARCHAR(120) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    country_id    INT UNSIGNED NOT NULL,
    created_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (user_id),
    UNIQUE KEY uq_user_username (username),
    UNIQUE KEY uq_user_email (email),
    CONSTRAINT fk_user_country FOREIGN KEY (country_id) REFERENCES country (country_id)
) ENGINE=InnoDB;

CREATE TABLE playlist (
    playlist_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    user_id     INT UNSIGNED NOT NULL,
    name        VARCHAR(100) NOT NULL,
    description VARCHAR(255) NULL,
    is_public   BOOLEAN NOT NULL DEFAULT TRUE,
    created_at  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (playlist_id),
    UNIQUE KEY uq_playlist_user_name (user_id, name),
    CONSTRAINT fk_playlist_user FOREIGN KEY (user_id) REFERENCES app_user (user_id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE playlist_song (
    playlist_id INT UNSIGNED NOT NULL,
    song_id     INT UNSIGNED NOT NULL,
    position    SMALLINT UNSIGNED NOT NULL,
    added_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (playlist_id, song_id),
    UNIQUE KEY uq_ps_position (playlist_id, position),
    CONSTRAINT fk_ps_playlist FOREIGN KEY (playlist_id) REFERENCES playlist (playlist_id) ON DELETE CASCADE,
    CONSTRAINT fk_ps_song     FOREIGN KEY (song_id)     REFERENCES song (song_id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE now_playing (
    user_id      INT UNSIGNED NOT NULL,
    song_id      INT UNSIGNED NOT NULL,
    started_at   DATETIME NOT NULL,
    progress_sec SMALLINT UNSIGNED NOT NULL DEFAULT 0,
    is_paused    BOOLEAN NOT NULL DEFAULT FALSE,
    PRIMARY KEY (user_id),
    CONSTRAINT fk_np_user FOREIGN KEY (user_id) REFERENCES app_user (user_id) ON DELETE CASCADE,
    CONSTRAINT fk_np_song FOREIGN KEY (song_id) REFERENCES song (song_id) ON DELETE CASCADE
) ENGINE=InnoDB;


CREATE INDEX idx_song_title        ON song (title);
CREATE INDEX idx_artist_name       ON artist (name);
CREATE INDEX idx_album_title       ON album (title);
CREATE INDEX idx_album_release     ON album (release_date);
CREATE INDEX idx_playlist_ps_song  ON playlist_song (song_id);

-- =====================================================
-- =====================================================

INSERT INTO country (country_id, name, iso_code) VALUES
(1,'Ukraine','UA'),(2,'United States','US'),(3,'United Kingdom','GB'),
(4,'Germany','DE'),(5,'Sweden','SE'),(6,'Canada','CA');

INSERT INTO genre (genre_id, name) VALUES
(1,'Pop'),(2,'Rock'),(3,'Hip-Hop'),(4,'Electronic'),(5,'Jazz'),(6,'Folk');

INSERT INTO language (language_id, name, code) VALUES
(1,'Ukrainian','uk'),(2,'English','en'),(3,'German','de'),
(4,'Swedish','sv'),(5,'Spanish','es');

INSERT INTO label (label_id, name, country_id, founded_year) VALUES
(1,'Sunrise Records',2,1995),
(2,'Northern Lights Music',5,2001),
(3,'Carpathian Sound',1,2010),
(4,'Red Brick Studio',3,1988),
(5,'Berlin Beat',4,2005);

INSERT INTO artist (artist_id, name, country_id, bio) VALUES
(1,'Olena Marchenko',1,'Pop-folk singer'),
(2,'The Night Owls',3,'Rock band from London'),
(3,'DJ Aurora',5,'Electronic producer'),
(4,'Max Stone',2,'Rapper and songwriter'),
(5,'Lviv Folk Ensemble',1,'Folk music ensemble'),
(6,'Hans Keller',4,'German electronic artist'),
(7,'Luna Park',6,'Indie singer'),
(8,'Jazz Quartet Nova',2,'Jazz quartet');

INSERT INTO album (album_id, title, release_date, album_type, label_id) VALUES
(1,'Morning Light','2022-03-15','album',3),
(2,'Midnight Drive','2021-10-01','album',4),
(3,'Aurora Beats','2023-05-20','EP',2),
(4,'Stone Road','2020-08-12','album',1),
(5,'Carpathian Echoes','2019-11-30','album',3),
(6,'Neon Waves','2024-02-14','single',5);

INSERT INTO album_artist (album_id, artist_id) VALUES
(1,1),(2,2),(3,3),(4,4),(5,5),(6,6),(6,3);

INSERT INTO song (song_id, title, duration_sec, album_id, track_number, genre_id, is_explicit) VALUES
(1,'Sunrise Walk',215,1,1,1,FALSE),
(2,'City Rain',198,1,2,1,FALSE),
(3,'Golden Fields',244,1,3,6,FALSE),
(4,'Midnight Drive',262,2,1,2,FALSE),
(5,'Broken Radio',231,2,2,2,FALSE),
(6,'Highway Dreams',289,2,3,2,FALSE),
(7,'Northern Pulse',205,3,1,4,FALSE),
(8,'Polar Night',238,3,2,4,FALSE),
(9,'Dust and Gold',252,4,1,3,TRUE),
(10,'Stone Road',227,4,2,3,TRUE),
(11,'Mountain Song',270,5,1,6,FALSE),
(12,'Neon Waves',190,6,1,4,FALSE);

INSERT INTO song_artist (song_id, artist_id, role) VALUES
(1,1,'main'),(2,1,'main'),(3,1,'main'),(3,5,'featured'),
(4,2,'main'),(5,2,'main'),(6,2,'main'),
(7,3,'main'),(8,3,'main'),
(9,4,'main'),(10,4,'main'),(10,7,'featured'),
(11,5,'main'),(12,6,'main'),(12,3,'featured');

INSERT INTO lyrics (lyrics_id, song_id, language_id, lyrics_text) VALUES
(1,1,1,'Test lyrics for song 1. Line one. Line two.'),
(2,2,1,'Test lyrics for song 2. Line one. Line two.'),
(3,4,2,'Test lyrics for song 4. Line one. Line two.'),
(4,5,2,'Test lyrics for song 5. Line one. Line two.'),
(5,7,4,'Testtext for song 7. Rad ett. Rad tva.'),
(6,12,3,'Testtext fuer Lied 12. Zeile eins. Zeile zwei.');

INSERT INTO app_user (user_id, username, email, password_hash, country_id) VALUES
(1,'ivan_m','ivan@example.com','hash_001',1),
(2,'olga_k','olga@example.com','hash_002',1),
(3,'john_d','john@example.com','hash_003',2),
(4,'anna_s','anna@example.com','hash_004',5),
(5,'peter_w','peter@example.com','hash_005',4),
(6,'maria_l','maria@example.com','hash_006',6);

INSERT INTO playlist (playlist_id, user_id, name, description, is_public) VALUES
(1,1,'Morning','For a good start of the day',TRUE),
(2,1,'Road','Music for the road',TRUE),
(3,2,'Work','Background music',FALSE),
(4,3,'Sport','For workouts',TRUE),
(5,4,'Relax','Calm tracks',TRUE),
(6,5,'Favorites','My favorites',FALSE);

INSERT INTO playlist_song (playlist_id, song_id, position) VALUES
(1,1,1),(1,2,2),(1,3,3),
(2,4,1),(2,5,2),(2,6,3),
(3,7,1),(3,8,2),(3,12,3),
(4,9,1),(4,10,2),(4,12,3),
(5,3,1),(5,11,2),
(6,1,1),(6,4,2),(6,11,3);

INSERT INTO now_playing (user_id, song_id, started_at, progress_sec, is_paused) VALUES
(1,1,'2026-10-23 10:15:00',45,FALSE),
(2,4,'2026-10-23 10:20:00',120,FALSE),
(3,7,'2026-10-23 10:22:30',10,TRUE),
(4,9,'2026-10-23 10:25:00',200,FALSE),
(5,11,'2026-10-23 10:30:00',60,FALSE);

SELECT u.username, s.title AS song, a.name AS artist, np.progress_sec
FROM now_playing np
JOIN app_user u   ON u.user_id = np.user_id
JOIN song s       ON s.song_id = np.song_id
JOIN song_artist sa ON sa.song_id = s.song_id AND sa.role = 'main'
JOIN artist a     ON a.artist_id = sa.artist_id;
