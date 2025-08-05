
username={
    "Praveen":"praveen.15",
    "Ashwin":"ashwin.11",
    "Sarvesh":"sarvesh.03",
    "Gandhi":"gandhi.02",
    "Vaithi":"vaithi.16"
}

def worker_name(name,password):
            return name in username and username[name]==password  
def show_success(name):
    print("Login successful ",name)

def show_error():
    print(" Incorrect username or password. Try again.")    
             