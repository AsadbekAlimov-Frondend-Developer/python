import psycopg2
def get_connection():
    fornow = psycopg2.connect(
        dbname = 'salom',
        user = 'postgres',
        password = '123456',
        host = 'localhost',
        port = '5432'
    )
    return fornow

conn = get_connection()

laptop_quantity = int(input("nechta qoshasiz novutbuk: "))

for i in range(1,laptop_quantity+1):
    import random
    from faker import Faker
    modellar = [
        'Acer',
        'Asus',
        'Lenovo',
        'HP',
        'Dell',
        'MSI',
        'Apple',
        'Samsung',
        'Huawei',
        'Toshiba'
    ]
    model = random.choice(modellar)

    faker = Faker()
    color = faker.color_name()

    price = random.randint(100000,200000)
    yil = faker.year()
    oy = faker.month()
    kun = faker.day_of_month()
    invented_year = yil+'-'+oy+'-' + kun

    quanity = random.randint(1,100)
    is_new = faker.boolean()

    cur = conn.cursor()
    cur.execute("""
        INSERT INTO notebook(model, color, price, invented_year, quantity, is_new) VALUES(%s, %s, %s, %s, %s, %s)""", (model, color, price,invented_year, quanity, is_new))
    conn.commit()
print(f"{laptop_quantity} ta notebuk qoshildi !")
conn.close()
