
print("===== CLOUD VM MONITORING =====")

vm_name = input("Enter VM name: ")

try:
    cpu_usage = int(input("Enter CPU usage (%): "))
    disk_usage = int(input("Enter disk usage (%): "))

    if cpu_usage < 0 or cpu_usage > 100:
        print("Error: CPU usage must be between 0 and 100.")

    elif disk_usage < 0 or disk_usage > 100:
        print("Error: Disk usage must be between 0 and 100.")

    else:
        print("\n===== MONITORING RESULT =====")
        print(f"VM Name: {vm_name}")

        if cpu_usage > 80:
            print("CPU Status: WARNING - High CPU usage!")
        else:
            print("CPU Status: Normal")

        if disk_usage > 80:
            print("Disk Status: WARNING - Storage almost full!")
        else:
            print("Disk Status: Normal")

except ValueError:
    print("Error: Please enter valid numerical values.")
