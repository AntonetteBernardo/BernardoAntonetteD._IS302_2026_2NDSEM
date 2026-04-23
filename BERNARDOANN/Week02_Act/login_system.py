correct_username_adb = "admin"
correct_password_adb = "1234"
attempts_adb = 0
while attempts_adb < 3:
    username_adb = input("Enter username: ")
    password_adb = input("Enter password: ")
    if username_adb == correct_username_adb and password_adb == correct_password_adb:
        print("Login Successful")
        break
    else:
        print("Invalid Credentials")
        attempts_adb += 1
if attempts_adb == 3:
    print("Account Locked")
