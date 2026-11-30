import mysql.connector
conn=mysql.connector.connect(
    host="localhost",   
    username="root",
    password="Unnatikapath",
    database="disease_prediction"
)
my_cursor=conn.cursor()



create_table="""
CREATE TABLE IF NOT EXISTS employees(
fever BOOLEAN,
headache BOOLEAN,
nausea BOOLEAN,
vomiting BOOLEAN,
fatigue BOOLEAN,
joint_pain BOOLEAN,
skin_rash BOOLEAN,
cough BOOLEAN,
weight_loss BOOLEAN,
yellow_eyes BOOLEAN
);
"""

# my_cursor.execute(create_table)
# print("the table is created")
# insert_query="""
#     INSERT INTO employee(fever,headache,nausea,vomiting,fatigue,joint_pain,skin_rash,cough,weight_loss,yellow_eyes) 
#     VALUES 
# """
conn.commit()
conn.close()

def insert_into_table():
