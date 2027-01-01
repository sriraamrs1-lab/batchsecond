class a():
    x=100
    y=200
    for i in range(1,6):
        for y in range(1,6):
            for z in range(1,6):
                print(i,y,z)
obj=a()
print(obj.x+obj.y)
