# List wajib sesuai Bagian C
slots = []
members = ["BP 1234 AA", "BP 5678 BB"]
parked = []
history = []


def initialize_slots():
    # Membuat 6 slot motor (M01-M06) dan 4 slot mobil (C01-C04) menggunakan loop
    for i in range(1, 7):
        slots.append([f"M{i:02d}", "motor", ""])

    for i in range(1, 5):
        slots.append([f"C{i:02d}", "mobil", ""])


def show_menu():
    print("\n========================================")
    print("          SISTEM PARKIR GEDUNG")
    print("========================================")
    print("1. Kendaraan Masuk")
    print("2. Kendaraan Keluar")
    print("3. Denah Slot")
    print("4. Cari Kendaraan")
    print("5. Rekap")
    print("0. Tutup")
    print("========================================")


def input_number(message, minimum, maximum):
    # Validasi input angka agar program tidak crash jika user mengetik huruf/simbol
    while True:
        value = input(message).strip()

        # isascii() + isdigit() memastikan hanya angka 0-9 standar yang diterima
        if not value.isascii() or not value.isdigit():
            print("Input harus berupa angka!")
            continue

        if len(value) > 9:
            print("Angka terlalu besar!")
            continue

        value = int(value)

        if value < minimum or value > maximum:
            print("Pilihan tidak valid!")
            continue

        return value


def input_time(message):
    # Meminta jam format HH:MM, memvalidasi, lalu mengubahnya menjadi total menit sejak 00:00
    while True:
        time = input(message).strip()

        if len(time) != 5 or time[2] != ":":
            print("Format jam salah! Gunakan HH:MM.")
            continue

        hour = time[:2]
        minute = time[3:]

        if not hour.isascii() or not minute.isascii():
            print("Format jam salah!")
            continue

        if not hour.isdigit() or not minute.isdigit():
            print("Format jam salah!")
            continue

        hour = int(hour)
        minute = int(minute)

        if hour > 23 or minute > 59:
            print("Jam tidak valid!")
            continue

        return hour * 60 + minute


def format_time(minutes):
    hour = minutes // 60
    minute = minutes % 60

    return f"{hour:02d}:{minute:02d}"


def format_duration(minutes):
    hour = minutes // 60
    minute = minutes % 60

    return f"{hour} jam {minute} menit"


def format_money(amount):
    return "Rp" + f"{amount:,}".replace(",", ".")


def find_vehicle(plate):
    # Mencari indeks kendaraan di list parked berdasarkan plat nomor
    for i in range(len(parked)):
        if parked[i][1] == plate:
            return i

    return -1


def find_empty_slot(vehicle_type):
    # Mencari slot kosong pertama yang sesuai jenis kendaraan
    for i in range(len(slots)):
        if slots[i][1] == vehicle_type and slots[i][2] == "":
            return i

    return -1


def input_plate():
    while True:
        # Otomatis ubah ke huruf besar dan rapikan spasi berlebih
        plate = input("Masukkan plat kendaraan: ").strip().upper()
        plate = " ".join(plate.split())

        if plate == "":
            print("Plat kendaraan tidak boleh kosong!")
            continue

        return plate


def vehicle_entry():
    print("\n========== KENDARAAN MASUK ==========")

    plate = input_plate()

    if find_vehicle(plate) != -1:
        print("Kendaraan masih berada di dalam parkiran!")
        return

    print("\nJenis kendaraan:")
    print("1. Motor")
    print("2. Mobil")

    choice = input_number("Pilih jenis kendaraan: ", 1, 2)

    if choice == 1:
        vehicle_type = "motor"
    else:
        vehicle_type = "mobil"

    entry_minutes = input_time("Jam masuk (HH:MM): ")

    slot_index = find_empty_slot(vehicle_type)

    if slot_index == -1:
        print("PARKIR PENUH")
        return

    ticket_no = len(parked) + len(history) + 1
    slot_code = slots[slot_index][0]

    slots[slot_index][2] = plate

    parked.append([
        ticket_no,
        plate,
        vehicle_type,
        slot_code,
        entry_minutes
    ])

    print("\n========================================")
    print("             KARCIS PARKIR")
    print("========================================")
    print(f"Nomor tiket : {ticket_no:03d}")
    print(f"Plat nomor  : {plate}")
    print(f"Jenis       : {vehicle_type.capitalize()}")
    print(f"Slot parkir : {slot_code}")
    print(f"Jam masuk   : {format_time(entry_minutes)}")
    print("========================================")
    print("Kendaraan berhasil masuk.")


