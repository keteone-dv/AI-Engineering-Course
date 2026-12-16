first_name = input("Enter Your Name: ")
last_name = input("Enter Your Name: ")

striped_f_name = first_name.strip()
striped_l_name = last_name.strip()

cap_first_name = striped_f_name.capitalize()
cap_last_name = striped_l_name.capitalize()

print(f"First Name : {cap_first_name} ; Last Name: {cap_last_name}")


