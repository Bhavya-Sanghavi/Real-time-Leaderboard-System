## Real-time Leaderboard System: Interview Explanation

### 1. Short Introduction

This project is a real-time leaderboard system built with FastAPI, SQLite, and Redis-style sorted sets. The main goal was to allow users to register, log in, submit scores for different games, and instantly see ranked leaderboard results. I used FastAPI for the backend, SQLite for persistent storage, and Redis logic for fast leaderboard ranking operations.

### 2. Problem It Solves

In many gaming or competition platforms, you need two things at the same time:

- very fast ranking updates
- permanent storage of score history

If I only use a traditional database, ranking queries can become slower as data grows. If I only use Redis or an in-memory store, I risk losing historical records. So in this project I combined both approaches:

- SQLite stores the score history permanently
- Redis sorted sets handle fast leaderboard ordering

That gives both performance and persistence.

### 3. Tech Stack

- FastAPI for building the web application and routes
- SQLite with SQLAlchemy for storing users and score records
- Redis logic through `fakeredis` for leaderboard ranking
- Jinja2 templates for rendering the frontend pages
- JWT for authentication
- bcrypt password hashing through Passlib
- TailwindCSS CDN for simple UI styling

### 4. How the System Works

The flow of the system is:

1. A new user registers with a username and password.
2. The password is hashed before storing it in the database.
3. The user logs in, and the system creates a JWT access token.
4. That token is stored in a cookie.
5. When the user submits a score, the backend reads the token, identifies the user, and saves the score in two places:
   - Redis sorted set for real-time ranking
   - SQLite database for permanent history
6. When the leaderboard is opened, the app fetches scores from both sources, merges them, keeps the best score per user, and sorts the final list in descending order.

### 5. Database Design

There are two main tables in SQLite:

- `users`
  - `id`
  - `username`
  - `hashed_password`

- `scores`
  - `id`
  - `user_id`
  - `game`
  - `score`
  - `timestamp`

This design separates authentication data from gameplay score data, which keeps the schema cleaner and easier to extend.

### 6. Key Backend Logic

One of the most important parts is the combined leaderboard function.

It does three things:

- reads the latest ranking data from Redis
- reads persisted score history from SQLite
- merges them so each user appears once with their highest score

This is useful because Redis gives fast leaderboard access, while SQLite provides backup and history. So even if one data source is used mainly for speed and the other for storage, the UI can present a unified result.

### 7. Security Features

For security, I included:

- password hashing using bcrypt
- JWT-based authentication
- server-side validation of score values
- duplicate username check during registration

So the system does not store plain text passwords, and only authenticated users can submit scores.

### 8. Frontend

The frontend is intentionally simple. I used Jinja2 templates and TailwindCSS to create pages for:

- home page
- login
- register
- submit score
- leaderboard view

The goal was to keep the interface lightweight and make the backend logic the main focus of the project.

### 9. What I Learned

This project helped me understand:

- how authentication works in a web app
- how to combine a relational database with an in-memory store
- how sorted sets are useful for ranking systems
- how to design a small full-stack application with clear flow from UI to backend to database

### 10. Challenges and Tradeoffs

A key design challenge was balancing speed and persistence.

- Redis is great for fast leaderboard operations
- SQLite is better for long-term storage

So instead of choosing only one, I used both and merged the results.

Another tradeoff is that the current project uses `fakeredis`, which is good for development and demonstration, but in production I would replace it with a real Redis server.

### 11. How I Would Improve It

If I continued this project, I would improve it by:

- replacing `fakeredis` with real Redis
- adding WebSockets for live leaderboard updates without refreshing the page
- storing only best score or supporting multiple leaderboard rules
- improving token handling and logout flow
- adding tests for authentication and score submission
- adding pagination or filtering for larger leaderboards

### 12. 60-Second Interview Version

This project is a real-time leaderboard system where users can register, log in, submit scores, and view rankings for different games. I built it using FastAPI, SQLite, and Redis-style sorted sets. The main idea was to combine speed and persistence: Redis handles fast ranking operations, while SQLite stores the score history permanently. When a user submits a score, the backend validates it, authenticates the user with JWT, stores the score in both systems, and then generates a merged leaderboard showing the highest score per user. This project helped me understand backend design, authentication, database modeling, and how to use the right storage system for the right task.

### 13. Simple "Explain the Architecture" Answer

The architecture is a small full-stack web application. The frontend uses Jinja templates for forms and leaderboard pages. FastAPI handles the routing and business logic. SQLite stores user accounts and score history. Redis sorted sets are used for fast ranking retrieval. Authentication is handled using JWT tokens stored in cookies. So overall, the architecture separates concerns clearly: UI, application logic, fast ranking store, and persistent storage.

### 14. If the Interviewer Asks "Why Did You Use Redis?"

I used Redis because leaderboards are a ranking problem, and Redis sorted sets are very efficient for that. They allow fast insertion and retrieval of scores in sorted order, which is ideal for top-N leaderboard operations. A relational database can store the data permanently, but Redis is better optimized for fast real-time ranking access.

### 15. If the Interviewer Asks "Why SQLite?"

I used SQLite because this was a lightweight project and SQLite is simple to set up, easy to integrate with SQLAlchemy, and good enough for a prototype or internship-level project. It allowed me to persist users and score history without needing a more complex database setup.

### 16. If the Interviewer Asks "What Makes It Real-Time?"

It is real-time in the sense that leaderboard ranking is updated immediately when a new score is submitted, because the score is inserted into a Redis-style sorted set right away. The leaderboard page then reads that ranking data directly. In a more advanced version, I would make it fully live on the frontend using WebSockets so the page updates automatically without refresh.

### 17. Honest Note You Can Say if They Ask About Limitations

Right now the project simulates Redis using `fakeredis`, so it demonstrates the architecture and logic, but for production I would switch to a real Redis instance. Also, the frontend is intentionally simple because I focused more on backend design and data flow.
