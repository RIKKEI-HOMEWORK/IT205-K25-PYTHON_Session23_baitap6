from tabulate import tabulate


def display_records(attendance_book):

    if not attendance_book:
        print("Chưa có dữ liệu chấm công.")
        return

    table = []

    for employee in attendance_book:

        clock_in, clock_out = employee["times"]

        if clock_out is None:
            clock_out = "[Đang làm việc]"

        table.append([
            employee["id"],
            employee["name"],
            clock_in,
            clock_out
        ])

    print(
        tabulate(
            table,
            headers=[
                "Mã NV",
                "Tên",
                "Giờ vào",
                "Giờ ra"
            ],
            tablefmt="grid"
        )
    )