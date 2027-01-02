CREATE TABLE IF NOT EXISTS waste_images (
  id SERIAL PRIMARY KEY,
  waste_id INTEGER NOT NULL REFERENCES wastes(id) ON DELETE CASCADE,
  image_url VARCHAR(255) NOT NULL
);

ALTER TYPE waste_condition ADD VALUE IF NOT EXISTS 'bersih & kering';
ALTER TYPE waste_condition ADD VALUE IF NOT EXISTS 'kotor / basah';
ALTER TYPE waste_condition ADD VALUE IF NOT EXISTS 'campuran';
ALTER TYPE waste_condition ADD VALUE IF NOT EXISTS 'rusak / pecah';