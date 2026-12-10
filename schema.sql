-- Struktura databáze ukázkového IS „Školní knihovna“.

DROP TABLE IF EXISTS sklad;
DROP TABLE IF EXISTS typy;


CREATE TABLE "sklad" (
	"id"	INTEGER NOT NULL UNIQUE,
	"typ"	TEXT NOT NULL,
	"znacka"	TEXT NOT NULL,
	"barva"	TEXT NOT NULL,
	"pocet"	INTEGER NOT NULL,
	"tiskne_se"	INTEGER NOT NULL,
	PRIMARY KEY("id" AUTOINCREMENT)
);

CREATE TABLE "typy" (
	"id"	INTEGER NOT NULL UNIQUE,
	"nazev"	TEXT NOT NULL UNIQUE,
	"teplota_tryska"	INTEGER NOT NULL,
	"teplota_podlozka"	INTEGER NOT NULL,
	PRIMARY KEY("id" AUTOINCREMENT)
);


