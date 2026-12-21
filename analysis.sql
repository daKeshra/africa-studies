CREATE TABLE countries(country TEXT PRIMARY KEY, low_income INTEGER);
CREATE TABLE studies(id TEXT PRIMARY KEY, year TEXT, kind TEXT, status TEXT, sponsor TEXT, class TEXT, enrollment INTEGER, basis TEXT);
CREATE TABLE sites(id TEXT, country TEXT, PRIMARY KEY(id,country));
CREATE VIEW country_counts AS
 SELECT country, low_income, count(id) AS studies FROM countries LEFT JOIN sites USING(country)
 GROUP BY country ORDER BY studies DESC,country;
CREATE VIEW annual AS
 SELECT year,count(*) AS studies,sum(kind='INTERVENTIONAL') AS trials,sum(kind='OBSERVATIONAL') AS observational FROM studies GROUP BY year ORDER BY year DESC;
CREATE VIEW summary AS
 SELECT count(*) AS studies,sum(n>1) AS multinational_africa,sum(n) AS pairs,sum(low) AS low_income_presence FROM
 (SELECT id,count(*) AS n,max(low_income) AS low FROM sites JOIN countries USING(country) GROUP BY id);
