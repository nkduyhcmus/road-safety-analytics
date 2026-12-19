# Từ điển dữ liệu STATS19

## Collisions

| Tên cột | Kiểu dữ liệu | Ý nghĩa | Miền giá trị |
| :--- | :--- | :--- | :--- |
| `collision_index` | `object` | Mã định danh duy nhất cho từng vụ tai nạn (dùng làm khóa chính) | Chuỗi ký tự định danh duy nhất |
| `collision_year` | `int64` | Năm xảy ra vụ tai nạn | Số nguyên năm (ví dụ: `2021`–`2025`) |
| `collision_ref_no` | `object` | Mã tham chiếu nội bộ của cảnh sát trong năm | Chuỗi mã tham chiếu |
| `location_easting_osgr` | `float64` | Tọa độ Đông theo lưới Quốc gia Anh OSGR (đơn vị: mét) | Số thực tọa độ Easting; `NaN`: Thiếu |
| `location_northing_osgr` | `float64` | Tọa độ Bắc theo lưới Quốc gia Anh OSGR (đơn vị: mét) | Số thực tọa độ Northing; `NaN`: Thiếu |
| `longitude` | `float64` | Kinh độ theo hệ tọa độ WGS84 (đơn vị: độ thập phân) | Số thực tọa độ kinh độ; `NaN`: Thiếu |
| `latitude` | `float64` | Vĩ độ theo hệ tọa độ WGS84 (đơn vị: độ thập phân) | Số thực tọa độ vĩ độ; `NaN`: Thiếu |
| `police_force` | `int64` | Lực lượng cảnh sát ghi nhận vụ việc | 52 mã lực lượng cảnh sát (số nguyên) |
| `collision_severity` | `int64` | Mức độ nghiêm trọng của vụ tai nạn | `1`: Tử vong (Fatal)<br>`2`: Nghiêm trọng (Serious)<br>`3`: Nhẹ (Slight) |
| `number_of_vehicles` | `int64` | Tổng số phương tiện liên quan trong vụ tai nạn | Số nguyên $\ge 1$ |
| `number_of_casualties` | `int64` | Tổng số nạn nhân (bị thương hoặc tử vong) | Số nguyên $\ge 1$ |
| `date` | `object` | Ngày xảy ra tai nạn | Chuỗi định dạng `DD/MM/YYYY` |
| `day_of_week` | `int64` | Thứ trong tuần xảy ra tai nạn | `1` $\rightarrow$ `7`: Chủ Nhật $\rightarrow$ Thứ Bảy |
| `time` | `object` | Giờ xảy ra tai nạn | Chuỗi định dạng `HH:MM` (24 giờ) |
| `local_authority_district` | `int64` | Mã quận/huyện theo chuẩn cũ | 533 mã cũ; `-1`: Mã đã ngưng sử dụng |
| `local_authority_ons_district` | `object` | Mã quận/huyện theo chuẩn ONS | 423 mã chuẩn ONS; `-1`: Bản ghi trước khi áp dụng chuẩn ONS |
| `local_authority_highway` | `object` | Cơ quan quản lý đường bộ tại thời điểm tai nạn | 220 mã; `-1`: Bản ghi trước khi áp dụng chuẩn mã này |
| `local_authority_highway_current` | `object` | Cơ quan quản lý đường bộ theo ranh giới ONS mới nhất | 208 mã ONS hiện hành; `-1`: Thiếu |
| `first_road_class` | `int64` | Phân cấp tuyến đường chính | `1`: Motorway; `2`: A(M); `3`: A; `4`: B; `5`: C; `6`: Unclassified; `-1`: Thiếu |
| `first_road_number` | `int64` | Số hiệu tuyến đường chính | `1`–`9999`: Số hiệu đường; `0`: Đường cấp C hoặc Unclassified (không có số chính thức); `-1`: Unknown |
| `road_type` | `int64` | Loại hình mặt cắt đường | `1`: Vòng xuyến; `2`: Đường một chiều; `3`: Đường đôi; `6`: Đường đơn; `7`: Đường dẫn; `12`: Một chiều/đường dẫn; `9`: Unknown; `-1`: Thiếu |
| `speed_limit` | `int64` | Giới hạn tốc độ cho phép (đơn vị: dặm/giờ - mph) | Các mức tốc độ (mph); `99`: Unknown (tự khai báo); `-1`: Thiếu/ngoài miền |
| `junction_detail_historic` | `int64` | Chi tiết nút giao (chuẩn cũ 2011 trở về trước) | `0`: Không ở nút giao (trong 20m); `1`–`9`: Các loại nút giao cũ (vòng xuyến, ngã ba, ngã tư...); `99`: Unknown; `-1`: Thiếu |
| `junction_detail` | `int64` | Chi tiết nút giao (chuẩn mới từ 2024) | `0`: Không ở nút giao; `13`: Ngã ba/so le; `16`: Ngã tư; `17`: Trên 4 nhánh; `18`: Lối ra vào tư nhân; `19`: Khác; `99`: Unknown; `-1`: Thiếu |
| `junction_control` | `int64` | Hình thức điều tiết tại nút giao | `0`: Không ở nút giao; `1`: Người điều tiết; `2`: Đèn tín hiệu; `3`: Biển Stop; `4`: Nhường đường/không điều tiết; `9`: Unknown; `-1`: Thiếu |
| `second_road_class` | `int64` | Phân cấp tuyến đường giao cắt (nếu ở nút giao) | Tương tự `first_road_class`; `0`: Không có đường giao cắt; `-1`: Thiếu |
| `second_road_number` | `int64` | Số hiệu tuyến đường giao cắt | `1`–`9999`: Số hiệu đường; `0`: Không có/không số; `-1`: Thiếu/Unknown |
| `pedestrian_crossing_human_control_historic` | `int64` | Điều tiết lối qua đường bằng con người (chuẩn cũ) | `0`: Không có trong 50m; `1`: Đội qua đường trường học; `2`: Người có thẩm quyền khác; `9`: Unknown; `-1`: Thiếu |
| `pedestrian_crossing_physical_facilities_historic` | `int64` | Hạ tầng lối qua đường cho người đi bộ (chuẩn cũ) | `0`: Không có trong 50m; `1`: Zebra; `4`: Đèn qua đường (Pelican/Puffin/Toucan); `5`: Pha đi bộ ở ngã tư đèn; `7`: Cầu vượt/hầm; `8`: Đảo chờ giữa đường; `9`: Unknown; `-1`: Thiếu |
| `pedestrian_crossing` | `int64` | Lối qua đường cho người đi bộ (chuẩn mới 2024, gộp 2 cột `_historic`) | `0`: Không có trong 50m; `11`–`12`: Điều tiết bằng người; `13`–`17`: Hạ tầng vật lý (Zebra, đèn, cầu vượt, đảo chờ); `99`: Unknown; `-1`: Thiếu |
| `light_conditions` | `int64` | Điều kiện ánh sáng lúc xảy ra tai nạn | `1`: Ban ngày; `4`: Trời tối - đèn đường sáng; `5`: Trời tối - đèn đường tắt; `6`: Trời tối - không có đèn đường; `7`: Trời tối - không rõ chiếu sáng; `-1`: Thiếu |
| `weather_conditions` | `int64` | Điều kiện thời tiết lúc xảy ra tai nạn | `1`: Quang đãng không gió lớn; `2`: Mưa không gió lớn; `3`: Tuyết không gió lớn; `4`–`6`: Tương ứng kèm gió lớn; `7`: Sương mù; `8`: Khác; `9`: Unknown; `-1`: Thiếu |
| `road_surface_conditions` | `int64` | Tình trạng bề mặt đường | `1`: Khô; `2`: Ẩm/ướt; `3`: Tuyết; `4`: Băng giá; `5`: Ngập sâu trên 3cm; `6`: Dầu/diesel; `7`: Bùn; `9`: Unknown; `-1`: Thiếu |
| `special_conditions_at_site` | `int64` | Tình trạng bất thường tại hiện trường (chuẩn cũ) | `0`: Không có (None); `1`–`2`: Đèn tín hiệu tắt/hỏng; `3`: Biển báo/vạch kẻ hỏng hoặc bị che; `4`: Công trường; `5`: Mặt đường hỏng; `6`: Dầu; `7`: Bùn; `9`: Unknown; `-1`: Thiếu |
| `carriageway_hazards_historic` | `int64` | Chướng ngại vật trên lòng đường (chuẩn cũ) | `0`: Không có (None); `1`: Hàng rơi từ xe; `2`: Vật thể khác; `3`: Tai nạn trước đó; `4`: Chó; `5`: Động vật khác; `6`: Người đi bộ không bị thương; `7`: Động vật bất kỳ (trừ ngựa đang cưỡi); `9`: Unknown; `-1`: Thiếu |
| `carriageway_hazards` | `int64` | Chướng ngại vật & sự cố lòng đường (chuẩn mới 2024, gộp 2 cột cũ) | `0`: Không có (None); `11`: Đèn hỏng; `12`: Biển/vạch hỏng; `13`: Công trường; `14`: Dầu; `15`: Bùn; `16`: Hàng rơi; `17`: Vật thể khác; `18`: Liên quan tai nạn trước; `19`: Người đi bộ không bị thương; `20`: Động vật; `21`: Mặt đường xấu; `99`: Unknown; `-1`: Thiếu |
| `urban_or_rural_area` | `int64` | Phân loại khu vực đô thị hay nông thôn | `1`: Đô thị (Urban); `2`: Nông thôn (Rural); `3`: Chưa phân bổ; `-1`: Thiếu |
| `did_police_officer_attend_scene_of_accident` | `int64` | Cảnh sát có mặt tại hiện trường hay không | `1`: Có; `2`: Không; `3`: Không - báo cáo qua mẫu tự khai (self-rep); `-1`: Thiếu |
| `trunk_road_flag` | `int64` | Tuyến đường có phải quốc lộ (Trunk road) không | `1`: Quốc lộ (Trunk); `2`: Không phải; `-1`: Thiếu |
| `lsoa_of_accident_location` | `object` | Mã khu vực thống kê cấp nhỏ (LSOA) nơi xảy ra tai nạn | Chuỗi mã LSOA (ví dụ: `E01032739`); `'-1'`: Thiếu |
| `enhanced_severity_collision` | `int64` | Mức độ nghiêm trọng chi tiết (tách sâu nhóm Serious, triển khai từ 2023) | `1`: Fatal; `5`: Very Serious; `6`: Moderately Serious; `7`: Less Serious; `3`: Slight; `-1`: Thiếu |
| `collision_injury_based` | `int64` | Hệ thống báo cáo dùng để đánh giá thương tích | `0`: Dựa trên báo cáo mức độ cũ (severity reporting); `1`: Dựa trên hệ thống mã chấn thương mới (Injury code / CRASH) |
| `collision_adjusted_severity_serious` | `float64` | Xác suất hiệu chỉnh vụ tai nạn thuộc nhóm "Nghiêm trọng" | Số thực trong đoạn `[0.0, 1.0]` |
| `collision_adjusted_severity_slight` | `float64` | Xác suất hiệu chỉnh vụ tai nạn thuộc nhóm "Nhẹ" | Số thực trong đoạn `[0.0, 1.0]` |

