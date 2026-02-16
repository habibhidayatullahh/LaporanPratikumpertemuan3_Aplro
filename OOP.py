#Python OOP= Object-Oriented Programming (Pemrograman Berorientasi Objek).
#maksudnya adalalh kita membuat atau menggunakan kelas dan objek untuk pengorganisasian dan peggunaan lebih baik.
#Keunggulan OOP adalah 
#1.Memberikan struktur yang jelas pada program.
#2.Membuat kode lebih mudah dipelihara, digunakan kembali, dan di-debug
#3.Membantu menjaga agar kode Anda tetap DRY (Jangan Ulangi Diri Anda Sendiri).
#4.Memungkinkan Anda membangun aplikasi yang dapat digunakan kembali dengan lebih sedikit kode.

#CONTOH MISALNYA kalo kelas nya Buah makan objekya adalah(apple,banana,mango)

#Pyton classe and objects
#contoh kita membuat kelas dengan nama MyClass dengan properti bernama x
#membuat kelas dengan menggunakan kata kunci class

class MyClass:
    x = 5

print(MyClass)

#membuat objek kita dapat menggunakan kelas bernama Myclass untuk membuat objek
#membuat objek bernama p1 dan dan cetak nilai x

class Myclass:
    x = 5

p1 = (MyClass)
print(p1.x)

#kita bisa menghapus objek dengan kata kunci del
del p1

#dan ada juga kita dapat membuat banyak objek dari kelas yang sama 

class MyClass:
    x = 5

p1 = MyClass()
p2 = MyClass()
p3 = MyClass()

print(p1.x)
print(p2.x)
print(p3.x)

#Note=jika ada suatu asalan sebuah kelas tidak ada isinya maka harus mengingput kata pass
class Person:
    pass

#Python __init__()Method
#Metode __init__() digunakan untuk menetapkan nilai ke properti objek, atau untuk melakukan operasi yang diperlukan saat objek sedang dibuat.
"""
Buat kelas bernama Person, gunakan metode __init__() untuk menetapkan nilai untuk nama dan usia.

"""
class Person:
  def __init__(self, name, age ):
    self.name = name
    self.age = age

p1 = Person("Habib", 19)

print(p1.name)
print(p1.age)

"""
kenapa harus pakai init,Tanpa metode __init__(), 
Anda perlu mengatur properti secara manual untuk setiap objek.
Penggunaan __init__() memudahkan pembuatan objek dengan nilai awal.
kita  juga dapat mengatur nilai default untuk parameter dalam metode __init__().
"""

class Person:
  def __init__(self, name, age=18):
    self.name = name
    self.age = age

p1 = Person("Emil")
p2 = Person("Tobias", 25)

print(p1.name, p1.age)
print(p2.name, p2.age)

#Multiple Parameters
#Metode __init__() dapat memiliki parameter sebanyak yang Anda butuhkan.
#kita akan membuat kelas person dengan beberapa parameter

class Person:
  def __init__(self, name, age, city, country):
    self.name = name
    self.age = age
    self.city = city
    self.country = country

p1 = Person("Linus", 30, "Oslo", "Norway")

print(p1.name)
print(p1.age)
print(p1.city)
print(p1.country)