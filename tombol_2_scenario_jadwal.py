import time
# Import dokter log
from utils import kirim_payload_ke_server, cek_status_bot

def jalankan(bot, chat_id):
    """
    LOGIC TOMBOL 2: Navigasi Menu 1 -> 4 & Cek Kesehatan
    """
    bot.send_message(chat_id, "📅 **[TOMBOL 2]** Testing Menu Jadwal...")
    
    # Sequence Testing
    kirim_payload_ke_server("1") # Pilih Menu Cek Jadwal
    time.sleep(1)
    
    http_code = kirim_payload_ke_server("4") # Pilih Kembali/Menu Lain
    time.sleep(1) # Beri waktu server merespon
    
    # --- DIAGNOSA DOKTER ---
    status_bot = cek_status_bot()
    icon_http = "✅" if http_code == 200 else "❌"

    laporan = (
        f"🏁 **HASIL TESTING JADWAL**\n"
        f"-----------------------------\n"
        f"📡 HTTP Response: {icon_http} {http_code}\n"
        f"🤖 **Status Bot: {status_bot}**\n"
        f"-----------------------------\n"
    )
    
    bot.send_message(chat_id, laporan, parse_mode="Markdown")