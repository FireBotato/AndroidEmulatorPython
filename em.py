import socket
import time
import random

def connect_to_emulator(host, port, auth_token):
    try:
        
        emulator_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        emulator_socket.connect((host, port))
        print("Connected to the emulator.")

        
        response = emulator_socket.recv(1024).decode('utf-8')
        if "OK" in response:
            print("Initial connection successful.")
        
        
        emulator_socket.sendall(f'auth {auth_token}\n'.encode())
        response = emulator_socket.recv(1024).decode('utf-8')
        if "OK" in response:
            print("Authenticated with the emulator.")
        
        return emulator_socket
    except Exception as e:
        print("An error occurred:", e)
        return None

def set_sensor_data(emulator_socket, sensor, x, y, z):
    try:
        
        command = f'sensor set {sensor} {x:.2f}:{y:.2f}:{z:.2f}\n'
        emulator_socket.sendall(command.encode())

        
        response = emulator_socket.recv(1024).decode('utf-8')
        if "OK" in response:
            print(f"{sensor.capitalize()} data set:", command.strip())
        else:
            print(f"Failed to set {sensor} data:", response.strip())
    except Exception as e:
        print(f"An error occurred while setting {sensor} data:", e)

def generate_random_sensor_data():
    
    x = random.uniform(-1.0, 1.0)
    y = random.uniform(-9.0, 9.0)
    z = random.uniform(1.5, -10.5)  
    return x, y, z

if __name__ == "__main__":
    emulator_host = "localhost"  
    emulator_port = 5554  
    auth_token = "<---------->"  #C:\Users\<Username>\.emulator_console_auth_token

    emulator_socket = connect_to_emulator(emulator_host, emulator_port, auth_token)
    if emulator_socket:
        try:
            while True:
                
                accelerometer_data = generate_random_sensor_data()
                gyroscope_data = generate_random_sensor_data()

                
                set_sensor_data(emulator_socket, "acceleration", *accelerometer_data)
                set_sensor_data(emulator_socket, "gyroscope", *gyroscope_data)
                time.sleep(0.1)  # Set the time interval for sending data
        except KeyboardInterrupt:
            pass
        finally:
            emulator_socket.close()
            print("Socket connection closed.")
