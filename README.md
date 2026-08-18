<h2>📖 Swagger UI Documentation</h2>

<p>
This project provides interactive API documentation using <b>FastAPI's Swagger UI</b>.
After starting the server, open the following URL in your browser:
</p>

<pre><code>http://127.0.0.1:8000/docs</code></pre>

<h3>📸 Swagger UI Preview</h3>

<p align="center">
  <img src="https://github.com/user-attachments/assets/901e565f-9dc9-4b40-8d6b-52422764d13c"
       alt="Swagger UI"
       width="900">
</p>

<p align="center">
  <i>Interactive API documentation generated automatically by FastAPI.</i>
</p>

<h2>🗄️ SQLite Database</h2>

<p>
This project uses <b>SQLite</b> as the database because it is lightweight,
serverless, and stores the application data in a single file.
</p>

<h3>📁 Database Location</h3>

<p>
The SQLite database is automatically created in the project root directory:
</p>

<pre><code>tasks.db</code></pre>

<p>
The database and <code>tasks</code> table are created automatically when the
application starts. Three example tasks are inserted only when the table is empty.
</p>

<h3>🔍 SQL Query Example</h3>

<p>
One of the SQL queries executed during this assignment was:
</p>

<pre><code>SELECT * FROM tasks;</code></pre>

<h3>📸 Database Preview</h3>

<p align="center">
  <img src="https://github.com/user-attachments/assets/f0903d38-0e09-469d-9429-75aafb970205"
       alt="SQLite Database"
       width="900">
</p>

<p align="center">
  <i>SQLite database viewed using DB Browser for SQLite.</i>
</p>

<h2>🚀 Running the Project</h2>

<pre><code>pip install -r requirements.txt
uvicorn main:app --reload</code></pre>

<p>
Once the server starts, open:
</p>

<pre><code>http://127.0.0.1:8000</code></pre>

<p>
Swagger documentation:
</p>

<pre><code>http://127.0.0.1:8000/docs</code></pre>
