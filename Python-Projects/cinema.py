'''
<h2><font color="red">Task 7 – Cinema Seat Number Generator</font> <font color="green"><b>(8 Marks)</b></font></h2>

**Scenario:** A cinema wants to print sequential seat labels for one row.

**Requirements:**
1. Ask for a row letter (2 marks)
2. Ask for number of seats (2 marks)
3. Use `for` and `range()` to generate sequential seat numbers (3 marks)
4. Display formatted seat labels (1 mark)

**Example:** Row B, 4 seats → B1 B2 B3 B4.

**Python concepts:** for, range(), input(), f-strings.
'''
row=(input("Enter row: "))
seat=int(input("Enter seat number: "))
print("Seats:")
for i in range(1,seat+1):
    print(f"{row}{i}", end=" ")