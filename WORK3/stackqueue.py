import array
from collections import deque
UR_L = input("input number of lessons: ")
library = []
for i in range(4):
    UR_L = input(f"enter the {i+1} modules: ")
    library.append(UR_L)
# library.pop()
# print(library)
top = library[-1]
print("top before popping:", top)
library.pop()
print("now library:", library)


irembo = input("input number of forms: ")
form = []
for i in range(3):
    irembo = input(f"enter the {i+1} forms: ")
    form.append(irembo)
form.pop()
print("remain form:", form)

stack = ["1","2","3"]
stack.pop()
stack.pop()
stack.append("4")
# print(stack)
print("top:", stack[-1])


queue = deque(["client1","client2","client3","client4","client5"])
queue.popleft()
print(queue)

airtel = int(input("input client number: "))
queue = deque([])
for i  in range(airtel):
    airtel = input(f"enter the {i+1} client: ")
    queue.append(airtel)
queue.popleft()
print("next is:", queue[0])


queue = deque(["buses1","buses2","buses3","buses4","buses5","buses6","buses7","buses8","buses9","buses10","buses11","buses12"])
queue.popleft()
queue.popleft()
queue.popleft()
queue.popleft()
queue.popleft()
queue.popleft()
queue.popleft()
queue.popleft()
print("next bus is:", queue[0])