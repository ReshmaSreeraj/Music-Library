# Music Library Management System with Membership & Payment Scheme
# Author: Abhiram S
# Class :12 A

import mysql.connector as ms
# Connect with MySQL
def sqlconnect():
    return ms.connect(
        host="localhost",
        user="root",
        password="Abhiram05@",
        database="musicdb")

# Create the Tables

def tables():
    mycon=sqlconnect()
    cur=mycon.cursor()
    query1='''CREATE TABLE IF NOT EXISTS songs(
            song_id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(50),
            artist VARCHAR(50),
            genre VARCHAR(30))AUTO_INCREMENT = 100'''
    cur.execute(query1)
    query2='''CREATE TABLE IF NOT EXISTS users(
            user_id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(50),
            plan VARCHAR(20))'''
    cur.execute(query2)
    query3='''CREATE TABLE IF NOT EXISTS payments(
            payment_id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT,
            amount DECIMAL(10,2),
            payment_date DATE,
            FOREIGN KEY(user_id) REFERENCES users(user_id))'''
    cur.execute(query3)
    mycon.commit()
    mycon.close()

#Add song
    
def add_song():
    mycon= sqlconnect()
    cur = mycon.cursor()
    title = input("Enter Song Title: ")
    artist = input("Enter Artist Name: ")
    genre = input("Enter Genre: ")
    data=(title, artist, genre)
    query="INSERT INTO songs(title, artist, genre) VALUES (%s, %s, %s)" 
    cur.execute(query,data)
    mycon.commit()
    mycon.close()
    print("Song added successfully\n")
    
#Display the available songs in the Library
    
def view_songs():
    mycon = sqlconnect()
    cur = mycon.cursor()
    cur.execute("SELECT COUNT(*) FROM songs")
    count=cur.fetchone()[0]
    if count==0:
        print("No songs available in the library\n")
        mycon.close()
        return
    cur.execute("SELECT * FROM songs")
    songs = cur.fetchall()
    print("-------------------------- MUSIC LIBRARY----------------------------------")
    print(f"{'ID':<5}| {'TITLE':<25}| {'ARTIST':<20}| {'GENRE':<15}|")
    print("--------------------------------------------------------------------------")
    for i in songs:
        print(f"{i[0]:<5}| {i[1]:<25}| {i[2]:<20}| {i[3]:<15}|")

    mycon.close()
    
#Delete a song
    
def delete_song():
    mycon=sqlconnect()
    cur=mycon.cursor()
    cur.execute("SELECT COUNT(*) FROM songs")
    count=cur.fetchone()[0]
    if count == 0:
        print("No songs available to delete\n")
        mycon.close()
        return
    view_songs()
    song_id = input("Enter Song ID to delete: ").strip()
    # use parameterized query
    try:
        sid = int(song_id)
    except ValueError:
        print("Invalid ID.")
        mycon.close()
        return
    query="DELETE FROM songs WHERE song_id = %s"
    cur.execute(query, (sid,))
    mycon.commit()
    mycon.close()
    print("Song deleted")
    
#Search a Song by Title
    
def search_song_by_title():
    mycon=sqlconnect()
    cur=mycon.cursor()
    cur.execute("SELECT COUNT(*) FROM songs")
    count=cur.fetchone()[0]
    if count==0:
        print("No songs available to search\n")
        mycon.close()
        return
    title=input("Enter Song Title keyword: ")
    query="SELECT * FROM songs WHERE title LIKE %s"
    cur.execute(query,("%"+title+"%",))
    data=cur.fetchall()
    if not data:
        print("No matching songs found")
    else:
        print("----------------------- SONG DETAILS (Title Search) -------------------------")
        print(f"{'ID':<5} | {'TITLE':<25} | {'ARTIST':<20} | {'GENRE':<15}")
        print("-" * 75)
        for s in data:
            print(f"{s[0]:<5} | {s[1]:<25} | {s[2]:<20} | {s[3]:<15}")
        print()
    mycon.close()

#Search a Song by Artist

def search_song_by_artist():
    mycon=sqlconnect()
    cur=mycon.cursor()
    cur.execute("SELECT COUNT(*) FROM songs")
    count=cur.fetchone()[0]
    if count==0:
        print("No songs available to search\n")
        mycon.close()
        return
    artist=input("Enter Artist Name keyword: ")
    query="SELECT * FROM songs WHERE artist LIKE %s"
    cur.execute(query,("%"+artist+"%",))
    data=cur.fetchall()
    if not data:
        print("No matching songs found for that artist")
    else:
        print("----------------------- SONG DETAILS (Artist Search) ------------------------")
        print(f"{'ID':<5} | {'TITLE':<25} | {'ARTIST':<20} | {'GENRE':<15}")
        print("-" * 75)
        for s in data:
            print(f"{s[0]:<5} | {s[1]:<25} | {s[2]:<20} | {s[3]:<15}")
        print()
    mycon.close()

#Search a Song by Genre

