m_1 = int(input("Enter the initial value for m_1: "))
ms_1 = 0.2
ms_2 = 0.12  # Updated value for ms_2
cost_1 = 29.99
cost_2 = 139.99

while cost_2 > cost_1:
    # Update costs
    cost_1 += (m_1 * ms_1)
    cost_2 += (m_1 * ms_2)
    
    # Print updated costs for both companies
    print("{:.2f} - Company 1".format(cost_1))
    print("{:.2f} - Company 2".format(cost_2))
    
    # Increment m_1
    m_1 += 1

    # Prevent an infinite loop by limiting the number of iterations
    if m_1 > 1000:  # Arbitrary limit to stop if the loop is taking too long
        print("Loop stopped due to too many iterations.")
        break

print("Final value of m_1: {}".format(m_1))
