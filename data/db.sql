CREATE DATABASE IF NOT EXISTS pybooks_db;
USE pybooks_db;

DROP TABLE IF EXISTS users;

CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL,
    department VARCHAR(50),
    salary DECIMAL(10,2) DEFAULT 0.00,
    join_date DATE NOT NULL,
    email VARCHAR(100),
    is_trusted BOOLEAN DEFAULT FALSE,
    active BOOLEAN DEFAULT TRUE
);

INSERT INTO users (id, name, username, password_hash, role, department, salary, join_date, email, is_trusted) VALUES
(10, 'Alec do Nascimento', 'alecn', 'hash10', 'user', 'legal', 3000.00, '2023-04-20', 'alecn@example.com', FALSE),
(20, 'Arthur Assis', 'arthura', 'hash20', 'librarian', 'legal', 5000.00, '2020-05-29', 'arthura@example.com', FALSE),
(30, 'Caio Cesar', 'caioc', 'hash30', 'user', 'finance', 3000.00, '2021-10-01', 'caioc@example.com', FALSE),
(40, 'Daniel da Silva', 'danield', 'hash40', 'librarian', 'finance', 5000.00, '2023-01-30', 'danield@example.com', FALSE),
(50, 'Davi de Oliveira', 'david', 'hash50', 'librarian', 'tech', 5000.00, '2022-10-28', 'david@example.com', FALSE),
(60, 'Gabriel Maia', 'gabrielm', 'hash60', 'user', 'finance', 3000.00, '2024-01-20', 'gabrielm@example.com', FALSE),
(70, 'Gabriel Cavalcante', 'gabrielc', 'hash70', 'librarian', 'tech', 5000.00, '2020-06-18', 'gabrielc@example.com', FALSE),
(80, 'Igor Cruz', 'igorc', 'hash80', 'user', 'finance', 3000.00, '2024-02-15', 'igorc@example.com', FALSE),
(90, 'João David Castro', 'joaodc', 'hash90', 'coordinator', 'tech', 6000.00, '2024-02-08', 'joaodc@example.com', TRUE),
(100, 'João Miguel da Silva', 'joaomds', 'hash100', 'admin', 'legal', 7500.00, '2021-05-20', 'joaomds@example.com', TRUE),
(110, 'João Paulo de Abreu', 'joaopda', 'hash110', 'cfo', 'finance', 15000.00, '2021-12-20', 'joaopda@example.com', TRUE),
(120, 'Jorge Henrique da Silva', 'jorgehds', 'hash120', 'admin', 'finance', 8500.00, '2022-01-11', 'jorgehds@example.com', TRUE),
(130, 'Júlia Pereira Santos', 'juliaps', 'hash130', 'librarian', 'legal', 5000.00, '2020-10-04', 'juliaps@example.com', FALSE),
(140, 'Karoline de Oliveira', 'karolinedo', 'hash140', 'user', 'legal', 3000.00, '2023-04-19', 'karolinedo@example.com', FALSE),
(150, 'Kauã Correia', 'kauac', 'hash150', 'librarian', 'legal', 5000.00, '2020-08-31', 'kauac@example.com', FALSE),
(160, 'Kauan Torres', 'kauant', 'hash160', 'user', 'tech', 3000.00, '2020-08-25', 'kauant@example.com', FALSE),
(170, 'Lara Pessanha', 'larap', 'hash170', 'librarian', 'tech', 5000.00, '2022-03-12', 'larap@example.com', FALSE),
(180, 'LauraSantos', 'lauras', 'hash180', 'user', 'tech', 3000.00, '2022-10-06', 'lauras@example.com', FALSE),
(190, 'Lauro Andrade', 'lauroa', 'hash190', 'ceo', 'exec', 30000.00, '2022-09-08', 'lauroa@example.com', TRUE),
(200, 'Matheus da Silva', 'matheusds', 'hash200', 'librarian', 'finance', 5000.00, '2020-04-01', 'matheusds@example.com', FALSE),
(210, 'Miguel Chaves', 'miguelc', 'hash210', 'user', 'finance', 3000.00, '2022-05-16', 'miguelc@example.com', FALSE),
(220, 'NIcollas Theodoro', 'nicollast', 'hash220', 'user', 'tech', 3000.00, '2022-05-21', 'nicollast@example.com', FALSE),
(230, 'Pedro Henrique Santos', 'pedrohs', 'hash230', 'user', 'tech', 3000.00, '2021-06-05', 'pedrohs@example.com', FALSE),
(240, 'Rayssa da Silva', 'rayssads', 'hash240', 'admin', 'tech', 8500.00, '2021-04-08', 'rayssads@example.com', TRUE),
(250, 'Rebeca Alves', 'rebecaa', 'hash250', 'librarian', 'tech', 5000.00, '2023-01-09', 'rebecaa@example.com', FALSE),
(260, 'Tábatha Tavares', 'tabathat', 'hash260', 'user', 'tech', 3000.00, '2021-03-22', 'tabathat@example.com', FALSE),
(270, 'Vinicius Araujo', 'viniciusa', 'hash270', 'librarian', 'tech', 5000.00, '2023-09-03', 'viniciusa@example.com', FALSE),
(280, 'Yan Tavares', 'yant', 'hash280', 'user', 'tech', 3000.00, '2023-06-13', 'yant@example.com', FALSE);

SELECT * FROM users WHERE department = 'tech';

SELECT name FROM users WHERE salary > 5000.00;

SELECT name, join_date FROM users WHERE join_date > '2022-01-01';

SELECT department, AVG(salary) AS avg_salary FROM users GROUP BY department;

SELECT name, role FROM users WHERE name LIKE '%da Silva%';

SELECT * FROM users WHERE is_trusted = TRUE;

SELECT name, department FROM users WHERE role = 'librarian';

SELECT name, salary FROM users ORDER BY salary DESC;

SELECT name, id FROM users WHERE YEAR(join_date) = 2023;

SELECT name FROM users WHERE department = 'legal' AND salary <= 3000.00;

SELECT name FROM users WHERE role = 'admin';

SELECT name, FLOOR(DATEDIFF('2025-10-06', join_date) / 365) AS years_experience FROM users;

SELECT name, department FROM users ORDER BY name ASC;

SELECT name, role FROM users WHERE name LIKE 'João%';

SELECT department, COUNT(*) AS count_users FROM users GROUP BY department;
