# Multi-Threaded Port Scanner

Python ile gelistirilmis cok is parcacikli TCP port tarayici.

## Tamamlanan Kademeler
- Core: Hedef adres cozumleme, port araligi dogrulama, TCP soket kontrolu ve timeout.
- + Kademe: socket.getservbyport() ile servis esleme ve OSError yonetimi.
- Bonus: ThreadPoolExecutor ile eszamanli tarama, threading.Lock ve sure olcumu.

## Kullanim
python scanner.py

## Ornek Cikti
scanme.nmap.org uzerinde yapilan tarama sonuclari results/ klasorundedir.