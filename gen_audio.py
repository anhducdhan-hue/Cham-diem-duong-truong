import asyncio
import os

AUDIO_DIR = os.path.join("www", "audio")
os.makedirs(AUDIO_DIR, exist_ok=True)

VOICE = "vi-VN-NamMinhNeural"
RATE = "+5%"

CLIPS = {
    # 4 bai chinh (TT 12/2025)
    "xuat_phat": "Xuất phát",
    "tang_so": "Tăng số, tăng tốc độ",
    "giam_so": "Giảm số, giảm tốc độ",
    "ket_thuc": "Kết thúc",

    # Loi chung
    "khong_thuc_hien_hl": "Không thực hiện hiệu lệnh của sát hạch viên",
    "choang_lai": "Xe bị choạng lái",
    "xu_ly_tinh_huong": "Xử lý tình huống không hợp lý",
    "vi_pham_qtgt": "Vi phạm quy tắc giao thông đường bộ",
    "rung_giat": "Xe bị rung giật",
    "chet_may": "Chết máy",
    "qua_vong_tua": "Quá vòng tua động cơ",
    "sai_so": "Sử dụng số không phù hợp",

    # Bai Xuat phat
    "qua_30s": "Quá 30 giây không xuất phát được",
    "qua_20s": "Quá 20 giây chưa xuất phát",
    "quen_xinhan_trai": "Không bật đèn xi nhan trái",
    "quen_phanh_tay": "Không nhả hết phanh tay",
    "khong_tang_dung_so_xp": "Không tăng đúng số, tốc độ theo quy định",
    "quen_day_an_toan": "Không thắt dây an toàn",

    # Bai Tang so / Giam so
    "khong_tang_so": "Không tăng đúng số quy định",
    "khong_dat_toc_do": "Không đạt tốc độ quy định",
    "khong_giam_so": "Không giảm đúng số quy định",

    # Bai Ket thuc
    "quen_xinhan_phai": "Không bật đèn xi nhan phải",
    "khong_ve_so_0": "Không về được số 0",
    "khong_ve_so_p": "Không về được số P",
    "khong_keo_thang_tay": "Không kéo phanh tay",

    # Loi TT 108/2026 (5km - 12 bai)
    "tinh_huong_nguy_hiem": "Tình huống nguy hiểm. Yêu cầu dừng xe sát lề, bật đèn cảnh báo và đặt biển báo phía sau tối thiểu 20 mét",
    "khong_quan_sat_guong": "Không quan sát gương khi chuyển hướng, trừ 10 điểm",
    "khong_nhuong_duong": "Không nhường đường xe ngược chiều, trừ 10 điểm",
    "chuyen_lan_sai": "Chuyển làn không đúng quy định, trừ 10 điểm",
    "dung_qua_vach": "Dừng xe quá vạch quy định, trừ 10 điểm",
    "dung_cach_le": "Dừng xe cách lề quá quy định, trừ 10 điểm",
    "mo_cua_thieu_qs": "Mở cửa xe thiếu quan sát an toàn",
    "khong_dat_canh_bao": "Không dừng xe hoặc không đặt biển cảnh báo tình huống nguy hiểm",

    # Ket qua
    "thi_dat": "Chúc mừng bạn đã thi đạt phần thi lái xe trên đường",
    "thi_truot": "Bạn đã thi trượt",
}


async def generate_with_edge(key: str, text: str, out_path: str) -> bool:
    try:
        import edge_tts
        comm = edge_tts.Communicate(text=text, voice=VOICE, rate=RATE)
        await comm.save(out_path)
        return os.path.exists(out_path) and os.path.getsize(out_path) > 500
    except Exception as e:
        print(f"[edge-tts warn] {key}: {e}")
        return False


def generate_with_gtts(key: str, text: str, out_path: str) -> bool:
    try:
        from gtts import gTTS
        tts = gTTS(text=text, lang="vi", slow=False)
        tts.save(out_path)
        return os.path.exists(out_path) and os.path.getsize(out_path) > 500
    except Exception as e:
        print(f"[gTTS warn] {key}: {e}")
        return False


async def main():
    ok = 0
    for key, text in CLIPS.items():
        out_path = os.path.join(AUDIO_DIR, f"{key}.mp3")
        success = await generate_with_edge(key, text, out_path)
        if not success:
            success = generate_with_gtts(key, text, out_path)
        if success:
            ok += 1
            print(f"OK: {out_path} ({os.path.getsize(out_path)} bytes)")
        else:
            print(f"FAILED: {key}")
    print(f"Generated {ok}/{len(CLIPS)} Vietnamese audio clips.")
    if ok == 0:
        raise RuntimeError("No audio clips generated!")


if __name__ == "__main__":
    asyncio.run(main())
