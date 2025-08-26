from abc import ABC, abstractmethod

# -------------------------
# Abstract Base Class
# -------------------------


class Person(ABC):
    def __init__(self, name, user_id):
        self.__name = name            # Encapsulation (private attribute)
        self.__user_id = user_id

    # Getter and Setter (Encapsulation)
    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_user_id(self):
        return self.__user_id

    @abstractmethod
    def view_details(self):   # Abstraction
        pass


# -------------------------
# 1. User Class
# -------------------------
class User(Person):
    def __init__(self, name, user_id, balance=0):
        super().__init__(name, user_id)   # Inheritance (from Person)
        self.__balance = balance          # Encapsulation

    # Deposit
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"✅ {amount} deposited successfully!")
        else:
            print("❌ Invalid deposit amount.")

    # Withdrawal
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"✅ {amount} withdrawn successfully!")
        else:
            print("❌ Insufficient balance or invalid amount.")

    # View Balance
    def view_balance(self):
        print(f"💰 Current Balance: {self.__balance}")

    # Polymorphism (different implementation of view_details)
    def view_details(self):
        print(
            f"👤 User ID: {self.get_user_id()}, Name: {self.get_name()}, Balance: {self.__balance}")


# -------------------------
# 2. Admin Class
# -------------------------
class Admin(Person):
    def __init__(self, name, admin_id):
        super().__init__(name, admin_id)
        self.customers = []   # Admin manages list of customers

    # Add Customer
    def add_customer(self, customer):
        if isinstance(customer, User):
            self.customers.append(customer)
            print(f"✅ Customer {customer.get_name()} added successfully!")
        else:
            print("❌ Only User type can be added.")

    # Remove Customer
    def remove_customer(self, user_id):
        for c in self.customers:
            if c.get_user_id() == user_id:
                self.customers.remove(c)
                print(f"✅ Customer {c.get_name()} removed successfully!")
                return
        print("❌ Customer not found.")

    # View all customers
    def view_customers(self):
        print("\n📋 Customer Details:")
        for c in self.customers:
            c.view_details()

    # Polymorphism: Admin's view_details is different from User
    def view_details(self):
        print(f"👑 Admin ID: {self.get_user_id()}, Name: {self.get_name()}")


# -------------------------
# Example Run
# -------------------------
if __name__ == "__main__":
    # Create Admin
    admin = Admin("Bank Manager", "A101")

    # Create Users
    user1 = User("Ahsan", "U001", 5000)
    user2 = User("Ali", "U002", 3000)

    # Admin adds users
    admin.add_customer(user1)
    admin.add_customer(user2)

    # User actions
    user1.deposit(2000)
    user1.withdraw(1500)
    user1.view_balance()

    # Admin views all customers
    admin.view_customers()

    # Admin removes a customer
    admin.remove_customer("U002")
    admin.view_customers()