## Vehicles

| Tên cột | Kiểu dữ liệu | Ý nghĩa | Miền giá trị |
| :--- | :--- | :--- | :--- |
| `collision_index` | `str` | Mã vụ tai nạn, dùng làm khóa ngoại nối với bảng Collisions | Chuỗi định danh, có thể lặp khi một vụ có nhiều phương tiện |
| `collision_year` | `int64` | Năm xảy ra vụ tai nạn | Số nguyên từ `2021` đến `2025` trong bộ dữ liệu này |
| `collision_ref_no` | `str` | Mã tham chiếu hồ sơ vụ tai nạn do cảnh sát quản lý trong năm | Chuỗi mã tham chiếu, có thể bắt đầu bằng số 0 |
| `vehicle_reference` | `int64` | Số tham chiếu của phương tiện trong vụ tai nạn | Số nguyên dương. Cặp (`collision_index`, `vehicle_reference`) xác định duy nhất một phương tiện trong vụ và dùng để nối với bảng Casualties |
| `vehicle_type` | `int64` | Loại phương tiện liên quan | `1`: Xe đạp, `2`–`5`: Mô tô theo dung tích động cơ, `8`: Taxi/xe thuê có tài xế, `9`: Ô tô con, `10`: Xe buýt nhỏ, `11`: Xe buýt/xe khách, `16`: Ngựa có người cưỡi, `17`: Xe nông nghiệp, `18`: Tàu điện, `19`–`21`: Xe chở hàng theo khối lượng, `22`: Xe hỗ trợ di chuyển, `23`: Mô tô điện, `33`: Phương tiện cá nhân có động cơ, `90`: Khác, `97`: Mô tô không rõ dung tích, `98`: Xe chở hàng không rõ khối lượng, `99`: Không rõ loại, `-1`: Thiếu dữ liệu |
| `towing_and_articulation` | `int64` | Kiểu xe có khớp nối hoặc loại rơ-moóc được kéo | `0`: Không kéo/không có khớp nối, `1`: Xe có khớp nối, `2`: Kéo từ hai rơ-moóc, `3`: Kéo rơ-moóc nhà ở, `4`: Kéo một rơ-moóc, `5`: Kéo loại khác, `9`: Không rõ, `-1`: Thiếu dữ liệu |
| `vehicle_manoeuvre_historic` | `int64` | Thao tác của phương tiện lúc xảy ra tai nạn (chuẩn cũ) | `1`: Lùi, `2`: Đã đỗ, `3`: Chờ đi tiếp, `4`: Giảm tốc hoặc dừng, `5`: Bắt đầu di chuyển, `6`: Quay đầu, `7`–`10`: Rẽ trái/chờ rẽ trái/rẽ phải/chờ rẽ phải, `11`–`12`: Chuyển làn trái/phải, `13`–`15`: Vượt xe, `16`–`18`: Đi tiếp ở đoạn cong trái/cong phải/đoạn khác, `99`: Không rõ, `-1`: Thiếu dữ liệu |
| `vehicle_manoeuvre` | `int64` | Thao tác của phương tiện lúc xảy ra tai nạn (chuẩn 2024) | `1`–`15`: Như cột `vehicle_manoeuvre_historic`, `19`: Đi tiếp, `20`: Đang đỗ xe vào vị trí, `99`: Không rõ, `-1`: Thiếu dữ liệu |
| `vehicle_direction_from` | `int64` | Hướng phương tiện đi từ đó tới điểm va chạm | `0`: Xe đã đỗ, `1`–`8`: Bắc, Đông Bắc, Đông, Đông Nam, Nam, Tây Nam, Tây, Tây Bắc (theo thứ tự), `9`: Không rõ, `-1`: Thiếu dữ liệu |
| `vehicle_direction_to` | `int64` | Hướng phương tiện đang đi tới khi xảy ra tai nạn | Cùng bảng mã với `vehicle_direction_from` |
| `vehicle_location_restricted_lane_historic` | `int64` | Vị trí phương tiện so với làn dành riêng hoặc lề đường (chuẩn cũ) | `0`: Làn thông thường, `1`: Đường ray tàu điện, `2`: Làn xe buýt, `3`: Đường riêng cho xe buýt, `4`: Làn xe đạp trên lòng đường, `5`: Đường xe đạp hoặc lối đi chung ngoài lòng đường, `6`–`8`: Đang ở/đi vào/đi ra khỏi chỗ dừng xe hoặc làn dừng khẩn cấp, `9`: Vỉa hè, `99`: Không rõ, `-1`: Thiếu dữ liệu |
| `vehicle_location_restricted_lane` | `int64` | Vị trí phương tiện so với làn dành riêng hoặc lề đường (chuẩn 2024) | `0`: Làn thông thường, `1`: Đường ray tàu điện, `2`: Làn hoặc đường riêng cho xe buýt, `4`: Làn xe đạp trên lòng đường, `5`: Đường xe đạp hoặc lối đi chung ngoài lòng đường, `6`: Chỗ dừng xe hoặc làn dừng khẩn cấp, `9`: Vỉa hè, `99`: Không rõ, `-1`: Thiếu dữ liệu |
| `junction_location` | `int64` | Vị trí của phương tiện so với nút giao | `0`: Cách nút giao trên 20 m, `1`–`2`: Phía vào/phía ra nút giao, `3`–`4`: Ra khỏi/vào vòng xuyến, `5`–`6`: Rời khỏi/vào đường chính, `7`: Đi vào từ đường nhánh dẫn, `8`: Trong nút giao, `9`: Không rõ, `-1`: Thiếu dữ liệu |
| `skidding_and_overturning` | `int64` | Tình trạng trượt bánh, gập giữa đầu kéo và rơ-moóc hoặc lật xe | `0`: Không xảy ra, `1`: Trượt bánh, `2`: Trượt rồi lật, `3`: Gập, `4`: Gập rồi lật, `5`: Lật xe, `9`: Không rõ, `-1`: Thiếu dữ liệu |
| `hit_object_in_carriageway` | `int64` | Vật hoặc chướng ngại mà phương tiện đâm phải trên lòng đường | `0`: Không có, `1`: Chướng ngại từ tai nạn trước, `2`: Công trường, `4`: Xe đang đỗ, `5`–`6`: Gầm/thành cầu, `7`: Cọc chắn hoặc đảo trú chân, `8`: Cửa xe đang mở, `9`: Đảo giữa vòng xuyến, `10`: Bó vỉa, `11`: Vật khác, `12`: Động vật (trừ ngựa có người cưỡi), `99`: Không rõ, `-1`: Thiếu dữ liệu |
| `vehicle_leaving_carriageway` | `int64` | Hướng phương tiện rời khỏi phần đường xe chạy | `0`: Không rời phần đường, `1`–`2`: Ra phía trái/ra trái rồi bật lại, `3`: Đi thẳng ra ngoài tại nút giao, `4`–`6`: Lên dải phân cách giữa/lên rồi bật lại/vượt qua dải phân cách, `7`–`8`: Ra phía phải/ra phải rồi bật lại, `9`: Không rõ, `-1`: Thiếu dữ liệu |
| `hit_object_off_carriageway` | `int64` | Vật bị đâm hoặc vị trí phương tiện lao vào ngoài phần đường xe chạy | `0`: Không có, `1`: Biển báo hoặc đèn tín hiệu, `2`: Cột đèn, `3`: Cột viễn thông hoặc cột điện, `4`: Cây, `5`: Điểm dừng hoặc nhà chờ xe buýt, `6`–`7`: Hộ lan giữa đường/bên đường, `8`: Chìm trong nước, `9`: Lao xuống mương, `10`: Vật cố định khác, `11`: Tường hoặc hàng rào, `99`: Không rõ, `-1`: Thiếu dữ liệu |
| `first_point_of_impact` | `int64` | Vị trí va chạm đầu tiên trên phương tiện | `0`: Không va chạm, `1`: Phía trước, `2`: Phía sau, `3`: Bên phải (offside), `4`: Bên trái (nearside), `9`: Không rõ, `-1`: Thiếu dữ liệu |
| `vehicle_left_hand_drive` | `int64` | Xe có vô lăng bên trái hay không | `1`: Không, `2`: Có, `9`: Không rõ, `-1`: Thiếu dữ liệu |
| `journey_purpose_of_driver_historic` | `int64` | Mục đích chuyến đi của người điều khiển (chuẩn cũ) | `1`: Di chuyển khi làm nhiệm vụ, `2`: Đi làm hoặc từ chỗ làm về, `3`: Đưa đón học sinh, `4`: Học sinh tự đi học hoặc về nhà, `5`: Khác, `6`: Không rõ, `-1`: Thiếu dữ liệu |
| `journey_purpose_of_driver` | `int64` | Mục đích chuyến đi của người điều khiển (chuẩn 2024) | `1`: Di chuyển khi làm nhiệm vụ, `2`: Đi làm hoặc từ chỗ làm về, `6`: Không rõ hoặc không được hỏi, `7`: Đi học hoặc đưa đón người đi học, `8`: Xe ưu tiên đang ứng cứu, `9`: Việc cá nhân hoặc giải trí, `-1`: Thiếu dữ liệu |
| `sex_of_driver` | `int64` | Giới tính của người điều khiển | `1`: Nam, `2`: Nữ, `3`: Không rõ, `-1`: Thiếu dữ liệu |
| `age_of_driver` | `int64` | Tuổi của người điều khiển (năm) | Tuổi quan sát được từ `1` đến `105`, `-1`: Thiếu dữ liệu |
| `age_band_of_driver` | `int64` | Nhóm tuổi của người điều khiển (năm) | `1`: 0–5, `2`: 6–10, `3`: 11–15, `4`: 16–20, `5`: 21–25, `6`: 26–35, `7`: 36–45, `8`: 46–55, `9`: 56–65, `10`: 66–75, `11`: Trên 75, `-1`: Thiếu dữ liệu |
| `engine_capacity_cc` | `int64` | Dung tích động cơ (cm³) | Giá trị quan sát được từ `1` đến `48000` cm³, `-1`: Thiếu dữ liệu |
| `propulsion_code` | `int64` | Loại nhiên liệu hoặc hệ động lực của phương tiện | `1`: Xăng, `2`: Dầu nặng (diesel), `3`: Điện, `4`: Hơi nước, `5`: Khí, `6`: Xăng/LPG, `7`: Khí/nhiên liệu kép, `8`: Hybrid điện, `9`: Khí/diesel, `10`: Công nghệ nhiên liệu mới, `11`: Pin nhiên liệu, `12`: Điện/diesel, `-1`: Chưa xác định |
| `age_of_vehicle` | `int64` | Tuổi phương tiện tại thời điểm xảy ra tai nạn (năm) | Số nguyên không âm, `-1`: Thiếu dữ liệu. Giá trị lớn nhất trong dữ liệu thô là `2023` năm, bất thường đối với tuổi xe |
| `generic_make_model` | `str` | Hãng và dòng xe | Chuỗi tên xe, ví dụ `AUDI A7`. `'-1'`: Thiếu dữ liệu |
| `driver_imd_decile` | `int64` | Nhóm 10% theo chỉ số thiếu thốn đa chiều (IMD) của khu vực người điều khiển cư trú | `1`–`10`, từ nhóm khu vực thiếu thốn nhất đến nhóm ít thiếu thốn nhất. `-1`: Thiếu dữ liệu |
| `lsoa_of_driver` | `str` | Mã khu vực thống kê cấp nhỏ (LSOA) nơi người điều khiển cư trú tại Anh hoặc Wales | Chuỗi mã LSOA, ví dụ `E01015600`. `'-1'`: Thiếu dữ liệu |
| `escooter_flag` | `int64` | Phương tiện có phải xe scooter điện hay không | `0`: Không, `1`: Có |
| `driver_distance_banding` | `int64` | Nhóm khoảng cách từ mã bưu chính nơi người điều khiển cư trú đến hiện trường (km) | `1`: Đến 5 km, `2`: Trên 5 đến 10 km, `3`: Trên 10 đến 20 km, `4`: Trên 20 đến 100 km, `5`: Trên 100 km, `-1`: Thiếu dữ liệu |