def round_up_hours(minutes):
    # Pembulatan ke atas: contoh (61 + 59) // 60 = 2 jam, (60 + 59) // 60 = 1 jam
    return (minutes + 59) // 60


def calculate_base_fee(vehicle_type, rounded_hours):
    if vehicle_type == "motor":
        return 2000 + (rounded_hours - 1) * 1000
    elif vehicle_type == "mobil":
        return 5000 + (rounded_hours - 1) * 3000
    return 0


def calculate_fee(plate, vehicle_type, duration):
    # 1. Gratis jika durasi <= 15 menit atau terdaftar sebagai member
    if duration <= 15 or plate in members:
        return 0

    # 2. Bulatkan durasi jam ke atas
    rounded_hours = round_up_hours(duration)

    # 3 & 4. Hitung tarif dasar dan terapkan batas maksimal sesuai jenis kendaraan
    fee = calculate_base_fee(vehicle_type, rounded_hours)

    if vehicle_type == "motor" and fee > 10000:
        fee = 10000
    elif vehicle_type == "mobil" and fee > 25000:
        fee = 25000

    return fee


def vehicle_exit():
    print("\n========== KENDARAAN KELUAR ==========")

    plate = input_plate()
    vehicle_index = find_vehicle(plate)

    if vehicle_index == -1:
        print("Kendaraan tidak ditemukan!")
        return

    vehicle = parked[vehicle_index]

    ticket_no = vehicle[0]
    vehicle_type = vehicle[2]
    slot_code = vehicle[3]
    entry_minutes = vehicle[4]

    print(f"Jenis kendaraan : {vehicle_type.capitalize()}")
    print(f"Slot parkir     : {slot_code}")
    print(f"Jam masuk       : {format_time(entry_minutes)}")

    while True:
        exit_minutes = input_time("Jam keluar (HH:MM): ")

        if exit_minutes < entry_minutes:
            print("Jam keluar tidak boleh lebih awal dari jam masuk!")
            continue

        break

    while True:
        lost_ticket = input("Karcis hilang? (y/n): ").strip().lower()

        if lost_ticket == "y" or lost_ticket == "n":
            break

        print("Masukkan y atau n!")

    duration = exit_minutes - entry_minutes
    rounded_hours = round_up_hours(duration)

    fee = calculate_fee(plate, vehicle_type, duration)

    # 5. Denda karcis hilang ditambahkan setelah batas maksimal (berlaku juga untuk member)
    if lost_ticket == "y":
        fine = 25000
    else:
        fine = 0

    total = fee + fine

    print("\n========================================")
    print("              STRUK PARKIR")
    print("========================================")
    print(f"Nomor tiket : {ticket_no:03d}")
    print(f"Plat nomor  : {plate}")
    print(f"Jenis       : {vehicle_type.capitalize()}")
    print(f"Slot parkir : {slot_code}")
    print(f"Jam masuk   : {format_time(entry_minutes)}")
    print(f"Jam keluar  : {format_time(exit_minutes)}")
    print(f"Durasi      : {format_duration(duration)}")
    print(f"Pembulatan  : {rounded_hours} jam")
    print("----------------------------------------")

    if duration <= 15:
        print("Tarif       : Rp0 (Gratis <= 15 menit)")

    elif plate in members:
        print("Tarif       : Rp0 (Member)")

    else:
        original_fee = calculate_base_fee(vehicle_type, rounded_hours)

        if original_fee > fee:
            print(f"Tarif awal  : {format_money(original_fee)}")
            print(f"Tarif maks  : {format_money(fee)}")
        else:
            print(f"Tarif       : {format_money(fee)}")

    print(f"Denda       : {format_money(fine)}")
    print("----------------------------------------")
    print(f"TOTAL       : {format_money(total)}")
    print("========================================")

    history.append([
        ticket_no,
        plate,
        vehicle_type,
        duration,
        total
    ])

    for slot in slots:
        if slot[0] == slot_code:
            slot[2] = ""
            break

    parked.pop(vehicle_index)

    print("Kendaraan berhasil keluar.")


