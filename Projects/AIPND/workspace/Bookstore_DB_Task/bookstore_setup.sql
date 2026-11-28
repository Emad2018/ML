CREATE TABLE IF NOT EXISTS Authors(author_id PK, name, birth_year); 
CREATE TABLE IF NOT EXISTS Books(book_id PK, title, author_id FK, price); 
CREATE TABLE IF NOT EXISTS Sales(sale_id PK, book_id FK, sale_date, quantity)