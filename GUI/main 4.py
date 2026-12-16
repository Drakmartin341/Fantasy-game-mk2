# Let's create an alien zoo
# First let import the libraries we need for this project
################################# This is our Import section #############################################
# for our GUI we will use tkinter which is a standard GUI library for Python
# It is very basic and easy to use, a great starter for devs new to GUI programming in python
import tkinter as tk
# Importing the random library to make our alien pets do random things
import random
################################# This is the end of our Import section ###################################

#################################### Start our Creating Classes NOT OBJECTS section ########################################
# Let's make a food class for our alien pets
class Food:
    # __init_ method is the constructor of the class, 
    # it is called one time for each, object when an object of the class is created
    # It is called automatically and is used to set the values of the properties of the object
    def __init__(self, name, nutrition):
        # identifies the name of the food
        self.name = name
        # points of nutrition the food provides to the alien pet
        self.nutrition = nutrition

# Make a Parent class for our alien pets
class AlienPet:
    def __init__(self, name):
        # Gives the alien pet a name just like we have
        self.name = name
        # Sets the initial hunger level of the alien pet to 50
        self.hunger = 50
        # Sets the initial health level 
        self.sick = False

    # Method to for them to eat
    def eat(self, food):
        # When the alien pet eats, their hunger level decreases by the nutrition value of the food
        self.hunger = max(0, self.hunger - food.nutrition)
        # Keep the user informed of the alien pet's hunger level
        # by returning a string that can be displayed in the GUI
        return f"{self.name} ate {food.name} and their hunger level is now (-{food.nutrition} hunger)"

    # New day method to simulate the passing of a day for the alien pet    
    def new_day(self, habitat):
        # lets have the hunger rise 15 points per day, but not above 100
        self.hunger = min(100, self.hunger + 15)
        # if the habitat is dirty, the alien pet has a greater chance of getting sick
        self.sick = self.sick or random.random() < (100 - habitat.cleanliness) / 200

    # Set the default behavior
    def behave(self):
        # Lets have the alien do something harmless
        return f"{self.name} is floating around happily."

    # Lets control how the object looks  when turned into text
    def __str__(self):
        # Return a string representation of the alien pet's name, hunger level, and health status
        return f"{type(self).__name__:<12} {self.name:<8} Hunger: {self.hunger:>3}" + (" Sick!" if self.sick else "Healthy")

# Create a child class for a specific type of alien pet, the GlorbSlime
class GlorbSlime(AlienPet):
    # Gorbs make the habitat dirty, so we will override the new_day method to reflect this
    def behave(self, habitat):
        # reduce clenliness of the habitat by 15 but not below 0
        habitat.cleanliness = max(0, habitat.cleanliness - 15)
        # Return a string to inform the user of the GlorbSlime's behavior
        return f"{self.name} is bouncing around and making a mess with it's slime everywhere! cleanliness - 15"

class RockMuncher(AlienPet):
    # RockMuncher Chews on the fences
    def behave(self, habitat):
    # reduce security of the habitat by 20 but not below 0
        habitat.security = max(0, habitat.security - 20)
        # Return a string to inform the user of the RockMuncher's behavior
        return f"{self.name} is chewing on the fences! security - 20"

class SkyJelly(AlienPet):
    # Sky Jellies burn up energy by floating around
    def behave(self, habitat):
        # Floating makes it hungry. Note we delare habitat.energy here to show that we can access the properties of the habitat object from within the alien pet object
        habitat.energy = max(0, habitat.hunger + 10)
        # Return a string to inform the user of the SkyJelly's behavior
        return f"{self.name} is floating around makes it extra hungry! hunger + 10"

