-- Testovací data

INSERT INTO typy (id, nazev, teplota_tryska, teplota_podlozka) VALUES
    (1, 'PLA',       210, 60),
    (2, 'PETG',      240, 90),
    (3, 'TPU',       235, 65),
    (4, 'PC Blend',  275, 110);

INSERT INTO sklad (id, typ, znacka, barva, pocet, tiskne_se) VALUES
    (1,  'PLA',     'Prusament',   'Galaxy Black', 3, 0),
    (2,  'PLA',     'Prusament',   'Lipstick Red', 1, 0),
    (3,  'PLA',     'Filament PM', 'Bílá',          4, 0),
    (4,  'PLA',     'Filament PM', 'Šedá',          2, 0),
    (5,  'PETG',    'Prusament',   'Prusa Orange',  2, 0),
    (6,  'PETG',    'Prusament',   'Jet Black',     3, 0),
    (7,  'PETG',    'Renkforce',   'Průhledná',     2, 0),
    (8,  'PETG',    'Renkforce',   'Modrá',         1, 0),
    (9,  'TPU',     'Prusament',   'Flex98 Černá',  1, 0),
    (10, 'PC Blend','Prusament',   'Urban Grey',    2, 0),
    (11, 'PC Blend','Prusament',   'Jet Black',     1, 0);


