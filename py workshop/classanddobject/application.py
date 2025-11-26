class Application:
    def __init__(self,application_name,category,company,app_size,no_of_users,ratings):
        self.application_name=application_name
        self.category = category
        self.company = company
        self.app_size = app_size
        self.no_of_users= no_of_users
        self.ratings = ratings

    def sigup(self):
        print(f"Sigup done,{self.application_name}")

    def login(self):
        print(f"Welcome to Application,{self.application_name}")

    def logout(self):
        print("Successful Logout")

    def show_details(self):
        print("----- Application Details -----")
        print(f"Name: {self.application_name}")
        print(f"Category: {self.category}")
        print(f"Company: {self.company}")
        print(f"App Size: {self.app_size}")
        print(f"No. of Users: {self.no_of_users}")
        print(f"Ratings: {self.ratings}")
        print("--------------------------------")


app1=Application("Instagram","Social Media","Meta","42.47","1000","4.4")
app2=Application("Facebook","Social Media","Meta","50","2000","3.5")
app3=Application("Snapchat","Social Media","abc","27","3000","3.7")
app4=Application("5vs5","Games","xyz","60","100","2.9")

app1.sigup()
app1.login()
app1.logout()

app2.sigup()
app2.login()
app2.logout()

app3.sigup()
app3.login()
app3.logout()

app4.sigup()
app4.login()
app4.logout()

app1.show_details()
app2.show_details()
app3.show_details()
app4.show_details()