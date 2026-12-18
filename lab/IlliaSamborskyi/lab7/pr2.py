seats_total = 10
station_names = ["Львів", "Стрий", "Сколе", "Славське", "Ворохта"]
fares_from_start = [0, 80, 130, 170, 220]
stations_count = len(station_names)

occupied_seats = {}
for station_name in station_names:
    occupied_seats[station_name] = 0

total_revenue = 0
continue_choice = "так"

print("Маршрут (місць в автобусі: %d):" % seats_total)
for station_index in range(stations_count):
    station_name = station_names[station_index]
    station_fare = fares_from_start[station_index]
    print("%d. %s (від початку маршруту: %d грн)" % (station_index + 1, station_name, station_fare))

while continue_choice == "так":
    from_number = int(input("\nНомер станції відправлення: "))
    to_number = int(input("Номер станції призначення: "))
    if from_number < 1 or to_number > stations_count or from_number >= to_number:
        print("Некоректні станції: відправлення має бути раніше за призначення")
    else:
        from_index = from_number - 1
        to_index = to_number - 1
        ticket_price = fares_from_start[to_index] - fares_from_start[from_index]
        max_occupied = 0
        for station_index in range(from_index, to_index):
            station_occupied = occupied_seats[station_names[station_index]]
            if station_occupied > max_occupied:
                max_occupied = station_occupied
        free_seats = seats_total - max_occupied
        print("Вартість одного квитка: %d грн" % ticket_price)
        print("Вільних місць: %d" % free_seats)
        tickets_count = int(input("Скільки квитків замовити? "))
        if tickets_count < 1 or tickets_count > free_seats:
            print("Замовлення неможливе. Доступно квитків: %d" % free_seats)
        else:
            for station_index in range(from_index, to_index):
                occupied_seats[station_names[station_index]] += tickets_count
            order_cost = tickets_count * ticket_price
            total_revenue += order_cost
            print("Замовлено квитків: %d, сума: %d грн" % (tickets_count, order_cost))
    continue_choice = input("Продовжити замовлення? (так/ні): ")

print("\nЗаповненість місць на відрізках маршруту:")
for station_index in range(stations_count - 1):
    station_name = station_names[station_index]
    next_station_name = station_names[station_index + 1]
    occupied_count = occupied_seats[station_name]
    print("%s - %s: %d з %d" % (station_name, next_station_name, occupied_count, seats_total))
print("Виручка перевізника: %d грн" % total_revenue)