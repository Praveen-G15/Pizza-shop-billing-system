a=0
price={
    "big":200,
    "medium":140,
    "small":99,
    "topings":30
}
pizza_types={
     "mar":"Margarita(VEG)",
     "chee":"Cheese & Corn(VEG)",
     "spicy":"Spicy Chilli(VEG)",
     "mush":"Mushroomita(VEG)",
     "pan.spe":"Paneer Special(VEG)",
     "cri.chi":"Crispy Chicken(NON-VEG)",
     "spi.chi":"Spicy Chicken(NON-VEG) ",
     "spe.chi":"Special Chicken(NON-VEG)"
}
pizza_price={
     "mar":90,
     "chee":100,
     "spicy":90,
     "mush":130,
     "pan.spe":130,
     "cri.chi":130,
     "spi.chi":130,
     "spe.chi":150
}

pizza_amount={
      "mar":0,
     "chee":0,
     "spicy":0,
     "mush":0,
     "pan.spe":0,
     "cri.chi":0,
     "spi.chi":0,
     "spe.chi":0
}
                                                              
orderlist={
    "BIG":0,
    "MEDIUM":0,
    "SMALL":0,
    "TODAY TOTAL AMOUNT":0
}
amount=0
amount1=0
amount2=0
# amount3=0
no_pizza1=0
noOfpizza=0
total_amount=0
def pizzaName(pizza_name):
    return pizza_name=='b'
def pizzaName1(pizza_name):
      return pizza_name in pizza_price
def sizeOfpizza(size_pizza,no_pizza,pizza_name,topings):
    global amount3,amount2,amount1,amount,no_pizza1,noOfpizza
    amount2*=0
    no_pizza1*=0
    amount1*=0
    pizza_list={key:0 for key in pizza_price}        # when this line we used the key:0 because of explain eay in example
                                                        #     eg:
                                                        #         when pizza_price={
                                                        #             mar:200
                                                        #             chee:150,
                                                        #         }
                                                        #         when we used key :0  for key in pizza_price
                                                        #         to change that pizza_list={
                                                        #             mar:0,
                                                        #             chee:0
                                                        #         }
    sizeOfpizza={
     "big":0,
     "medium":0,
     "small":0,

    }
    topingsOfpizza={
        "toping":0
    }
   
    pizza_list[pizza_name]+=no_pizza
    f=False
    while f== False:
                            if size_pizza=="B":
                                amount=pizza_price[pizza_name]*no_pizza+no_pizza*price["big"]
                                sizeOfpizza["big"]+=no_pizza
                                orderlist["BIG"]+=no_pizza
                                f=True
                                
                            
                            elif size_pizza=="M":
                                amount=pizza_price[pizza_name]*no_pizza+no_pizza*price["medium"]
                                sizeOfpizza["medium"]+=no_pizza
                                orderlist["MEDIUM"]+=no_pizza
                                f=True
                                
                            elif size_pizza=="S":
                                amount=pizza_price[pizza_name]*no_pizza+no_pizza*price["small"]
                                sizeOfpizza["small"]+=no_pizza
                                orderlist["SMALL"]+=no_pizza
                                f=True
                            else:
                                print("Type 'b' or'm' or 's' ")
                                f=False

           
            
            
                            if topings=="yes" or topings=="y" :
                                    amount1=no_pizza*price["topings"]
                                    topingsOfpizza["toping"]+=no_pizza
                                        
                            elif topings=="no" or topings=="n":
                                    amount1=0
     
                            amount2+=amount+amount1
                            no_pizza1+=no_pizza    
    amount3=amount2
    noOfpizza=no_pizza1
   
    orderlist["TODAY TOTAL AMOUNT"]+=amount3
    return pizza_list, sizeOfpizza, topingsOfpizza,noOfpizza, amount3

def bill1( pizza_list, sizeOfpizza, topingsOfpizza,noOfpizza, amount3):
    print("/n==================BILL=========================")

    print("No.Of.Pizza:",noOfpizza)
    print("Topings :",topingsOfpizza)
    for name,count in pizza_list.items():
         if count!=0:
              print(f"{pizza_types[name]}:{count}X{pizza_price[name]}={count*pizza_price[name]}")

    for size,count1 in sizeOfpizza.items():
         if count1!=0 and size!="topings" :
              print(f"No.of {size} :{count1}x{price[size]}={count1*price[size]}")

    
    print(f"Topings amount :{topingsOfpizza['toping']}X{price['topings']}={topingsOfpizza['toping']*price['topings']}")

         
    print("...........................")
    
    print("Total amount:",amount3)

    print("...........................")
    
    print("=====================================================")
    return amount3

def merge_dicts(dicts):
    result = {}                             
    for d in dicts:
        for k, v in d.items():                                      
            result[k] = result.get(k, 0) + v
    return result                                       # eg:         
                                                        # d1 = {'mar': 2, 'chee': 0}
                                                        # d2 = {'mar': 1, 'chee': 1}   output: {'mar': 3, 'chee': 3}
                                                        # 1 ) result['mar'] = result.get('mar', 0) + 2     2) result['chee'] = result.get('chee', 0) + 0
                                                         #     result['mar'] = 0 + 2 = 2                       result['chee'] = 0 + 0 = 0
                                                        # 3 ) result['mar'] = result.get('mar', 0) + 1     4) result['chee'] = result.get('chee', 0) + 1
                                                        #     result['mar'] = 2 + 1 = 3                       result['chee'] = 0 + 1 = 1

def again1():
    
    for z,a in orderlist.items():
            print(z,"=",a)                        

def get_value():
      return amount3
def get_value1():
      return noOfpizza