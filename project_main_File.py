import random
subjecrs =["Imran khan", 'Nawaz Sharif', 'Zardari', 'Bilawal Bhutto', 'Maryam Nawaz', 'Fawad Chaudhry', 'Shahbaz Sharif']
action= ['launch', 'cancel', 'dance with ', 'eats', 'declare war on', 'order', 'celebrate']
places= ['at the lahre fort', 'Railwat station', 'at the street of Anarkali', 'Ravi River', 'Model Town', 'Faisal Town']

while True:
    headlines= (f'Breaking News: {random.choice(subjecrs)} {random.choice(action)} {random.choice(subjecrs)} {random.choice(places)}')
    print("\n+" + headlines + "\n")
    user_input= input("Do you want to see another headline? (yes/no): ").strip().lower()
    if user_input=='no':
        break
print("Thank you for reading the headlines!")