import sqlite3
conn = sqlite3.connect("users.db")
cr = conn.cursor()
cr.execute('''CREATE TABLE if not exists users(id INTEGER PRIMARY KEY AUTOINCREMENT, Username STR UNQUE NOT NULL , password STR NOT NULL , bio STR)''')
conn.commit()


def Signup():
      print("=> Sign Up : ")
      username= input("Plrase input the user Name : ")
      cr.execute("SELECT * From users WHERE  username=?",(username,))

      if cr.fetchone() :
             print("The username Alredy Exists : ")
             return 
      password = input("Please input the password : ")
      bio = input ("Write a short bio about yourself : ")
      cr.execute("INSERT INTO users (username , password , bio) VALUES(?,?,?)",(username , password , bio))
      conn.commit()           
      print("Sign_up Succesfully!\n")


def Login() :
       print("=> Log in : ")
       username = input("Please input the User_name : ")
       password = input("Please input the Password : ")
       cr.execute("SELECT * From users WHERE username =? AND password=?",(username , password))
       user = cr.fetchone() 
       if user :
              print(f"Welcom , {username}!\n Your Bio : {user[3]}\n")      
       else :
              print("Invalid user_name Or password.\n")
def Delete_account() :
       print("=> Delete Account :")
       username = input("Please input a username : ")
       password = input("Plese input a password : ")
       cr.execute("SELECT * From users WHERE username = ? AND password =?",(username , password))
       if cr.fetchone():
               cr.execute("DELETE From users WHERE username=?",(username,))
               conn.commit()
               print("Account Delete succesfully.\n")
       else :
              print("Invalid username or password.\n")        


while True :
       print("1 - Sing_up\n" "2 - Log_in\n" "3 - Delete Account\n" "4 - Exit\n")
       choice = input("Choose : ")

       if choice == "1" :
              Signup()
       elif choice == "2" :
              Login()
       elif choice == "3" :
              Delete_account()     
       elif choice == "4" :
              print("Goodbye!")
              break
       else :
              print("Invalid choice.\n")  


conn.close()