# Now lets create a Habitat class to hold the alien creature / pets 
class Habitat:
    # Create the optional constructor to set the values of the instance of the class
    # which is the object.
    def __init__(self, name, pets):
        # Set the name of the habitat
        self.name = name
        # set the cleanliness of the habitat
        # Values here can be from 0 to 100, 100 being clean as possible
        self.cleanliness = 100
        # Lets set the state of the fence aka security of the habitat
        # Values here can be from 0 to 100, 100 being strong
        self.security = 100
        # Create a list to hold the alien pets in the habitat
        self.pets = pets
        # Time has to pass, we need to keep track of the days so we can 
        # simulate the passing of time for the alien pets
        self.day = 1

    # Let's have some fun and create an escape method for the alien pets, 
    # if the security aka the fence strength of the habitat is too low, they may try to escape
    def check_escapes(self):
        # Let's find any hungry alient pets that have escaped by checking if their hunger level is above 70 
        # and if a random number we generate is greater than the current security 
        # aka the fence strength of the habitat
        escaped = [c for c in self.pets if c.hunger > 70 and random.randint(0, 100) > (self.security)]
        # Let's keep the alien pets that have not escaped in the habitat
        self.pets = [c for c in self.pets if c not in escaped]
        # Get the user a list of escaped alien pets to inform them of the escape
        return escaped
# This is the END of the Habitat class

# Now lets create a new class for our staff members
class Keeper:    
    # Create the optional constructor to set the values of the instance of the class
    # which is the object. This auto runs once when we create an instance of the class, which is the object.
    def __init__(self, name):
        # Each keeper will have a name
        self.name = name
        # Each keeper will have a list of tasks they can do
        self.tasks = ["Feed", "Clean", "Repair", "Check Health"]

    # Lets create a method for the keeper to perform the feeding task on the alien pets in the habitat
    def feed(self, pet, food):
        # Call the eat method of the alien pet to eat it
        return pet.eat(food)

    # Let's maintain the habitat by cleaning it, and repairing the fences
    def maintain(self, habitat):
        # Reset the cleanliness of the habitat to 100
        habitat.cleanliness = 100
        # Reset the security aka fix the fence of the habitat to a strength of 100
        habitat.security = 100
        # Report to our user that the habitat has been cleaned and repaired by a keeper
        return f'''{self.name} has cleaned the habitat and repaired the fences. 
        Cleanliness: {habitat.cleanliness}, Security: {habitat.security}'''
# End of the Keeper class

# Lets start the Vet class to take care of the alien pets when they get sick
# This is a child class of the Keeper class, so it will inherit all the properties and methods of the Keeper class
class Veterinarian(Keeper):
    # Create methods that only the vet can do
    # Treat the alien pet when they are sick
    def treat(self, pet):
        # Check if the alien pet is sick, if they are not, give them a clean bill of health
        if not pet.sick:
            return f"Dr. {self.name} has examined {pet.name} and found they are not sick and do not need treatment."
        # If the alien pet is sick, treat it and set its sick status to False
        pet.sick = False
        # Report to the user that the alien pet has been treated and is now healthy
        return f"Dr. {self.name} has treated {pet.name} and they are now healthy."

#################################### End of our Creating Classes NOT OBJECTS section #####################################

#################################### Start our Creating the OBJECTS section ########################################

# Let's create a list of food objects for our alien pets to eat
foods = [Food("Moon Melon", 20,), Food("Plasma Pizza", 35), Food("Comet Crunchies", 10)]
# Let's create a single habitat object to hold our alien pets
habitat = Habitat("Crator Dome", [GlorbSlime("Gloopy"), RockMuncher("Rocky"), SkyJelly("Wobbles"), GlorbSlime("Gloopster")])
# Lets create one keeper object to take care of the alien pets and maintain the habitat
keeper01 = Keeper("Zara")
# Lets create one vet object to take care of the alien pets when they get sick
vet01 = Veterinarian("Dr. Sues")

#################################### End our Creating the OBJECTS section ########################################

#################################### Start our Creating GUI ########################################

