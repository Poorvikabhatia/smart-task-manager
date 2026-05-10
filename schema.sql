CREATE TABLE "user" (

    id SERIAL PRIMARY KEY,

    name VARCHAR(100),

    email VARCHAR(100) UNIQUE,

    password VARCHAR(200)

);

CREATE TABLE task (

    id SERIAL PRIMARY KEY,

    title VARCHAR(200),

    description TEXT,

    priority VARCHAR(50),

    status VARCHAR(50),

    created_date TIMESTAMP,

    user_id INTEGER REFERENCES "user"(id)

);