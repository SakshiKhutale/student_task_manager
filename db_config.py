import mysql.connector

def get_database_connection():

    connection=mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="3fhiLmA9ZQzqcR2.root",
        password="iM3qP1wpb2voBYmd",
        database="student_task_manager",
        port=4000
    )
    return connection