import utils.transport
import utils.session
#1. open the file
with open(r'C:\Users\ghjes\Downloads\advent of code 2026\inputs\input1.txt')as f:
    #2.(line.strip) skips empty lines, turn each line into an int 
    ids=[int(line) for line in f if line.strip()]
#3. count how many times each ID appears and put it a a dictionary :example {145:5}
counts={}
for id in ids:
    if id in counts:
        counts[id]+=1
    else:
        counts[id]=1
#return the top 3 numbers
top3=sorted(counts,key=counts.get,reverse=True)[:3]
last3=sorted(counts,key=counts.get,reverse=False)[:3]
#multiply these numbers and print the result
answer1=top3[0]*top3[1]*top3[2]
answer2=last3[0]*last3[1]*last3[2]
print(answer1)
print(answer2)