CREATE DATABASE IF NOT EXISTS meu_banco_ads;
USE meu_banco_ads;

CREATE TABLE IF NOT EXISTS noticias_ti (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(255),
    link TEXT,
    data_coleta DATETIME
);
