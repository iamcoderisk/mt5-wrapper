from fastapi import FastAPI, Request
from users.UserModel import UserModel
# Import the Conn class
from conn.Conn import Conn
from generatepass.GeneratePass import GeneratePass
import MT5Manager
# create manager interface
manager = MT5Manager.ManagerAPI()

# Create an instance of the Conn class
connect_instance = Conn()
random_pass = GeneratePass()

app = FastAPI()


@app.get('/')
def read_root():
    return {"hello": "world"}


@app.post("/add_user")
async def add_user(request: Request):
    data = await request.json()
    user_object = UserModel()
    user_object.set_balance(data['balance'])
    user_object.set_email(data['email'])
    user_object.set_first_name(data['firstname'])
    user_object.set_last_name(data['lastname'])
    user_object.set_group(data['group'])
    user_object.set_leverage(data['leverage'])
    user_object.set_phone(data['phone'])
    user_object.set_country(data['country'])
    if manager.Connect(connect_instance.getLoginAddress(), connect_instance.getLoginId(), connect_instance.getLoginPassword(), 0):
        # create a user
        user = MT5Manager.MTUser(manager)
       
        # fill in the required fields: group, leverage, first and last name
        user.Group = user_object.get_group()
        user.Leverage = user_object.get_leverage()
        user.FirstName = user_object.get_first_name()
        user.LastName = user_object.get_last_name()
        user.EMail = user_object.get_email()
        user.Phone = user_object.get_phone()
        user_balance = user_object.get_balance()
        user.Country = user_object.get_country()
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
            return{
                    "mt5_id": user.Login,
                    "trader_password": trader_password,
                    "investor_password": investor_password
            }
        
        deal_id = manager.DealerBalance(user.Login, user_balance, MT5Manager.MTDeal.EnDealAction.DEAL_BALANCE, "Initial balance")
          
        if deal_id is False:
                # depositing ended with error
            error = MT5Manager.LastError()
                # too much deposit amount
            if error[1] == MT5Manager.EnMTAPIRetcode.MT_RET_TRADE_MAX_MONEY:
                return {"msg": "money limit"}
                # insufficient money on the account
            elif error[1] == MT5Manager.EnMTAPIRetcode.MT_RET_REQUEST_NO_MONEY:

                return{"msg": "not enough money"}
                # another error
            else:
                print(f"Balance operation failed {MT5Manager.LastError()}")
        else:

            user = manager.UserRequest(user.Login)

            if user is False:

                # print(f"Failed to request user: {MT5Manager.LastError()}")
                return {"msg": "Failed to request user: " + MT5Manager.LastError()}
            else:
                # print(f"Found user {user.Login}, balance: {user.Balance}")
                user.Rights = MT5Manager.MTUser.EnUsersRights.USER_RIGHT_ENABLED | MT5Manager.MTUser.EnUsersRights.USER_RIGHT_PASSWORD | MT5Manager.MTUser.EnUsersRights.USER_RIGHT_EXPERT
            
                # update user on server
                if not manager.UserUpdate(user):
                    # print(f"Failed to update user: {MT5Manager.LastError()}")
                    return {"msg": "Failed update request user: " + MT5Manager.LastError()}
                else:
                    # change user password
                    if not manager.UserPasswordChange(MT5Manager.MTUser.EnUsersPasswords.USER_PASS_MAIN, user.Login, trader_password):
                        # print(f"Failed to update user password: {MT5Manager.LastError()}")
                        return {"msg": "Failed to change user password: " + MT5Manager.LastError()}
        # disconnect from the server
        manager.Disconnect()
    else:
        # failed to connect to the server
        # print(f"Failed to connect to server: {MT5Manager.LastError()}")
        return {
            "msg": "failed to connect to server :" + MT5Manager.LastError()
        }
        