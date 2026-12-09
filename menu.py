employee_skills=["Pyhton","SQL","Azure","Git","Docker"]

while True:
    print("\n===============")
    print("Employee Skill Managemnet")
    print("=================")
    print("1.Display Skills")
    print("2.Add Skills")
    print("3.Insert Skills")
    print("4.Update Skills")
    print("5.Remove Skills")
    print("6.Search Skills")
    print("7.Count Skills")
    print("8.Sort Skills")
    print("9.Reverse Skills")
    print("10.Copy Skills")
    print("11.Clear Skills")
    print("12.Exit")

    choice=int(input("Enter your choice :"))
    
    if choice==1:
        for skills in employee_skills:
            print (skills)

    if choice==2:
        print ()