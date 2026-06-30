from pymodbus.client import ModbusTcpClient

class ModbusConnection:
    def __init__(self, host="localhost", port=502):
        self.host = host
        self.port = port
        self.client = ModbusTcpClient(host, port=port)

    def connect(self):
        result = self.client.connect()
        if result:
            print(f"PLC 연결 성공 - {self.host}:{self.port}")
        else:
            print("PLC 실패")
        return result
    
    def read_temperature(self):
        result = self.client.read_holding_registers(0, 1)
        return result.registers[0] / 10 # 10으로 나눠서 소수점 복원
    
    def read_pressure(self):
        result = self.client.read_holding_registers(1, 1)
        return result.registers[0] / 10
    
    def disconnect(self):
        self.client.close()
        print("PLC 연결 종료")

if __name__ == "__main__":
    import time

    plc = ModbusConnection()
    plc.connect()

    for _ in range(5):
        temp = plc.read_temperature()
        press = plc.read_pressure()
        print(f"온도: {temp} | 압력: {press}bar")
        time.sleep(1)

    plc.disconnect()