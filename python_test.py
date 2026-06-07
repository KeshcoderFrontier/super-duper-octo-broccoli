score_dict = {"Raj":50, "Chloe":75, "Pilme": 83 ,"Keshava": 88 , "Christy": 48}
total = 0


for marks in score_dict.values():
    total += marks
        
average = total / 5
print("average:",average)

min_score = min(score_dict.values())
print("lowest score:", min_score)


max_score = max(score_dict.values())
print("highest score:",max_score)


Student_lookup = input("Enter student name to look up\n1.Raj\n2.Chloe\n3.Pilme\n4.Keshava\n5.Christy\n")

x = score_dict.get(Student_lookup)

print("Marks:",x)



