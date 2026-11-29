from django.db import connection, transaction


def run_database_operations():
    try:
        # 1. Cədvəl yaratmaq
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS lab3_students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    department TEXT NOT NULL
                )
            """)

            print("Cədvəl yaradıldı.")

        # 2. Cədvələ məlumat əlavə etmək
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT OR IGNORE INTO lab3_students (name, department) VALUES (%s, %s)",
                ["Elchieva Aidan", "İnformasiya Texnologiyaları"]
            )

            print("Məlumat əlavə edildi.")

        # 3. Məlumatları oxumaq
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM lab3_students")
            students = cursor.fetchall()

            print("Tələbələrin siyahısı:")
            for student in students:
                print(student)

        # 4. Tranzaksiya nümunəsi
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS lab3_accounts (
                    id INTEGER PRIMARY KEY,
                    balance INTEGER NOT NULL
                )
            """)
            cursor.execute(
                "INSERT OR IGNORE INTO lab3_accounts (id, balance) VALUES (%s, %s)",
                [1, 500]
            )

        try:
            with transaction.atomic():
                with connection.cursor() as cursor:
                    cursor.execute(
                        "UPDATE lab3_accounts SET balance = balance - %s WHERE id = %s",
                        [100, 1]
                    )

                raise Exception("Sınaq xətası: rollback yoxlanılır.")

        except Exception as error:
            print("Tranzaksiya geri qaytarıldı:", error)

        # 5. Balansı yoxlamaq
        with connection.cursor() as cursor:
            cursor.execute("SELECT balance FROM lab3_accounts WHERE id = 1")
            print("Son balans:", cursor.fetchone()[0])

    finally:
        # 6. Verilənlər bazası bağlantısını bağlamaq
        connection.close()
        print("Bağlantı bağlıdır:", connection.connection is None)