def search_song_by_genre():
    mycon=sqlconnect()
    cur=mycon.cursor()
    cur.execute("SELECT COUNT(*) FROM songs")
    count=cur.fetchone()[0]
    if count==0:
        print("No songs available to search\n")
        mycon.close()
        return
    genre=input("Enter Genre keyword: ")
    query="SELECT * FROM songs WHERE genre LIKE %s"
    cur.execute(query,("%"+genre+"%",))
    data=cur.fetchall()
    if not data:
        print("No matching songs found for that genre")
    else:
        print("----------------------- SONG DETAILS (Genre Search) -------------------------")
        print(f"{'ID':<5} | {'TITLE':<25} | {'ARTIST':<20} | {'GENRE':<15}")
        print("-" * 75)
        for s in data:
            print(f"{s[0]:<5} | {s[1]:<25} | {s[2]:<20} | {s[3]:<15}")
        print()
    mycon.close()

membership_cost={"Free": 0.0,"Silver": 199.0,"Gold": 299.0,"Platinum": 499.0}

#Adding New User

def add_user():
    mycon=sqlconnect()
    cur=mycon.cursor()
    name = input("Enter User Name: ")
    print("Available Plans\n* Free\n* Silver\n* Gold\n* Platinum")
    plan=input("Choose Plan: ")

    if plan not in membership_cost:
        print("Invalid plan.\n")
        mycon.close()
        return
    cur.execute("INSERT INTO users(name, plan) VALUES (%s, %s)", (name, plan))
    mycon.commit()
    amount=membership_cost[plan]
    cur.execute("SELECT MAX(user_id)FROM users")
    userid=cur.fetchone()[0]
    query= '''INSERT INTO payments(user_id, amount, payment_date)
        VALUES (%s,%s,CURDATE())'''
    cur.execute(query,(userid,amount))
    mycon.commit()
    print(f"User added with {plan} plan. Payment Rs.{amount} recorded")
    print()
    mycon.close()
    
#Display the Users
    
def view_users():
    mycon=sqlconnect()
    cur=mycon.cursor()
    cur.execute("SELECT * FROM users")
    users = cur.fetchall()
    print("\n-------------- USER LIST ---------------")
    print(f"{'ID':<5} | {'NAME':<20} | {'PLAN':<12}")
    print("-" * 45)
    for u in users:
        print(f"{u[0]:<5} | {u[1]:<20} | {u[2]:<12}")
    print()
    mycon.close()
    
#Existing User Plans can be upgraded
    
def upgrade_plan():
    mycon=sqlconnect()
    cur =mycon.cursor()
    cur.execute("SELECT COUNT(*) FROM users")
    count=cur.fetchone()[0]
    if count==0:
        print("No users available. Please add users first\n")
        mycon.close()
        return
    view_users()
    userid = input("Enter User ID: ")
    print("Available Plans\n* Free\n* Silver\n* Gold\n* Platinum")
    new_plan=input("Enter New Plan: ")
    if new_plan not in membership_cost:
        print("Invalid plan")
        mycon.close()
        return
    cur.execute("UPDATE users SET plan=%s WHERE user_id=%s", (new_plan, userid))
    mycon.commit()
    amount = membership_cost[new_plan]
    query='''INSERT INTO payments(user_id, amount, payment_date)
        VALUES (%s, %s, CURDATE())'''
    cur.execute(query,(userid, amount))
    mycon.commit()
    print("Upgraded your plan successfully\n")
    
#To view the Payments
    
def view_payments():
    mycon=sqlconnect()
    cur=mycon.cursor()
    cur.execute('''SELECT p.payment_id, u.name, p.amount, p.payment_date
        FROM payments p,users u where p.user_id=u.user_id''')
    payments = cur.fetchall()
    print("\n------------------ PAYMENT RECORDS---------------------")
    print(f"{'PID':<5} | {'USER':<20} | {'AMOUNT':<10} | {'DATE':<12}")
    print("-" * 55)
    for p in payments:
        print(f"{p[0]:<5} | {p[1]:<20} | Rs.{p[2]:<10} | {str(p[3]):<12}")
    print()
    mycon.close()
#Music library menu
def start():
    tables()
    while True:
        print("---------MUSIC LIBRARY MENU----------")
        print("1. Add Song")
        print("2. View Songs")
        print("3. Delete Song")
        print("4. Search Song by Title")
        print("5. Search Song by Artist")
        print("6. Search Song by Genre")
        print("7. Add User")
        print("8. View Users")
        print("9. Upgrade Membership Plan")
        print("10. View Payment Records")
        print("11. Exit")
        try:
            choice=int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.\n")
            continue
        if choice==1:
            add_song()
        elif choice==2:
            view_songs()
        elif choice == 3:
            delete_song()
        elif choice==4:
            search_song_by_title()
        elif choice==5:
            search_song_by_artist()
        elif choice==6:
            search_song_by_genre()
        elif choice ==7:
            add_user()
        elif choice==8:
            view_users()
        elif choice==9:
            upgrade_plan()
        elif choice==10:
            view_payments()
        elif choice==11:
            print("Thank you for using the Music Library System!")
            break
        else:
            print("Invalid choice.\n")

#Program starts from here
start()
