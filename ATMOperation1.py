#ATMOperation1.py
from ATMException import DepositError
from ATMException import WithDrawError
from ATMException import InSuffFundError

bal=500.00
def deposit():
    damt=float(input("Enter Ur Deposit Amount:"))#pvm implicitly raise value error
    if(damt<=0):
        raise DepositError
    else:
        global bal
        bal=bal+damt
        print("Ur Account xxxxxx435 Credited with INR {}".format(damt))
        print("After Deposit Ur Account xxxxxx435 BAl INR {}".format(bal))
def withdraw():
    global bal
    wamt=float(input("Enter Ur WithDraw Amount:"))
    if(wamt<=0):
        raise WithDrawError
    elif((wamt+500)>bal):
        raise InSuffFundError
    else:
        bal=bal-wamt
        print("Ur Account xxxxxx435 Debited With INR {}".format(wamt))
        print("NOW Ur Available Account xxxxxxx4355 BalAnce INR{}".format(bal))

def balenq():
    print("UR  Account xxxxx435 Availabel BAl is INR {}".format(bal))






