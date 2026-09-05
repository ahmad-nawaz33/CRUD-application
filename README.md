<h2>📖 Swagger UI Documentation</h2>

<p>
This project provides interactive API documentation using <b>FastAPI's Swagger UI</b>.
After starting the application, open the following URL in your browser:
</p>

<pre><code>http://localhost:8000/docs</code></pre>

<h3>📸 Swagger UI Preview</h3>

<p align="center">
  <img src="https://github.com/user-attachments/assets/901e565f-9dc9-4b40-8d6b-52422764d13c"
       alt="Swagger UI"
       width="900">
</p>

<p align="center">
  <i>Interactive API documentation generated automatically by FastAPI.</i>
</p>

<h2>🗄️ PostgreSQL Database</h2>

<p>
This project uses <b>PostgreSQL</b> as its relational database.
PostgreSQL runs in a Docker container and stores the application data
persistently using a Docker volume.
</p>

<h3>🐳 Database Configuration</h3>

<p>
The PostgreSQL database is managed using <b>Docker Compose</b>.
The database configuration is loaded from environment variables defined
in the <code>.env</code> file.
</p>

<pre><code>POSTGRES_DB=tasksdb
POSTGRES_USER=taskuser
POSTGRES_PASSWORD=your-password

DATABASE_URL=postgresql://taskuser:your-password@db:5432/tasksdb</code></pre>

<p>
The <code>.env</code> file contains local configuration and credentials and
should <b>not</b> be committed to GitHub. A safe template is provided in
<code>.env.example</code>.
</p>

<h3>📋 Database Schema</h3>

<p>
The <code>tasks</code> table is created automatically when the PostgreSQL
container is initialized.
</p>

<pre><code>CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    done INTEGER NOT NULL DEFAULT 0
);</code></pre>

<p>
The project also includes <code>sql/init.sql</code>, which initializes the
database and inserts example tasks when the database is created.
</p>

<h3>🔍 SQL Query Example</h3>

<p>
One of the SQL queries used by the API is:
</p>

<pre><code>SELECT * FROM tasks;</code></pre>

<h2>🐳 Running with Docker</h2>

<p>
The recommended way to run the project is using <b>Docker Compose</b>.
Docker Compose starts both the FastAPI application and PostgreSQL database
automatically.
</p>

<h3>1️⃣ Start the Application</h3>

<pre><code>docker compose up -d --build</code></pre>

<h3>2️⃣ Check Running Containers</h3>

<pre><code>docker compose ps</code></pre>

<p>
You should see both the FastAPI API container and PostgreSQL database
container running.
</p>

<h3>3️⃣ Access the API</h3>

<p>
Once the containers are running, open:
</p>

<pre><code>http://localhost:8000</code></pre>

<h3>📖 Swagger Documentation</h3>

<pre><code>http://localhost:8000/docs</code></pre>

<h3>❤️ Health Check</h3>

<pre><code>http://localhost:8000/health</code></pre>

<p>
To stop the application:
</p>

<pre><code>docker compose down</code></pre>

<p>
The PostgreSQL data is stored in a Docker volume, so stopping the containers
does not remove the database data.
</p>
