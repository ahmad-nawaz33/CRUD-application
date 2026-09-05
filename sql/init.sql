CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    done INTEGER NOT NULL DEFAULT 0
);

INSERT INTO tasks (title, done)
SELECT 'Learn FastAPI', 0
WHERE NOT EXISTS (SELECT 1 FROM tasks);

INSERT INTO tasks (title, done)
SELECT 'Complete CRUD Assignment', 0
WHERE NOT EXISTS (SELECT 1 FROM tasks WHERE title = 'Complete CRUD Assignment');

INSERT INTO tasks (title, done)
SELECT 'Push Project to GitHub', 0
WHERE NOT EXISTS (SELECT 1 FROM tasks WHERE title = 'Push Project to GitHub');