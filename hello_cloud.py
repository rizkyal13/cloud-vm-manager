
vm_name = "wordpress-vm"
operating_system = "Ubuntu 24.04 LTS"
cpu = 1
ram = 1
disk = 20
is_running = True
region = "Jakarta 2"
cpu_usage = 85

print("===== CLOUD VM INFORMATION =====")
print(f"VM Name: {vm_name}")
print(f"Operating System: {operating_system}")
print(f"CPU: {cpu} vCPU")
print(f"RAM: {ram} GB")
print(f"Disk: {disk} GB")
print(f"Region: {region}")
if is_running:
    print("Status: RUNNING")
    print("VM is available for use.")
else:
    print("Status: STOPPED")
    print("VM needs to be started.")

if cpu_usage > 80:
    print("Warning: CPU usage is high!")
else:
    print("CPU usage is normal.")