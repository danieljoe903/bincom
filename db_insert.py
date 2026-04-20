import mysql.connector
from bs4 import BeautifulSoup
from collections import Counter


with open("colors.html","r",encoding="utf-8") as file:
    data = file.read()

    soup = BeautifulSoup(data, "html.parser")
    rows = soup.find("tbody").find_all("tr")

    all_colour = []

    for row in rows:
        cell = row.find_all("td")
        colours_text= cell[1].get_text(strip=True)
        colours=[colour.strip().upper() for colour in colours_text.split(",") ]

        for colour in colours:
            if colour == "BLEW":
                colour = "BLUE"
            elif colour =="ARSH":
                colour = "ASH"

            all_colour.append(colour)
    colour_count = Counter(all_colour)

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="bincom_colors"
    )

    cur = conn.cursor()
    for colour,reg in colour_count.items():
        sql=f"""
            INSERT INTO colors_frequencies(colors,frequencies)
                        VALUES(%s,%s)
                ON DUPLICATE KEY UPDATE frequencies= %s
            """
        
        cur.execute(sql,(colour,reg,reg))

    conn.commit()

    print("inserted successfully")

    cur.close()
    conn.close()





