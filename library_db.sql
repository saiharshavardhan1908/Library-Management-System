create database library_db;
use library_db;

create table books(
		book_id int primary key,
        book_name varchar(50),
        author varchar(50),
        category varchar(50),
        qunatity int,
        available_quantity int
);
create table students(
		student_id int primary key,
        student_name varchar(50),
        department varchar(50)
);

create	table issued_books(
		issue_id int auto_increment primary key,
        student_id int,
        book_id int,
		issue_date date,
        status varchar(50)
        );
