from pathlib import Path
from html import escape as esc

root = Path("docs")
email = "kimjingun141022@gmail.com"
languages = {"ko": ("한국어", "한국어"), "en": ("English", "English"), "id": ("Bahasa Indonesia", "Bahasa Indonesia")}
copy = {
"ko": [
("개인정보처리방침", [
("누가 운영하나요?", "KeyWagl 운영자는 JINGUN KIM입니다. 이 방침은 Android와 iPhone용 KeyWagl에 적용됩니다. 개인정보 문의와 삭제 요청은 아래 이메일로 보내 주세요."),
("입력한 글과 음성", "일반 타이핑과 편집용 붙여넣기는 기기에서 처리됩니다. 온라인 번역이나 추천 답장을 요청하면 입력하거나 복사한 글과 언어 설정이 전송됩니다. 동의 후 복사 자동 번역을 사용하면 해당하는 복사 글이 자동으로 전송될 수 있습니다. 서버 받아쓰기는 녹음 음성을 전송하며, 번역·정리를 선택하면 전사문도 처리합니다. iPhone은 Apple 음성 인식을 사용할 수 있으며 Apple이 기기 밖에서 처리할 수 있습니다. 서버 받아쓰기를 허용한 경우 필요한 음성은 KeyWagl 서버에서 처리합니다."),
("서버, 위탁 처리와 보존", "요청은 HTTPS로 서울의 Google Cloud Run에 전송됩니다. 번역·답장·음성 받아쓰기·전사문 정리에 필요한 내용은 OpenAI API로 보내며 공급자가 한국 외에서 처리할 수 있습니다. KeyWagl 서버 애플리케이션은 글과 음성을 요청 처리 중 메모리에서 사용하고 번역·음성 기록으로 보관하지 않습니다. OpenAI 공개 기본 정책상 텍스트 요청의 악용 모니터링 로그는 최대 30일, 음성 전사 API는 해당 로그와 애플리케이션 상태 보존이 없습니다. 전사문을 번역·정리하는 요청에는 텍스트 규칙이 적용됩니다. 공급자의 법적 의무와 적용 설정은 보존에 영향을 줄 수 있습니다."),
("사용량과 기기 정보", "설치 식별자와 사용량은 한도와 구독 권한을 계산하는 데 사용하고, 접속 IP는 요청 제한에 사용합니다. Cloud Run 요청 로그에는 IP, 요청 URL, 사용자 에이전트가 포함될 수 있으며, 일반 요청 로그가 저장되는 Cloud Logging 기본 버킷의 보존 기간은 30일입니다. 언어·동의 설정 또는 재처리를 위한 임시 녹음은 기기에 남을 수 있습니다."),
("게스트, 로그인과 구독", "기본 키보드는 로그인 없이 사용할 수 있습니다. 계정 기능을 제공하는 버전에서는 설치별 게스트로 시작할 수 있고 iPhone의 Apple 또는 Android의 Google 로그인으로 회원 계정을 연결할 수 있습니다. 인증에는 Firebase를 사용하며, 계정 식별자와 인증 증명, 동의, 사용량 및 구매 권한을 계정 확인·복구에 사용합니다. 구독 결제는 App Store 또는 Google Play에서 이루어집니다. KeyWagl은 구매 증명, 거래 식별자 및 구독 상태를 권한 확인과 복원에 사용합니다. 계정과 구매 관련 기록은 서비스를 제공하고 권한을 확인하는 동안, 또는 법적으로 필요한 기간에 보관합니다."),
("선택과 문의", "앱 설정에서 온라인 기능 동의를 철회하거나 복사 자동 번역을 끌 수 있습니다. 기기 설정에서 마이크 및 Apple 음성 인식 권한을 끌 수 있습니다. iPhone에서 전체 접근을 끄면 키보드 온라인 기능을 중지할 수 있습니다. 문의 이메일과 보내 주신 내용은 요청을 처리하고 필요한 후속 연락을 하는 데 사용합니다. 삭제 절차는 계정 및 데이터 삭제 페이지를 확인하세요.")
]),
("지원", [
("키보드 설정", "Android에서는 KeyWagl 앱에서 설정 안내를 열고 입력 방식으로 KeyWagl을 선택하세요. iPhone에서는 설정 → 일반 → 키보드 → 키보드 → 새로운 키보드 추가에서 KeyWagl을 추가하세요. 온라인 기능에는 인터넷이 필요하며 iPhone 키보드는 전체 접근 허용이 필요합니다."),
("번역, 답장과 음성", "키보드의 번역 입력칸에서 글과 언어를 지정해 번역하세요. 받은 메시지의 뜻과 답장을 확인하려면 복사한 뒤 붙여넣기 번역을 쓰세요. Android는 키보드 마이크를, iPhone은 본 앱이 안내하는 녹음 기능을 사용하세요."),
("문의", "기기 모델, 운영체제 및 앱 버전, 문제 발생 순서를 아래 주소로 보내 주세요. 비밀번호, 메시지 원문, 녹음 또는 결제수단 정보는 보내지 마세요.")
]),
("계정 및 데이터 삭제", [
("앱에서 요청", "계정 기능이 있는 버전에서는 KeyWagl → 모든 설정 → 계정에서 계정 삭제를 선택하세요. 연결 계정은 Apple 또는 Google로 다시 인증해야 할 수 있습니다."),
("웹에서 요청", "앱을 사용할 수 없거나 계정을 유지한 채 데이터 일부 또는 전체의 삭제를 요청하려면 아래 이메일에 ‘KeyWagl 삭제 요청’이라고 적어 보내 주세요. 연결 계정 또는 게스트 여부, Android 또는 iPhone, 답변을 받을 주소를 알려 주세요. 계정을 안전하게 찾을 수 있도록 필요한 경우 추가 확인을 요청합니다. 비밀번호, 인증 코드, 카드번호, 메시지 또는 녹음은 보내지 마세요."),
("삭제 범위", "확인 후 삭제 가능한 KeyWagl 계정, 세션, 사용량 및 연결 정보를 삭제하고 결과를 안내합니다. Google Cloud 요청 로그는 30일 보존 설정을 따릅니다. 법률·거래 정산·부정 사용 방지에 필요한 기록, 스토어 구매 기록 및 처리업체가 자체 보존 정책에 따라 유지하는 정보에는 별도 제한이 있을 수 있습니다. 설치 ID를 확인할 수 없는 경우 과거 게스트 기록이 특정되지 않을 수 있습니다."),
("구독 취소와 기기 사본", "계정 삭제는 유료 구독을 자동 취소하지 않습니다. App Store 또는 Google Play의 구독 관리 화면에서 별도로 취소하세요. 기기에 남은 임시 음성은 앱에서 지우거나 기기의 앱 데이터 삭제 기능을 사용하세요.")
])],
"en": [
("Privacy policy", [
("Who operates KeyWagl?", "KeyWagl is operated by JINGUN KIM. This policy applies to KeyWagl on Android and iPhone. Use the email below for privacy questions and deletion requests."),
("Text and voice", "Ordinary typing and pasting for editing take place on your device. If you request online translation or a suggested reply, KeyWagl sends the text you entered or copied and the language settings. If you consent to automatic clipboard translation, eligible copied text may be sent automatically. Server dictation sends your recording; translation and cleanup can also process the transcript. On iPhone, Apple Speech may process speech off-device. When you enable server dictation, KeyWagl can send audio for server processing when needed."),
("Servers, service providers and retention", "Requests travel over HTTPS to KeyWagl on Google Cloud Run in Seoul, South Korea. We send content needed for translation, replies, server transcription and cleanup to the OpenAI API. Providers may process data outside South Korea. KeyWagl’s server application uses text and audio in memory to fulfill requests and does not keep a translation or recording history. Under OpenAI’s published defaults, abuse-monitoring logs for text can be retained for up to 30 days. Its transcription endpoint has no abuse-monitoring or application-state retention listed. Transcripts sent for translation or cleanup follow the text pathway. Provider settings and legal obligations may affect retention."),
("Usage and device data", "We use an installation identifier and usage counters to apply limits and manage entitlements. We use IP addresses to limit request rates. Google Cloud Run request logs can contain an IP address, request URL and user agent. The default Cloud Logging bucket for these logs retains them for 30 days. Language settings, consent choices and temporary recordings for recovery can remain on your device."),
("Guests, sign-in and subscriptions", "You can use the basic keyboard without signing in. Versions with account features can start with a guest tied to the installation and can link an Apple sign-in on iPhone or Google sign-in on Android. Authentication uses Firebase. We use account identifiers, authentication proofs, consent, usage and purchase entitlements to manage and recover accounts. The App Store or Google Play handles payments. KeyWagl uses purchase proofs, transaction identifiers and subscription status to verify and restore access. We retain account and purchase information while needed to provide the service, verify access or meet legal requirements."),
("Your choices and contact", "Withdraw online processing consent or turn off automatic clipboard translation in app settings. You can turn off microphone and Apple Speech permissions in device settings. On iPhone, disabling Full Access stops the keyboard’s online features. We use the email address and information you provide to respond and follow up. See Account and data deletion for the steps.")
]),
("Support", [
("Set up the keyboard", "On Android, open KeyWagl and follow the setup steps, then select KeyWagl as the input method. On iPhone, go to Settings → General → Keyboard → Keyboards → Add New Keyboard, then choose KeyWagl. Online features need an internet connection. The iPhone keyboard also needs Full Access for online features."),
("Translate, reply and dictate", "Enter text in the keyboard’s translation field, choose a language and tap Translate. To read a copied message and get a reply suggestion, use paste translation. Use the keyboard microphone on Android, or the recording instructions in the KeyWagl app on iPhone."),
("Get help", "Email your device model, OS version, app version and the steps that led to the issue. Please omit passwords, private messages, recordings and payment details.")
]),
("Account and data deletion", [
("Request in the app", "In versions with account features, go to KeyWagl → All Settings → Account and choose the account deletion option. You may need to authenticate again with Apple or Google for a linked account."),
("Request on the web", "If you cannot use the app or want to request deletion of some or all data while keeping your account, email us with the subject ‘KeyWagl deletion request’. Tell us whether you used a linked or guest account, whether you use Android or iPhone, and how to contact you. We may ask for information needed to verify your request. Please omit passwords, codes, card numbers, messages and recordings."),
("What is deleted", "After verification we delete the KeyWagl account data, sessions, usage records and links that we can identify and remove, and tell you the result. Google Cloud request logs follow the 30-day retention setting. Legal, settlement or fraud-prevention records, store purchase records and data held under a processor’s retention policy can be subject to separate limits. We may be unable to identify old guest data if the installation is unavailable."),
("Subscriptions and local copies", "Deleting KeyWagl data does not automatically cancel a paid subscription. Cancel it separately in the App Store or Google Play subscription settings. Remove remaining temporary audio in the app or clear its data in device settings.")
])],
"id": [
("Kebijakan privasi", [
("Siapa pengelola KeyWagl?", "KeyWagl dikelola oleh JINGUN KIM. Kebijakan ini berlaku untuk KeyWagl di Android dan iPhone. Gunakan email di bawah untuk pertanyaan privasi dan permintaan penghapusan."),
("Teks dan suara", "Pengetikan biasa dan penempelan untuk mengedit berlangsung di perangkat. Jika Anda meminta terjemahan daring atau saran balasan, KeyWagl mengirim teks yang dimasukkan atau disalin serta pengaturan bahasa. Jika Anda menyetujui terjemahan papan klip otomatis, teks salinan yang memenuhi syarat dapat dikirim otomatis. Dikte melalui server mengirim rekaman suara. Terjemahan dan penyuntingan juga dapat memproses transkrip. Di iPhone, Apple Speech dapat memproses suara di luar perangkat. Jika dikte server diizinkan, KeyWagl dapat mengirim audio untuk diproses di server saat diperlukan."),
("Server, penyedia layanan, dan penyimpanan", "Permintaan dikirim melalui HTTPS ke server KeyWagl di Google Cloud Run, Seoul, Korea Selatan. Isi yang diperlukan untuk terjemahan, balasan, transkripsi, dan penyuntingan dikirim ke API OpenAI. Penyedia dapat memproses data di luar Korea Selatan. Aplikasi server KeyWagl menggunakan teks dan audio di memori selama memproses permintaan dan tidak menyimpan riwayat terjemahan atau rekaman. Menurut pengaturan standar yang dipublikasikan OpenAI, log pemantauan penyalahgunaan untuk teks dapat disimpan hingga 30 hari. Untuk endpoint transkripsi, tabel OpenAI tidak mencantumkan retensi log tersebut atau status aplikasi. Transkrip yang dikirim untuk diterjemahkan atau disunting mengikuti aturan teks. Pengaturan penyedia dan kewajiban hukum dapat memengaruhi retensi."),
("Penggunaan dan data perangkat", "Kami memakai ID instalasi dan penghitung penggunaan untuk menerapkan batas dan mengelola hak akses, serta alamat IP untuk membatasi laju permintaan. Log permintaan Google Cloud Run dapat memuat alamat IP, URL, dan agen pengguna. Bucket bawaan Cloud Logging untuk log tersebut menyimpannya selama 30 hari. Pengaturan bahasa, pilihan persetujuan, dan rekaman sementara untuk pemulihan dapat tersimpan di perangkat."),
("Tamu, akun, dan langganan", "Papan ketik dasar dapat digunakan tanpa masuk akun. Versi yang memiliki fitur akun dapat dimulai sebagai tamu per instalasi, dengan opsi menghubungkan Apple di iPhone atau Google di Android. Autentikasi menggunakan Firebase. ID akun, bukti autentikasi, persetujuan, penggunaan, dan hak pembelian digunakan untuk mengelola dan memulihkan akun. App Store atau Google Play menangani pembayaran. KeyWagl menggunakan bukti pembelian, ID transaksi, dan status langganan untuk verifikasi dan pemulihan akses. Data akun dan pembelian disimpan selama diperlukan untuk layanan, verifikasi akses, atau kewajiban hukum."),
("Pilihan dan kontak", "Anda dapat menarik persetujuan pemrosesan daring atau mematikan terjemahan papan klip otomatis di setelan aplikasi. Izin mikrofon dan Apple Speech dapat dinonaktifkan di setelan perangkat. Di iPhone, menonaktifkan Akses Penuh menghentikan fitur daring papan ketik. Email dan informasi yang Anda berikan kami gunakan untuk menanggapi serta menindaklanjuti permintaan. Lihat halaman penghapusan akun dan data untuk langkahnya.")
]),
("Dukungan", [
("Setel papan ketik", "Di Android, buka KeyWagl dan ikuti panduan, lalu pilih KeyWagl sebagai metode masukan. Di iPhone, buka Pengaturan → Umum → Papan Ketik → Papan Ketik → Tambah Papan Ketik Baru, lalu pilih KeyWagl. Fitur daring memerlukan internet dan Akses Penuh pada papan ketik iPhone."),
("Terjemahkan, balas, dan dikte", "Ketik teks di kolom terjemahan pada papan ketik, pilih bahasa, lalu ketuk Terjemahkan. Gunakan terjemahan tempel untuk melihat arti dan saran balasan pesan yang disalin. Gunakan mikrofon papan ketik di Android atau ikuti petunjuk rekaman di aplikasi KeyWagl di iPhone."),
("Hubungi kami", "Kirim model perangkat, versi sistem operasi, versi aplikasi, dan langkah yang menyebabkan masalah. Jangan sertakan kata sandi, pesan pribadi, rekaman, atau detail pembayaran.")
]),
("Penghapusan akun dan data", [
("Ajukan dari aplikasi", "Pada versi yang memiliki fitur akun, buka KeyWagl → Semua Setelan → Akun, lalu pilih penghapusan akun. Untuk akun terhubung, Anda mungkin perlu melakukan autentikasi ulang dengan Apple atau Google."),
("Ajukan melalui web", "Jika tidak dapat menggunakan aplikasi atau ingin meminta penghapusan sebagian atau seluruh data sambil mempertahankan akun, kirim email dengan subjek ‘KeyWagl deletion request’. Tuliskan apakah Anda memakai akun terhubung atau tamu, apakah perangkat Anda Android atau iPhone, dan cara kami menghubungi Anda. Kami mungkin meminta informasi yang diperlukan untuk memverifikasi permintaan. Jangan kirim kata sandi, kode, nomor kartu, pesan, atau rekaman."),
("Data yang dihapus", "Setelah verifikasi, kami menghapus data akun, sesi, penggunaan, dan tautan KeyWagl yang dapat diidentifikasi dan dihapus, lalu memberi tahu hasilnya. Log permintaan Google Cloud mengikuti retensi 30 hari. Catatan hukum, penyelesaian transaksi, pencegahan penipuan, catatan pembelian toko, dan data yang disimpan menurut kebijakan penyedia dapat memiliki batas terpisah. Data tamu lama mungkin tidak dapat ditemukan bila instalasi tidak tersedia."),
("Langganan dan salinan lokal", "Penghapusan data KeyWagl tidak otomatis membatalkan langganan berbayar. Batalkan secara terpisah melalui setelan langganan App Store atau Google Play. Hapus audio sementara di aplikasi atau bersihkan data aplikasi di setelan perangkat.")
])]
}
slugs = ("privacy", "support", "deletion")
dates = {"ko": "시행일 2026년 12월 14일", "en": "Effective December 14, 2026", "id": "Berlaku 14 Desember 2026"}
contact_label = {"ko": "이메일 문의", "en": "Email us", "id": "Hubungi kami"}
style = """*{box-sizing:border-box}body{margin:0;color:#151515;background:#fff;font:1rem/1.65 system-ui,sans-serif}header{border-bottom:1px solid #ddd}main,header>div,footer{max-width:49rem;margin:auto;padding:1.25rem clamp(1rem,4vw,2rem)}strong{font-size:1.22rem}nav{display:flex;flex-wrap:wrap;gap:.4rem 1.1rem;margin-top:.45rem}a{color:#151515;text-underline-offset:.18em}a:focus-visible{outline:2px solid #151515;outline-offset:4px}h1{font-size:clamp(1.85rem,5vw,3rem);font-weight:750;line-height:1.15;margin:1.4rem 0 .45rem}h2{font-size:1.23rem;line-height:1.3;margin:1.7rem 0 .4rem}p{margin:.35rem 0 .75rem}.date{color:#444}footer{border-top:1px solid #ddd;padding-bottom:2.5rem}"""
root.mkdir(exist_ok=True)
(root / ".nojekyll").write_text("")
(root / "style.css").write_text(style)
def document(lang, title, nav, main, footer, css):
    return f'''<!doctype html>
<html lang="{lang}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>KeyWagl · {esc(title)}</title><link rel="stylesheet" href="{css}">
<body><header><div><strong>KeyWagl</strong>{nav}</div></header><main>{main}</main><footer>{footer}</footer></body></html>'''
for lang, pages in copy.items():
    for i, (slug, (title, sections)) in enumerate(zip(slugs, pages)):
        page = root / slug if lang == "ko" else root / lang / slug
        page.mkdir(parents=True, exist_ok=True)
        back = "../" if lang == "ko" else "../../"
        loc = "".join(f'<a lang="{code}" href="{back}{"" if code=="ko" else code+"/"}{slug}/"'+(' aria-current="page"' if code==lang else '')+f'>{label[0]}</a>' for code,label in languages.items())
        links = "".join(f'<a href="../{other}/">{esc(pages[j][0])}</a>' for j,other in enumerate(slugs) if j != i)
        body = f"<h1>{esc(title)}</h1>"+(f'<p class="date">{dates[lang]}</p>' if i==0 else "")+"".join(f"<section><h2>{esc(h)}</h2><p>{esc(p)}</p></section>" for h,p in sections)
        if i == 0:
            body += '<p><a href="https://developers.openai.com/api/docs/guides/your-data">OpenAI API data controls</a></p>'
        body += f'<p>{contact_label[lang]} <a href="mailto:{email}">{email}</a></p>'
        (page / "index.html").write_text(document(lang,title,f"<nav>{loc}</nav>",body,f"<nav>{links}</nav>",back+"style.css"),encoding="utf-8")
home = "".join(f'<section lang="{lang}"><h2>{label[1]}</h2><nav>'+''.join(f'<a href="{"./" if lang=="ko" else lang+"/"}{slug}/">{esc(copy[lang][i][0])}</a>' for i,slug in enumerate(slugs))+'</nav></section>' for lang,label in languages.items())
(root / "index.html").write_text(document("ko","정책 및 지원","","<h1>KeyWagl</h1>"+home,f'<a href="mailto:{email}">{email}</a>',"style.css"),encoding="utf-8")
