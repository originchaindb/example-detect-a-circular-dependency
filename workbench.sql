-- Detect a circular dependency
-- Run each statement separately in a fresh development database.

CREATE TABLE unishop.modules (id TEXT PRIMARY KEY, parent TEXT);

INSERT INTO unishop.modules VALUES ('Editor', 'Fonts'), ('Fonts', 'Editor'), ('Theme', 'Fonts');

SELECT id, parent
FROM unishop.modules
ORDER BY id;

SELECT a.id, b.id
FROM unishop.modules a
JOIN unishop.modules b ON a.parent = b.id
WHERE b.parent = a.id
AND a.id = 'Editor';
