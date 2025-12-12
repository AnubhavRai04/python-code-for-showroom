#modules
import mysql.connector as mc

#database and tables
mydb = mc.connect(host='localhost',user='root',password=' ')

mycursor = mydb.cursor()

mycursor.execute("CREATE DATABASE IF NOT EXISTS Showroom")

mycursor.execute("USE Showroom")

mycursor.execute("CREATE TABLE IF NOT EXISTS Admin (username VARCHAR(20) NOT NULL PRIMARY KEY, password VARCHAR(15) NOT NULL)")

mycursor.execute("CREATE TABLE IF NOT EXISTS user (username VARCHAR(20) NOT NULL PRIMARY KEY, password VARCHAR(15) NOT NULL)")

mycursor.execute('''CREATE TABLE IF NOT EXISTS cars (
    car_id INT AUTO_INCREMENT PRIMARY KEY,
    brand VARCHAR(50) NOT NULL,
    model VARCHAR(50) NOT NULL,
    color VARCHAR(30) NOT NULL,
    price INT NOT NULL,
    fuel_type VARCHAR(20) NOT NULL,
    engine VARCHAR(50),
    seating_capacity INT,
    mileage VARCHAR(20),
    stock INT DEFAULT 1
);''')

mycursor.execute('''CREATE TABLE IF NOT EXISTS booking (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(20) NOT NULL,
    car_id INT NOT NULL,
    booking_date DATE NOT NULL,
    status VARCHAR(20) DEFAULT 'Pending'
);''')

mycursor.execute('''CREATE TABLE IF NOT EXISTS testdrive (
    testdrive_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(20) NOT NULL,
    car_id INT NOT NULL,
    drive_date DATE NOT NULL,
    drive_time VARCHAR(20),
    status VARCHAR(20) DEFAULT 'Pending'
);''')

mycursor.execute('''CREATE TABLE IF NOT EXISTS sessions (
    session_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(20) NOT NULL,
    role VARCHAR(10) NOT NULL,
    login_time DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);''')


mydb.commit()



#main program

print(' '*40,'Welcome  TO')

print(' '*39,'Techno Motors \n')



#user

def user():
    
    print('''1. View All Cars  
2. Search Cars    
3. Book Test Drive    
4. Book a Car  
5. View My Bookings
6. Test Drive Status
7. Logout''')

    user_choice=int(input('Choose any service'))
    
    if user_choice == 1:
        
        mycursor.execute('Select * from cars;')
        
        car_details = mycursor.fetchall()
        
        for i in car_details:
            
            print(i)

        user()


    elif user_choice == 2:
        
        brand1 = str(input('Enter the brand name'))
        
        model1 = str(input('Enter the model of car'))
        
        min_price = int(input('Enter your minimum budget'))
        
        max_price = int(input('Enter your maximum budget'))
        
        mycursor.execute("SELECT * FROM cars WHERE brand LIKE %s AND model LIKE %s AND price BETWEEN %s AND %s",
(f"%{brand1}%", f"%{model1}%", min_price, max_price))
        
        search_car = mycursor.fetchall()
        
        for i in search_car:
            
            print(i)

        user()


    elif user_choice == 3:
        
        print("Kindly verify the full specifications and features of the car prior to booking a test drive. This will help you make an informed selection.")
        
        car_id = int(input("Please enter the Car ID of the vehicle for which you would like to book a test drive."))
        
        drive_date = str(input("Please enter the date on which you would like to schedule the test drive."))
        
        drive_time = str(input("Please enter the time at which you would like to schedule the test drive."))
        
        mycursor.execute("INSERT INTO testdrive (username, car_id, drive_date, drive_time, status) VALUES (%s, %s, %s, %s, %s)",
(username, car_id, drive_date, drive_time, "Pending"))

        mydb.commit()

        user()


    elif user_choice == 4:

        print("Kindly verify the full specifications and features of the car prior to booking a car. This will help you make an informed selection.")

        car_id = int(input("Please enter the Car ID of the vehicle which you would like to book."))

        mycursor.execute("INSERT INTO booking (username, car_id, status) VALUES (%s, %s, %s)",
(username, car_id, "Pending"))
        
        mydb.commit()

        user()


    elif user_choice == 5:

        mycursor.execute("SELECT * FROM booking WHERE username = %s", (username,))

        booking_detail = mycursor.fetchall()

        if booking_detail == []:
            
            print('Kindly book a Car first')

        else:

            for i in booking_detail:
                
                print(i)

        user()


    elif user_choice == 6:

        mycursor.execute("SELECT * FROM testdrive WHERE username = %s", (username,))

        testdrive_detail = mycursor.fetchall()

        if testdrive_detail == []:

            print('Kindly book a test drive first')

        else:

            for i in testdrive_detail:

                print(i)

        user()


    elif user_choice == 7:

        print("Logged out.")

        current_user = None
        
        login()
        

    
        
#login system
        
def login():
    
    signin_up = int(input('''1.Login
2.Register:'''))
    
    print()

    if signin_up == 1:
        
        Login_category = int(input('''1.User Login
2.Admin Login
Choose Any 1 type of login:'''))
        
        print()
        
        if Login_category == 1:
            
            global username
            
            username = str(input('Enter the username:'))
            
            password = str(input('Enter the password'))
            
            mycursor.execute('Select * from user;')
            
            user_detail = mycursor.fetchall()
            
            if (username,password) in user_detail:

                current_user = username

                mycursor.execute("INSERT INTO sessions (username, role) VALUES (%s, %s)",(current_user, "user"))

                mydb.commit()
                
                user()

                
            else:

                print('Kindly ensure that your username and password are correct. \nIf you have not registered yet, please register before proceeding.')
            

        elif Login_category == 2:
            
            username = str(input('Enter the username:'))
            
            password = str(input('Enter the password'))
            
            mycursor.execute('Select * from Admin;')
            
            Admin_detail = mycursor.fetchall()
            
            if (username,password) in Admin_detail:

                current_user = username

                mycursor.execute("INSERT INTO sessions (username, role) VALUES (%s, %s)",(current_user, "Admin"))

                mydb.commit()
                
                Admin()
                
            else:
                
                print('Kindly ensure that your username and password are correct.')


        else:
            
            print('Invalid input')
            
            login()
            
    elif signin_up == 2:
        
        username = str(input('Create a username in not more then 20 character'))
        
        password = str(input('Create a password in not more then 15 character'))
        
        mycursor.execute("INSERT INTO `user` (username, password) VALUES (%s, %s)",(username, password))
        
        print("Account created successfully. Please log in to continue.")

        login()





login()








        
