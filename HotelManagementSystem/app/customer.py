import csv

DATA_FILE = 'app/data/customers.csv'

def get_customers():
    customers = []
    with open(DATA_FILE, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            customers.append(row)
    return customers

def add_customer(name, contact, id_proof):
    with open(DATA_FILE, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([name, contact, id_proof])

def update_customer(customer_id, name, contact, id_proof):
    customers = get_customers()
    customers[int(customer_id)] = {'Name': name, 'Contact': contact, 'ID Proof': id_proof}
    
    with open(DATA_FILE, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['Name', 'Contact', 'ID Proof'])
        writer.writeheader()
        writer.writerows(customers)

def delete_customer(customer_id):
    customers = get_customers()
    del customers[int(customer_id)]
    
    with open(DATA_FILE, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['Name', 'Contact', 'ID Proof'])
        writer.writeheader()
        writer.writerows(customers)