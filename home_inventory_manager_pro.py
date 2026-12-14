"""Home Inventory Manager Pro."""
from dataclasses import dataclass, field
from datetime import date, timedelta

@dataclass
class Item:
    name:str; room:str; category:str; price:float; purchase:date; warranty_months:int=0
    def warranty_end(self):
        y=self.purchase.year+(self.purchase.month-1+self.warranty_months)//12
        m=(self.purchase.month-1+self.warranty_months)%12+1
        return date(y,m,min(self.purchase.day,28))
    def warranty_status(self,today=None):
        today=today or date.today(); end=self.warranty_end(); days=(end-today).days
        if self.warranty_months==0: return "no warranty"
        return f"EXPIRED {end}" if days<0 else f"expires in {days} days ({end})" if days<=30 else f"valid till {end}"

@dataclass
class Inventory:
    items:list=field(default_factory=list)
    def add(self,item): self.items.append(item)
    def total_value(self): return sum(i.price for i in self.items)
    def by_room(self):
        out={}
        for i in self.items: out[i.room]=out.get(i.room,0)+i.price
        return out
    def alerts(self,today=None):
        return [i for i in self.items if i.warranty_months and (i.warranty_end()-(today or date.today())).days<=30]
    def search(self,kw): return [i for i in self.items if kw.lower() in i.name.lower()]

def main():
    inv=Inventory()
    today=date.today()
    inv.add(Item("Smart TV 55 inch","Living Room","Electronics",45000,today-timedelta(days=340),12))
    inv.add(Item("Refrigerator","Kitchen","Appliance",32000,today-timedelta(days=400),24))
    inv.add(Item("Laptop","Study","Electronics",65000,today-timedelta(days=60),12))
    inv.add(Item("Sofa set","Living Room","Furniture",28000,today-timedelta(days=700),0))
    print(f"Total asset value: Rs {inv.total_value():,.0f}")
    for room,val in inv.by_room().items(): print(f"  {room}: Rs {val:,.0f}")
    print("Warranty alerts:")
    for i in inv.alerts(): print(f"  {i.name} ({i.room}): {i.warranty_status()}")
    print("Search 'lap':", [i.name for i in inv.search("lap")])

if __name__=="__main__":
    main()
