import requests
import time
import os
from config import WA_SERVER_URL, TESTER_WA_NUMBER, TESTER_NAME

PATH_LOG_SERVER = "../BotKesra/server_activity.log"

def kirim_payload_ke_server(pesan_text):
    payload = {
        "payload": {
            "from": TESTER_WA_NUMBER,
            "body": pesan_text,
            "pushName": TESTER_NAME,
            "timestamp": int(time.time())
        }
    }
    try:
        print(f"📡 Mengirim: '{pesan_text}'")
        resp = requests.post(WA_SERVER_URL, json=payload)
        return resp.status_code
    except Exception as e:
        print(f"❌ Error: {e}")
        return 500

# ==========================================
# [BARU] FUNGSI DOKTER LOG
# ==========================================
def cek_status_bot():
    """
    Membaca log dan menyimpulkan status dalam bahasa manusia.
    """
    if not os.path.exists(PATH_LOG_SERVER):
        return "⚠️ File Log Tidak Ditemukan (Server Mati?)"

    try:
        with open(PATH_LOG_SERVER, "r", encoding="utf-8") as f:
            lines = f.readlines()
            # Ambil 10 baris terakhir
            last_logs = "".join(lines[-10:])
            
            # --- LOGIKA DIAGNOSA ---
            if "Traceback" in last_logs or "Error:" in last_logs:
                # Jika ada kata "Traceback", berarti crash codingan
                return "❌ **CRASH / ERROR!** (Cek Terminal Server)"
            
            elif "UnicodeEncodeError" in last_logs:
                 return "❌ **ERROR EMOJI WINDOWS** (Perlu fix encoding)"

            elif "Menerima Pesan" in last_logs:
                # Ini tanda bagus, bot sadar ada pesan masuk
                return "✅ **NORMAL (Bot Merespon)**"
            
            else:
                return "⚠️ **IDLE / MENUNGGU** (Tidak ada aktivitas baru)"
            
    except Exception as e:
        return "❌ Gagal baca log."