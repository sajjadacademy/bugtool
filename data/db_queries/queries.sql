-- MySQL
SELECT user, authentication_string FROM mysql.user;
SELECT host, user, password FROM mysql.user;
SELECT schema_name FROM information_schema.schemata;

-- PostgreSQL
SELECT usename, passwd FROM pg_shadow;
SELECT datname FROM pg_database;

-- MSSQL
SELECT name, password_hash FROM sys.sql_logins;
SELECT name FROM master.dbo.sysdatabases;
