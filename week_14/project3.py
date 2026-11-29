import random
'''
Project 1 - Hotel Reservation System (Part 1) - Spring 2026  
Author: Collin Steele, collinsteele

This program simulates a hotel reservation system. The program presents an intial system for user interaction with basic input values. 
The program asks for value like, name, age, number of nights. Then the program computes and prints the total cost of the users stay.

I have neither given or received unauthorized assistance on this assignment.
Signed:  Collin Steele
'''
def main():
    ''' Runs the hotel reservation program's main menu.
    This function has no parameters and returns no value. '''

    all_reservations = {}

    print("Welcome to the Python hotel reservation system!\n")
    while True:
        print_menu()
        first_option = int(input("What is your selection? "))

        if first_option == 1: 
            print('\n--------------------------------------------------\n')
            all_reservations = create_reservation(all_reservations)
            print('--------------------------------------------------\n')
        elif first_option == 2:
            view_reservations(all_reservations)
        elif first_option == 3:
            all_reservations = edit_reservation(all_reservations)
        elif first_option == 4:
            all_reservations = delete_reservation(all_reservations)
        elif first_option == 5:
            save_reservations(all_reservations)
        elif first_option == 6:
            all_reservations = load_reservations()
        elif first_option == 7: 
            print('\nNow exiting program. Thanks for visiting!')
            break
        else:
            print('\nInvalid choice. Please try again.\n')
    
def calculate_discounted_rate(nightly_rate, age):
    ''' Computes and returns the discounted nightly rate using the
    nightly_rate and guest age values passed as parameters. '''

    if age < 22:
        return nightly_rate * 0.9
    elif age > 64:
        return nightly_rate * 0.85
    else:
        return nightly_rate

def determine_standard_rate(room_type):
    ''' Returns the standard nightly rate for the room_type passes as 
    a parameter. '''

    room_rates = {
        'single': 100.00,
        'double': 125.00,
        'king': 150.00,
        'suite': 200.00,
    }
    return room_rates[room_type]

def calculate_reservation_total(room_type, nights, age):
    ''' Computes and returns the reservation total, including tax, using
    the room type, number of nights, and guest age values passed as parameters. '''

    standard_rate = determine_standard_rate(room_type)
    discounted_rate = calculate_discounted_rate(standard_rate, age)
    subtotal = discounted_rate * nights
    total_cost = subtotal + subtotal * 0.06

    return total_cost


def create_reservation(all_reservations):
    ''' Gets reservation information from the user and prints the total cost,
    and returns the reservation information in a dictionary.
    This function takes all_reservations as a parameter. '''

    print('Creating new reservation...')
    first_name = input("What is the guest's first name? ")
    last_name = input("What is the guest's last name? ")
    room_type = input('What type of room (single, double, king, suite)? ')

    valid_room_types = ['single', 'double', 'king', 'suite']
    while room_type not in valid_room_types:
        room_type = input("Invalid room type. Please reenter: ")

    nights = int(input("How many nights? "))
    age = int(input("What is the age of the primary guest? "))

    total_cost = calculate_reservation_total(room_type, nights, age)
    print(f"\nThe cost of this reservation for {first_name} {last_name} is ${total_cost:.2f}.")


    reservation = [first_name, last_name, room_type, nights, age]

    reservation_id = get_new_reservation_id(all_reservations)
    all_reservations[reservation_id] = reservation
    print(f'The reservation ID is {reservation_id}\n')
    
    return all_reservations

def print_menu():
    ''' Prints the seven hotel reservation menu options.
    This function has no parameters and returns no value. '''

    print("Select an option from the following menu:")
    print('1. Create a reservation')
    print('2. View reservations')
    print('3. Edit reservation')
    print('4. Delete reservation')
    print('5. Save reservations')
    print('6. Load reservations')
    print('7. Exit the program\n')

def view_reservations(all_reservations):
    ''' Prints every reservation in the all_reservations dictionary.
    This function returns no value. '''

    print('Current reservations:\n')
    for reservation_id, r in all_reservations.items():
        print(f'Reservation ID: {reservation_id}')
        print(f'Guest: {r[0]} {r[1]} (age {r[4]})')
        print(f'Room type: {r[2]}')
        print(f'Number of nights: {r[3]}\n')


def edit_reservation(all_reservations):
    ''' Updates the room type and number of nights and returns the dictionary. '''

    reservation_id = input('Enter the reservation ID you wish to edit: ')
    if reservation_id not in all_reservations:
        print('That reservation ID does not exist.')
        return all_reservations

    print('Modifying reservation: ')
    room_type = input('What type of room (single, double, king, suite)? ')
    valid_room_types = ['single', 'double', 'king', 'suite']
    while room_type not in valid_room_types:
        room_type = input('Invalid room type. Please reenter: ')

    nights = int(input('How many nights? '))
    reservation = all_reservations[reservation_id]
    first_name, last_name, _, _, age = reservation
    all_reservations[reservation_id] = [first_name, last_name, room_type, nights, age]

    total_cost = calculate_reservation_total(room_type, nights, age)
    print(f'\nThe updated cost of this reservation is ${total_cost:.2f}.')
    return all_reservations


def delete_reservation(all_reservations):
    ''' Prompts for a reservation ID, deletes it if found, and returns the dictionary. '''

    reservation_id = input('What is the reservation ID to delete? ')
    if reservation_id not in all_reservations:
        print('That reservation ID does not exist.')
        return all_reservations

    del all_reservations[reservation_id]
    print('That reservation has been deleted.')
    return all_reservations


def save_reservations(all_reservations):
    ''' Saves the all_reservations dictionary to a reservations.txt.
    This function returns no value. '''

    try: 
        output_file = open('reservations.txt', 'w')
        for reservation_id, r in all_reservations.items():
            reservation_line = reservation_id + ' ' + r[0] + ' ' + r[1] + ' ' + r[2] + ' ' + str(r[3]) + ' ' + str(r[4]) + '\n'
            output_file.write(reservation_line)
        output_file.close()
        print('Data saved successfully.')
    except: 
        print('There was an error saving the data.')

def load_reservations():
    ''' Loads and returns reservations from reservations.txt in a dictionary.
    This function has no parameters. '''

    all_reservations = {}

    try:
        with open('reservations.txt', 'r') as input_file:
            for line in input_file:
                reservation_id, first_name, last_name, room_type, nights, age = line.split()
                all_reservations[reservation_id] = [
                    first_name,
                    last_name,
                    room_type,
                    int(nights),
                    int(age)
                ]
        print('Data loaded successfully')
        return all_reservations
    except (OSError, ValueError):
        print('There was an error loading the data.')
        return {}

def get_new_reservation_id(all_reservations):
    id_prefix = 'PHS-734-'
    reservation_id = id_prefix + str(random.randint(100, 999))

    while reservation_id in all_reservations:
        reservation_id = id_prefix + str(random.randint(100, 999))

    return reservation_id


if __name__ == '__main__':
    main()
