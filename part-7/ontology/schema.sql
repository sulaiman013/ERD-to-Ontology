-- My ontology, in Snowflake tables. Not Snowflake's Business Ontology, which is a preview and not switched on in this account.
-- The columns follow its fields, so that the entries could be moved there later.
CREATE OR REPLACE SCHEMA acme_ontology;

CREATE OR REPLACE TABLE acme_ontology.entries (
  entry_id INT NOT NULL, domain STRING NOT NULL, name STRING NOT NULL, kind STRING NOT NULL,
  definition STRING NOT NULL, synonyms ARRAY, formula STRING, status STRING NOT NULL,
  CONSTRAINT pk_entries PRIMARY KEY (entry_id));

CREATE OR REPLACE TABLE acme_ontology.relationships (
  source_id INT NOT NULL, relationship_type STRING NOT NULL, target_id INT NOT NULL, because STRING NOT NULL,
  CONSTRAINT fk_source FOREIGN KEY (source_id) REFERENCES acme_ontology.entries (entry_id),
  CONSTRAINT fk_target FOREIGN KEY (target_id) REFERENCES acme_ontology.entries (entry_id));

CREATE OR REPLACE TABLE acme_ontology.relationship_types (relationship_type STRING NOT NULL, reads STRING NOT NULL, reads_back STRING NOT NULL);

-- One spelling for a word: small letters, no plural s. Words that carry nothing are left out.
CREATE OR REPLACE FUNCTION acme_ontology.words_of(words STRING) RETURNS ARRAY AS
$$
  ARRAY_DISTINCT(TRANSFORM(
    FILTER(REGEXP_SUBSTR_ALL(LOWER(words), '[a-z0-9]+'),
      w STRING -> NOT ARRAY_CONTAINS(w::VARIANT, SPLIT('a an and are as at be been but by can did do does for from had has have how i if in into is it its me my no not of on or our out so than that the their them there these they this to us was we were what when where which who why will with you your much many any all about get give show tell list one', ' ')::ARRAY)),
    w STRING -> IFF(LENGTH(w) > 3 AND ENDSWITH(w, 'ies'), LEFT(w, LENGTH(w) - 3) || 'y', IFF(LENGTH(w) > 3 AND ENDSWITH(w, 's') AND NOT ENDSWITH(w, 'ss'), LEFT(w, LENGTH(w) - 1), w))))
$$;

-- Every word of every entry once, with the best place it stands in: name 6, synonym 5, first paragraph 3, the rest 1.
CREATE OR REPLACE TABLE acme_ontology.words (word STRING, entry_id INT, points INT);

-- Search: the points of the words that match, rare words count more. A synonym or name that stands in the question as a whole adds a bonus.
CREATE OR REPLACE FUNCTION acme_ontology.search(question STRING) RETURNS TABLE (name STRING, domain STRING, kind STRING, summary STRING, synonyms ARRAY, score FLOAT) AS
$$
  WITH asked AS (SELECT value::STRING AS word FROM TABLE(FLATTEN(acme_ontology.words_of(question)))),
       rare AS (SELECT word, LN(1 + 40 / COUNT(DISTINCT entry_id)) AS weight FROM acme_ontology.words GROUP BY word),
       hits AS (SELECT w.entry_id, SUM(w.points * r.weight) AS score FROM asked AS a JOIN acme_ontology.words AS w ON w.word = a.word JOIN rare AS r ON r.word = a.word GROUP BY w.entry_id),
       whole AS (SELECT e.entry_id, MAX(ARRAY_SIZE(acme_ontology.words_of(s.value::STRING))) * 8 AS bonus
                 FROM acme_ontology.entries AS e, LATERAL FLATTEN(ARRAY_APPEND(e.synonyms, e.name)) AS s
                 WHERE ARRAY_SIZE(acme_ontology.words_of(s.value::STRING)) > 0
                   AND ARRAY_SIZE(ARRAY_EXCEPT(acme_ontology.words_of(s.value::STRING), acme_ontology.words_of(question))) = 0
                 GROUP BY e.entry_id)
  SELECT e.name, e.domain, e.kind, SPLIT_PART(e.definition, '\n\n', 1), e.synonyms, h.score + COALESCE(b.bonus, 0)
  FROM hits AS h JOIN acme_ontology.entries AS e ON e.entry_id = h.entry_id LEFT JOIN whole AS b ON b.entry_id = h.entry_id
  WHERE e.status = 'APPROVED'
$$;

-- The neighbours of one entry, read from its side.
CREATE OR REPLACE FUNCTION acme_ontology.neighbours(entry STRING) RETURNS TABLE (reads STRING, name STRING, summary STRING, because STRING) AS
$$
  SELECT t.reads, b.name, SPLIT_PART(b.definition, '\n\n', 1), r.because
  FROM acme_ontology.relationships AS r JOIN acme_ontology.entries AS a ON a.entry_id = r.source_id JOIN acme_ontology.entries AS b ON b.entry_id = r.target_id
  JOIN acme_ontology.relationship_types AS t ON t.relationship_type = r.relationship_type WHERE LOWER(a.name) = LOWER(entry)
  UNION ALL
  SELECT t.reads_back, a.name, SPLIT_PART(a.definition, '\n\n', 1), r.because
  FROM acme_ontology.relationships AS r JOIN acme_ontology.entries AS a ON a.entry_id = r.source_id JOIN acme_ontology.entries AS b ON b.entry_id = r.target_id
  JOIN acme_ontology.relationship_types AS t ON t.relationship_type = r.relationship_type WHERE LOWER(b.name) = LOWER(entry)
$$;
