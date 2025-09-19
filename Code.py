import mysql.connector
import matplotlib.pyplot as plt

# -----------------------------
# Database connection
# -----------------------------
def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Santhoshkumar@2204",  # change to your MySQL password
        database="log_analyzer"
    )

# -----------------------------
# Analyzer functions
# -----------------------------

def failed_logins():
    conn = connect()
    cursor = conn.cursor(buffered=True)
    cursor.execute("""
        SELECT ip, COUNT(*) AS failures
        FROM logs
        WHERE status = 'FAILED'
        GROUP BY ip
        ORDER BY failures DESC;
    """)
    rows = cursor.fetchall()
    conn.close()

    print("\n❌ Failed Logins:")
    if not rows:
        print("No failed logins found.")
        return
    for ip, count in rows:
        print(f"{ip} → {count} times")

    # Plot graph
    ips = [row[0] for row in rows]
    counts = [row[1] for row in rows]
    plt.bar(ips, counts, color='red')
    plt.xlabel("IP Address")
    plt.ylabel("Failed Login Attempts")
    plt.title("Failed Logins per IP")
    plt.show()
    input("\nPress Enter to return to the menu...")

def total_events_per_service():
    conn = connect()
    cursor = conn.cursor(buffered=True)
    cursor.execute("""
        SELECT service, COUNT(*) AS total
        FROM logs
        GROUP BY service;
    """)
    rows = cursor.fetchall()
    conn.close()

    print("\n📊 Events per Service:")
    if not rows:
        print("No events found.")
        return
    for service, count in rows:
        print(f"{service} → {count}")

    # Plot graph
    services = [row[0] for row in rows]
    counts = [row[1] for row in rows]
    plt.bar(services, counts, color='blue')
    plt.xlabel("Service")
    plt.ylabel("Number of Events")
    plt.title("Events per Service")
    plt.show()
    input("\nPress Enter to return to the menu...")

def suspicious_ips():
    conn = connect()
    cursor = conn.cursor(buffered=True)
    cursor.execute("""
        SELECT ip, COUNT(*) AS failures
        FROM logs
        WHERE status = 'FAILED'
        GROUP BY ip
        HAVING failures > 5
        ORDER BY failures DESC;
    """)
    rows = cursor.fetchall()
    conn.close()

    print("\n🚨 Suspicious IPs (more than 5 failures):")
    if not rows:
        print("No suspicious IPs found.")
        return
    for ip, count in rows:
        print(f"{ip} → {count} failed attempts")

    # Plot graph
    ips = [row[0] for row in rows]
    counts = [row[1] for row in rows]
    plt.bar(ips, counts, color='purple')
    plt.xlabel("IP Address")
    plt.ylabel("Failed Login Attempts")
    plt.title("Suspicious IPs")
    plt.show()
    input("\nPress Enter to return to the menu...")

def peak_attack_hours():
    conn = connect()
    cursor = conn.cursor(buffered=True)
    cursor.execute("""
        SELECT HOUR(`timestamp`) AS hour, COUNT(*) AS attempts
        FROM logs
        WHERE status = 'FAILED'
        GROUP BY hour
        ORDER BY attempts DESC;
    """)
    rows = cursor.fetchall()
    conn.close()

    print("\n⏰ Peak Attack Hours (by failed logins):")
    if not rows:
        print("No failed login activity found.")
        return
    for hour, count in rows:
        print(f"{hour}:00 → {count} attempts")

    # Plot graph
    hours = [row[0] for row in rows]
    counts = [row[1] for row in rows]
    plt.bar(hours, counts, color='orange')
    plt.xlabel("Hour of Day")
    plt.ylabel("Failed Login Attempts")
    plt.title("Peak Attack Hours")
    plt.xticks(range(0, 24))
    plt.show()
    input("\nPress Enter to return to the menu...")

def show_sample():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM logs;")
    total = cursor.fetchone()[0]
    print(f"\n📝 logs table has {total} rows")
    cursor.execute("SELECT * FROM logs LIMIT 5;")
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    conn.close()
    input("\nPress Enter to return to the menu...")

# -----------------------------
# Menu
# -----------------------------
def main():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT DATABASE();")
    print("Connected to database:", cursor.fetchone()[0])
    conn.close()

    while True:
        print("\n--- Cybersecurity Log Analyzer ---")
        print("1. Show Failed Logins (with Graph)")
        print("2. Show Events per Service (with Graph)")
        print("3. Show Suspicious IPs (with Graph)")
        print("4. Show Peak Attack Hours (with Graph)")
        print("5. Show Sample Data (Debug)")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            failed_logins()
        elif choice == "2":
            total_events_per_service()
        elif choice == "3":
            suspicious_ips()
        elif choice == "4":
            peak_attack_hours()
        elif choice == "5":
            show_sample()
        elif choice == "6":
            print("Exiting... ✅")
            break
        else:
            print("Invalid choice, try again!")

if __name__ == "__main__":
    main()
