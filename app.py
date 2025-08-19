import logging as lg
lg.basicConfig(
    filename="app.log",
    level=lg.DEBUG,
    format="[%(asctime)s-%(levelname)s]-%(message)s"
)
#total operations
operations=(
    "1. Balance\n",
    "2. withdraw\n",
    "3. deposite\n",
    "4. Transfer\n",
    "5. History\n",
    "6. Exit\n"
)

#account table
account_table={12345:6789,123456:7897}
#users tables
users_table={12345:["Manohar","manohar@gmail.com",2000],
             123456:["reddy",'reddy@gmail.com',1000]}
#transaction table
#checking valid user
def valid_user(user_name:int,password:int):
    lg.debug("user in login page")
    if user_name in account_table:
        if account_table[user_name]==password:
            lg.info("user succesfully logined")
            print("user succesfully logined")
            return True
        else:
            lg.warning("Please check your login credentials")
            print("Please check your login credentials")
            return False
    else:
        lg.warning("Please check your login credentials")
        print("Please check your login credentials")
        return False
    
#balence function
def balence(user_name):
    lg.info("user in balence page")
    if user_name in users_table:
        amount=users_table[user_name][2]
        lg.info(f"{user_name} user current balence is {amount}")
        print(f"{user_name} user current balence is {amount}")
    else:
        lg.warning("user not found")
        print("user not found")
    

#withdraw function
def withdraw(user_name):
    lg.debug("user in withdraw page")
    amount=users_table[user_name][2]
    withdraw_amount=int(input("please enter withdraw amount:"))
    if amount >= withdraw_amount:
        users_table[user_name][2] -= withdraw_amount
        lg.info(f'{withdraw_amount} withdraw successful and current balence is {users_table[user_name][2]}')
        print(f'{withdraw_amount} withdraw successful and current balence is {users_table[user_name][2]}')

    else:
        lg.warning("insufficeint amount")
        print("insufficeint amount")
    
    

#deposite function
def deposit(user_name:int):
    lg.debug("user in deposite page")
    deposit_amount=int(input("please enter despoit amount:"))
    if user_name in users_table:
        users_table[user_name][2] += deposit_amount
        lg.info(f'{deposit_amount} deposit successful and current balence is {users_table[user_name][2]}')
        print(f'{deposit_amount} deposit successful and current balence is {users_table[user_name][2]}')
    else:
        lg.warning("user not found")
        print("user not found")
    

#transfer function
def transfer(user_name):
    lg.info("user in transfer page")
    receiver_account=int(input("enter receiver account number:"))
    amount=int(input("enter amount:"))
    lg.info(f"receiver account is {receiver_account} and amount is {amount}")
    current_amount = users_table[user_name][2]
    if receiver_account in users_table:
        if current_amount >= amount:
            #amount updatention in users table
            users_table[user_name][2] -= amount
            users_table[receiver_account][2] += amount
            lg.info(f'{amount} transfer succesfully and current balence is {users_table[user_name][2]} ')
            print(f'{amount} transfer succesfully and current balence is {users_table[user_name][2]} ')
        else:
            lg.warning("insufficient amount")
            print("insufficient amount")
    else:
        lg.warning(f'{receiver_account} not found')
        print(f'{receiver_account} not found')

    

#history function
def history(user_name):
    lg.info("user in history page")
    print("history is under development....")
    

#exit function
def exit_fun():
    lg.info("user in exit page")
    print("succesfully completed, thankyou for using net banking service")
    return True

#choose_operation
def choose_operation(account_no, choice):
    lg.info(f"selected operation is {operations[choice-1]}")
    if choice==1:
        balence(user_name=account_no)
    elif choice==2:
        withdraw(user_name=account_no)
    elif choice==3:
        deposit(user_name=account_no)
    elif choice==4:
        transfer(user_name=account_no)
    elif choice==5:
        history(user_name=account_no)
    elif choice==6:
        exit_fun()
    else:
        print("Please select between 1-6")


if __name__ =="__main__":
    print("Welcome to the online codegnan Banking")
    lg.info("Welcome to the online codegnan Banking")
    account_no=int(input("Please, enter account number:"))
    pin=int(input("Please enter pin number"))
    lg.info(f"user credentials are {account_no} and {pin}")
    while True:
      if valid_user(user_name=account_no, password=pin):
        print(*operations)
        lg.info(operations)
        choice=int(input("Please select operation (1-6): "))
        exit_fun_val = choose_operation(account_no=account_no, choice=choice)
        if exit_fun_val:
            break
      else:
        lg.warning("user not found, please check with your credentials")
        print("user not found, please check with your login credetials")
        break
