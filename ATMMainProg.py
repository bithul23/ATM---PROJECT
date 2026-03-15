#ATMMenuProg.py
from ATMException import DepositError,WithDrawError,InSuffFundError
from ATMMenu import menu
from ATMOperation1 import deposit, withdraw, balenq

while(True):
    menu()
    try:
     ch=int(input("\tEnter ur choice:"))
     match(ch):
        case 1:
            try:
                deposit()
            except ValueError:
                print("DON't Try Deposit Alnums,str,Symbols")
            except DepositError:
                print("Don't try deposit Zero/-ve Values")
        case 2:
             try:
                 withdraw()
             except ValueError:
                 print("don't  try withdraw Alnums ,STR,Symbol")
             except WithDrawError:
                 print("don't try withdraw Zero/-ve values")
             except InSuffFundError:
                 print("Ur Account HAVE INSUFFICENT FUND  ---Try Again")
        case 3:
                balenq()
        case 4:
            print("thanks for using this program")
            break
        case 5:
          print("Ur Selections of Operations is Wrong---Try Again")
    except ValueError:
        print("Don't Enter alnums,str,symobol")