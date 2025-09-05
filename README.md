This Python script allows you to convert one or more .csv files in your current working directory into structured SQLite database tables.

For current release/version of program see tag page!

What it does:

	This project converts .csv data files into SQLite database tables. Its purpose is to create a structured
  	database schema for each CSV file by asking the user to define data types and constraints for each column. 
  	As a result, a .db SQLite database file is generated with user-defined specifications.

How to run:

	1.	Place all .csv files in the same directory as csv_to_db.py.
	2.	Open a terminal and navigate to that directory.
       for windows like => cd C:\Users\Your_name\Projects\csv-to-db
       for mac and linux like =>cd /Users/Your_name/Projects/csv-to-db
	3.	Run the script with the following command:
       python csv_to_db.py
	4.	Follow the on-screen prompts to define table and column specifications.
