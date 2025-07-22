import MT5Manager
# create manager interface
manager = MT5Manager.ManagerAPI()
import sys
import os
import random
from users.UserModel import UserModel
# Add the directory of the Conn module to the system path
sys.path.append(os.path.abspath('conn'))
sys.path.append(os.path.abspath('generatepass'))

# Import the Conn class
from Conn import Conn
from GeneratePass import GeneratePass

connect_instance = Conn()
random_pass = GeneratePass()

if manager.Connect(connect_instance.getLoginAddress(), connect_instance.getLoginId(), connect_instance.getLoginPassword(), 0):
    # create a user
    user = MT5Manager.MTUser(manager)
    # fill in the required fields: group, leverage, first and last name
    user.Group = "real\\ASSEX_STANDARD_U"
    user.Leverage = 10000
    user.FirstName = "Prince"
    user.LastName = "Darlington"
    user.EMail = "ekeminyd@gmail.com"
    user.Phone = "08141261989"
    user_balance = 100000
    # user. = random.randint(1000000, 9999999)
    # user.
    user.Country = "Nigeria"
    # add a user to the server
    trader_password = random_pass.generate()

    investor_password = random_pass.generate()
    
    if not manager.UserAdd(user, trader_password, investor_password):
        # adding failed with an error
        error = MT5Manager.LastError()
        # no more logins
        if error[1] == MT5Manager.EnMTAPIRetcode.MT_RET_USR_LOGIN_EXHAUSTED:
            print("No free logins on server")
        # add a user to another server
        elif error[1] == MT5Manager.EnMTAPIRetcode.MT_RET_USR_LOGIN_PROHIBITED:
            print("Can't add user for non current server")
        # such a user already exists
        elif error[1] == MT5Manager.EnMTAPIRetcode.MT_RET_USR_LOGIN_EXIST:
            print("User with same login already exists")
        # another error
        else:
            print(f"User was not added: {MT5Manager.LastError()}")
    else:
        # user added successfully
        print(f"User {user.Login} was added, Trader password: {trader_password} investor password {investor_password} ")
        # deposit balance
        deal_id = manager.DealerBalance(user.Login, user_balance, MT5Manager.MTDeal.EnDealAction.DEAL_BALANCE, "Initial balance")
        if deal_id is False:
            # depositing ended with error
            error = MT5Manager.LastError()
            # too much deposit amount
            if error[1] == MT5Manager.EnMTAPIRetcode.MT_RET_TRADE_MAX_MONEY:
                print("Money limit")
            # insufficient money on the account
            elif error[1] == MT5Manager.EnMTAPIRetcode.MT_RET_REQUEST_NO_MONEY:
                print("Not enough money")
            # another error
            else:
                print(f"Balance operation failed {MT5Manager.LastError()}")
        else:
            # balance deposited successfully
            print(f"Balance operation succeeded")
            # make sure the balance deposited
            user = manager.UserRequest(user.Login)
            # user not found
            if user == False:
                print(f"Failed to request user: {MT5Manager.LastError()}")
            else:
                # display user balance
                print(f"Found user {user.Login}, balance: {user.Balance}")
            # update user rights
           
            # user.Rights = MT5Manager.MTUser.EnUsersRights.USER_RIGHT_ALL
            user.Rights = MT5Manager.MTUser.EnUsersRights.USER_RIGHT_ENABLED | MT5Manager.MTUser.EnUsersRights.USER_RIGHT_PASSWORD | MT5Manager.MTUser.EnUsersRights.USER_RIGHT_EXPERT
           
            # update user on server
            if not manager.UserUpdate(user):
                print(f"Failed to update user: {MT5Manager.LastError()}")
            else:
                # change user password
                if not manager.UserPasswordChange(MT5Manager.MTUser.EnUsersPasswords.USER_PASS_MAIN, user.Login, trader_password):
                    print(f"Failed to update user password: {MT5Manager.LastError()}")
    # disconnect from the server
    manager.Disconnect()
else:
    # failed to connect to the server
    print(f"Failed to connect to server: {MT5Manager.LastError()}")