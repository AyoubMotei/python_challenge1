import lists
from utils import funccumul, fileterfunc, myFunc , displaylist

tuplelist=funccumul(lists.produits, lists.prix)

print (tuplelist)

filterobj=filter(fileterfunc, tuplelist)

filtredlist = list(filterobj)

print (filtredlist)

# fstringfunc()

# for (produits , prix) in tuplelist :
#      print(f"{produits} coute {prix} DH")
     
for product in tuplelist:
    name, price = product
    print(f"{name} coute {price} DH")


tuplelist.sort(key=myFunc)

print("tuplelist", tuplelist)

displaylist(tuplelist)