# Create the main window for our GUI
root = tk.Tk()
# Set the title of the window
root.title("Alien Zoo Park")
# Let's create a label to display stats
status = tk.Label(root, font=("arial", 12, "bold"))
# Place the label we created in our GUI window
status.pack(pady=10)
# Create a List box to display alien pet behaviors and other messages to the user
listbox = tk.Listbox(root, width=50, height=6, font=("Courier", 10), exportselection=False)
# Place the List box we created in our GUI window
listbox.pack(pady=10)
log = tk.Text(root, width=60, height=10, bg="black", fg="lime")
# Place the log we created in our GUI window
log.pack(pady=10)

# Create a function to update the status label with the current stats of the 
# habitat and alien pets
def refresh(message):
    # selected alien
    pick = listbox.curselection()
    # Clear the list box to update it with new messages
    listbox.delete(0, tk.END)
    # Loop through the alien pets in the habitat and add their string representation to the list box
    for pet in habitat.pets:
        listbox.insert(tk.END, str(pet))
    # highlight the selected alien pet in the list box if one is selected
    if pick and pick[0] < listbox.size(): listbox.selection_set(pick[0])
    # Update the status label with the current stats of the habitat and alien pets
    status.config(text=f"Day: {habitat.day} | Cleanliness: {habitat.cleanliness} | Security: {habitat.security} | Pets: {len(habitat.pets)}\n{message}")
    # Add a message to the log to inform the user of the current status of the habitat and alien pets
    log.insert(tk.END, f"Day: {habitat.day} | Cleanliness: {habitat.cleanliness} | Security: {habitat.security} | Pets: {len(habitat.pets)}\n{message}\n")
    # Scroll the log to the bottom
    log.see(tk.END)

# Select an alien pet from the list box
def selected():
    # Get the index of the selected alien pet in the list box
    pick = listbox.curselection()
    # If an alien pet is selected, return the corresponding alien pet object from the 
    # habitat's pets list
    return habitat.pets[pick[0]] if pick else None

# Create a function to feed
def feed():
    # Feed the selected alien pet with a random food from the foods list
    refresh(keeper01.feed(selected(), random.choice(foods)) 
            if selected() else "Please select an alien pet to feed.")

# Create a function to treat a sick alien pet
def treat():
    # Treat the selected alien pet if it is sick, otherwise inform the user that the alien pet is not sick
    refresh(vet01.treat(selected()) 
            if selected() else "Please select an alien pet to treat.")

# Make a day pass function to simulate the passing of a day for the alien pets and habitat
def next_day():
    # Increment the day counter for the habitat
    habitat.day = habitat.day + 1
    messages = [f"Day {habitat.day} ---------"] + [pet.behave(habitat) for pet in habitat.pets]
    # Loop through the alien pets in the habitat and call their new_day method to simulate the passing of a day
    for pet in habitat.pets:
        pet.new_day(habitat)
    # Check for any alien pets that have escaped from the habitat and add a message to inform the user
    messages += [f"{pet.name} has escaped!" for pet in habitat.check_escapes()]
    # If no alien pets are left in the habitat, inform the user that the zoo is empty and exit the program
    if not habitat.pets:
        refresh("All alien pets have escaped! The zoo is empty.")
        root.after(2000, root.destroy)
    else:
        # Update the status label with the current stats of the habitat and alien pets
        refresh("\n".join(messages))

# Frame  the groups of buttons
buttons = tk.Frame(root)
# Put the frame at top of main window
buttons.pack(pady=5)
# Pair each button with a function to call when the button is clicked
for text, action in [("Feed", feed), ("Treat", treat), 
                     ("Maintain", lambda: refresh("Maintenance mode activated.")), 
                     ("Next Day", next_day)]:
    # Create a button with the text and action specified
    tk.Button(buttons, text=text, command=action, width=12).pack(side=tk.LEFT, padx=3)

# Spin up the starting screen of the GUI with the current stats of the habitat and alien pets
refresh("Welcome to the Alien Zoo Park! Select an alien pet to interact with.")
# Most importantly, start the main loop of the GUI to keep it running and responsive to user input
root.mainloop()


 




                  








    






    
    
        

