import sqlite3
c = sqlite3.connect('backend/optic_forms.db')
print("=== KULLANICILAR ===")
for row in c.execute("SELECT * FROM users"):
    print(row)
