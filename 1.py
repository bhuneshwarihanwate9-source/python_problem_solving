frnds = int(input("Number of friends:"))
slices = int(input("Slices for each member:"))
pizza_required = frnds*slices
total_slices = (pizza_required + 7)//8
print(f"total slices needed:{pizza_required}")
print(f"Minimum no. of pizza required:{total_slices}")
        