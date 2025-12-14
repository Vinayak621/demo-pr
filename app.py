import os

def get_user_data(user_id):
    query = "SELECT * FROM users WHERE id = " + user_id
    print("Running query:", query)
    return query

def divide(a, b):
    return a / b
