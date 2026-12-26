import pyodbc

cnxn = pyodbc.connect("DSN=test;PWD=password")
cursor = cnxn.cursor()
