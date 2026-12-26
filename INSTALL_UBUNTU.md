# Using B13-Library on Ubuntu / Ubuntu で使う

[English](#en) · [日本語](#ja) · [简体中文](#zh-hans) · [繁體中文（廣東話）](#yue) · [한국어](#ko) · [Español](#es) · [Português](#pt) · [Français](#fr) · [Deutsch](#de) · [हिन्दी](#hi) · [Bahasa Indonesia](#id)

The commands are the same in every language. If you find a translation error, the English and Japanese versions take priority.

<a id="en"></a>

## English

You only need Python 3. There are no external dependencies.

1. Get the repository.

   ```bash
   sudo apt install git
   git clone https://github.com/morcb13-bit/B13-Library.git
   cd B13-Library/code
   ```

   Without git, use "Code" → "Download ZIP" on the GitHub page, extract it, and open the `code` folder.

2. Run the quickstart. If it ends with "PASS", everything works.

   ```bash
   python3 b13_quickstart.py
   ```

3. Start the interactive calculator.

   ```bash
   python3 b13_repl.py
   ```

   For example, type `2026 / 7`. The operators are `+` `-` `*` `/`, and all numbers are integers. Division returns the nearest quotient, so the remainder can be negative. Type `q` to quit.

   ```
   b13> 2026 / 7
   商   / quotient  : (+2,−4,+3)₁₃ = 289
   余り / remainder : (+3)₁₃ = 3
   検算 / check     : 289 × (7) + (3) = 2026
   OK
   ```

Once downloaded, it runs offline.

<a id="ja"></a>

## 日本語

必要なのは Python 3 だけです。外部ライブラリは使いません。

1. リポジトリを手元に置きます。

   ```bash
   sudo apt install git
   git clone https://github.com/morcb13-bit/B13-Library.git
   cd B13-Library/code
   ```

   git を使わない場合は、GitHub のページの「Code」→「Download ZIP」で受け取って展開し、`code` フォルダに入ります。

2. 最初の一本を走らせます。最後に「PASS」と出れば、正しく動いています。

   ```bash
   python3 b13_quickstart.py
   ```

3. 対話電卓を起動します。

   ```bash
   python3 b13_repl.py
   ```

   たとえば `2026 / 7` と打ちます。使える演算は `+` `-` `*` `/`、数は整数だけです。割り算は一番近い商を返すので、余りは負になることがあります。終わるときは `q` を打ちます。

   ```
   b13> 2026 / 7
   商   / quotient  : (+2,−4,+3)₁₃ = 289
   余り / remainder : (+3)₁₃ = 3
   検算 / check     : 289 × (7) + (3) = 2026
   OK
   ```

受け取った後は、インターネットにつながっていなくても動きます。

<a id="zh-hans"></a>

## 简体中文

只需要 Python 3，不依赖任何外部库。

1. 获取代码库。

   ```bash
   sudo apt install git
   git clone https://github.com/morcb13-bit/B13-Library.git
   cd B13-Library/code
   ```

   如果不使用 git，可以在 GitHub 页面点击 “Code” → “Download ZIP” 下载并解压，然后进入 `code` 文件夹。

2. 运行快速入门脚本。如果最后显示 “PASS”，说明运行正常。

   ```bash
   python3 b13_quickstart.py
   ```

3. 启动交互式计算器。

   ```bash
   python3 b13_repl.py
   ```

   例如输入 `2026 / 7`。支持的运算符为 `+` `-` `*` `/`，且仅支持整数。除法返回最接近的商，因此余数可能为负数。输入 `q` 退出。

下载之后，不联网也可以运行。

<a id="yue"></a>

## 繁體中文（廣東話）

只需要 Python 3，唔需要任何外部程式庫。

1. 攞個程式碼庫返嚟。

   ```bash
   sudo apt install git
   git clone https://github.com/morcb13-bit/B13-Library.git
   cd B13-Library/code
   ```

   如果唔用 git，可以喺 GitHub 頁面撳「Code」→「Download ZIP」下載，解壓之後入去 `code` 資料夾。

2. 執行快速入門程式。如果最後顯示「PASS」，就代表一切正常。

   ```bash
   python3 b13_quickstart.py
   ```

3. 啟動互動式計數機。

   ```bash
   python3 b13_repl.py
   ```

   例如輸入 `2026 / 7`。可以用嘅運算符號係 `+` `-` `*` `/`，而且只支援整數。除法會俾出最接近嘅商，所以餘數有可能係負數。輸入 `q` 退出。

下載之後，冇網絡都可以執行。

<a id="ko"></a>

## 한국어

Python 3만 있으면 됩니다. 외부 라이브러리는 필요 없습니다.

1. 저장소를 내려받습니다.

   ```bash
   sudo apt install git
   git clone https://github.com/morcb13-bit/B13-Library.git
   cd B13-Library/code
   ```

   git을 쓰지 않는다면 GitHub 페이지에서 "Code" → "Download ZIP"으로 내려받아 압축을 풀고 `code` 폴더로 들어갑니다.

2. 첫 예제를 실행합니다. 마지막에 "PASS"가 나오면 제대로 동작하는 것입니다.

   ```bash
   python3 b13_quickstart.py
   ```

3. 대화형 계산기를 실행합니다.

   ```bash
   python3 b13_repl.py
   ```

   예를 들어 `2026 / 7`을 입력합니다. 연산자는 `+` `-` `*` `/`이고, 정수만 쓸 수 있습니다. 나눗셈은 가장 가까운 몫을 돌려주므로 나머지가 음수가 될 수 있습니다. 끝내려면 `q`를 입력합니다.

한 번 내려받으면 인터넷 연결 없이도 동작합니다.

<a id="es"></a>

## Español

Solo necesitas Python 3. No hay dependencias externas.

1. Descarga el repositorio.

   ```bash
   sudo apt install git
   git clone https://github.com/morcb13-bit/B13-Library.git
   cd B13-Library/code
   ```

   Si no usas git, elige "Code" → "Download ZIP" en la página de GitHub, descomprime el archivo y entra en la carpeta `code`.

2. Ejecuta el primer ejemplo. Si al final aparece "PASS", todo funciona correctamente.

   ```bash
   python3 b13_quickstart.py
   ```

3. Inicia la calculadora interactiva.

   ```bash
   python3 b13_repl.py
   ```

   Por ejemplo, escribe `2026 / 7`. Los operadores son `+` `-` `*` `/` y solo se admiten números enteros. La división devuelve el cociente más cercano, así que el resto puede ser negativo. Escribe `q` para salir.

Una vez descargado, funciona sin conexión a Internet.

<a id="pt"></a>

## Português

Você só precisa do Python 3. Não há dependências externas.

1. Baixe o repositório.

   ```bash
   sudo apt install git
   git clone https://github.com/morcb13-bit/B13-Library.git
   cd B13-Library/code
   ```

   Se não usar git, escolha "Code" → "Download ZIP" na página do GitHub, extraia o arquivo e entre na pasta `code`.

2. Execute o primeiro exemplo. Se aparecer "PASS" no final, está tudo funcionando.

   ```bash
   python3 b13_quickstart.py
   ```

3. Inicie a calculadora interativa.

   ```bash
   python3 b13_repl.py
   ```

   Por exemplo, digite `2026 / 7`. Os operadores são `+` `-` `*` `/` e só são aceitos números inteiros. A divisão retorna o quociente mais próximo, por isso o resto pode ser negativo. Digite `q` para sair.

Depois de baixado, funciona sem conexão com a internet.

<a id="fr"></a>

## Français

Il suffit d'avoir Python 3. Il n'y a aucune dépendance externe.

1. Récupérez le dépôt.

   ```bash
   sudo apt install git
   git clone https://github.com/morcb13-bit/B13-Library.git
   cd B13-Library/code
   ```

   Sans git, choisissez « Code » → « Download ZIP » sur la page GitHub, décompressez l'archive et ouvrez le dossier `code`.

2. Lancez le premier exemple. Si « PASS » s'affiche à la fin, tout fonctionne.

   ```bash
   python3 b13_quickstart.py
   ```

3. Lancez la calculatrice interactive.

   ```bash
   python3 b13_repl.py
   ```

   Par exemple, tapez `2026 / 7`. Les opérateurs sont `+` `-` `*` `/` et seuls les nombres entiers sont acceptés. La division renvoie le quotient le plus proche ; le reste peut donc être négatif. Tapez `q` pour quitter.

Une fois téléchargé, tout fonctionne hors connexion.

<a id="de"></a>

## Deutsch

Sie benötigen nur Python 3. Es gibt keine externen Abhängigkeiten.

1. Laden Sie das Repository herunter.

   ```bash
   sudo apt install git
   git clone https://github.com/morcb13-bit/B13-Library.git
   cd B13-Library/code
   ```

   Ohne git wählen Sie auf der GitHub-Seite „Code“ → „Download ZIP“, entpacken die Datei und öffnen den Ordner `code`.

2. Starten Sie das erste Beispiel. Wenn am Ende „PASS“ erscheint, funktioniert alles.

   ```bash
   python3 b13_quickstart.py
   ```

3. Starten Sie den interaktiven Rechner.

   ```bash
   python3 b13_repl.py
   ```

   Geben Sie zum Beispiel `2026 / 7` ein. Die Operatoren sind `+` `-` `*` `/`, und es sind nur ganze Zahlen erlaubt. Die Division liefert den nächstgelegenen Quotienten, daher kann der Rest negativ sein. Mit `q` beenden Sie das Programm.

Nach dem Herunterladen läuft alles ohne Internetverbindung.

<a id="hi"></a>

## हिन्दी

आपको केवल Python 3 चाहिए। किसी बाहरी लाइब्रेरी की ज़रूरत नहीं है।

1. रिपॉज़िटरी डाउनलोड करें।

   ```bash
   sudo apt install git
   git clone https://github.com/morcb13-bit/B13-Library.git
   cd B13-Library/code
   ```

   अगर आप git का उपयोग नहीं करते, तो GitHub पेज पर "Code" → "Download ZIP" से फ़ाइल डाउनलोड करें, उसे अनज़िप करें और `code` फ़ोल्डर में जाएँ।

2. पहला उदाहरण चलाएँ। अगर अंत में "PASS" दिखे, तो सब कुछ ठीक से काम कर रहा है।

   ```bash
   python3 b13_quickstart.py
   ```

3. इंटरैक्टिव कैलकुलेटर शुरू करें।

   ```bash
   python3 b13_repl.py
   ```

   उदाहरण के लिए, `2026 / 7` टाइप करें। ऑपरेटर `+` `-` `*` `/` हैं, और केवल पूर्णांक ही मान्य हैं। भाग देने पर सबसे नज़दीकी भागफल मिलता है, इसलिए शेषफल ऋणात्मक हो सकता है। बाहर निकलने के लिए `q` टाइप करें।

एक बार डाउनलोड करने के बाद यह बिना इंटरनेट के भी चलता है।

<a id="id"></a>

## Bahasa Indonesia

Anda hanya memerlukan Python 3. Tidak ada pustaka eksternal yang dibutuhkan.

1. Unduh repositori.

   ```bash
   sudo apt install git
   git clone https://github.com/morcb13-bit/B13-Library.git
   cd B13-Library/code
   ```

   Jika tidak memakai git, pilih "Code" → "Download ZIP" di halaman GitHub, ekstrak berkasnya, lalu buka folder `code`.

2. Jalankan contoh pertama. Jika di akhir muncul "PASS", semuanya berjalan dengan benar.

   ```bash
   python3 b13_quickstart.py
   ```

3. Jalankan kalkulator interaktif.

   ```bash
   python3 b13_repl.py
   ```

   Misalnya, ketik `2026 / 7`. Operatornya adalah `+` `-` `*` `/`, dan hanya bilangan bulat yang dapat digunakan. Pembagian menghasilkan hasil bagi terdekat, sehingga sisanya bisa negatif. Ketik `q` untuk keluar.

Setelah diunduh, program ini dapat berjalan tanpa koneksi internet.

## License

MIT License (see `LICENSE`)
