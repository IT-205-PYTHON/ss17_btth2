current_playlist = []


def process_song_data():
    song_title = input("Nhập tên bài hát: ").strip()
    artist_name = input("Nhập tên nghệ sĩ: ").strip()

    if song_title == "" or artist_name == "":
        print("\nTên bài hát và Nghệ sĩ không được để trống.")
        return None

    genres_string = input("Nhập danh sách thể loại, cách nhau bởi dấu phẩy: ")

    song_title = song_title.title()
    artist_name = artist_name.upper()

    genre_list = genres_string.split(",")

    for i in range(len(genre_list)):
        genre_list[i] = genre_list[i].strip()

    print("\nThông tin bài hát sau khi chuẩn hóa:")
    print("Tên bài hát:", song_title)
    print("Nghệ sĩ:", artist_name)
    print("Danh sách thể loại:", genre_list)
    print("Số lượng thể loại:", len(genre_list))

    full_song = song_title + " - " + artist_name

    return full_song


while True:
    print("\n========== HỆ THỐNG QUẢN LÝ PLAYLIST SPOTIFY ==========")
    print("1. Thêm bài hát mới & Phân tích dữ liệu")
    print("2. Quản lý danh sách phát")
    print("3. Tìm kiếm và thay thế tên bài hát")
    print("4. Sắp xếp danh sách phát")
    print("5. Thoát chương trình")
    print("=======================================================")

    choice = input("Chọn chức năng (1-5): ")

    if not choice.isdigit():
        print("Lựa chọn phải là số nguyên, vui lòng nhập lại.")
        continue

    choice = int(choice)

    if choice == 1:
        print("\n--- THÊM BÀI HÁT MỚI ---")

        song = process_song_data()

        if song is not None:
            current_playlist.append(song)
            print("\nĐã thêm bài hát vào Playlist:", song)

    elif choice == 2:
        while True:
            print("\n========== QUẢN LÝ DANH SÁCH PHÁT ==========")
            print("1. Chèn bài hát vào vị trí bất kỳ")
            print("2. Xóa bài hát theo tên chính xác")
            print("3. Xóa bài hát cuối cùng")
            print("4. Xem Playlist")
            print("5. Quay lại menu chính")
            print("============================================")

            sub_choice = input("Chọn chức năng con (1-5): ")

            if not sub_choice.isdigit():
                print("Lựa chọn phải là số nguyên, vui lòng nhập lại.")
                continue

            sub_choice = int(sub_choice)

            if sub_choice == 1:
                print("\n--- CHÈN BÀI HÁT VÀO PLAYLIST ---")

                index_input = input("Nhập vị trí index muốn chèn: ")

                if not index_input.isdigit():
                    print("Vị trí chèn không hợp lệ.")
                    index = len(current_playlist)
                else:
                    index = int(index_input)

                    if index < 0 or index > len(current_playlist):
                        print("\nVị trí chèn không hợp lệ.")
                        print("Bài hát sẽ được thêm vào cuối Playlist.")
                        index = len(current_playlist)

                song = process_song_data()

                if song is not None:
                    if index == len(current_playlist):
                        current_playlist.append(song)
                        print("\nĐã thêm bài hát vào cuối Playlist:", song)
                    else:
                        current_playlist.insert(index, song)
                        print(
                            f"\nĐã chèn bài hát vào vị trí index {index}:",
                            song
                        )

            elif sub_choice == 2:
                print("\n--- XÓA BÀI HÁT THEO TÊN ---")

                song_name = input(
                    "Nhập chính xác tên bài hát cần xóa: "
                )

                if song_name in current_playlist:
                    current_playlist.remove(song_name)
                    print("\nĐã xóa bài hát khỏi Playlist:", song_name)
                else:
                    print("\nBài hát không tồn tại trong Playlist.")

            elif sub_choice == 3:
                print("\n--- XÓA BÀI HÁT CUỐI CÙNG ---")

                if len(current_playlist) == 0:
                    print(
                        "Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1)."
                    )
                else:
                    deleted_song = current_playlist.pop()
                    print(
                        "Đã xóa bài hát cuối cùng:",
                        deleted_song
                    )

            elif sub_choice == 4:
                print("\n--- PLAYLIST HIỆN TẠI ---")

                if len(current_playlist) == 0:
                    print("Playlist đang trống.")
                else:
                    for i in range(len(current_playlist)):
                        print(f"{i + 1}. {current_playlist[i]}")

                    print("-------------------------")
                    print(
                        "Tổng số bài hát hiện có:",
                        len(current_playlist)
                    )

            elif sub_choice == 5:
                break

            else:
                print("Lựa chọn không hợp lệ.")

    elif choice == 3:
        print("\n--- TÌM KIẾM VÀ THAY THẾ TÊN BÀI HÁT ---")

        if len(current_playlist) == 0:
            print(
                "Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1)."
            )
        else:
            search_keyword = input(
                "Nhập từ khóa cần tìm: "
            )

            replace_keyword = input(
                "Nhập từ khóa thay thế: "
            )

            count = 0

            print("\nCác bài hát đã được thay đổi:")

            for i in range(len(current_playlist)):
                old_song = current_playlist[i]

                if search_keyword.lower() in old_song.lower():
                    new_song = old_song.replace(
                        search_keyword,
                        replace_keyword
                    )

                    current_playlist[i] = new_song

                    count += 1

                    print(
                        f"{count}. {old_song} -> {new_song}"
                    )

            if count == 0:
                print(
                    "Không tìm thấy bài hát nào chứa từ khóa này."
                )
            else:
                print(
                    "\nTổng số lần thay thế thành công:",
                    count
                )

    elif choice == 4:
        print("\n--- SẮP XẾP DANH SÁCH PHÁT ---")

        if len(current_playlist) == 0:
            print(
                "Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1)."
            )
        else:
            print("1. Sắp xếp A-Z")
            print("2. Đảo ngược danh sách")

            sort_choice = input("Chọn kiểu sắp xếp: ")

            if not sort_choice.isdigit():
                print(
                    "Lựa chọn phải là số nguyên, vui lòng nhập lại."
                )
            else:
                sort_choice = int(sort_choice)

                if sort_choice == 1:
                    current_playlist.sort()

                    print(
                        "\nĐã sắp xếp Playlist theo thứ tự A-Z."
                    )

                elif sort_choice == 2:
                    current_playlist.reverse()

                    print(
                        "\nĐã đảo ngược thứ tự Playlist."
                    )

                else:
                    print("Lựa chọn không hợp lệ.")
                    continue

                print("\n--- PLAYLIST SAU KHI XỬ LÝ ---")

                for i in range(len(current_playlist)):
                    print(f"{i + 1}. {current_playlist[i]}")

    elif choice == 5:
        print(
            "\nDữ liệu Playlist đã được lưu. Đóng hệ thống Spotify Curation."
        )
        break

    else:
        print("Lựa chọn không hợp lệ.")