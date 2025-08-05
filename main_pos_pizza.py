import datetime                                          
now1 = datetime.datetime.now()
file=open("sample\\log.txt","a+")

class Mem_card:              # This class used for user member ship card balence to buy pizza
        account_bal=None
        loop_class="Done"                       
        def __init__(self,x):
                                    
            self.x=x
        def buying(self,amount):
            if amount >=self.x:
                print("Insufficient balance")
                print(f"\nbalance:{self.x}") 
                Mem_card.loop_class=False

            elif amount <=self.x:
                self.x-=amount
                print("Amount paid")
                print(f"\nbalance:{self.x}") 
                Mem_card.account_bal=self.x
                Mem_card.loop_class=True
import mysql.connector
conn=mysql.connector.connect(
     host="localhost",
     user="root",
     password="root",
    database="pizza_praveen"
    # database="praveen_pizza"
)
cursor=conn.cursor()



membership_card={
     123456:0000,
     98765:1111,
     5678:2222
}
balance_amo={
     123456:0,
     98765:0,
     5678:0
}
customer_name=str()
def entry():
    global now1
    user=False   
    while user==False:
        name=input("Enter a Username :")
        password=input("Enter a Password:")

        import login
        if login.worker_name(name,password):
            login.show_success(name)
            file.write(f"\n{now1} : Log in {name}")
            file.seek(0)
            user=True
        else:
            login.show_error()
            user=False

def bill():
    import shop_heading
    shop_heading.pattern()
    done=False
    all_order=[]
    while done==False:
        pizza_name=input("Enter a name of pizza:")
       
           
        import calculate_pizza
        import bill_print_out
        if  calculate_pizza.pizzaName1(pizza_name):

            no_pizza=int(input("Enter a no .of Pizza:"))
            size_pizza=input("Enter a Size of Pizza('B','M','S'):").upper()
            topings=input("Do you want topings:").lower()
    
            result=calculate_pizza.sizeOfpizza(size_pizza,no_pizza,pizza_name,topings)
            if result:
                all_order.append(result)     
                                            # in this line used append because of when use the code get different order of. 
                                            # in this arrange of variable in all_order stored because of when the sizeOfpizza function.
                                            # we write return in last of function in that order only come out from the function to stored in result.
                #                                 eg:
                #                                     order1 ={{'mar':1,'chee':1},{'medium':2},{'toping':1},2,350}
                #                                     order2={{'chee':2},{'big}:2},{'topings':1},2,500}
                #                                 thi two order are append in all_order list like 
                #                                     all_order=[order1,order2]

        elif calculate_pizza.pizzaName(pizza_name):
            if all_order:
                combined_pizza = calculate_pizza.merge_dicts([x[0] for x in all_order])
                combined_size = calculate_pizza.merge_dicts([x[1] for x in all_order])
                combined_toppings = calculate_pizza.merge_dicts([x[2] for x in all_order])
                total_pizza_count = sum(x[3] for x in all_order)
                total_amount = sum(x[4] for x in all_order)
            calculate_pizza.bill1(
            combined_pizza,
            combined_size,
            combined_toppings,
            total_pizza_count,
            total_amount
            )
            bill_print_out.billPrint_out( now1,combined_pizza,
            combined_size,
            combined_toppings,
            total_amount)
        # order1 = (                                     callculat_pizza.merge_dicts([
        #     {'mar': 2, 'chee': 1},    # x[0]              order1[0],#{'mar':2,'chee':1}   order2[0] ,# {'chee':1}
        #     {'big': 2, 'medium': 0},  # x[1]           1)combined_size = calculate_pizza.merge_dicts([x[1] for x in all_orders])
        #     {'toping': 2},            # x[2]           2)calculate_pizza.merge_dicts([
        #     2,                        x[3]               order1[1],  # {'big': 2, 'medium': 0}
        #     500                       x[4]               order2[1]   # {'big': 0, 'medium': 1}
        #     )                                              ])           
        # order2=(                                             3)calculate_pizza.merge_dicts([
        #      {'mar':0,'chee':1}                                    {'big': 2, 'medium': 0},
        #      {'big':0,'medium':1}                                     {'big': 0, 'medium': 1}
        #       {'toping':0}                                           ])
        #      1,                                              result:
        #     280                                                Big size: 2 x ₹50 = ₹100
        #                                                        Medium size: 1 x ₹30 = ₹30                          
        #                                                        output became eturn pizza_list, size_data, toppings_data, no_pizza1, amount2
        #                                                                    #        x[0]       x[1]       x[2]           x[3]      x[4]
            
            return combined_pizza,combined_size,combined_toppings,total_pizza_count,total_amount
        
