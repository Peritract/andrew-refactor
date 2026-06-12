DROP TABLE score;
DROP TABLE user;
DROP TABLE level;

CREATE TABLE level (
    level_id INTEGER PRIMARY KEY AUTOINCREMENT,
    level_name TEXT
);

CREATE TABLE user (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_name TEXT
);

CREATE TABLE score (
    score_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    level_id INTEGER NOT NULL,
    score INT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES user(user_id),
    FOREIGN KEY (level_id) REFERENCES level(level_id)
);

INSERT INTO level
    (level_name)
VALUES
    ('The Sewers'),
    ('The Sewers: Secret Tunnel'),
    ('The Market: Part I'),
    ('The Market: Part II'),
    ('The Market: Part III')
;

INSERT INTO user
    (user_name)
VALUES
    ('Jonty'),
    ('Ben-HR'),
    ('Ben'),
    ('Suzi'),
    ('OV3RL0RD')
;

INSERT INTO score
    (user_id, level_id, score)
VALUES
    (1, 1, 10),
    (1, 1, 23),
    (2, 1, 87),
    (3, 1, 6),
    (3, 1, 17),
    (3, 1, 450),
    (3, 1, 68),
    (5, 1, 1013),
    (4, 2, 303),
    (4, 2, 321),
    (5, 1, 208)
;