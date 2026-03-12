class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0   # atribut jumlah pelanggan (default 0)

    def describe_restaurant(self):
        print("Nama Restoran:", self.restaurant_name)
        print("Jenis Masakan:", self.cuisine_type)

    def open_restaurant(self):
        print(self.restaurant_name, "sekarang buka!")

    # metode untuk mengatur jumlah pelanggan
    def set_number_served(self, number):
        self.number_served = number

    # metode untuk menambah jumlah pelanggan
    def increment_number_served(self, additional):
        self.number_served += additional


# Membuat instance
restaurant = Restaurant("Warung Nusantara", "Masakan Indonesia")

# Menampilkan jumlah pelanggan awal
print("Jumlah pelanggan yang telah dilayani:", restaurant.number_served)

# Mengubah jumlah pelanggan
restaurant.number_served = 10
print("Jumlah pelanggan setelah diubah:", restaurant.number_served)

# Menggunakan metode set_number_served()
restaurant.set_number_served(25)
print("Jumlah pelanggan setelah set_number_served():", restaurant.number_served)

# Menambah jumlah pelanggan
restaurant.increment_number_served(15)
print("Jumlah pelanggan setelah penambahan:", restaurant.number_served)


class User:
    def __init__(self, first_name, last_name, username, email):
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.email = email
        self.login_attempts = 0  # atribut jumlah percobaan login

    # metode menambah login attempts
    def increment_login_attempts(self):
        self.login_attempts += 1

    # metode reset login attempts
    def reset_login_attempts(self):
        self.login_attempts = 0


# Membuat instance user
user1 = User("Gandawa", "Ripo", "gandawa123", "gandawa@email.com")

# Menambah percobaan login beberapa kali
user1.increment_login_attempts()
user1.increment_login_attempts()
user1.increment_login_attempts()

# Menampilkan jumlah login attempts
print("Jumlah login attempts:", user1.login_attempts)

# Reset login attempts
user1.reset_login_attempts()

# Menampilkan kembali setelah reset
print("Login attempts setelah reset:", user1.login_attempts)