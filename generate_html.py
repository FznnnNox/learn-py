nama = str(input("Siapa nama kamu : "))
kota = str(input("Dikota mana kamu tinggal : "))
gabung = nama +' '+ kota
print(f"Nama kamu digabung menjadi : {gabung}")

html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Output Gabungan</title>
</head>
<body>
    <h1>Nama kamu digabung menjadi: {gabung}</h1>
</body>
</html>
"""

# Menulis hasil ke file html
with open("output.html", "w") as file:
    file.write(html_content)
print("file html telah dibuat. silahkan buka 'output.html' untuk melihat hasilnya. ")