def print_area_slots(title, vehicle_type):
    # Menampilkan denah slot untuk satu jenis kendaraan (3 slot per baris)
    empty_count = 0
    count = 0

    print(f"\n{title}")

    for slot in slots:
        if slot[1] != vehicle_type:
            continue

        if slot[2] == "":
            plate = "----"
            empty_count += 1
        else:
            plate = slot[2]

        print(f"[{slot[0]}: {plate:<10}]", end=" ")

        count += 1

        if count % 3 == 0:
            print()

    if count % 3 != 0:
        print()

    return empty_count


def show_slots():
    print("\n========== DENAH SLOT PARKIR ==========")

    empty_motor = print_area_slots("Area Motor:", "motor")
    empty_car = print_area_slots("Area Mobil:", "mobil")

    print("\n----------------------------------------")
    print(f"Slot kosong motor : {empty_motor}")
    print(f"Slot kosong mobil : {empty_car}")
    print(f"Total slot kosong : {empty_motor + empty_car}")
    print("----------------------------------------")


def search_vehicle():
    print("\n========== CARI KENDARAAN ==========")

    plate = input_plate()
    vehicle_index = find_vehicle(plate)

    if vehicle_index == -1:
        print("Kendaraan tidak ditemukan!")
        return

    vehicle = parked[vehicle_index]

    print("\nKendaraan ditemukan!")
    print("----------------------------------------")
    print(f"Nomor tiket : {vehicle[0]:03d}")
    print(f"Plat nomor  : {vehicle[1]}")
    print(f"Jenis       : {vehicle[2].capitalize()}")
    print(f"Slot parkir : {vehicle[3]}")
    print(f"Jam masuk   : {format_time(vehicle[4])}")
    print("----------------------------------------")


def show_summary():
    print("\n========== REKAP PARKIR ==========")

    total_entry = len(parked) + len(history)
    total_exit = len(history)
    total_parked = len(parked)

    motor_income = 0
    car_income = 0
    free_parking = 0

    longest_duration = -1
    longest_plate = ""

    for vehicle in history:
        plate = vehicle[1]
        vehicle_type = vehicle[2]
        duration = vehicle[3]
        fee = vehicle[4]

        if vehicle_type == "motor":
            motor_income += fee

        elif vehicle_type == "mobil":
            car_income += fee

        if fee == 0:
            free_parking += 1

        if duration > longest_duration:
            longest_duration = duration
            longest_plate = plate

    total_income = motor_income + car_income

    print(f"Kendaraan masuk    : {total_entry}")
    print(f"Kendaraan keluar   : {total_exit}")
    print(f"Masih di dalam     : {total_parked}")

    print("----------------------------------------")

    print(f"Pendapatan motor   : {format_money(motor_income)}")
    print(f"Pendapatan mobil   : {format_money(car_income)}")
    print(f"Total pendapatan   : {format_money(total_income)}")

    print("----------------------------------------")

    print(f"Parkir gratis      : {free_parking} kendaraan")

    if len(history) == 0:
        print("Durasi terlama     : Belum ada data")
    else:
        print(f"Durasi terlama     : {longest_plate}")
        print(f"Lama parkir        : {format_duration(longest_duration)}")

    print("========================================")


def main():
    initialize_slots()

    while True:
        show_menu()

        choice = input_number("Pilih menu: ", 0, 5)

        if choice == 1:
            vehicle_entry()

        elif choice == 2:
            vehicle_exit()

        elif choice == 3:
            show_slots()

        elif choice == 4:
            search_vehicle()

        elif choice == 5:
            show_summary()

        elif choice == 0:
            print("\nProgram ditutup.")
            print("Terima kasih!")
            break

        input("\nTekan Enter untuk kembali ke menu...")


main()