import MySQLdb
import sys

credentials = [
    {'user': 'root', 'password': 'root'},
    {'user': 'root', 'password': ''},
    {'user': 'root', 'password': 'password'},
    {'user': 'root', 'password': '123456'},
]

for cred in credentials:
    try:
        conn = MySQLdb.connect(
            host='localhost',
            user=cred['user'],
            passwd=cred['password']
        )
        print(f"✓ SUCCESS: root@localhost with password '{cred['password']}'")
        conn.close()
        sys.exit(0)
    except MySQLdb.OperationalError as e:
        print(f"✗ Failed: user='{cred['user']}', password='{cred['password']}' - {e}")

print("\nNone of the standard credentials worked.")
print("You may need to reset the MySQL root password or provide the correct password.")
