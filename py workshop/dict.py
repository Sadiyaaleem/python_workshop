data={"Name":"Lisa","Age":23,"Gender":"Female","Country":"Korea","State":"Seoul"}
print(data)
print(type(data))

data["Age"]=25
print(data)

print(data.values())

print(data.keys())
print(data)
data.update({"Name":"Lisa","Name":"Jenny"})
print(data)
