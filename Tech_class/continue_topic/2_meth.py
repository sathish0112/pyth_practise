#Write a program that goes through numbers from 1 to 30:
#Skip numbers divisible by 3.
#Stop completely when the number reaches 25. Print all the remaining numbers.
for i in range(1,30+1,+1):
    if i%3==0:
        continue
    if i==25:
        break

    print(i)
