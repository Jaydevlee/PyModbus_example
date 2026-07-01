from pymodbus.client import ModbusTcpClient
import time

# OpenPLC Runtime 502포트 접속
client = ModbusTcpClient('127.0.0.1', port=502)

print("OpenPLC 연결 시도 중...")

if client.connect():
    print("PLC 연결 완료")

    try:
        slave_id = 1
        client.write_coil(0, True, slave=slave_id)
        client.write_register(0, 1500, slave=slave_id)
        print("제어명령 전송")

        time.sleep(1) #PLC 스캔 대기

        # 데이터 읽기 (온도)
        read_res = client.read_input_registers(0, 1, slave=slave_id)
        if not read_res.isError():
            print(f"현재 온도: {read_res.registers[0]}")
        else:
            print("데이터 읽기 실패")

        read_res = client.read_holding_registers(0, 1, slave=slave_id)
        if not read_res.isError():
            print(f"현재 목표 속도: {read_res.registers[0]}")
        else:
            print("데이터 읽기 실패")

    except Exception as e:
        print(f"통신에러:{e}")

    finally:
        client.close()
        print("\n통신 끝")
else: 
    print("연결 실패")