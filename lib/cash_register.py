#!/usr/bin/env python3


class CashRegister:
  def __init__(self, discount = 0):
    self.discount = discount
    
    self.total = 0
    self.items = []
    self.previous_transaction = []

  @property 
  def discount(self):
    return self._discount
  @discount.setter
  def discount(self, value):
    if type(value) is int and 0 <= value <= 100:
      self._discount = value
    else:
      raise ValueError("Not valid discount")
  
  def add_item(self, item, price, quantity =1):
    self.total += price * quantity
    if item not in self.items:
      self.items.append(item)
    new_transaction = {
      "item": item, 
      "price": price,
      "quantity": quantity
    }
    self.previous_transaction.append(new_transaction)
  
  def apply_discount(self, discount = None):
    if not self.previous_transaction:
        print("There is no discount to apply.")
        return
    if discount is None:
        discount = self.discount
   
    self.total *= (1 - discount /100)
    self.previous_transaction.pop()
    
    print(f"After the discount, the total comes to ${int(self.total)}.")
    
juice = CashRegister(discount = 20)
juice.add_item("Juice",100, 5)
juice.apply_discount(20)
print(juice.total)
print(juice.items)