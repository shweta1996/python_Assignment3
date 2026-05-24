#wap to display all possible pair of 3
#example: 1:3, 2:3,3:3, 2:1, 2:2, 2:3,3:1, 3:2,3:3
for i in range(1,4):
    for j in range(1,4):
        print(f"{i}:{j}", end=" ,")