## Casualties

| Tên cột | Kiểu dữ liệu | Ý nghĩa | Miền giá trị |
| :--- | :--- | :--- | :--- |
| `collision_index` | `str` | Mã vụ tai nạn, dùng làm khóa ngoại nối với bảng Collisions | Chuỗi định danh, có thể lặp khi một vụ có nhiều nạn nhân |
| `collision_year` | `int64` | Năm xảy ra vụ tai nạn | Số nguyên, từ `2021` đến `2025` trong bộ dữ liệu này |
| `collision_ref_no` | `str` | Mã tham chiếu hồ sơ vụ tai nạn do cảnh sát quản lý | Chuỗi mã tham chiếu, có thể bắt đầu bằng số 0 |
| `vehicle_reference` | `int64` | Số tham chiếu của phương tiện liên quan đến nạn nhân trong vụ tai nạn | Số nguyên dương. Kết hợp với `collision_index` để tham chiếu phương tiện |
| `casualty_reference` | `int64` | Số thứ tự của nạn nhân trong vụ tai nạn | Số nguyên dương. Kết hợp với `collision_index` làm khóa chính |
| `casualty_class` | `int64` | Vai trò của nạn nhân trong vụ tai nạn | `1`: Người điều khiển phương tiện, `2`: Hành khách, `3`: Người đi bộ |
| `sex_of_casualty` | `int64` | Giới tính của nạn nhân | `1`: Nam, `2`: Nữ, `9`: Không rõ, `-1`: Thiếu dữ liệu |
| `age_of_casualty` | `int64` | Tuổi của nạn nhân (năm) | Số nguyên không âm, từ `0` đến `105` trong bộ dữ liệu này. `-1`: Thiếu dữ liệu |
| `age_band_of_casualty` | `int64` | Nhóm tuổi của nạn nhân (năm) | `1`: 0–5, `2`: 6–10, `3`: 11–15, `4`: 16–20, `5`: 21–25, `6`: 26–35, `7`: 36–45, `8`: 46–55, `9`: 56–65, `10`: 66–75, `11`: Trên 75, `-1`: Thiếu dữ liệu |
| `casualty_severity` | `int64` | Mức độ nghiêm trọng của thương vong | `1`: Tử vong (Fatal), `2`: Nặng (Serious), `3`: Nhẹ (Slight) |
| `pedestrian_location` | `int64` | Vị trí của người đi bộ lúc xảy ra tai nạn | `0`: Không áp dụng, `1`–`10`: Các mã vị trí, chẳng hạn lối sang đường, lòng đường hoặc vỉa hè, `-1`: Thiếu dữ liệu |
| `pedestrian_movement` | `int64` | Hành động hoặc hướng di chuyển của người đi bộ lúc xảy ra tai nạn | `0`: Không áp dụng, `1`–`8`: Các mã hành động hoặc hướng di chuyển, `9`: Không rõ, `-1`: Thiếu dữ liệu |
| `car_passenger` | `int64` | Vị trí ngồi của hành khách trên ô tô con | `0`: Không phải hành khách ô tô con, `1`: Ghế trước, `2`: Ghế sau, `9`: Không rõ, `-1`: Thiếu dữ liệu |
| `bus_or_coach_passenger` | `int64` | Tình trạng của hành khách trên xe buýt hoặc xe khách lúc xảy ra tai nạn | `0`: Không áp dụng, `1`: Đang lên xe, `2`: Đang xuống xe, `3`: Đang đứng, `4`: Đang ngồi, `9`: Không rõ, `-1`: Thiếu dữ liệu |
| `pedestrian_road_maintenance_worker` | `int64` | Nạn nhân có phải công nhân bảo trì đường bộ đang làm nhiệm vụ hay không | `0`: Không hoặc không áp dụng, `1`: Có, `2`: Không rõ, `-1`: Thiếu dữ liệu |
| `casualty_type` | `int64` | Loại phương tiện hoặc phương thức di chuyển của nạn nhân | 24 mã quan sát được, ví dụ `0`: Người đi bộ, `1`: Người đi xe đạp, `9`: Người trên ô tô con, `19`: Người trên xe tải nhẹ (van), `-1`: Thiếu dữ liệu |
| `casualty_imd_decile` | `int64` | Nhóm 10% theo chỉ số thiếu thốn đa chiều (IMD) của khu vực nạn nhân cư trú | `1`–`10`, từ nhóm khu vực thiếu thốn nhất đến nhóm ít thiếu thốn nhất. `-1`: Thiếu dữ liệu |
| `lsoa_of_casualty` | `str` | Mã khu vực thống kê cấp nhỏ (LSOA) nơi nạn nhân cư trú | Chuỗi mã LSOA (ví dụ: `E01019456`). `'-1'`: Thiếu dữ liệu |
| `enhanced_casualty_severity` | `int64` | Mức độ thương vong chi tiết theo hệ thống báo cáo dựa trên chấn thương | `1`: Tử vong, `3`: Nhẹ, `5`: Rất nặng, `6`: Nặng vừa, `7`: Ít nặng hơn, `-1`: Thiếu dữ liệu |
| `casualty_injury_based` | `int64` | Hệ thống báo cáo dùng để xác định mức độ thương vong | `0`: Báo cáo theo mức độ nghiêm trọng, `1`: Báo cáo dựa trên chấn thương |
| `casualty_adjusted_severity_serious` | `float64` | Trọng số do DfT ước tính để hiệu chỉnh số liệu thương vong nặng (Serious) giữa các hệ thống báo cáo | Số thực trong đoạn `[0, 1]` |
| `casualty_adjusted_severity_slight` | `float64` | Trọng số do DfT ước tính để hiệu chỉnh số liệu thương vong nhẹ (Slight) giữa các hệ thống báo cáo | Số thực trong đoạn `[0, 1]` |
| `casualty_distance_banding` | `int64` | Nhóm khoảng cách từ nơi cư trú của nạn nhân đến hiện trường (dặm) | `1`: Dưới 1, `2`: 1–5, `3`: 5–10, `4`: 10–25, `5`: Trên 25, `-1`: Không rõ |
| `escooter_flag` | `int64` | Cờ cho biết thương vong có liên quan đến xe scooter điện hay không | `0`: Không, `1`: Có |