def member_ship_card():
    global customer_name
    import calculate_pizza
    amount3=calculate_pizza.get_value()
    noOfpizza=calculate_pizza.get_value1()
    customer_name=input("Enter a customer Name:")
    our=False
    while our==False:
        
        cash=input("Pay a amount in cash('c') or card('m'):").lower()
        if cash=="c":
                    card=input("If you have member_ship card('y' or 'n'):").lower()
                    if card=="y":
                        card_no1=int(input("Enter a card.no :"))
                        
                        if card_no1 in balance_amo:
                            amount_balance=10*noOfpizza

                            # Fetch previous balance from DB
                            sql = "SELECT bal_amount FROM member_ship_card WHERE card_no = %s"
                            cursor.execute(sql, (card_no1,))
                            result = cursor.fetchone()

                            if result:
                                prev_balance = result[0]
                            else:
                                prev_balance = 0
                                # If card doesn't exist, you may want to create it
                                cursor.execute("INSERT INTO member_ship_card (card_no, bal_amount) VALUES (%s, %s)", (card_no1, 0))
                                conn.commit()
                            
                            new_balance = prev_balance + amount_balance
                            # Update new balance in DB
                            sql = "UPDATE member_ship_card SET bal_amount = %s WHERE card_no = %s"
                            cursor.execute(sql, (new_balance, card_no1))
                            conn.commit()
                            print("Amount paid")

        
                        
                    
        elif cash=="m":
                    payment_success = False
                    while not payment_success:
                        card_no=int(input("Enter a card.no :"))
                        code=int(input("Enter a code :"))
                        if card_no in membership_card:
                            if membership_card[card_no]==code:
                                    sql = "SELECT bal_amount FROM member_ship_card WHERE card_no = %s"
                                    cursor.execute(sql, (card_no,)) 
                                    result1 = cursor.fetchone()
                                    # our=Mem_card.loop_class
                                    if result1:
                                        x = result1[0]  # result is a tuple like (100,)
                                        money = Mem_card(x)
                                        money.buying(amount3)
                                        if Mem_card.loop_class:
                                            updated_balance = Mem_card.account_bal
                                            update_sql = "UPDATE member_ship_card SET bal_amount = %s WHERE card_no = %s"
                                            cursor.execute(update_sql, (updated_balance, card_no))
                                            conn.commit()
                                            payment_success = True
                                            our = True
                                        else:
                                            print("\n Please try again or pay with cash.\n")
                                            our=False
                                    else:
                                        print("Card number not found in database.")
                                        payment_success=False
                            else:
                                print("Invalid card number or code.")
                                payment_success=False

                                                  
        return cash
def useAgain():
    again=False
    while again==False:
        bill()
        member_ship_card()
        import datetime
        now = datetime.datetime.now()
        me=False                   #This me used for looping the use need to restart a order page
        while me==False: 
            use_again=input("do you want use again(Press 'r')or Quit(Press 'q')orReport(Press 'a')"
                                "or log form(Press 'l'):").upper()
            if use_again=='Q':
                import shop_heading
                shop_heading.end()
                file.write(f"\n{now} :Log out time ")
                cursor.close()                        
                conn.close()   
                again=True       #This again=true  used to stop looping of order page
                me=True
            elif use_again=="R":
                again=False
                bill()
                member_ship_card()
                me=False
            elif use_again=="L":
                print(content)
                me=False
            elif use_again=="A":
                import calculate_pizza
                x=calculate_pizza.again1()
                print(x)
                me=False
            elif use_again!='Q' or use_again!='R':
                print("Type 'Q' or 'R'")
                me=False
            else:
                me=False
entry()
content=file.read()
useAgain()   
file.close()

