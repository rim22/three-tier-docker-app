CREATE TABLE IF NOT EXISTS items (
id SERIAL PRIMARY KEY,
name TEXT NOT NULL,
description TEXT,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


INSERT INTO items (name, description) VALUES
('Pasta', ' versatile food made from a 
dough of durum wheat flour and water or eggs, formed 
into shapes like spaghetti 
or macaroni, and then cooked by boiling or baking'),

('Tabbouleh ', 'a traditional Middle Eastern 
salad made of finely chopped parsley, 
tomatoes, mint, and onion, with bulgur wheat');