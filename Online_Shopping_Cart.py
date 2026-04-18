from abc import ABC,abstractmethod
class Account:
    def __init__(self,name,phno,password):
        self.name=name
        self.ph_no=phno
        self.__password=password
    def login(self):
        User_name=input("Please enter your name : ")
        User_Phno=int(input("Please enter your phone number: "))
        User_password=input("Please enter your password: ")
        if User_name==self.name and User_Phno==self.ph_no and User_password==self.__password:
               return True
        else:
             print("Invaild Details")
             return False
class Payment(ABC):
     @abstractmethod
     def pay(self,amount):
          pass
class UPI(Payment):
     def pay(self):
          print(f"✅Paid via UPI \nThank you for Shopping 😊")
class Cardpayment(Payment):
     def pay(self):
          print(f"✅paid via card \nThank you for Shopping 😊")
class Googlepay(Payment):
     def pay(self):
          print(f"✅Paid via GooglePay \nThank you for Shopping 😊")
class CashOnDelivery(Payment):
     def pay(self):
          print(f"✅paid via Cash on Devlivery \nThank you for Shopping 😊")        

class Product:
     def __init__(self,product_name,price):
          self.product_name=product_name
          self.price=price
     def display(self):
          print(f"{self.product_name}-{self.price}")
class Cart:
     def __init__(self):
          self.items=[]
     def add_item(self,product):
          self.items.append(product)
          print("\n✅",product.product_name,"added to cart")
     def show_cart(self):
          print("\nCart items: ")
          total=0
          for item in self.items:
               print(item.product_name,"-",item.price)
               total+=item.price
          print("Total Price:",total)
class Fashion_store:
     def __init__(self):
          self.products=[Product("T-shirt",200),Product("Shirt",500),Product("Jeans",700),Product("jacket",1000)]
          self.cart=Cart()
     def show_products(self):
          print("\nAvaliable Products: ")
          for i,p in enumerate(self.products):
               print(i+1,end=" ")
               p.display()
person1=Account("Munnir",9391243094,"1234")
if person1.login():
     Store=Fashion_store()
     while True:
          Store.show_products()
          print("\n0 Exit")
          choice=int(input("Select product number to add to cart: "))
          if choice==0:
               break
          
          elif 1<=choice<=len(Store.products):
               Store.cart.add_item(Store.products[choice-1])
          else:
               print("Invalid choice")
          
     Store.cart.show_cart()
     print("\n Choose Payment Mode:" )
     print(f"1: Via UPI \n2: Via Card \n3: Via GooglePay \n4: Via Cash On Delivery")
     payment_choice=input("Select 1 or 2 or 3 or 4 :")
     cart=Cart()
     match payment_choice:
          case "1":
               Payment1=UPI()
               
               Payment1.pay()
          case "2":
               Payment1=Cardpayment()
               Payment1.pay()
          case "3":
               Payment1=Googlepay()
               Payment1.pay()
          case "4":
               Payment1=CashOnDelivery()
               Payment1.pay()          