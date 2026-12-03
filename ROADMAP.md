# Repo hedefleri ve kabul ölçütleri

Fonksiyon metadata’sını doğrulayan, DDM-IR yükleyen ve açık çağrıyla çalıştıran runtime’ın sahibidir.

## 1. Deklaratif fonksiyon

FunctionRef içeren dosya açılınca hiçbir fonksiyon çağrılmaz. Eksik bağımlılığın kimliği raporlanır.

Durum: planlandı.

## 2. IR doğrulama

Geçersiz talimat, hatalı dal hedefi ve tip uyuşmazlığı yürütme öncesinde yakalanır.

Durum: planlandı.

## 3. Yürütme

Açık çağrı için izin ve kaynak bütçesi uygulanır. Bütçeyi bitiren program tanımlı hata ile durur.

Durum: planlandı.

## Teslim kaydı

Her aşamanın sonuna kullanılan spec sürümünü, test vaka kimliklerini, sonuç bağlantısını ve açık kalan uyumsuzlukları ekle. Bir sonraki aşama önceki sözleşmeye bağımlıysa bu bağımlılığı PR içinde göster.
