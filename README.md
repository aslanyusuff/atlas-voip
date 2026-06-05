# Atlas

## Dokümantasyon

Aşağıdaki sorular kısa şekilde cevaplanmıştır.

---

## 1. Asterisk Entegrasyonu

### Çağrı nasıl karşılanır?
Asterisk, gelen çağrıyı `extensions.conf` dosyası üzerinden karşılar. Belirlenen extension (örneğin 100) çağrıyı yakalar ve dialplan çalışır.

### API nasıl çağrılır?
Asterisk içerisinde iki temel yöntem kullanılır:

- AGI (Asterisk Gateway Interface)
- ARI (Asterisk REST Interface)

Genellikle AGI tercih edilir.

**Akış:**
1. Çağrı gelir  
2. AGI script tetiklenir  
3. Script HTTP ile .NET API’ye istek atar  
4. API cevabı alınır  

### Ses nasıl oynatılır?
API’den gelen metin TTS servisine gönderilir.

- Metin → ses (WAV) dönüşümü yapılır  
- Asterisk `Playback()` ile ses çalınır  

---

## 2. STT (Speech To Text)

**Tercih edilen teknoloji:** Whisper (OpenAI Whisper / whisper.cpp)

**Neden:**
- Türkçe dil desteği güçlüdür  
- Gürültülü ortamlarda yüksek doğruluk sağlar  
- Offline çalışabilen versiyonu (whisper.cpp) sayesinde internet bağımsızdır  
- Açık kaynak ve ücretsizdir  
- Production ortamına kolay entegre edilebilir  

---

## 3. TTS (Text To Speech)

**Tercih:** Piper TTS  

**Neden:**
- Offline çalışabilir  
- Düşük CPU ve RAM kullanımı ile hızlıdır  
- Docker ortamına kolay entegre edilir  
- Açık kaynak ve ücretsizdir  

---

## 4. Yapay Zeka

**Tercih:** Ollama (Llama 3 / Mistral)

**Neden:**
- Local çalışabilir  
- Ücretsizdir ve açık kaynak modelleri destekler  
- Docker ile kolayca deploy edilebilir  
- REST API üzerinden kolay entegre edilir  

---

## 5. Test Süreci

### 5.1 Gereksinimler
- .NET 8 SDK  
- Docker & Docker Compose  
- Asterisk (Docker veya local kurulum)  
- Postman veya curl  
- Zoiper  

---

### 5.2 Projeyi Başlatma (.NET API)

```bash
dotnet restore
dotnet build
dotnet run
```

API varsayılan olarak:
```
http://localhost:5092
```

---

### 5.3 Asterisk Sistemini Başlatma

```bash
docker-compose up -d
```

Asterisk CLI’ye bağlanmak için:

```bash
docker exec -it asterisk asterisk -rvvv
```

---

### 5.4 API Test Etme

```bash
curl -X POST http://localhost:5000/api/endpoint
```

---

### 5.5 Asterisk ile Test Etme (Zoiper)

Zoiper içinde SIP hesabı oluşturulur:

- Username: 1001  
- Password: 1001  
- Domain / Host: Bilgisayarın yerel IP adresi  

Windows IP öğrenmek için:

```bash
ipconfig
```

Örnek:
```
192.168.1.123
```

- Protocol: UDP  
- Port: 5060  

---

### 5.6 Bağlantı Kontrolü

Asterisk CLI:

```bash
docker exec -it asterisk asterisk -rvvv
pjsip show endpoints
```

---

### 5.7 Çağrı Testi

- Zoiper üzerinden extension aranır  
- Dialplan tetiklenir  
- Asterisk logları izlenir  
