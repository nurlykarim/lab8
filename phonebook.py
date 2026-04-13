from connect import get_connection


def setup_db():
    conn = get_connection()
    cur = conn.cursor()
    for filename in ["functions.sql", "procedures.sql"]:
        with open(filename, encoding="utf-8") as f:
            cur.execute(f.read())
    conn.commit()
    conn.close()
    print("Функциялар мен процедуралар дерекқорға жүктелді.")


def search_contacts():
    pattern = input("Аты, тегі немесе телефонын енгіз: ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM search_contacts(%s)", (pattern,))
    rows = cur.fetchall()
    conn.close()
    if not rows:
        print("Ештеңе табылмады.")
    else:
        for row in rows:
            print(f"ID:{row[0]}  {row[1]} {row[2]}  {row[3]}")


def upsert_contact():
    first = input("Аты: ")
    last  = input("Тегі: ")
    phone = input("Телефоны: ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("CALL upsert_contact(%s, %s, %s)", (first, last, phone))
    conn.commit()
    conn.close()
    print("Контакт қосылды немесе жаңартылды.")


def bulk_insert():
    names  = input("Аттарды үтірмен енгіз: ").split(",")
    phones = input("Телефондарды үтірмен енгіз: ").split(",")
    names  = [n.strip() for n in names]
    phones = [p.strip() for p in phones]
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("CALL bulk_insert(%s, %s)", (names, phones))
    conn.commit()
    conn.close()
    print("Дайын. Қате деректер жоғарыда көрсетілді.")


def get_paginated():
    page      = int(input("Бет нөмірі: "))
    page_size = int(input("Беттегі контакт саны: "))
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM get_contacts_paginated(%s, %s)", (page, page_size))
    rows = cur.fetchall()
    conn.close()
    if not rows:
        print("Деректер жоқ.")
    else:
        for row in rows:
            print(f"ID:{row[0]}  {row[1]} {row[2]}  {row[3]}")


def delete_contact():
    first = input("Аты (бос қалдыруға болады): ")
    phone = input("Телефоны (бос қалдыруға болады): ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("CALL delete_contact(%s, %s)", (first or None, phone or None))
    conn.commit()
    conn.close()
    print("Контакт жойылды.")


def main():
    setup_db()
    while True:
        print("\n1. Контакт іздеу")
        print("2. Контакт қосу / жаңарту")
        print("3. Көп контакт қосу")
        print("4. Беттеп көрсету")
        print("5. Контакт жою")
        print("0. Шығу")
        choice = input("Таңдау: ")

        if choice == "1":
            search_contacts()
        elif choice == "2":
            upsert_contact()
        elif choice == "3":
            bulk_insert()
        elif choice == "4":
            get_paginated()
        elif choice == "5":
            delete_contact()
        elif choice == "0":
            break


if __name__ == "__main__":
    main()