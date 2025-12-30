import time
# Import fungsi diagnosa baru
from utils import kirim_payload_ke_server, cek_status_bot

def jalankan(bot, chat_id):
    """
    LOGIC TOMBOL 1: Login & Cek Kesehatan
    """
    bot.send_message(chat_id, "🤖 **[TOMBOL 1]** Testing Login...")
    
    # Sequence Testing
    kirim_payload_ke_server("logout")
    time.sleep(0.5)
    kirim_payload_ke_server("Hai")
    time.sleep(0.5)
    http_code = kirim_payload_ke_server("101") # Simpan kode HTTP terakhir
    time.sleep(1) # Beri waktu server mikir
    
    # --- DIAGNOSA ---
    status_bot = cek_status_bot()
    
    # Tentukan Icon HTTP
    icon_http = "✅" if http_code == 200 else "❌"

    # Laporan Bersih
    laporan = (
        f"🏁 **HASIL TESTING**\n"
        f"-----------------------------\n"
        f"📡 Koneksi Server: {icon_http} {http_code} OK\n"
        f"🤖 **Status Bot: {status_bot}**\n"
        f"-----------------------------\n"
        f"_(Jika status ✅ NORMAL, berarti fitur aman)_"
    )
    
    bot.send_message(chat_id, laporan, parse_mode="Markdown")