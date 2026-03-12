students = ["John", "Mary", "Bob", "Alice", "Tyron","Thabo","Sizwe","Sibusiso","Sipho","Sanele","Thulani","Sifiso","Sibongile","Sibusiso","Sanele","Thulani","Sifiso","Sibongile","Sibasiso","Sanele","Thulani","Sifiso","Sibongile","Sbusiso","Sanele","Thulani","Sifiso","Sibongile","Sibasiso","Sanele","Thulani","Sifiso","Sibongile"]
Name = input("What is your name? \n")
if Name in students:
    print("You are number " + str(students.index(Name) + 1) + " on the list.")
else:
    print("not part of the above students list")

    students[3] = "Blacks"
    print(students)
