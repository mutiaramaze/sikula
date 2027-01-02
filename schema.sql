CREATE TYPE waste_condition AS ENUM ('bersih','kotor','kering','basah');
CREATE TYPE project_status AS ENUM ('in_progress','completed');
CREATE TYPE education_status AS ENUM ('started','completed');
CREATE TYPE chat_sender AS ENUM ('user','kula');

CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(150) NOT NULL UNIQUE,
  password_hash VARCHAR(100) NOT NULL,
  avatar_url VARCHAR(255),
  created_at TIMESTAMP DEFAULT now(),
  updated_at TIMESTAMP DEFAULT now()
);
CREATE TABLE waste_categories (
  id SERIAL PRIMARY KEY,
  name VARCHAR(50) NOT NULL UNIQUE
);
CREATE TABLE wastes (
  id SERIAL PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  category_id INTEGER NOT NULL REFERENCES waste_categories(id),
  image_url VARCHAR(255),
  description TEXT,
  weight_kg DECIMAL(5,2) CHECK (weight_kg >= 0),
  condition waste_condition,
  created_at TIMESTAMP DEFAULT now()
);
CREATE TABLE waste_projects (
  id SERIAL PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  waste_id INTEGER NOT NULL REFERENCES wastes(id) ON DELETE CASCADE,
  title VARCHAR(150) NOT NULL,
  status project_status NOT NULL DEFAULT 'in_progress',
  created_at TIMESTAMP DEFAULT now(),
  completed_at TIMESTAMP
);
CREATE TABLE processing_steps (
  id SERIAL PRIMARY KEY,
  project_id INTEGER NOT NULL REFERENCES waste_projects(id) ON DELETE CASCADE,
  step_order INTEGER NOT NULL,
  instruction TEXT NOT NULL,
  is_completed BOOLEAN NOT NULL DEFAULT false,
  completed_at TIMESTAMP
);
CREATE TABLE educations (
  id SERIAL PRIMARY KEY,
  title VARCHAR(150) NOT NULL,
  summary VARCHAR(255),
  duration_minutes INTEGER,
  content TEXT,
  icon_url VARCHAR(255),
  theme_color VARCHAR(20),
  created_at TIMESTAMP DEFAULT now()
);
CREATE TABLE user_educations (
  id SERIAL PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  education_id INTEGER NOT NULL REFERENCES educations(id) ON DELETE CASCADE,
  status education_status NOT NULL DEFAULT 'started',
  last_accessed_at TIMESTAMP DEFAULT now(),
  UNIQUE (user_id, education_id)
);
CREATE TABLE kula_chats (
  id SERIAL PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  waste_id INTEGER REFERENCES wastes(id) ON DELETE SET NULL,
  sender chat_sender NOT NULL,
  message TEXT NOT NULL,
  attachment_url VARCHAR(255),
  created_at TIMESTAMP DEFAULT now()
);

INSERT INTO waste_categories (name) VALUES
  ('Plastik'), ('Organik'), ('Elektronik'), ('Lainnya');
