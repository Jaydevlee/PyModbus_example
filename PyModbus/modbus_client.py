from pymodbus.client import ModbusTcpClient

class ModbusConnection:
    def __init__(self, host="localhost", retry = 3, port=502):
        self.host = host
        self.port = port
        self.retry = retry
        self.client = ModbusTcpClient(host, port=port)

    def connect(self):
        for i in range (self.retry):
            result = self.client.connect()
            if result:
                print(f"PLC 연결 성공 - {self.host}:{self.port}")
                return True
            else:
                print(f"PLC 연결 재시도 {i + 1} / {self.retry}")
        time.sleep(1)
        print("PLC 연결 최종 실패")
        return False
    def is_connect(self):
        return self.client.is_socket_open()

    def read_temperature(self):
        try:
            if not self.is_connect():
                self.connect()
            result = self.client.read_input_registers(0, 1)
            if result.isError():
                return None
            return result.registers[0] / 10 # 10으로 나눠서 소수점 복원
        except Exception as e:
            print(f"온도읽기 실페{e}")
            return None
     
    
    def read_pressure(self):
        try: 
            if not self.is_connect():
                self.connect()
            result = self.client.read_input_registers(1, 1)
            if result.isError():
                return None
            return result.registers[0] / 10
        except Exception as e:
            print(f"압력 읽기{e}")
            return None
        
    def read_all(self):
        try:
            if not self.is_connect():
                self.connect()
            result = self.client.read_input_registers(0, 2)
            if result.isError():
                return None, None
            return result.registers[0] / 10, result.registers[1] / 10
        except Exception as e:
            print(f"읽기 실패{e}")
            return None, None
    
    def write_speed(self, speed):
        if not self.is_connect():
                self.connect()
        result = self.client.write_register(2, int(speed * 10))
        if not result.isError():
            print(f"속도 조절 성공{speed}rpm")
        else:
            print("속도 조절 실패")

    def write_motor(self, on_off):
        if not self.is_connect():
                self.connect()
        result = self.client.write_coil(0, on_off)
        if not result.isError():
            print(f"모터 {'ON' if on_off else 'OFF'} 성공")
        else: 
            print("모터 제어 실패")

    def disconnect(self):
        self.client.close()
        print("PLC 연결 종료")

if __name__ == "__main__":
    import time

    plc = ModbusConnection()
    plc.connect()

    plc.write_speed(120.0)
    plc.write_motor(True)


    for _ in range(5):
        result = plc.read_all()
        temp = result[0]
        press = result[1]
        if temp is None or press is None:
            print("데이터 읽기 실패")
            continue
        print(f"온도: {temp} | 압력: {press}bar")
        time.sleep(1)

    plc.disconnect()