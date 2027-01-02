## Day 8 — Web APIs with `requests` (GitHub Profile Checker)

### 0. Poora Din Ek Nazar Mein (Ye Kab Kiya aur Aisa Hi Kyun?)
- **Setup (`pip install`):** Python ke paas internet se data laane ka tool built-in nahi hota, isliye bahar ki library `requests` install ki. Windows pe `python` likhne se fake Microsoft Store shortcut khul raha tha, isliye asli `python.exe` ka poora path use kiya.
- **Block 1 (`scratch_api.py` — Pehla Live API Call):** Sabse pehle hardcoded URL (`dhairyasoni-tech`) pe `requests.get(url)` chalaya, browser mein raw JSON dekha (33 pairs), aur dekha ki `response` ek parcel hai aur `response.json()` uske text se ek **nayi dictionary (`data`)** banata hai. Phir fake username (`zzz-not-real-12345`) daal ke jaan-boojh ke toda → `404` aur `KeyError` aaya.
- **Block 2 (`scratch_api2.py` — Guard + `.get()`):** Crash rokne ke liye `if response.status_code == 200:` lagaya, user se input lekar `+` se URL banaya, aur missing fields se bachne ke liye `.get()` + fallback (`"N/A"` / `"MISSING"`) seekha. Yahin pe `.get()` ka `None` trap pakda (`null` value vs missing key).
- **Block 3 (`day08_github.py` — Full Menu App):** Block 1–2 ko Week 1 (`while True`, `def`, `list`) ke saath jodkar ek repeatable **GitHub Profile Checker** banaya. 3 pieces mein build kiya: (1) basic `check_user()`, (2) `None` → `"Not set"` cleanup + `404` vs other errors (`elif`/`else`), (3) `show_history()` + menu loop.
- **Block 4 (`day08_rebuild.py` — Rebuild + 2 Variations):** Bina dekhe poora app dubara banaya + 2 twists jode: `location` field add kiya (with `None` cleanup) aur `not in` se `history` mein duplicate usernames roke.

---

### 1. Hinglish Hinted Pseudocode (Padhte Hi Poora Program Yaad Aa Jaye)
1. **Top setup:**
   - `requests` toolbox mangwao (`import requests`).
   - Ek khali list banao (`history = []`) — yeh **RAM** mein poora session zinda rahegi aur sirf valid usernames yaad rakhegi.
2. **Function 1: `check_user()`** *(API se ek user ka live data laana)*
   - User se GitHub username maango aur `"[https://api.github.com/users/](https://api.github.com/users/)" + username` jodkar URL banao.
   - `response = requests.get(url)` se GitHub server (kitchen) se parcel mangwao.
   - **Pehle label check karo (`if response.status_code == 200:`):** *(Why not direct `data["login"]`? Kyunki galat username pe `KeyError` aayega. Why not `try/except`? Kyunki `404` crash nahi hai, bas parcel ka label hai.)*
     - **Sabse pehli line:** `data = response.json()` *(parcel kholo aur RAM mein ek nayi dictionary banao — iske upar `data` use kiya toh `UnboundLocalError` aayega).*
     - `name`, `bio`, `location` ko `.get()` se alag variables (sticky notes) mein nikaalo.
     - Agar koi variable `== None` ho *(bina quotes, capital `N`)*, toh usse `"Not set"` bana do *(Why not `.get("bio", "Not set")`? Kyunki key exist karti hai aur value `null` hai, toh fallback nahi chalta).*
     - Saari details print karo — **`name`, `bio`, `location` variables print karo**, `data.get(...)` nahi!
     - Duplicate rokne ke liye `if username not in history:` check karke `history.append(username)` karo *(sirf `200` ke andar, taaki fake usernames save na hon)*.
   - **`elif response.status_code == 404:`** → `"User not found."` print karo.
   - **`else:`** → `"Something went wrong. Status code:"` aur code print karo *(taaki `403` rate limit jaise errors galat message na dikhayein)*.
3. **Function 2: `show_history()`** *(Session mein check kiye gaye valid users dikhana)*
   - Agar `len(history) == 0` hai → `"No users checked yet."` print karo *(warna blank screen dikhegi)*.
   - Warna `for user in history:` se har ek username alag line pe print karo.
4. **Menu Loop (`while True:`):**
   - Options dikhao (`1. Check profile`, `2. Show history`, `3. Quit`) aur string `choice` lo.
   - `"1"` → `check_user()`, `"2"` → `show_history()`, `"3"` → bye + `break`, `else:` → `"Invalid choice"`.

---

### 2. Complete Cheat Sheet (Saare New Ideas, Keywords aur Why Nots)

**(1) `pip install` (External Libraries Laana)**
- **Kya karta hai:** Python ke built-in toolbox ke bahar ki library (jaise `requests`) internet se download karke install karta hai.
- **Kab use karein:** Har nayi external library ke liye sirf **ek baar** terminal mein. Uske baad har `.py` file mein sirf `import requests` likhna hota hai.
- **Aisa hi kyun / Why not just `import requests`?** `json` Python ke saath built-in aata hai, `requests` nahi aata. Bina `pip install` ke `import requests` fail ho jaata hai.
- **Dhyan rakhein:** Windows pe sirf `python` likhne se Microsoft Store ka fake shortcut khul sakta hai — poora `python.exe` path use karo. Install ke waqt aane wale yellow `WARNING (not on PATH)` (`idna.exe`, `normalizer.exe`) aur pip update notice ignore kar sakte ho; library phir bhi poori chalti hai.
- **Syntax:** `& "C:\Users\HP\AppData\Local\Python\pythoncore-3.14-64\python.exe" -m pip install requests`
- **Verify:** `& "C:\Users\HP\AppData\Local\Python\pythoncore-3.14-64\python.exe" -c "import requests; print(requests.__version__)"`

**(2) API aur `requests.get(url)`**
- **Kya karta hai:** API ek web address hai jahan se program doosre server se seedha data maangta hai. `requests.get(url)` us address pe jaake poora reply (`response`) wapas laata hai.
- **Analogy:** Program = hum, URL = menu item, `requests` = delivery app/waiter, GitHub server = kitchen, `response` = parcel.
- **Kab use karein:** Jab data kisi external jagah pe ho (GitHub, weather, currency rates, AI/LLM models) aur laptop ki local file mein na ho.
- **Aisa hi kyun / Why not file (`open`)?** `open()` sirf hard drive ki local files padhta hai; live internet data ke liye `requests.get()` chahiye.
- **Dhyan rakhein:** Internet chahiye. GitHub bina login ke **~60 requests/hour** allow karta hai — zyada karoge toh status code `403` aayega.
- **Syntax:** `response = requests.get(url)`
- **Example:** `response = requests.get("[https://api.github.com/users/dhairyasoni-tech](https://api.github.com/users/dhairyasoni-tech)")`

**(3) `response` (Poora Parcel), `.status_code`, `.text`, aur `.json()`**
- **Kya karta hai:** `response` poora parcel hai — iske andar label bhi hai aur data bhi:
  - `response.status_code` → parcel ka **label** (`200` = OK, `404` = Not Found, `403` = Rate limit / Forbidden).
  - `response.text` → raw data as plain text (`str`).
  - `response.json()` → us JSON text ko padhkar **ek bilkul nayi Python dictionary (`dict`)** banata hai (bilkul `json.load(f)` jaisa, bas source internet hai).
- **Kab use karein:** Har API call ke baad pehle `status_code` dekho, phir `200` hone par `data = response.json()` chalao.
- **Aisa hi kyun / Why not `response["login"]` or `response.get("login")`?** Kyunki `response` khud dictionary nahi hai, band parcel hai. Dictionary tab banti hai jab `.json()` chalate ho aur usse kisi variable (`data = ...`) mein save karte ho.
- **Dhyan rakhein:** `data =` likhna zaroori hai, warna dictionary banke gayab ho jaati hai. JSON ka `null` Python mein `None` banta hai, aur `false` → `False`.
- **Syntax & Example:**
```python
if response.status_code == 200:
    data = response.json()
    print(data["login"])
```

**(4) Dynamic URL banana (`+` se string jodna)**
- **Kya karta hai:** Fixed base URL ke aage user ka input jodkar naya address banata hai.
- **Kab use karein:** Jab har baar alag user/item ka data mangwana ho.
- **Dhyan rakhein:** `+` ke dono taraf string (`str`) hona chahiye; string + number pe `TypeError` aayega.
- **Example:** `url = "[https://api.github.com/users/](https://api.github.com/users/)" + username`

**(5) Multiple Status Codes Guard (`if / elif / else`)**
- **Kya karta hai:** `200` pe data padhta hai, `404` pe `"User not found"` bolta hai, aur baaki sab (`403`, `500`, etc.) pe actual status code dikhata hai.
- **Kab use karein:** Har API call ke turant baad, data ko chhune se pehle.
- **Aisa hi kyun / Why not only `if` (bina `else`)?** Agar `else` hata doge toh fake username pe screen pe kuch print hi nahi hoga — user ko lagega program hang ho gaya.
- **Aisa hi kyun / Why not only `if / else`?** Sirf `else: print("User not found")` likhne se `403` (rate limit) pe bhi jhootha `"User not found"` dikhega. `elif == 404` aur `else` alag rakhna zyada honest aur accurate hai.
- **Dhyan rakhein:** Check ke liye `==` use karo, `=` nahi. `history.append(username)` hamesha `200` ke andar rakho.

**(6) `.get(key)` aur `.get(key, fallback)`**
- **Kya karta hai:**
  - `data.get("bio")` → key ho toh value deta hai, key **missing** ho toh crash (`KeyError`) ki jagah `None` deta hai.
  - `data.get("nothing_here", "N/A")` → key **missing** ho toh `None` ki jagah diya hua fallback (`"N/A"`) deta hai.
- **Kab use karein:** Real-world APIs mein jab koi field kabhi-kabhi gayab ho sakti hai aur program crash nahi karwana ho.
- **Aisa hi kyun / Why not `data["key"]`?** `data["nothing_here"]` seedha `KeyError` dekar poora program band kar deta hai; `.get()` safely handle karta hai.
- **Dhyan rakhein (SABSE BADA TRAP):**
  1. Fallback sirf **missing key** pe chalta hai, **null value** pe NAHI! Agar `"bio": null` JSON mein maujood hai, toh `data.get("bio", "Not set")` phir bhi `None` hi dega.
  2. Galat spelling (`"public_repo"` instead of `"public_repos"`) pe `.get()` crash nahi karta — chupchaap `None` de deta hai (silent bug).
- **Example:**
  - `data.get("bio", "MISSING")` → `None` *(key hai, value `null` hai)*
  - `data.get("nothing_here", "MISSING")` → `"MISSING"` *(key gayab hai)*

**(7) `"key" in data` (Key Maujood Hai Ya Nahi)**
- **Kya karta hai:** `True` ya `False` batata hai ki key dictionary mein exist karti hai ya nahi — bhale hi uski value `None` ho.
- **Kab use karein:** Jab pata lagana ho ki key sach mein dictionary mein hai ya bilkul gayab hai.
- **Dhyan rakhein:** Dictionary pe `in` sirf **keys** check karta hai, values nahi (`"dhairyasoni-tech" in data` → `False`, `"login" in data` → `True`).

**(8) `None` Check (Khali API Fields Saaf Karna)**
- **Kya karta hai:** Jab API field ki value `None` (JSON `null`) ho, toh screen pe ganda `None` dikhane ki jagah saaf `"Not set"` set kar deta hai.
- **Kab use karein:** Optional user fields (`name`, `bio`, `location`, `email`) print karne se pehle.
- **Aisa hi kyun / Why not `if bio == "None":`?** `"None"` quotes mein ek normal word (string) hai. JSON ka `null` (bina quotes) Python mein special empty value `None` (bina quotes, capital `N`) banta hai. Quotes lagaoge toh condition kabhi `True` nahi hogi.
- **Dhyan rakhein:** `bio = "Not set"` sirf `bio` variable (sticky note) badalta hai, `data` dictionary (notebook) nahi — isliye print karte waqt `print("Bio:", bio)` likho, `data.get("bio")` nahi!
- **Syntax:**
```python
bio = data.get("bio")
if bio == None:
    bio = "Not set"
print("Bio:", bio)
```

**(9) `not in` (List Mein Duplicate Rokna)**
- **Kya karta hai:** `True` deta hai agar item list mein **nahi** hai, `False` agar pehle se andar hai. Ye `in` ka exact ulta hai.
- **Kab use karein:** Jab list mein har value sirf ek baar rakhni ho (unique `history`).
- **Aisa hi kyun / Why not `for` loop?** `not in` andar hi andar poori list scan karke 1 line mein Yes/No bata deta hai; `for` loop se wahi kaam 5–6 lines leta.
- **Syntax:**
```python
if username not in history:
    history.append(username)
```

---

### 3. Complete Error & Bug Log (Day 8 Ke Saare 7 Errors/Traps)

**(1) `Python was not found; run without arguments to install from the Microsoft Store`**
- **Kya hua:** Terminal mein `python -m pip install requests` chalaya, aur Windows ka fake `python` shortcut Store kholne chala gaya.
- **Fix:** Asli `python.exe` ka poora path use karo: `& "C:\Users\HP\AppData\Local\Python\pythoncore-3.14-64\python.exe" -m pip install requests`. *(Optional permanent fix: Windows Settings > Apps > Advanced app settings > App execution aliases mein `python.exe` / `python3.exe` off kar sakte ho.)*

**(2) `KeyError: 'login'` (Fake username `zzz-not-real-12345` pe)**
- **Kya hua:** User exist nahi karta tha, toh GitHub ne `404` ke saath chhoti dictionary `{"message": "Not Found", ...}` bheji jisme `"login"` key thi hi nahi.
- **Fix:** Data padhne se pehle `if response.status_code == 200:` check lagao.

**(3) `SyntaxError: cannot assign to attribute here. Maybe you meant '==' instead of '='?`**
- **Kya hua:** `if response.status_code = 200:` mein `==` ki jagah single `=` likh diya.
- **Kab dikhta hai:** Program chalne se **pehle** (bilkul `else choice == "4":` jaisa), kyunki Python line padh hi nahi paata.
- **Fix:** Comparison ke liye hamesha `==` likho.

**(4) `AttributeError: 'Response' object has no attribute 'get'`**
- **Kya hua:** `data = response.json()` likhe bina seedha `response.get("login")` chala diya. `response` parcel hai, dictionary nahi — `.get()` sirf dictionary pe kaam karta hai.
- **Fix:** Pehle `data = response.json()` likho, phir `data.get("login")` use karo.

**(5) `UnboundLocalError: cannot access local variable 'data' where it is not associated with a value`**
- **Kya hua:** `check_user()` ke andar line 12 pe `name = data.get("name")` likh diya jabki `data = response.json()` neeche line 20 pe tha. Python upar se neeche chalta hai.
- **Fix:** `data = response.json()` hamesha `if response.status_code == 200:` ki **pehli line** rakho.

**(6) Silent `None` Bug (Key Spelling Mistake: `"public_repo"` vs `"public_repos"`)**
- **Kya hua:** `"public_repos"` mein aakhiri `s` chhoot gaya. Kyunki `.get()` crash nahi karta, usne bina kisi error ke chupchaap `None` print kar diya.
- **Fix:** Browser mein API URL kholkar exact key spelling (singular/plural + casing) verify karo.

**(7) `name = "Not set"` Likhne Ke Baad Bhi `Name: None` Print Hona**
- **Kya hua:** Variable `name` aur `bio` update kar diye, par neeche `print("Name:", data.get("name"))` likha chhod diya.
- **Fix:** Dictionary ki jagah updated variables print karo: `print("Name:", name)` aur `print("Bio:", bio)`.

---

### 4. Complete Q&A Log (Saare 9 Sawal — Claude + Gemini Sessions)

**(Q1) Block 1 mein actually ho kya raha hai, step by step?**
- **Jawab:** `requests.get(url)` internet pe jaake GitHub server se parcel (`response`) laata hai. `response.status_code` parcel ka label batata hai (`200`/`404`). `response.json()` parcel ke JSON text ko asli Python dictionary (`data`) mein badal deta hai. Uske baad normal dictionary lookup (`data["login"]`) chalta hai.

**(Q2) `response.json()` kaunsi dictionary banata hai? Purani wali (`contacts`/`expenses`) ya koi nayi?**
- **Jawab:** Ek **bilkul nayi dictionary** jo usi second banti hai jab `data = response.json()` line chalti hai. `response.text` sirf plain text (`str`) hai; `.json()` usse `dict` banata hai aur `data =` usse naam deta hai. `data` ke andar wahi 33 key-value pairs hote hain jo browser page pe dikhte hain.

**(Q3) `data.get("bio")` dono cases mein `None` deta hai (key hai + value `null`, YA key hai hi nahi). Farak kaise pata chalega?**
- **Jawab:** Do tareeke hain:
  1. `"bio" in data` (`True`) vs `"nothing_here" in data` (`False`).
  2. Fallback use karo: `data.get("bio", "MISSING")` → `None` deta hai (kyunki key exist karti hai), jabki `data.get("nothing_here", "MISSING")` → `"MISSING"` deta hai (kyunki key missing hai). Fallback sirf missing key pe chalta hai, `null` value pe nahi.

**(Q4) Block 2 mein `404` ke liye `if / else` kyun use kiya, `try / except` kyun nahi?**
- **Jawab:** `try / except` sirf tab chalta hai jab Python **crash** ho. `404` koi crash nahi hai — delivery boy parcel sahi salamat laaya hai, bas label pe `404` likha hai. `try / except` tab kaam aata hai jab delivery bike hi crash ho jaye (Wi-Fi band ho, server down ho, koi parcel hi na aaye — **Day 9**). Aur `data["login"]` ko `try/except KeyError` mein daalne se asli wajah chhup jaati (`404` vs `403` vs typo).

**(Q5) Ye `data` dictionary (aur `history`) VS Code Explorer mein kyun nahi dikhti? Ye hai kaha?**
- **Jawab:** Laptop mein 2 jagah hoti hain: **Hard Drive / Explorer** (permanent almari — yahan sirf `.py` aur `.json` files dikhti hain) aur **RAM** (temporary blackboard). Saare Python variables (`data`, `history`, `username`, `tasks`) RAM mein bante hain aur program band hote hi mit jaate hain. Hard drive pe laane ke liye `json.dump()` se file save karni padti hai (jaise Day 5 mein `contacts.json`).

**(Q6) Maine `name = "Not set"` set kar diya tha, phir bhi pehli baar `Name: None` kyun print hua?**
- **Jawab:** `data` ek notebook hai aur `name = data.get("name")` ek sticky note hai jispe value copy hui. `name = "Not set"` sirf sticky note badalta hai, notebook (`data`) ke andar `"name"` abhi bhi `None` hai. Sticky note sudhaara par print notebook (`data.get("name")`) se kar diya tha. `print("Name:", name)` likhte hi sahi chal gaya.

**(Q7) `if bio == None:` mein quotes kyun nahi lagte (`"None"` kyun nahi)?**
- **Jawab:** Raw JSON mein text ke aas-paas quotes hote hain (`"login": "dhairyasoni-tech"`), par `null` ke aas-paas quotes **nahi** hote (`"bio": null`). Agar woh string hoti toh dictionary mein `"null"` likha aata, `None` nahi. `None` Python ki special empty value hai, string nahi.

**(Q8) Day 8 `history` mein duplicate rokne ke liye `not in` lagaya, par Day 6 `expenses` mein kyun nahi?**
- **Jawab:** Day 6 mein repeat entries zaroori thi — subah ₹20 chai aur shaam ₹20 chai dono alag kharche hain, rok dete toh total galat aata. Day 8 history mein sirf **unique** usernames chahiye, baar-baar ek hi naam repeat karna clutter hai.

**(Q9) `not in` toh naya hai — duplicate check karne ke liye yahan `for` loop kyun nahi use kiya?**
- **Jawab:** `in` aur `not in` andar hi andar poori list check karke 1 line mein `True`/`False` bata dete hain. Manual `for` loop se wahi kaam 5–6 lines mein hota (`found = False`, loop, `if`, etc.). Rule: sirf Yes/No check karna ho toh `in` / `not in`; har item pe kuch action karna ho (print ya total) toh `for` loop.

### Day 8 — Pseudocode / Program Plan (GitHub Profile Checker)

1. SETUP
   - Import `requests`
   - Ask user for a GitHub `username`
   - Build API URL: `https://api.github.com/users/` + username

2. FETCH DATA
   - Send `requests.get(url)` and store `response`

3. CHECK STATUS CODE
   - IF `response.status_code == 200`:
       - Convert response to dictionary using `response.json()`
       - Read fields safely with `.get()` (`name`, `bio`, `public_repos`, `followers`, etc.)
       - Replace `None` values with `"Not set"` so output stays clean
       - Print the profile details
   - ELIF `response.status_code == 404`:
       - Print `"User not found"`
   - ELSE:
       - Print unexpected status code error



## Day 9 — Crash-Proof APIs with `try / except` (Blocks 1, 2 & 3 Master Notes)

### 0. Poora Day 9 Ek Nazar Mein (Timeline & Story — Padhte Hi Sab Yaad Aa Jaye)
- **Setup & Split Notes:** Aaj se notes `notes_WEEK1.md` aur `notes_WEEK2.md` mein split ho gaye. Day 8 ke warm-up loose ends (`len(history) == 0` aur duplicate check) raat ko hi verify ho chuke the.
- **Block 1 (`scratch/scratch_net.py` — Pehla `try / except`):** Valid URL `"https://api.github.com/users/octocat"` pe `Status: 200` mila. Phir URL mein jaan-boojh ke typo daala (`api.githubb.com`) → crash nahi hua, `except` chala aur `NameResolutionError` (`getaddrinfo failed`) mila.
- **Block 2 (`scratch/scratch_net.py` — Break It On Purpose + Specific Buckets):**
  1. Valid URL wapas rakhke **Wi-Fi 10s band** kiya → wahi `NameResolutionError` mila, par is baar wajah alag thi (DNS server tak pahunch hi nahi paye).
  2. Wi-Fi on karke **`timeout=0.001`** kiya → bilkul naya error `ConnectTimeoutError` mila.
  3. Ek single `RequestException` ki jagah **3 stacked `except` blocks** lagaye (`Timeout`, `ConnectionError`, `RequestException as e`), taaki user ko neat messages dikhein.
- **Block 3 (`day09_github.py` — Crash-Proof GitHub Profile Checker):**
  1. **Planning:** Pehle 3 sawalon se design socha — wahin pakda gaya ki `if response.status_code == 200:` ko `except` ke *baad* nahi, `try:` ke *andar* rakhna hai.
  2. **Piece 1 (Core):** `404` bug (missing `/`), hidden `location.get` typo, `in None` (`TypeError`), aur missing 3rd `except` — sab solve karke Wi-Fi on (`octocat`) + Wi-Fi off dono tests pass kiye.
  3. **Piece 2 (Full App):** `show_history()` + `while True:` menu joda, `is` ko menu mein try karke `SyntaxWarning` firsthand dekha, aur saare 4 edge-case tests pass kiye (including apna smart test: Wi-Fi off pe *naya* username `dhairyasoni-tech` check karna!).

---

### 1. Hinglish Hinted Pseudocode (Rebuild Yaad Rakhne Ke Liye)
1. **Top setup:** `import requests` aur `history = []` (loop ke **bahar**, taaki RAM mein history har menu turn ke baad zinda rahe).
2. **`check_user()` function:**
   - `username` input lo aur base URL `"https://api.github.com/users/"` (end mein `/` mat bhoolna!) ke saath `+` karke `url` banao.
   - **`try:` block (jo bhi crash ho sakta hai + jis cheez ko `response` chahiye, sab yahin):**
     - `response = requests.get(url, timeout=5)`
     - `if response.status_code == 200:`
       - Sabse pehli line: `data = response.json()`
       - `name`, `bio`, `location` ko `data.get(...)` se nikaalo (`location.get` mat likhna!).
       - Teeno ko `if var is None:` se `"Not set"` banao (`is` with `s`, `in` nahi!).
       - Clean variables (`name`, `bio`, `location`) + `login`, `public_repos`, `followers` print karo.
       - Duplicate guard (`if username not in history:`) sirf `200` ke andar lagake `history.append(username)` karo.
     - `elif response.status_code == 404:` → `"User not found."`
     - `else:` → `"Error:", response.status_code`
   - **3 `except` blocks (specific upar, parent neeche):**
     - `requests.exceptions.Timeout` → `"Server took too long."`
     - `requests.exceptions.ConnectionError` → `"Check URL/Internet Connection"`
     - `requests.exceptions.RequestException as e` → `"Network Error:", e`
3. **`show_history()` function:**
   - `if len(history) == 0:` → `"No profiles searched yet."`
   - `else:` → `for username in history:` print karo.
4. **`while True:` menu (function ke bahar, `try/except` se alag):**
   - `choice` ko hamesha `==` se compare karo (`"1"`, `"2"`, `"3"`), `is` se nahi!

---

### 2. Core Concepts & Rules (Saare New Ideas, Analogies & Why Nots)

#### (a) `404` vs Real Network Crash (`if / elif / else` vs `try / except`)
- **Analogy:** Tum = program, URL = order, `requests` = delivery boy/app, GitHub server = kitchen, `response` = parcel.
  - **`404` (`if / elif / else`):** Delivery boy parcel sahi salamat laaya hai, bas label pe `404` (Not Found) likha hai. Koi crash nahi hua.
  - **Network crash (`try / except`):** Delivery bike hi raste mein ruk gayi (Wi-Fi band, galat address, server hung/down) — **koi parcel aaya hi nahi**, toh `status_code` check karne ka mauka hi nahi milta.
- **Why not sirf `if / else`?** Wi-Fi band hone pe `requests.get()` wahi line pe red crash dekar poora program maar deta hai; code `if` tak pahunchta hi nahi.

#### (b) `try / except` Flow & `timeout=` Parameter
- **`try:` ke andar:** Risky line (`requests.get(url, timeout=5)`) aur woh saari lines jo uske result (`response`) pe depend karti hain.
- **Skip rule:** Jaise hi `try:` ki kisi line pe crash hota hai, Python **turant** `try:` ki baaki saari lines skip karke matching `except:` pe kood jaata hai.
- **`timeout=5` kyun zaroori hai?** `requests` library mein **koi default timeout nahi hota**. Agar `timeout=` na do aur server freeze ho jaye, toh program bina ruke atka reh sakta hai. Normal apps mein usually `timeout=5` ya `timeout=10` rakhte hain. Test ke liye `timeout=0.001` (1 ms) diya toh healthy GitHub server bhi connect nahi ho paya.

#### (c) `requests.exceptions` Hierarchy — Umbrella vs Specific Buckets & Behind-the-Scenes `urllib3`
- **`requests` ka kaam:** Andar hi andar `requests` ek lower-level helper library **`urllib3`** use karta hai (jo asli network ka kaam karti hai). `urllib3` messy errors deta hai (`NameResolutionError`, `ConnectTimeoutError`). `requests` un sabko saaf buckets mein wrap kar deta hai:
  - **`requests.exceptions.Timeout`** ← wraps `ConnectTimeoutError` (server ne `timeout=` clock ke andar reply nahi diya; delivery boy wait karke laut aaya).
  - **`requests.exceptions.ConnectionError`** ← wraps `NameResolutionError` (server tak connect hi nahi hue — Wi-Fi off, fake URL, dead server; delivery boy ko restaurant mila hi nahi ya ghar se nikal hi nahi paya).
  - **`requests.exceptions.RequestException`** ← **Parent Umbrella / Family Surname** jo upar dono + baaki sab `requests` glitches pakad leta hai.
- **`as e` (Error ka nickname):** `except requests.exceptions.RequestException as e:` error message ko `e` variable mein daalta hai (jaise `import ... as r`). Debugging ke liye mast hai, end-user ke liye ganda (`HTTPSConnectionPool... 0x...`).
- **ORDER RULE (Bahut Important!):** Python `except` blocks **upar se neeche** check karta hai aur **pehle match pe ruk jaata hai**. Isliye:
  - Specific errors (`Timeout`, `ConnectionError`) **hamesha upar**.
  - Parent (`RequestException`) **sabse neeche**.
  - *(Agar parent upar rakh diya toh neeche wale neat messages dead code ban jayenge!)*

```python
try:
    response = requests.get(url, timeout=5)
    print("Status:", response.status_code)
except requests.exceptions.Timeout:
    print("Server took too long.")
except requests.exceptions.ConnectionError:
    print("Check URL/Internet Connection")
except requests.exceptions.RequestException as e:
    print("Network Error:", e)
```

#### (d) `try / except` ki Exact Placement (Function vs `while True:` vs After `except`)
- **`if response.status_code == 200:` kahan?** `try:` ke **andar**, `requests.get()` ke theek neeche.
  - *Why not `except` ke baad?* Agar Wi-Fi band hua aur `requests.get()` fail ho gaya, toh `response` variable kabhi banega hi nahi → `except` chalne ke baad Python neeche jaake `UnboundLocalError` se crash ho jayega.
- **`try / except` kahan?** `check_user()` function ke **andar** (sirf network call ke around), `while True:` ke **bahar nahi**.
  - *Why not `while True:` ke bahar?* Agar ek lookup pe Wi-Fi gira aur `try/except` bahar hua, toh poora loop toot jaata hai aur app band ho jaata hai (saari RAM `history` gayab). Andar rakhne se sirf ek lookup abort hota hai, menu zinda rehta hai aur purani `history` safe rehti hai.
- **`history.append(username)` kahan?** Sirf `if response.status_code == 200:` ke andar (jo khud `try:` ke andar hai), taaki `404` ya Wi-Fi off pe fake/failed username kabhi save na ho.
- **Note on design intent:** Menu zinda rakhna aur failed usernames na save karna **reliability aur user experience** ka matter hai (security ka nahi).

#### (e) The Big 3-Way Comparison: `is` vs `==` vs `in` (Aaj Ka Sabse Useful Table!)

| Operator | Kya Check Karta Hai | Kab Use Karein | Example | Trap / Warning |
| :--- | :--- | :--- | :--- | :--- |
| **`is`** / **`is not`** | **Identity** — kya RAM mein dono literally **ek hi object** hain? | `None` (standard Python habit: `is None`), kabhi-kabhi `True`/`False`. | `if bio is None:` | Strings/numbers pe mat lagao (`choice is "1"` gives `SyntaxWarning` — `input()` se bani lambi strings alag copy ho sakti hain aur `False` de sakti hain). |
| **`==`** / **`!=`** | **Value** — kya dono ki keemat/text barabar hai? | Strings, numbers, lists, dicts compare karne ke liye. | `if choice == "1":` `if status_code == 200:` | Single `=` mat likhna (`SyntaxError`). |
| **`in`** / **`not in`** | **Membership** — kya ye item kisi container (list/dict/string) ke andar hai? | List duplicates rokne ya dict keys check karne ke liye. | `if username not in history:` | `None` koi container nahi hai — `if name in None:` pe `TypeError` aata hai! |

- **Real-life analogy (`is` vs `==`):**
  - `==` = *"Kya in dono ₹100 notes ki value ₹100 hai?"* (Haan, alag-alag notes hon phir bhi).
  - `is` = *"Kya hum dono literally ek hi physical ₹100 note ki taraf ishara kar rahe hain?"*
  - Poori Python mein `None` ka sirf **ek hi single copy** hota hai RAM mein, isliye `is None` hamesha reliable hai.

---

### 3. Mera Complete Error & Slip Log (Blocks 1, 2 & 3 — Sab Ek Jagah!)

**(1) `"Network Problm "` string typo** *(Block 1 — `scratch_net.py` line 8)*
- **Kya hua:** `"Problem"` mein `e` chhoot gaya tha.
- **Fix:** Block 2 mein `"Network Problem "` kar diya.

**(2) Comment misunderstanding: DNS "not found" vs "no address found"** *(Block 1/2 — `scratch_net.py` line 3)*
- **Kya hua:** `api.githubb.com` pe comment likh diya `#NameResolutionError - DNS server not gound for githubB.` (typo `gound` + thoda off explanation).
- **Exact farak (correct fix):**
  - `api.githubb.com` (Wi-Fi ON): DNS server **mil gaya tha**, bas phonebook mein fake naam `api.githubb.com` ka koi address nahi tha.
  - `api.github.com` (Wi-Fi OFF): Laptop DNS server tak **pahunch hi nahi paya** (`getaddrinfo failed`).

**(3) `NameResolutionError` (`[Errno 11001] getaddrinfo failed`)** *(Blocks 1 & 2)*
- **Kya hua:** Do bilkul alag galtiyon (typo URL aur Wi-Fi off) pe ek hi error dikha.
- **Fix:** URL spelling aur internet dono check karo; code mein `requests.exceptions.ConnectionError` pakadta hai.

**(4) `ConnectTimeoutError` (`connect timeout=0.001`)** *(Block 2)*
- **Kya hua:** 1 millisecond mein GitHub server connect nahi ho paya.
- **Fix:** Normal timeout (`timeout=5`) rakho; code mein `requests.exceptions.Timeout` pakadta hai.

**(5) Planning error: `if response.status_code == 200:` ko `except` ke baad rakhna socha** *(Block 3 Plan)*
- **Kya hua:** Coding se pehle answer diya ki `status_code` check `except` blocks ke *baad* aayega.
- **Why wrong:** Wi-Fi off pe `requests.get()` fail → `response` variable banega hi nahi → `except` ke baad `if response.status_code` chalte hi `UnboundLocalError`.
- **Fix:** `if / elif / else` ko `try:` ke andar rakho.

**(6) Planning wording slips** *(Block 3 Plan)*
- `Exceptions.exception` likha tha → sahi naam: `requests.exceptions.RequestException`.
- "Menu should restart" bola → sahi idea: menu **continue** karega (restart nahi, warna `history` ud jayegi).
- "Security issue" bola → yeh **reliability / UX** issue hai.

**(7) `404` on real users (`dhairyasoni-tech`, `octocat`) — Missing `/` in URL** *(Block 3 Piece 1 — `day09_github.py` line 5)*
- **Kya hua:** `url = "https://api.github.com/users" + username` se URL ban gaya `"https://api.github.com/usersoctocat"` → GitHub ne `404` diya.
- **Fix:** End mein slash lagao: `"https://api.github.com/users/" + username`.

**(8) Hidden bug: `location = location.get("location")`** *(Block 3 Piece 1 — `day09_github.py` line 12)*
- **Kya hua:** `data.get("location")` ki jagah galti se `location.get(...)` likh diya.
- **Cool lesson:** Ye crash tab tak *chhupa raha* jab tak `404` fix nahi hua, kyunki Python kabhi `if 200:` block ke andar ghusa hi nahi tha! Bug fix karne se pehle kabhi assume mat karo ki unreached lines sahi hain.
- **Fix:** `location = data.get("location")`.

**(9) Missing 3rd `except` block** *(Block 3 Piece 1)*
- **Kya hua:** First pass mein `Timeout` aur `ConnectionError` likhe, par fallback `except requests.exceptions.RequestException as e:` chhoot gaya tha.
- **Fix:** Neeche `RequestException as e:` safety net add kiya.

**(10) `TypeError: argument of type 'NoneType' is not a container or iterable`** *(Block 3 Piece 1 — lines 13, 15, 17)*
- **Kya hua:** Claude ke note `is None` ko jaldi mein `in None` padh liya, aur `if name in None:` likh diya.
- **Fix:** `in` (with `n`) ko **`is`** (with `s`) kiya: `if name is None:`.

**(11) `SyntaxWarning: "is" with 'str' literal. Did you mean "=="?`** *(Block 3 Piece 2 — lines 48, 50, 52)*
- **Kya hua:** Menu mein `is` test karne ke liye `if choice is "1":`, `elif choice is "2":`, `elif choice is "3":` likh diya.
- **Why did it still work?** Python kuch chhoti (1-char) strings ko RAM mein reuse/recycle kar leta hai (interning), toh luck se chal gaya — par multi-char strings (`input()`) ke saath `is` fail ho sakta hai.
- **Fix:** Lines 48, 50, 52 pe `is` → `==` karo (`is None` lines 13/15/17 pe rehne do!).

**(12) Real sneaky bug STILL hiding in `day09_github.py` (Case sensitivity!)**
- **Kya hua:** Agar koi pehle `"octocat"` check kare aur phir `"Octocat"` (capital `O`): GitHub dono pe `200` dega (same profile), par Python dono ko **alag strings** samjhega → `history` mein dono save ho jayenge!
- **Future fix:** Ya toh `username.lower()` use karo, ya `history` mein `data.get("login")` store karo.

---

### 4. Saare Doubts, Questions, Predictions & Answers (Blocks 1, 2 & 3)

**(Q1) Claude ne Wi-Fi off karne ko nahi bola tha Block 1 mein — kya try karoon?**
- **Jawab:** Haan, par pehle URL ko wapas sahi `"https://api.github.com/users/octocat"` karo. Ek time pe ek hi cheez todo (isolate variables), warna pata nahi chalega ki error typo se aaya ya Wi-Fi se. Claude ne Wi-Fi off Block 2 ke liye bachaya tha taaki chat beech mein disconnect na ho.

**(Q2) Prediction — `api.githubb.com` pe `try` chalega ya `except`?**
- **Jawab:** `except` (sahi predict kiya!). `NameResolutionError` catch hua bina red crash ke.

**(Q3) Prediction — `timeout=0.001` pe same `NameResolutionError` aayega ya alag error?**
- **Jawab:** Alag error (`ConnectTimeoutError`) — sahi predict kiya! Aur dono ko ek hi `RequestException` ne pakad liya kyunki woh parent umbrella hai.

**(Q4) "You never told me about `Timeout` and `ConnectionError`!" (Fair callout)**
- **Jawab:** `Timeout` = connect/reply mein time limit khatam. `ConnectionError` = connect hi nahi ho paaye (Wi-Fi off, galat URL, dead server). `RequestException` = dono ka parent umbrella.

**(Q5) Terminal mein `NameResolutionError` aaya tha, toh `except` mein `NameError` ya `NameResolutionError` kyun nahi likha?**
- **Jawab:** Do alag cheezein:
  1. Python ka **`NameError`** internet error nahi hai — woh sirf tumhare apne variable name typo pe aata hai (`print(usernam)`).
  2. **`NameResolutionError`** aur **`ConnectTimeoutError`** neeche ki helper library **`urllib3`** ke errors hain. `requests` un messy errors ko wrap karke apne clean buckets (`ConnectionError` aur `Timeout`) mein daal deta hai.

**(Q6) Brain teaser — Agar `except requests.exceptions.RequestException as e:` ko sabse UPAR rakh dein toh kya hoga?**
- **Jawab:** Sahi guess kiya! Wahi sabse pehle saare errors pakad lega aur ganda messy `e` print hoga; neeche wale neat `Timeout` aur `ConnectionError` messages kabhi chalenge hi nahi.

**(Q7) Planning Q1–Q3 (`status_code` kahan, `history`/`while True` kya karein, `except` order kya)?**
- **Jawab:** `status_code` `try:` ke **andar** (warna `UnboundLocalError`), failed username save nahi hoga aur loop chalta rahega (UX/reliability), aur order: `Timeout` → `ConnectionError` → `RequestException`.

**(Q8) "Why is the status code 404?" (Jab real usernames `dhairyasoni-tech` aur `octocat` dale)**
- **Jawab:** Base URL mein trailing `/` miss hone se `"https://api.github.com/usersoctocat"` ban gaya tha.

**(Q9) "Claude told me `in` is more standard with `None`!"**
- **Jawab:** Screenshot zoom karke dekha toh Claude ne **`is None`** (`s`) likha tha, **`in None`** (`n`) nahi! `is` = RAM identity (`None` ke liye), `in` = container membership (list/dict/str ke liye). *(Side note: aise 1-letter typos / missing `/` senior devs se bhi hote hain — inpe embarrass hone ki zaroorat nahi!)*

**(Q10) `choice is "1"` ne `SyntaxWarning` kyun diya aur warning ke bawajood chala kyun?**
- **Jawab:** Kyunki `is` identity check karta hai, value nahi. Chhoti 1-character strings ko Python memory mein recycle kar leta hai isliye `"1"` luck se match ho gaya — par real strings/inputs ke liye hamesha `==` use karo, `is` sirf `None` (ya `True`/`False`) ke liye.

**(Q11) "What are some sneaky ways those 4 Block-3 tests could go wrong, and what's in my code holding it together?"**
- **Test 1 — Empty history message:**
  - *Sneaky break:* `if len(history) == 0:` bhool jao (blank screen), ya `history = []` ko `while True:` ke andar rakh do (har turn pe history clear!).
  - *Holding it together:* Top pe `history = []` + lines 38–39 pe `len(history) == 0`.
- **Test 2 — Duplicate username appears once:**
  - *Sneaky break:* Guard bhool jao; ya **`"octocat"` vs `"Octocat"`** (abhi bhi code mein real sneaky gap hai!).
  - *Holding it together:* `if username not in history:` strictly `200` ke andar.
- **Test 3 — Wi-Fi off: clean error, menu alive, old history intact, failed user NOT saved:**
  - *Sneaky break:* `try/except` ko `while True:` ke bahar rakhna (ek drop mein app band), `if 200` ko `except` ke baad rakhna (`UnboundLocalError`), ya `append` ko `requests.get()` se pehle rakhna.
  - *Holding it together:* `try/except` `check_user()` ke andar + `if 200` & `append` `try:` ke andar. *(Bonus win: Wi-Fi off pe **naya** username `dhairyasoni-tech` test kiya, sirf `octocat` nahi — isse actually prove hua ki `try/except` ne append roka, `not in` ne nahi!)*
- **Test 4 — Fake username (`404`): `"User not found."`, NOT saved:**
  - *Sneaky break:* `history.append()` ko `if 200:` ke bahar un-indent kar dena, ya base URL mein `/` miss karna (sab `404`!).
  - *Holding it together:* `elif response.status_code == 404:` + `append` strictly `200` ke andar.
### 6. Block 4 Addition (`day09_rebuild.py` — Case-Sensitive Duplicate Fix)

**(a) `history` mein `username` ki jagah `login = data.get("login")` store karna**
- **Kya karta hai:** User ne jo bhi capitalization type ki ho (`"Octocat"`, `"OCTOCAT"`, `"octocat"`), GitHub API ka canonical `login` (`"octocat"`) check aur append karta hai.
- **Kab use karein:** Jab API khud case-insensitive lookup kare, par tumhari local Python list (`history`) `"Octocat"` aur `"octocat"` ko alag strings maan rahi ho.
- **Aisa hi kyun (why not raw `username`):** Raw `username` se `"octocat"` aur `"Octocat"` dono save ho sakte hain. `data.get("login")` se API se aaya hua exact normalized naam save hota hai — aur `.lower()` alag se lagane ki zaroorat nahi padti (GitHub usernames ke liye).
- **Dhyan rakhein:**
  - Variable naam lowercase `login` rakho (`Login` nahi — standard Python convention).
  - `data.get("name")` jaisi optional fields ko **pehle variable mein nikaalo aur `is None` se clean karo**, seedha `print("Name:", data.get("name"))` mat karo (warna `None` dikhega). `login` generally missing nahi hota real accounts mein, phir bhi `.get("login")` safe habit hai.
- **Syntax:**
```python
login = data.get("login")
print("Login:", login)
if login not in history:
    history.append(login)
```
- **Example:** Pehle `"octocat"`, phir `"Octocat"` search kiya → `history` mein `"octocat"` sirf **ek baar** save hua.
---
# Day 9 Variation Notes — Persistent GitHub History (`github_history.json`)

## 1. Every Question You Asked (With Code)

### Q1: "Load once at start, and save right after changes right below functions?"
- **Why:** Loading once at startup keeps the script from re-reading the file on every menu press. Saving *inside* each function that changes `history` (not loose beneath `def`) ensures edits hit disk right away and won't be lost if the terminal closes.
- **Wrong placement (loose beneath `def` runs only once at startup, before the menu opens):**
```python
def search_profile():
    ...
    history.append(profile)

save_history()   # WRONG — runs once when the file loads, NOT after each search
```
- **Right placement (indented *inside* the function, right after `history` changes):**
```python
if found == False:
    history.append(profile)
    save_history()   # RIGHT — runs every time a NEW profile is added

def clear_history():
    history.clear()
    save_history()   # RIGHT — runs every time history is wiped
```

### Q2: "Have I encountered `JSONDecodeError` before? Why didn't I use both `except`s in Day 5 / Day 6?"
- In `day05_contacts.py` and `day06_expenses.py`, you used `except FileNotFoundError:` (falling back to `{}` or `[]`), not `except json.JSONDecodeError:`.
- When a file was empty or broken on Day 5, you hit `JSONDecodeError` and fixed it manually by deleting or repairing the file. Now the code itself handles a missing, blank, or corrupted `github_history.json` without crashing.
- **How the two `except` blocks split the job:**
```python
try:
    with open("github_history.json", "r") as f:   # fails with FileNotFoundError if file doesn't exist
        history = json.load(f)                     # fails with JSONDecodeError if blank or "{{{abc"
except FileNotFoundError:
    history = []
except json.JSONDecodeError:
    history = []
```
- **Optional shorthand when both errors run the exact same fallback:**
```python
except (FileNotFoundError, json.JSONDecodeError):
    history = []
```

### Q3: "Why is Pylance saying `Expected ':'` when my code looks completely fine?"
- Your indentation was fine at column 1; Pylance flagged line 5 col 16 (`Expected ":"`) and a cascade warning on line 6 col 29 (`"f" is not defined`) on valid Python 3.14.7 code.
- **When Pylance disagrees with valid-looking code:** run the script in the terminal first. Python itself is the real judge—if it runs with no `SyntaxError`, it's likely a Pylance glitch (fix via `Ctrl + Shift + P` -> `Python: Restart Language Server`).
- **If Python itself throws a `SyntaxError`:** there's likely an invisible stray character on that line—delete the line and retype it by hand.

### Q4: "If it runs, what do I have to do to test startup loading?"
- Pressing `2` three times in **one** run only reads `history` in RAM three times; it does **not** re-run the startup `try/except` block.
- Run **3 separate launches** (quit and re-run each time):
  1. **Junk file** (`{{{abc` in `github_history.json`) -> run -> press `2` -> quit
  2. **Blank file** (empty `github_history.json`, saved) -> run -> press `2` -> quit
  3. **Missing file** (delete `github_history.json`) -> run -> press `2` -> quit
- All three should print `No user profiles searched yet.` with no crash.

### Q5: "Isn't `data` already a dictionary? Why make a new `profile` dictionary?"
- Yes, `data = response.json()` is already a dictionary—but it typically holds dozens of extra GitHub API fields you don't use (IDs, avatar URLs, timestamps) and raw `None` values (which JSON saves as `null`).
- Packing your 4 cleaned variables into `profile` keeps `github_history.json` small and stores `"Not set"` directly so `show_history()` doesn't have to re-check `is None` every time.
```python
# Raw `data` -> bulky + still has None ("null" in JSON)
# data = {"login": "dhairyasoni-tech", "id": ..., "avatar_url": ..., "name": None, ...}

# Cleaned variables -> small + ready to save and print
profile = {"Name": name, "Bio": bio, "Location": location, "Login": login}
# saves as: {"Name": "Not set", "Bio": "Not set", "Location": "Not set", "Login": "dhairyasoni-tech"}
```

### Q6: "What is `found = False` / `break` doing, and where does it go?"
- **When to use it:** Whenever you need to check *every* item in a list of dictionaries before deciding to append a new one (especially when the list might start empty).
- **Where it goes:** Inside `search_profile()` under `if response.status_code == 200:`, right *after* creating `profile` and *before* your `print(...)` lines.
```python
found = False                              # 1. Start assuming "not in history yet"

for profile_item in history:               # 2. Check every saved dict one by one
    if profile_item["Login"] == login:     #    Does this saved dict match the new login?
        found = True                       #    Yes -> flip the flag to True
        break                              #    Stop checking the rest of the list

if found == False:                         # 3. AFTER the loop ends, check the flag
    history.append(profile)                #    Still False -> add the new dict
    save_history()                         #    Save updated list to github_history.json
```
- *(Shortcut: `if not found:` means the exact same thing as `if found == False:`.)*

### Q7: "What list method empties a list inside a function (instead of `del history`)?"
- **Use `history.clear()`.** See why the other two break inside a function:
```python
# 1. BROKEN — tries to delete the variable name itself -> UnboundLocalError
def clear_history():
    del history

# 2. BROKEN — creates a NEW local list named `history`, leaves global `history` full
def clear_history():
    history = []

# 3. RIGHT — empties the REAL global list in place, then overwrites the JSON file with []
def clear_history():
    history.clear()
    save_history()
    print("History cleared.")
```

---

## 2. Core Concepts — Why, When, and How

### Concept A: `FileNotFoundError` vs. `json.JSONDecodeError`
- **Why:** Opening a file and reading JSON are two separate steps that fail for two separate reasons.
- **When:** Any time a script loads saved state from a `.json` file at startup.
- **How:**
```python
try:
    with open("github_history.json", "r") as f:   # Step 1: file must exist
        history = json.load(f)                     # Step 2: text must be valid JSON
except FileNotFoundError:                          # catches Step 1 failure
    history = []
except json.JSONDecodeError:                       # catches Step 2 failure (empty or broken)
    history = []
```

### Concept B: Clean Data *Before* Packing Into a Dictionary
- **Why:** Python executes top to bottom and copies the *current* value of each variable when building a dictionary. Changing `name` later does not change an already-built `profile` dict.
- **When:** Any time you sanitize API/user data (`None` -> `"Not set"`, `.strip()`, `.lower()`) before saving it.
- **How:**
```python
# WRONG — profile captures raw None values before the if-checks run
profile = {"Name": name, "Bio": bio, "Location": location, "Login": login}
if name is None:
    name = "Not set"      # only updates `name`, NOT profile["Name"]

# RIGHT — sanitize first, build dict second
if name is None:
    name = "Not set"
if bio is None:
    bio = "Not set"
if location is None:
    location = "Not set"
profile = {"Name": name, "Bio": bio, "Location": location, "Login": login}
```

### Concept C: Match Dictionary Key Casing Exactly
- **Why:** Python dictionary keys are case-sensitive (`"Name"` and `"name"` are treated as different keys). A mismatch raises `KeyError` when reading the dict back.
- **When:** Whenever one function *writes* keys (`search_profile()`) and another function *reads* them (`show_history()`).
- **How:**
```python
# Writer (search_profile)
profile = {"Name": name, "Bio": bio, "Location": location, "Login": login}

# Reader (show_history) — exact same capitalized keys
print("Name->", profile["Name"], "\nLogin->", profile["Login"], "\nBio->", profile["Bio"], "\nLocation->", profile["Location"])
```

### Concept D: Separate Loop Variable Name (Don't Shadow `profile`)
- **Why:** `for profile in history:` overwrites your brand-new `profile` dict with each old saved dict from `history`. On your 2nd unique user, `history.append(profile)` would append the *old* user again instead of the new one.
- **When:** Anytime you loop through a list of dicts while holding a new dict of the same type.
- **How:**
```python
# WRONG — overwrites profile["Login"] on every iteration
for profile["Login"] in history:
    ...

# STILL WRONG — replaces the whole `profile` dict with saved items once history isn't empty
for profile in history:
    if profile["Login"] == login:
        ...

# RIGHT — separate name (`profile_item`) keeps your new `profile` safe
for profile_item in history:
    if profile_item["Login"] == login:
        found = True
        break
```

### Concept E: How Indentation Controls *When* `save_history()` Runs
- **Why:** A line indented *under* `if found == False:` only runs when a new user is added. At the same indent as `if`, it runs even on duplicate searches (unnecessary disk write).
- **How:**
```python
# WRONG — unindented; rewrites github_history.json even on duplicates
if found == False:
    history.append(profile)
save_history()

# RIGHT — indented inside the if-block; writes ONLY when history actually changed
if found == False:
    history.append(profile)
    save_history()
```

### Concept F: Why `octocat` and `Octocat` Didn't Duplicate
- Even without `.lower()`, searching `Octocat` didn't add a duplicate because GitHub's API returned `"login": "octocat"` (already lowercase) for both inputs. So `profile_item["Login"] == login` compared `"octocat" == "octocat"` -> `True`.
- **Good habit later:** if an API or user input isn't normalized, compare with `.lower()` on both sides: `profile_item["Login"].lower() == login.lower()`.

### Concept G: `in` Only Checks Direct List Items (Not Dict Fields)
- **Why:** In Day 9, `history` held plain strings (`["octocat"]`), so `if login not in history:` worked. Once `history` holds only dictionaries (`[{"Login": "octocat", ...}]`), `"octocat" not in history` evaluates to `True` because a string doesn't equal a dictionary.
- That's why the leftover Day 9 lines (`if login not in history: history.append(login)`) had to be removed/commented out—they would mix plain strings into your list of dicts and crash `show_history()` on `profile["Name"]`.

---

## 3. Step-by-Step Trace (How the Loop Actually Runs)

```python
found = False
for profile_item in history:
    if profile_item["Login"] == login:
        found = True
        break
if found == False:
    history.append(profile)
    save_history()
```

- **Run 1 — Search `octocat` (`history` is `[]`):**
  - `found` starts `False`.
  - `for profile_item in []:` runs **0 times** (skips straight past).
  - `if found == False:` is `True` -> appends `octocat` dict -> saves `[{"Login": "octocat", ...}]`.
- **Run 2 — Search `Octocat` (`history` has `[octocat_dict]`):**
  - API returns `login = "octocat"`. `found` starts `False`.
  - Loop item 1: `profile_item` is `octocat_dict`. `"octocat" == "octocat"` is `True` -> `found = True` -> `break` exits loop.
  - `if found == False:` is `False` -> **skips** append and save. No duplicate.
- **Run 3 — Search `dhairyasoni-tech` (`history` has `[octocat_dict]`):**
  - API returns `login = "dhairyasoni-tech"`. `found` starts `False`.
  - Loop item 1: `profile_item` is `octocat_dict`. `"octocat" == "dhairyasoni-tech"` is `False`. Loop ends.
  - `if found == False:` is `True` -> appends `profile` (untouched because we used `profile_item`!) -> saves both dicts.

---

## 4. Every Bug You Hit & Fixed in `day09_rebuild.py`

| Bug | What was written | Why it broke | Fix |
| :--- | :--- | :--- | :--- |
| Filename typo | `"github_hisoty.json"` | Saved to a different file than line 5 read | `"github_history.json"` |
| Missing JSON error | Only `except FileNotFoundError:` | Empty/corrupt file crashed `json.load(f)` | Added `except json.JSONDecodeError:` |
| `profile` too early | Built before `if ... is None:` | Saved raw `None` (`null` in JSON) | Moved below `"Not set"` checks |
| Key-case mismatch | `"Name"` written, `"name"` read | Would raise `KeyError` in `show_history()` | Matched all 4 keys as `"Name"`, `"Bio"`, `"Location"`, `"Login"` |
| Bad duplicate loop | `for profile["Login"] in history:` + append string | Overwrote new key; skipped 1st item on empty list; appended string | `found = False` + `for profile_item in history:` + `break` + decide after loop |
| Leftover Day 9 lines | `if login not in history: history.append(login)` | Would push raw string into list of dicts | Commented out / delete |
| Save before append | `save_history()` on line 24 | Wrote old list before new user was added | Moved beneath `history.append(profile)` |
| Loop overwrote `profile` | `for profile in history:` | Replaced new dict with old saved dict | Renamed to `profile_item` |
| Save outside `if` | `save_history()` lined up with `if found == False:` | Rewrites file even on duplicate searches | Indent once inside `if found == False:` |
| `del history` | `del history` in `clear_history()` | `UnboundLocalError` + didn't clear file | `history.clear()` + `save_history()` |
| Print typos | `"Histroy cleared"` and `"\n Login->"` | Visual typos | `"History cleared."` and `"\nLogin->"` |

---

## Day 9 Variation: Saved GitHub History (github_history.json) [ REBUILD ]

### Is program ne kya kiya
GitHub profile checker ab har profile ko `github_history.json` mein save karta hai, taaki program band karke dobara kholne pe bhi history wapas mile.

### Pura skeleton (padhte hi yaad aaye)
```python
import requests, json

try:
    with open("github_history.json", "r") as f:
        history = json.load(f)          # file hai aur theek hai
except FileNotFoundError:
    history = []                        # file hai hi nahi
except json.JSONDecodeError:
    history = []                        # file hai par khaali ya kharab

def save_history():
    with open("github_history.json", "w") as f:
        json.dump(history, f)
```

### (a) Dictionary tab banao jab values saaf ho chuki ho
- **Kya karta hai:** `profile = {"Name": name}` likhte hi Python `name` ki *abhi ki* value ki copy dictionary mein rakh deta hai.
- **Kab use karein:** jab None ko "Not set" mein badalna ho, toh pehle badlo, PHIR dictionary banao.
- **Aisa hi kyun:** dictionary pehle bana li toh usme `None` (file mein `null`) save ho jaata hai. Baad mein `name = "Not set"` likhne se dictionary nahi badalti, sirf variable badalta hai (sticky note vs notebook).
- **Dhyan rakhein:** order upar se neeche: data.get() -> None cleanup -> profile = {...}.
```python
name = None
if name is None:
    name = "Not set"            # pehle saaf karo
profile = {"Name": name}        # phir banao -> {'Name': 'Not set'}
```

### (b) found + break pattern (duplicate rokna)
- **Kya karta hai:** `for` loop saare saved profiles dekhta hai. Mil jaaye toh `found = True` aur `break`. Loop ke BAAD decide hota hai: `found` abhi bhi False ho tabhi append.
- **Kab use karein:** jab list mein ek cheez sirf ek baar rakhni ho.
- **Aisa hi kyun / Why not `if profile not in history`:** history mein poore dictionaries hain. `not in` poora dictionary compare karta hai, aur ek field bhi alag (jaise bio badal gayi) toh alag maan leta hai. Hume sirf "Login" same hai ya nahi dekhna hai, isliye loop mein `profile_item["Login"]` compare karte hain.
- **Dhyan rakhein:** `found = False` loop se PEHLE. `append` loop ke BAHAR. Loop ke andar append kiya toh har non-matching profile pe ek baar add ho jaayega, aur khaali history pe loop chalega hi nahi.
```python
found = False
for profile_item in history:
    if profile_item["Login"] == login:
        found = True
        break
if found == False:
    history.append(profile)
    save_history()
```

### (c) Loop variable ka naam alag rakho
- **Kya karta hai:** `for X in list:` har round mein X ko overwrite karta hai.
- **Aisa hi kyun:** `for profile in history:` likha toh nayi `profile` dictionary loop ke baad purani saved dictionary ban jaati hai, aur galat profile append hota hai.
- **Dhyan rakhein:** loop ke liye naya naam (`profile_item`). Jo naam kahin aur kaam mein hai, wo loop ka naam mat banao.
```python
total = 100
for total in [5, 10]:
    pass
print(total)       # 10, purani 100 gayab
```

### (d) save_history() ki indentation
- **Kya karta hai:** `if found == False:` ke andar wali lines sirf naye user pe chalti hain.
- **Aisa hi kyun:** `save_history()` ek level baayein gaya toh har search pe file dobara likhi jaati hai, chahe kuch badla ho ya nahi.
- **Dhyan rakhein:** save tab karo jab kuch change hua ho.

### (e) .clear() vs del vs = []
- **Kya karta hai:** `history.clear()` wahi list khaali karta hai.
- **Aisa hi kyun:** function ke andar `history = []` ek NAYI local list banata hai, aur `del history` local naam ko delete karne ki koshish karta hai (UnboundLocalError).
- **Dhyan rakhein:** `.clear()` ke baad `save_history()` zaroor, warna file mein purani profiles reh jaati hain. File ke top level pe (jaise except ke andar) `history = []` hi likhna hai, kyunki list abhi bani hi nahi.
```python
def clear_history():
    history.clear()
    save_history()
    print("History is cleared.")
```

### (f) Do alag errors, do alag lines se
- **FileNotFoundError:** `open()` se, jab file exist hi nahi karti.
- **json.JSONDecodeError:** `json.load(f)` se, jab file hai par khaali ya kharab (jaise `{{{abc`).
- **Dhyan rakhein:** load program ke shuru mein sirf EK baar chalta hai. Har test ko alag launch karo.

### (g) Sirf kaam ki fields kyun save karte hain
- `data` mein 33 fields hain (ids, urls, timestamps). Humne sirf 4 key wali nayi dictionary (`Login`, `Name`, `Bio`, `Location`) banai, taaki file chhoti aur saaf rahe.
- `Octocat` aur `octocat` duplicate nahi banate, kyunki `login` GitHub ke reply se aata hai, jo hamesha asli lowercase naam bhejta hai, tumhare type kiye hue se nahi.

### (h) Git: kaun si files push karni hain
- `git add .` se local `github_history.json` bhi chali jaati hai.
- Sahi: `git add day09_variation_rebuild.py notes_WEEK2.md wins.md`

### Error log (is variation ke)
1. **NameError (top level pe `history.clear()`):** `json.load` crash hua toh `history` bana hi nahi. Fix: except ke andar `history = []`.
2. **KeyError (`"login"` vs `"Login"`):** dictionary mein key bade L se likhi, loop mein chhote l se padhi. Fix: dono jagah same.
3. **UnboundLocalError (`del history` function ke andar).** Fix: `history.clear()`.
4. **Galat profile append hona (`for profile in history`).** Fix: loop ka naam `profile_item`.
5. **Pylance ka false `Expected ":"` error:** program chalta tha. Terminal ka result sahi maano, editor ka warning nahi.

### Sawal-jawab
- **`data` toh pehle se dictionary hai, phir nayi kyun banayi?** Kyunki `data` mein bahut faltu fields hain, aur uske None "Not set" nahi hue. Nayi dictionary chhoti aur saaf hai.
- **`if profile not in history` kyun nahi?** Poore dictionary ko compare karta hai, sirf login ko nahi.
- **Append mein kya jaata hai?** Poori nayi `profile` dictionary, loop ke baad, sirf jab `found` False ho.
- **Test ko ek hi run mein kyun nahi, alag launch kyun?** Kyunki load shuru mein ek baar chalta hai.

### Day 9 — Pseudocode / Program Plan (Crash-Proof GitHub Checker + Persistent History)

1. STARTUP (Load saved history from `github_history.json`)
   - TRY opening and loading `github_history.json` into `history` (list of dicts)
   - EXCEPT file missing or broken JSON:
       - Start with empty list `history = []`

2. HELPER: SAVE HISTORY
   - Open `github_history.json` in write mode and dump `history` list to disk

3. MAIN LOOP (`while True`)
   - Show menu: (1) Search GitHub user, (2) View history, (3) Clear history, (4) Quit
   - Ask for `choice`

   - IF choice == Search:
       - Ask for `username`
       - TRY `requests.get(url, timeout=...)`
       - EXCEPT network / timeout error (`requests.exceptions.RequestException`):
           - Print friendly network error message and continue loop (no crash)
       - Check `status_code` (200 = ok, 404 = not found, else = error)
       - Extract 4-key profile dict using `.get()`, turning `None` into `"Not set"`
       - Print profile
       - IF username not already in `history` (prevent duplicates):
           - Append profile dict to `history`
           - Save `history` to `github_history.json`

   - ELIF choice == View history:
       - IF `history` is empty -> print `"No history yet"`
       - ELSE -> loop over `history` and print each saved profile

   - ELIF choice == Clear history:
       - Set `history = []` and save empty list to `github_history.json`

   - ELIF choice == Quit:
       - `break` out of loop

## Day 10 — Block 1: Seeing What Changed (`git status`, `git diff`, `git log --oneline`)

### (a) `git status` (ek nazar mein folder ki halat)
- **Kya karta hai:** Read-only command hai jo batata hai abhi kis branch par ho, local aur GitHub sync hain ya nahi, aur kaun si files untracked, modified, ya staged hain.
- **Kab use karein:** Koi bhi Git command chalane se pehle aur baad mein — jitni baar chaaho safe hai kyunki yeh kuch change ya delete nahi karta.
- **Aisa hi kyun:** Bina dekhe `git add` ya `git commit` karne se galti se galat ya local data files (jaise `contacts.json`) commit ho sakti hain. File Explorer se sirf files dikhti hain, yeh nahi pata chalta ki Git unhe track kar raha hai ya nahi.
- **Dhyan rakhein:**
  - `working tree` = abhi tumhare folder mein rakhi asli files.
  - `origin` = GitHub repo URL ka nickname; `origin/main` = GitHub wali `main` branch.
  - `master` vs `main` = naye local repo mein Git kabhi-kabhi `master` banata hai, `python-daily` mein `main` hai.
  - `Untracked files` (red) = nayi file jise Git ne pehle kabhi save nahi kiya.
  - `modified:` (red) = pehle commit ho chuki file jo ab badal gayi hai, par stage nahi hui (`Changes not staged for commit`).
  - VS Code ka bottom-left branch label aur Explorer us folder ko dikhate hain jo VS Code window mein khula hai, terminal mein `cd` karne se wo nahi badalte.
- **Syntax:**
```
git status
```
- **Example:**
```
PS C:\Users\HP\Documents\git-practice> git status
On branch master
Changes not staged for commit:
        modified:   app.py
```

### (b) `git diff` (line-by-line kya badla)
- **Kya karta hai:** Read-only command hai jo tracked files ke andar purane (staged/committed) aur abhi wale version ka line-by-line farq dikhata hai.
- **Kab use karein:** `git add` ya `git commit` se pehle, check karne ke liye ki sirf sahi lines badli hain (koi typo ya galti se chhoda hua test code toh nahi).
- **Aisa hi kyun:** `git status` sirf file ka naam batata hai (`modified: app.py`), andar kya badla yeh nahi batata.
- **Dhyan rakhein:**
  - `git diff` sirf TRACKED files ke changes dikhata hai. Nayi untracked file (jaise galti se bani `add.py`) par blank output aata hai.
  - `a/` = purana version, `b/` = naya version (asli folders nahi hote, sirf labels hain).
  - `index b376c99..8abcb7d 100644` = purane aur naye file content ke short IDs; `100644` matlab normal file.
  - `---` = purani file ki lines (`-` se hatayi gayi), `+++` = nayi file ki lines (`+` se jodi gayi).
  - `@@ -1 +1,2 @@` = purane version mein line 1 se 1 line thi; naye version mein line 1 se 2 lines hain.
  - Shuru mein space = unchanged line (context ke liye). Shuru mein `+` (green) = nayi added line.
- **Syntax:**
```
git diff
```
- **Example:**
```
PS C:\Users\HP\Documents\git-practice> git diff
@@ -1 +1,2 @@
 print('hello')
+print('world')
```

### (c) `git log --oneline` (purane commits ki short list)
- **Kya karta hai:** Purane saved snapshots (commits) ko ek-ek chhoti line mein list karta hai: short commit ID + commit message.
- **Kab use karein:** Yeh dekhne ke liye ki ab tak kaun se commits save hue hain aur tumhara latest commit kya hai.
- **Aisa hi kyun:** Sirf `git log` likhne par har commit ke liye lamba detail block (author, date, poori ID) aata hai; `--oneline` se poori history jaldi padh sakte ho.
- **Dhyan rakhein:**
  - `root-commit` (commit message output mein) = repo ka sabse pehla commit.
  - `0115492` jaisa 7-character code = us commit ka unique short ID.
  - `HEAD -> master` = `HEAD` tumhari current position pointer hai, jo abhi `master` branch ke latest commit par hai.
  - Git koi message khud nahi banata — wahi exact text dikhta hai jo tumne `-m "..."` mein diya tha.
  - Silence in `git add` = koi error nahi, command chal gayi.
- **Syntax:**
```
git log --oneline
```
- **Example:**
```
PS C:\Users\HP\Documents\git-practice> git log --oneline
0115492 (HEAD -> master) Add app.py
```

### (d) Basic Terminal / PowerShell Helpers (aaj jo use hue)
- **Kya karta hai:** Files aur folders ko terminal se move, create, edit aur delete karne ke commands.
- **Kab use karein:** Practice folders banane ya chhoti test files turant edit karne ke liye.
- **Aisa hi kyun:** Older Windows PowerShell mein `echo >` se kabhi-kabhi UTF-16 encoding ban jaati hai jo `git diff` ko confuse karti hai; `Set-Content` aur `Add-Content` safe hain.
- **Dhyan rakhein:** `Remove-Item` file ko Seedha permanently delete karta hai (Recycle Bin mein nahi bhejta). `PS` = PowerShell prompt, `d-----` = folder (directory).
- **Syntax & Example:**
```
cd C:\Users\HP\Documents      # folder badlo (change directory)
mkdir git-practice            # naya folder banao (make directory)
cd git-practice               # uske andar jao
git init                      # hidden .git folder banao (repo shuru karo)
Set-Content app.py "print('hello')"    # nayi file banao ya poori replace karo
Add-Content app.py "print('world')"    # existing file ke end mein line jodo (na ho toh bana dega)
Remove-Item add.py            # file permanently delete karo
```

### Cheat Sheet (Block 1)
- `git init` -> current folder ko Git repo banao (hidden `.git` folder banta hai)
- `git status` -> folder ki current state (untracked / modified / staged / clean)
- `git diff` -> tracked files ke unstaged line-by-line changes
- `git log --oneline` -> past commits, ek line per commit (ID + message)
- `cd <path>` -> folder change karo
- `mkdir <name>` -> naya folder banao
- `Set-Content <file> "<text>"` -> file banao / replace karo
- `Add-Content <file> "<text>"` -> file ke end mein line add karo
- `Remove-Item <file>` -> file delete karo (permanent)

### Error Log (Block 1)
1. `fatal: not a git repository (or any of the parent directories): .git`
   - Kab aaya: `git-practice` mein `git init` chalane se pehle `git status` chalaya.
   - Kyun: Is folder ya iske kisi bhi parent folder (`Documents`, `HP`, `Users`, `C:\`) mein `.git` folder nahi mila.
   - Fix: Sahi repo folder mein `cd` karo, ya naya repo banana ho toh `git init` chalao.
2. `git diff` blank aaya (`add.py` typo)
   - Kab aaya: `app.py` ki jagah galti se `Add-Content add.py "print('world')"` chalaya.
   - Kyun: `add.py` nayi untracked file ban gayi; `git diff` sirf tracked files check karta hai aur `app.py` change hi nahi hui thi.
   - Fix: `Remove-Item add.py`, phir sahi file `app.py` mein `Add-Content` chalao.

### Questions to Ask / Self-Check
- Agar `git status` mein `fatal: not a git repository` aaye, toh pehle kya check karoge?
- `Untracked` aur `modified` mein kya farq hai?
- Agar kisi nayi untracked file mein 10 lines likh di hain, toh `git diff` kya print karega?
- `@@ -1 +1,2 @@` mein `-1` aur `+1,2` ka kya matlab hai?

## Day 10 — Block 2: Staging, Commit Messages & Safe Undo

### (a) `git add <file>` vs `git add .` (kya box mein jaayega)
- **Kya karta hai:** Working folder se files ko staging area (open shipping box) mein daalta hai taaki wo agle commit mein save hon.
- **Kab use karein:** Jab sirf specific files commit karni hon (`git add <file>`). Jab sach mein folder ki saari changed files ek hi commit mein jaani hon, tabhi `git add .` (dot `.` = current folder aur uske andar sab kuch).
- **Aisa hi kyun:** `git add .` har cheez ko bina puche stage kar deta hai — isse local data files (`contacts.json`, `github_history.json`) ya API keys (`.env`) galti se GitHub par push ho jaati hain.
- **Dhyan rakhein:**
  - 3 jagah hoti hain: working folder (desk) -> staging area (open box) -> commit (sealed & labeled box).
  - `git status` color rule: **Red** = stage nahi hua (`Untracked` ya `Changes not staged for commit`). **Green** = staged (`Changes to be committed`). **List se gayab** = commit ho chuka.
  - `Untracked` matlab Git ne is file ko pehle kabhi commit nahi kiya (yeh sirf "uncommitted" ka matlab nahi hota). Normal files tumhare working folder mein rehti hain, hidden `.git` folder mein nahi.
- **Syntax:**
```
git add <filename>
git add .
```
- **Example:**
```
Set-Content notes.txt "todo: test later"
git add app.py
git status
# Changes to be committed:
#         modified:   app.py        (green — box ke andar)
# Untracked files:
#         notes.txt                 (red — box ke bahar)
```

### (b) Commit Messages (present tense aur clear label)
- **Kya karta hai:** Staging box mein jo files hain unhe ek snapshot ID aur text label ke saath permanently save karta hai.
- **Kab use karein:** Har commit ke saath (`git commit -m "..."`). Alag-alag kaam ke liye alag-alag commits banao.
- **Aisa hi kyun:** Weak messages (`"updates"`, `"changed app.py"`) se baad mein `git log --oneline` padhkar kuch samajh nahi aata. Present tense message is sentence ko poora karta hai: *"This commit will ___"*.
- **Dhyan rakhein:**
  - Git tumhari files padhkar message check **nahi** karta — `-m` mein jo bhi type karoge wahi blindly save ho jaayega. Commit se pehle hamesha `git status` mein green files check karo.
  - `git log --oneline` mein sabse naya commit sabse **upar** aata hai, aur `(HEAD -> master)` sirf latest commit par rehta hai (purane commits par nahi).
  - `create mode 100644 <file>` = nayi normal file Git history mein pehli baar save hui.
- **Syntax:**
```
git commit -m "<present-tense summary>"
```
- **Example:**
```
# Weak:
git commit -m "updates"
git commit -m "changed app.py"

# Clear:
git add notes.txt
git commit -m "Add sample todo list text"
git log --oneline
# 869bb74 (HEAD -> master) Add sample todo list text
# aff442e make todo list text file
# 0115492 Add app.py
```

### (c) `git restore <file>` (galtiyan discard karna)
- **Kya karta hai:** Kisi tracked file mein pichhle staged/committed version ke baad jo bhi edits hue hain, unhe hata kar file ko purane clean state par wapas le aata hai.
- **Kab use karein:** Jab experiment karte hue file kharab ho jaaye aur tumhe last saved version wapas chahiye.
- **Aisa hi kyun:** Haath se ek-ek line undo karne ke bajay ek command se exact committed file wapas aa jaati hai.
- **Dhyan rakhein:** Yeh uncommitted edits ko **permanently** discard karta hai (Recycle Bin mein nahi jaate). Chalane se pehle `git diff` se dekh lo ki kya hatne wala hai.
- **Syntax:**
```
git restore <filename>
```
- **Example:**
```
Add-Content notes.txt "bad line"
git diff                        # +bad line dikhta hai (green)
git restore notes.txt           # bad line gayab, file commit 869bb74 jaisi ho gayi
git status                      # nothing to commit, working tree clean
Get-Content notes.txt           # todo: test later
```

### (d) `git restore --staged <file>` (box se bahar nikalna, edits rakhna)
- **Kya karta hai:** File ko staging area se wapas nikal deta hai (**green -> red**), par file ke andar tumhare edits ko **touch nahi karta**.
- **Kab use karein:** Jab galti se koi file `git add` ho gayi ho (ya `git add .` mein koi extra file aa gayi ho) aur commit karne se pehle use bahar nikalna ho.
- **Aisa hi kyun:** Agar `--staged` bhool gaye (`git restore <file>`), toh file ke edits bhi delete ho jaayenge. `--staged` sirf staging box se hatata hai, desk se nahi.
- **Dhyan rakhein:** Unstage ke baad `git status` mein file `Changes not staged for commit:` ke neeche **red** dikhti hai (green nahi). Edits file ke andar safely rehte hain.
- **Syntax:**
```
git restore --staged <filename>
```
- **Example:**
```
Add-Content notes.txt "Keep this line"
git add notes.txt                    # green (Changes to be committed)
git restore --staged notes.txt       # red (Changes not staged for commit)
Get-Content notes.txt
# todo: test later
# Keep this line                     # file ka data safe hai
```

### (e) `Get-Content <file>` (PowerShell helper)
- **Kya karta hai:** File ka poora text seedha terminal mein print karta hai (read-only).
- **Kab use karein:** VS Code mein file khole bina turant verify karne ke liye ki andar ka text kya hai (jaise `git restore` ke baad check karna).
- **Aisa hi kyun:** Fast aur bina click kiye terminal mein hi before/after dikh jaata hai.
- **Dhyan rakhein:** Yeh PowerShell command hai, Git command nahi.
- **Syntax & Example:**
```
Get-Content notes.txt
# todo: test later
# Keep this line
```

### Cheat Sheet (Block 2)
- `git add <file>` -> sirf ek specific file stage karo (green)
- `git add .` -> folder ki saari changed/untracked files stage karo (savdhani se!)
- `git commit -m "<msg>"` -> staged files ko present-tense message ke saath save karo
- `git restore <file>` -> uncommitted edits permanently discard karo (working tree reset)
- `git restore --staged <file>` -> file ko unstage karo (green -> red), edits safe rakho
- `Get-Content <file>` -> terminal mein file ka content padho

### Error Log (Block 2)
1. `fatal: unrecognized argument: --online`
   - Kab aaya: `git log --oneline` mein `e` chhoot gaya.
   - Kyun: `--online` naam ka koi flag Git mein exist nahi karta.
   - Fix: `git log --oneline` (spelling mein `one` + `line`).
2. Galat commit message (`aff442e make todo list text file`)
   - Kab aaya: staged tha `app.py`, message `notes.txt` ka likh diya.
   - Kyun: Git message ko file content se match nahi karta, jo `-m` mein do wahi save kar deta hai.
   - Fix: Commit karne se pehle `git status` mein green files check karo.
3. Prediction catch (color & status)
   - Commit hone ke baad file `git status` mein green nahi rehti — gayab ho jaati hai.
   - `git restore --staged` ke baad file green se **red** ho jaati hai.
   - `(HEAD -> master)` sirf sabse upar wale latest commit par dikhta hai.

### Questions to Ask / Self-Check
- `git restore notes.txt` aur `git restore --staged notes.txt` mein ek line ka kya farq hai?
- Agar galti se `git add .` chala diya aur `contacts.json` green ho gayi, toh commit se pehle kaun sa command chalaoge?
- Commit karne ke baad `app.py` `git status` mein kyun nahi dikhti?
- Agar commit message galat file ke baare mein likh do, toh kya Git error deta hai?

## Day 10 — Block 3: `.gitignore`, `.env` & Untracking Files (`git rm --cached`)

### (a) `.gitignore` (rulebook file)
- **Kya karta hai:** Ek normal plain-text rulebook file hai jo Git ko batati hai ki kaun si **untracked** files aur folders ko skip karna hai.
- **Kab use karein:** Har real repo ke shuru mein, taaki local data (`contacts.json`, `expenses.json`, `github_history.json`), secrets (`.env`), aur auto-generated folders (`__pycache__/`) galti se GitHub par na jaayein.
- **Aisa hi kyun:** `.gitignore` mein sirf rules ke naam hote hain, asli secrets nahi. Ise commit aur push karne se `git status` clean rehta hai aur naye laptop ya teammates ko clone karte hi same rules mil jaate hain.
- **Dhyan rakhein:**
  - `git init` khud `.gitignore` nahi banata — humein khud create karna padta hai.
  - Trailing slash (`__pycache__/`) Git ko batata hai ki yeh ek folder hai.
  - `.gitignore` sirf **untracked** files par kaam karta hai. Jo file pehle se commit ho chuki hai, uspe rule lagane ke bawajood Git use track karta rahega jab tak `git rm --cached` na chalao.
- **Syntax & Example:**
```powershell
Set-Content .gitignore "contacts.json", "expenses.json", "github_history.json", ".env", "__pycache__/"
Get-Content .gitignore
```

### (b) `.env` (secrets rakhne ki file)
- **Kya karta hai:** API keys, passwords, ya database URLs ko `.py` code se alag ek local file mein store karta hai.
- **Kab use karein:** Jab bhi script mein koi secret key use karni ho. `.env` ko hamesha `.gitignore` mein rakho.
- **Aisa hi kyun:** Public GitHub repo mein hard-coded API key push ho gayi toh koi bhi use read ya misuse kar sakta hai. `.env` sirf tumhare laptop par rehti hai, GitHub par nahi jaati.
- **Dhyan rakhein:** Agar teammate ya naye PC ko keys chahiye, toh `.env` push nahi karte — har koi apni local `.env` banata hai (ya safe `.env.example` placeholder file share hoti hai).

### (c) `git rm --cached <file>` (already-tracked file ko untrack karna)
- **Kya karta hai:** File ko sirf Git ki tracking list (staging index/cache) se hatata hai, **laptop (disk) se delete nahi karta**.
- **Kab use karein:** Jab koi local data ya secret file galti se pehle commit ho chuki ho aur ab use `.gitignore` ke under laana ho (jaise `contacts.json` aur `expenses.json`).
- **Aisa hi kyun:** Bina `--cached` ke `git rm <file>` file ko Git **aur** laptop dono se delete kar deta hai. `--cached` tumhara local data safe rakhta hai.
- **Dhyan rakhein:**
  - Chalane par `rm 'filename'` print hota hai aur `git status` mein **green `deleted:`** dikhta hai (VS Code mein red `D` + strikethrough) — ghabrao mat, yeh sirf agle commit ke liye staged untracking hai, asli file disk par safe hai.
  - Commit hone ke baad file VS Code Explorer mein dimmed grey dikhti hai aur future edits `git status` mein nahi aate.
  - Purane commits ki history se file gayab nahi hoti; bas naye commit se tracking band ho jaati hai.
- **Syntax & Example:**
```powershell
git rm --cached contacts.json expenses.json
Test-Path contacts.json, expenses.json    # True, True -> disk par safe hain
git add .gitignore
git commit -m "Add .gitignore and stop tracking local JSON files"
```

### (d) PowerShell & Git Helpers (Block 3)
- `Set-Content <file> "a", "b"` -> nayi file banata hai (ya purani overwrite karta hai); comma se har item nayi line par likha jaata hai.
- `Add-Content <file> "c"` -> existing file ke end mein nayi line jodta hai (purana content safe rakhta hai).
- `Test-Path <file1>, <file2>` -> check karta hai ki files disk par exist karti hain ya nahi (`True`/`False`).
- `git log --oneline -n 3` -> sirf latest 3 commits print karta hai (bina `-n` ke agar zyada commits hon toh `:` pager khul jaata hai; bahar nikalne ke liye **`q`** dabao).

### Cheat Sheet (Block 3)
- `Set-Content .gitignore "a", "b"` -> `.gitignore` banao aur rules likho
- `Add-Content .gitignore "c"` -> existing `.gitignore` mein naya rule jodo
- `git rm --cached <file>` -> tracking band karo, file laptop par safe rakho
- `Test-Path <file>` -> confirm karo file disk par abhi bhi hai
- `q` -> `git log` ke `:` pager se bahar niklo

### Error Log (Block 3)
1. `Get-Conent` / `Set-Contet` (`CommandNotFoundException`)
   - Kab aaya: `Content` ki spelling mein letter miss ho gaya.
   - Fix: Exact spelling `Get-Content` / `Set-Content`.
2. `.gitignore` mein `notes.txt` likhne ke baad bhi `modified: notes.txt` dikha
   - Kyun: `notes.txt` pehle commit (`869bb74`) mein track ho chuki thi; `.gitignore` sirf untracked files par chalta hai.
   - Fix: `git rm --cached notes.txt` chalao aur `.gitignore` ke saath commit karo.
3. `git log --oneline` ke baad terminal `:` par ruk gaya
   - Kyun: `-n 3` nahi lagaya tha, toh saare commits screen se bade the aur Git ne scroll pager khol diya.
   - Fix: Keyboard par `q` dabao.

### Questions to Ask / Self-Check
- `git rm notes.txt` aur `git rm --cached notes.txt` mein kya farq hai?
- Agar `.gitignore` pehle se local laptop par kaam kar rahi hai, toh use commit aur push kyun karte hain?
- Already-tracked `contacts.json` ko `.gitignore` mein likhne ke baad bhi woh `git status` se kyun nahi hat-ti?
- Agar `git log` chalane ke baad neeche `:` aa jaaye, toh prompt wapas kaise laoge?

## Day 10 — Block 4: Closed-Book Recall (`git-recall`) + `.gitignore` Wildcards

### (a) `.gitignore` wildcard (`*.log`)
- **Kya karta hai:** `*` ek wildcard hai jiska matlab "kuch bhi" — `*.log` har us file ko ignore karta hai jo `.log` pe khatam hoti hai (`debug.log`, `error.log`, `app.log`).
- **`.log` file kya hoti hai:** Plain-text file jisme program run hote waqt events, errors, ya timestamps likhta hai — local debugging data hota hai, GitHub par nahi jaata.

### (b) Key Mix-Ups Cleared in Recall
| Command | Kaam | File on Disk |
| :--- | :--- | :--- |
| `git restore <file>` | Unstaged edit **discard** karo | Last commit pe wapas (edits gayab) |
| `git restore --staged <file>` | Staging box se **unstage** karo | Safe rehti hai |
| `git rm --cached <file>` | Tracking band karo (**untrack**) | Safe rehti hai |
| `Remove-Item <file>` (PowerShell) | Untracked file disk se delete karo | Delete ho jaati hai |

### (c) Terminal & PowerShell Gotchas (Block 4)
- **JSON file banana:** `Set-Content data.json '{"items": []}'`
- **`git restore` untracked file par nahi chalta:** `error: pathspec '...' did not match any file(s) known to git` — kyunki Git use track hi nahi kar raha tha. Delete karne ke liye PowerShell ka `Remove-Item <file>` use karo.
- **Interactive `Value[0]:` prompt:** `Set-Content` ya `Add-Content` ke baad bina content likhe Enter dabane par PowerShell interactive prompt khol deta hai. Same line par content do taaki extra quotes na save hon.
- **Line-number proof:** `git check-ignore -v <file1> <file2>` exact `.gitignore` rule aur line number print karta hai.

### Cheat Sheet (Block 4)
- `*.log` -> saari `.log` files ignore karo
- `Remove-Item <file>` -> PowerShell se file delete karo (untracked files ke liye)
- `Set-Content data.json '{"items": []}'` -> empty JSON file banao
- `git check-ignore -v secrets.env data.json debug.log` -> verify ignore rules with line numbers

### Day 10 — Pseudocode / Workflow Plan (Daily Git + `.gitignore` + Untracking)

1. START / INSPECT REPO
   - New project only: `git init`
   - Always check current state first: `git status`
   - Inspect unstaged line edits: `git diff`
   - Check recent commits: `git log --oneline -n 3` (press `q` if pager `:` opens)

2. NORMAL SAVE LOOP (Granular Commits)
   - Edit code / notes
   - Check `git status`
   - Stage specific files only: `git add <file1> <file2>` (avoid blind `git add .`)
   - Commit with clear message: `git commit -m "What changed"`
   - Sync to GitHub: `git push`

3. UNDO DECISION FLOW
   - Want to throw away unstaged edit (file reverts to last commit):
       -> `git restore <file>`
   - Staged by mistake, want to keep edits on disk:
       -> `git restore --staged <file>`
   - Untracked junk file on disk you want deleted:
       -> `Remove-Item <file>` (PowerShell)

4. HIDE LOCAL / SECRET FILES (`.gitignore` + Untracking)
   - Add filenames or wildcards (`*.log`, `*.db`, `.env`) to `.gitignore`
   - IF file was NEVER committed before:
       -> `.gitignore` hides it immediately
   - IF file was ALREADY tracked/committed before:
       -> Run `git rm --cached <file>` (keeps file on disk, stages green `deleted:`)
   - Verify ignore rules with line numbers: `git check-ignore -v <files>`
   - Verify local copy survived: `Test-Path <file>`
   - Stage `.gitignore` (and staged removal), commit, and `git push`


## Day 11 — Block 1: SQLite ka pehla database

### Cheat sheet

**(a) Database aur table**
- Kya karta hai: database ek file hai (practice.db) jisme data tables mein rehta hai. Table ek sheet jaisi hai jisme pehle se naam wale columns hote hain aur har row ek record hoti hai.
- Kab use karein: jab data bahut ho, ya usse sawaal poochne ho ("sirf tea", "sorted by amount"). JSON mein poori file load karke khud loop chalana padta.
- Aisa hi kyun / Why not JSON: JSON mein sab kuch memory mein aata hai. Database sirf wahi nikalta hai jo maanga.
- Dhyan rakhein: .db file connect() se apne aap ban jaati hai, aur wahi folder mein banti hai jahan se program chalta hai (python-daily).

**(b) sqlite3 ke 4 steps**
- Kya karta hai: connect() file kholta hai, cursor() pen deta hai, execute() SQL command chalata hai, commit() save karta hai, close() file band karta hai.
- Dhyan rakhein: commit() bhoolne pe INSERT save nahi hota. SQL Python mein quotes ke andar likhte hain kyunki Python SQL samajhta hi nahi, wo sirf text SQLite ko deta hai.
```python
import sqlite3
conn = sqlite3.connect("practice.db")
cur = conn.cursor()
# ... execute(...) ...
conn.commit()
conn.close()
```

**(c) CREATE TABLE IF NOT EXISTS**
- Kya karta hai: table banata hai, par sirf tab jab pehle se na ho.
- Aisa hi kyun / Why not bina IF NOT EXISTS: program dobara chalane pe "table already exists" error aata hai.
- Syntax: CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, item TEXT, amount INTEGER)
- Dhyan rakhein: expenses table ka naam hai, id/item/amount columns ke naam. Ye naam hum khud rakhte hain. Har column ke baad type likhte hain: INTEGER (poora number), TEXT (shabd). PRIMARY KEY wale id ko SQLite khud 1, 2, 3 deta hai.

**(d) INSERT INTO ... VALUES (?, ?)**
- Kya karta hai: table mein nayi row jodta hai.
- Syntax: cur.execute("INSERT INTO expenses (item, amount) VALUES (?, ?)", ("tea", 20))
- Dhyan rakhein: ? ki ginti = values ki ginti. Values tuple mein, columns ke order mein. id nahi likhte, wo SQLite bhar deta hai. Column ke naam CREATE wale se bilkul match karne chahiye.

**(e) SELECT * FROM aur fetchall()**
- Kya karta hai: SELECT * FROM expenses saari columns ki saari rows maangta hai. fetchall() unhe list mein deta hai.
- Dhyan rakhein: har row ek tuple hai, jaise (1, 'tea', 20). Matlab position se milta hai: [0] id, [1] item, [2] amount. Dictionary ki tarah key se nahi.

### Error log
1. **sqlite3.ProgrammingError: Incorrect number of bindings supplied. The current statement uses 2, and there are 1 supplied.**
   - Kya hua: do ? the par ("tea",) mein sirf ek value di.
   - Fix: ? aur values ki ginti barabar rakho.
2. **sqlite3.OperationalError: table expenses already exists**
   - Kya hua: IF NOT EXISTS hata diya aur table pehle se bani thi.
   - Fix: CREATE TABLE IF NOT EXISTS likho.
3. **sqlite3.OperationalError: table expenses has no column named itemm**
   - Kya hua: INSERT mein column ka naam galat likha.
   - Fix: column ke naam CREATE wale se match karo (jaise dictionary key ka typo).

### Questions
- **practice.db kya hai?** Poora database ek hi file mein. connect() ise bana deta hai agar ye missing ho.
- **SQL quotes mein kyun?** Python SQL nahi samajhta, wo text SQLite ko pass karta hai. Isliye SQL ke typo run karte waqt pakde jaate hain.
- **Dobara chalane pe id 2 kyun aayi?** IF NOT EXISTS table ko nahi todta, aur INSERT nayi row jodta hai, jiska id SQLite aage badha deta hai.

## Day 11 — Block 2: SELECT, WHERE, ORDER BY aur fetchall() loop

### Cheat sheet

**(a) SELECT * vs chune hue columns**
- Kya karta hai: table se data padhta hai. * saare columns lata hai, jabki column ke naam comma se likhne par sirf wahi columns aate hain.
- Kab use karein: jab poora record chahiye tab SELECT *, jab sirf kuch fields chahiye (jaise item aur amount) tab columns ke naam likho.
- Aisa hi kyun / Why not hamesha *: kam columns maangne par result chhota aur saaf rehta hai, aur tuple mein sirf wahi values aati hain jo kaam ki hain.
- Dhyan rakhein: SELECT sirf data padhta hai (pure read), practice.db mein kuch badalta nahi. Isliye conn.commit() ki zaroorat nahi hoti aur baar-baar chalane par nayi rows nahi judti.
- Syntax: SELECT * FROM expenses  ya  SELECT item, amount FROM expenses
- Example:
```python
cur.execute("SELECT item, amount FROM expenses")
print(cur.fetchall())   # [('tea', 20), ('tea', 20), ('bus', 15)]
```

**(b) WHERE (filtering)**
- Kya karta hai: sirf un rows ko rakhta hai jo condition poori karti hain (Python ke if jaisa).
- Kab use karein: jab poori table nahi, sirf specific rows chahiye (jaise sirf 'tea' wale expenses).
- Aisa hi kyun / Why not Python mein if loop: database khud filter karke sirf matching rows bhejta hai, Python ko faltu rows nahi uthani padti.
- Dhyan rakhein: SQL mein barabar check karne ke liye single = lagta hai (Python ka == nahi). Double-quoted SQL string ke andar text value single quotes mein likhte hain, jaise 'tea'.
- Syntax: SELECT * FROM expenses WHERE item = 'tea'
- Example:
```python
cur.execute("SELECT * FROM expenses WHERE item = 'tea'")
print(cur.fetchall())   # [(1, 'tea', 20), (2, 'tea', 20)]
```

**(c) ORDER BY (sorting)**
- Kya karta hai: aane wali rows ko kisi column ke hisaab se sort karta hai.
- Kab use karein: jab data chhote se bade (ASC) ya bade se chhote (DESC) order mein dikhana ho.
- Aisa hi kyun / Why not Python ka sort(): SQLite result bhejte waqt hi sort kar deta hai, alag se Python sorting code nahi likhna padta.
- Dhyan rakhein: ASC (chhote se bada) default hota hai; bade se chhote ke liye DESC likhte hain.
- Syntax: SELECT * FROM expenses ORDER BY amount ASC
- Example:
```python
cur.execute("SELECT * FROM expenses ORDER BY amount ASC")
# (3, 'bus', 15) pehle aayega, phir 20 wali tea rows
```

**(d) rows, row aur for loop (fetchall ke saath)**
- Kya karta hai: cur.fetchall() saari matching rows ko ek list of tuples mein deta hai. for row in rows: us list se ek-ek tuple nikal kar kaam karta hai.
- Kab use karein: jab har row ko alag line par print karna ho ya uske amount ka total nikalna ho.
- Aisa hi kyun / Why not seedha print(cur.fetchall()): seedha print karne par raw list of tuples dikhti hai; loop se clean format aur calculation kar sakte hain.
- Dhyan rakhein: rows aur row sirf variable ke naam hain (koi special keyword nahi). rows ek list hai, aur row ek tuple hai (dictionary nahi). Isliye values position se milti hain: row[0] id, row[1] item, row[2] amount. Agar sirf 2 columns select kiye toh tuple mein sirf row[0] aur row[1] honge.
- Syntax: rows = cur.fetchall() ke baad for row in rows:
- Example:
```python
rows = cur.fetchall()               # [(3, 'bus', 15), (1, 'tea', 20), (2, 'tea', 20)]
for row in rows:                    # har baar ek tuple milta hai
    print(row[0], row[1], row[2])   # 3 bus 15, phir 1 tea 20, phir 2 tea 20
```

### Error log
1. **sqlite3.OperationalError: no such table: spends**
   - Kya hua: FROM ke baad galat table ka naam (spends) likha, jabki database mein table ka naam expenses hai.
   - Fix: table ka sahi naam likho jo CREATE TABLE mein rakha tha.
2. **sqlite3.OperationalError: no such column: amountt**
   - Kya hua: SELECT mein column ka naam galat likha (amountt).
   - Fix: column ka naam CREATE TABLE wale naam (amount) se bilkul match karo.

### Questions to ask
- **SELECT mein conn.commit() kyun nahi chahiye?** Kyunki SELECT sirf padhta hai, practice.db file mein kuch badalta nahi. commit() sirf tab chahiye jab INSERT/DELETE jaisa write ho.
- **Pure read ka matlab kya hai?** Aisa script jisme sirf SELECT ho aur koi INSERT na ho — ise 50 baar bhi chalao toh table mein extra duplicate rows nahi judti.
- **rows aur row kya hain — list ya dictionary?** rows ek list hai (tuples ki), aur loop mein row us list ka ek tuple hai — dictionary nahi.

### Pseudocode - 
## Day 11 — Block 3: Placeholders (?), SQL Injection aur Expense Menu (SQLite)

### Cheat sheet

**(a) `?` Placeholders vs f-strings (SQL Injection)**
- Kya karta hai: `?` SQL string ke andar ek sealed box banata hai jisme Python apni value alag se bhejta hai (tuple ke through).
- Kab use karein: hamesha jab bhi user ka `input()` ya koi Python variable SQL query mein bhejna ho (`INSERT`, `WHERE`, `DELETE`).
- Aisa hi kyun / Why not f-string: f-string (`f"... '{user_item}'"`) user ke text ko seedha SQL command mein chipka deta hai. `McDonald's` jaisa apostrophe query tod deta hai, aur `' OR '1'='1` jaisa input SQL injection karke poori table leak kar sakta hai.
- Dhyan rakhein: agar sirf **ek** `?` hai toh tuple mein comma lagana zaroori hai — `(item,)`. Bina comma ke Python use tuple nahi, plain string maanta hai aur SQLite error de deta hai.
- Syntax: `cur.execute("SELECT * FROM expenses WHERE item = ?", (item,))`
- Example:
```python
item = input("Enter item: ")
cur.execute("SELECT * FROM expenses WHERE item = ?", (item,))  # safe, 1-item tuple
```

**(b) Menu Program ka SQLite Structure**
- Kya karta hai: ek baar database khol kar table banata hai, `while True:` menu mein baar-baar queries chalata hai, aur quit par connection band karta hai.
- Kab use karein: jab koi CLI program user ke input par baar-baar data save aur read kare.
- Aisa hi kyun / Why not har loop mein connect/close: `connect()`, `cursor()`, aur `CREATE TABLE IF NOT EXISTS` loop ke upar sirf ek baar chalana clean aur fast hota hai; `conn.close()` loop ke baad ek baar.
- Dhyan rakhein: `INSERT` ke baad `conn.commit()` zaroori hai; `SELECT` ke baad nahi. Empty result check karne ke liye `if rows == []:` use karo, aur `else:` mein total print karo taaki missing item par 0 aur "not found" dono saath na print hon.
- Syntax:
```python
conn = sqlite3.connect("expenses.db")
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, item TEXT, amount INTEGER)")
# while True: menu ...
conn.close()
```

**(c) SQL `SUM(amount)` (Extra Idea)**
- Kya karta hai: database ke andar hi column ke saare numbers jod kar ek result deta hai.
- Kab use karein: jab sirf total chahiye aur saari rows Python mein laakar loop chalane ki zaroorat na ho.
- Aisa hi kyun / Why not hamesha Python loop: badi tables (hazaaron rows) mein `SUM` sirf 1 value wapas bhejta hai, poori table memory mein nahi laata.
- Dhyan rakhein: `fetchall()` ek list ke andar ek tuple deta hai, jaise `[(55,)]`, isliye value `rows[0][0]` se nikalti hai. Empty table par `[(None,)]` aata hai (`0` nahi), toh `if total is None: total = 0` check karna padta hai.
- Syntax: `cur.execute("SELECT SUM(amount) FROM expenses")`
- Example:
```python
cur.execute("SELECT SUM(amount) FROM expenses")
total = cur.fetchall()[0][0]   # 55 (ya None agar table khaali ho)
if total is None:
    total = 0
```

### Error log
1. **`CREATE TABLE` mein `TABLE` bhool gaye (line 6)**
   - Kya hua: `CREATE IF NOT EXISTS ...` likha, `TABLE` keyword miss ho gaya (`scratch` file dekh kar theek kiya).
   - Fix: poora syntax yaad rakho — `CREATE TABLE IF NOT EXISTS expenses (...)`.
2. **`INSERT` syntax bhool gaye (line 18)**
   - Kya hua: `INTO`, table ke baad `(item, amount)`, aur `VALUES` bhool gaye (`scratch` file dekh kar theek kiya).
   - Fix: `INSERT INTO expenses (item, amount) VALUES (?, ?)`.
3. **Empty list check aur uska order nahi pata tha (`if rows == []:`, line 23)**
   - Kya hua: `if rows == []:` instructions se dekha, aur shuru mein order nahi pata tha ki check loop se pehle aayega ya baad mein (baad mein samajh aa gaya).
   - Fix: `rows = cur.fetchall()` ke turant baad, `for` loop se pehle `if rows == []:` check karo.
4. **Choice 4 mein `print` bhool gaye + indentation + double output (line 44)**
   - Kya hua: pehle `print("Total for", ...)` likhna hi bhool gaye (run karke khud pakda), aur ise `for` ke indent par (loop ke bahar) rakhna tha; uske baad bina `else:` ke hone par missing item (`car`) par `0` aur "not found" dono print ho gaye.
   - Fix: `if rows == []:` mein not-found message, aur `else:` ke andar `for` loop + uske baad (loop ke bahar, `for` ke indent par) `print` rakho.

   ### Questions to ask
- **f-string (`f"..."`) kya hota hai?** String ke quotes ke aage `f` lagane se Python `{variable}` ki jagah us variable ki actual value rakh deta hai (normal `print()` ke liye achha hai, par SQL query banane ke liye khatarnak).
- **SQL mein f-string kyun khatarnak hai?** Kyunki user ka input seedha SQL command ka hissa ban jaata hai. `McDonald's` jaisa apostrophe (`'`) query tod deta hai, aur `' OR '1'='1` jaisa input SQL injection karke poori table leak kar deta hai. `?` placeholder user input ko sirf plain text data rakhta hai.
- **1-item tuple `(item,)` mein comma kyun zaroori hai?** Do values `("tea", 20)` mein comma pehle se hota hai. Ek value mein bina comma `(item)` ko Python plain string maanta hai, tuple nahi — isliye `(item,)` likhna zaroori hai.
- **Kya har menu option ke liye alag function (`def`) banana zaroori hai?** Nahi. Seedha `if / elif` ke andar likhna chhote scripts mein simpler hota hai kyunki `conn` aur `cur` pehle se available rehte hain. Functions bade programs mein clean lagte hain, par tab `conn` aur `cur` ko har function mein pass karna padta hai.
- **`if rows == []:` ka order kya hona chahiye?** `rows = cur.fetchall()` ke turant baad aur `for row in rows:` loop se pehle, aur `else:` ke andar loop + print — taaki empty list par sirf "not found / empty" print ho.
- **Choice 4 mein `if item == row[1]:` zaroori tha kya?** Nahi — SQL ka `WHERE item = ?` pehle hi sirf matching rows lata hai, isliye `if rows == []:` check kaafi hai.
  
  ## Day 11 — Block 4: Closed-Book Rebuild aur DELETE FROM ... WHERE

### Cheat sheet

**(a) `DELETE FROM ... WHERE`**
- Kya karta hai: table se condition match karne wali poori row(s) hamesha ke liye hata deta hai.
- Kab use karein: jab koi galat ya purana record database se mitana ho (jaise id se ek expense hatana).
- Aisa hi kyun / Why not bina `WHERE`: `DELETE FROM expenses` bina `WHERE` chalane par table ki saari rows delete ho jaati hain.
- Dhyan rakhein:
  1. `DELETE` mein `*` nahi lagta — seedha `DELETE FROM` likhte hain (kyunki poori row hat'ti hai, columns nahi).
  2. `DELETE` file badalta hai, isliye `conn.commit()` zaroori hai, warna restart par row wapas aa jaayegi.
  3. Delete hui `id` dobara use nahi hoti — id 2 hatane ke baad nayi row ko id 4 milti hai.
  4. Delete karne se pehle `SELECT * FROM expenses WHERE id = ?` se check kar lena achha rehta hai taaki missing id par clean message dikhe.
- Syntax: `cur.execute("DELETE FROM expenses WHERE id = ?", (item_id,))`
- Example:
```python
cur.execute("SELECT * FROM expenses WHERE id = ?", (item_id,))
if cur.fetchall() == []:
    print("No such id")
else:
    cur.execute("DELETE FROM expenses WHERE id = ?", (item_id,))
    conn.commit()
```

**(b) `.gitignore` mein `*.db` wildcard**
- Kya karta hai: repo ke saare `.db` database files (`practice.db`, `expenses.db`, `rebuild.db`) ko Git tracking se bahar rakhta hai.
- Kab use karein: har local SQLite project mein, taaki tumhara local test data GitHub par na jaaye (bilkul Day 10 ke `*.log` jaisa).
- Aisa hi kyun / Why not har `.db` file ka naam alag likhna: `*.db` likhne se aage banne wali koi bhi nayi `.db` file apne aap ignore ho jaati hai.
- Dhyan rakhein: `git check-ignore -v practice.db expenses.db rebuild.db` se confirm kar sakte ho ki rule match ho raha hai.

### Error log
1. **`CREATE TABLE IF NOT EXISTS` mein galti (line 6 — `#Wrote EXISTS, Found with error`)**
   - Kya hua: `IF NOT EXISTS` wala hissa galat likh diya, run karne par error se pakda.
   - Fix: poora phrase check karo — `CREATE TABLE IF NOT EXISTS expenses (...)`.
2. **`SyntaxWarning: 'str' object is not callable; perhaps you missed a comma?` (line 18)**
   - Kya hua: `cur.execute("INSERT INTO ..." (item, amount))` mein SQL string aur tuple ke beech `,` bhool gaye (error aur pichhli file se compare karke pakda).
   - Fix: SQL string aur tuple ke beech comma lagao: `cur.execute("...", (item, amount))`.
3. **Choice 2 mein `ORDER BY amount ASC` bhool gaye (line 22)**
   - Kya hua: sorting lagana bhool gaye; run karne par output dekh kar khud `ORDER BY amount ASC` joda.
   - Fix: `SELECT * FROM expenses ORDER BY amount ASC`.
4. **Choice 3 mein `print` ke andar `total` variable bhool gaye (line 35)**
   - Kya hua: `print("Total = ")` mein `total` pass karna bhool gaye; run karne par khud pakda aur joda.
   - Fix: `print("Total = ", total)`.
5. **`IndexError: list index out of range` (`total += rows[2]`, line 45)**
   - Kya hua: singular `row[2]` ki jagah poori list `rows[2]` likh diya (list mein sirf 2 tuples the); error se khud pakda.
   - Fix: loop ke andar `row[2]` use karo, `rows[2]` nahi.
6. **`DELETE * FROM expenses ...` syntax error (line 55)**
   - Kya hua: `SELECT *` ki aadat se `DELETE` mein `*` likh diya; error se khud hataya.
   - Fix: `DELETE FROM expenses WHERE id = ?` (koi `*` nahi).

### Questions to ask
- **Delete hone ke baad id 2 wapas kyun nahi mili?** `INTEGER PRIMARY KEY` hamesha pichhle sabse bade number se aage badhta hai (3 ke baad 4), taaki purani deleted id kisi naye record se mix na ho.
- **`input()` string hone ke baad bhi `WHERE id = ?` kyun chal gaya?** SQLite `INTEGER` column ke saath `"2"` ko khud `2` bana leta hai, par `int(input(...))` likhna cleaner habit hai.

### Day 11 — Pseudocode / Program Plan (SQLite Expense Tracker + Delete)

1. SETUP (Runs once at top)
   - `import sqlite3`
   - Connect to database file: `conn = sqlite3.connect("expenses.db")` (or `rebuild.db`)
   - Create cursor: `cur = conn.cursor()`
   - Create table safely:
     `CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, item TEXT, amount INTEGER)`

2. MAIN LOOP (`while True`)
   - Print menu: (1) Add, (2) Show all, (3) Show total, (4) Total for one item, (5) Delete by id, (6) Quit
   - Ask for `choice`

   - IF choice == Add:
       - Ask for `item` (text) and `amount` (`int`)
       - `INSERT INTO expenses (item, amount) VALUES (?, ?)` with `(item, amount)`
       - `conn.commit()` (write -> save to disk)

   - ELIF choice == Show all:
       - `SELECT * FROM expenses ORDER BY amount ASC`
       - `rows = cur.fetchall()`
       - IF `rows == []` -> print empty message
       - ELSE -> loop `for row in rows:` and print `row[0]`, `row[1]`, `row[2]`

   - ELIF choice == Show total:
       - `SELECT * FROM expenses` -> `rows = cur.fetchall()`
       - Set `total = 0`, loop `for row in rows: total += row[2]`, print `total`
       - *(Optional SQL shortcut: `SELECT SUM(amount) FROM expenses` -> handle `None` as `0`)*

   - ELIF choice == Total for one item:
       - Ask for `item`
       - `SELECT * FROM expenses WHERE item = ?` with `(item,)`
       - `rows = cur.fetchall()`
       - IF `rows == []` -> print `"not found"`
       - ELSE -> loop `for row in rows: total += row[2]` -> print `total`

   - ELIF choice == Delete by id:
       - Ask for `item_id` (`int`)
       - Check existence first: `SELECT * FROM expenses WHERE id = ?` with `(item_id,)`
       - IF `cur.fetchall() == []` -> print `"id not found"`
       - ELSE -> `DELETE FROM expenses WHERE id = ?` with `(item_id,)` -> `conn.commit()`

   - ELIF choice == Quit:
       - `break`

   - ELSE:
       - Print `"Invalid choice"`

3. CLEANUP (Runs once after loop)
   - `conn.close()`


## Day 12 — Block 1: UPDATE aur .db Backup/Restore

### Cheat sheet

**(a) UPDATE ... SET ... WHERE**
- Kya karta hai: table ke andar pehle se maujood kisi row ke ek ya zyada columns ki value badalta hai (row ki id wahi rehti hai).
- Kab use karein: jab kisi existing record ko edit karna ho (jaise galat amount theek karna ya purani profile update karna) bina row delete kiye.
- Aisa hi kyun (why not DELETE + INSERT): DELETE aur INSERT karne se purani row aur uski original id chali jaati hai aur nayi id banti hai. UPDATE usi row ko jagah par theek kar deta hai aur CRUD (Create, Read, Update, Delete) poora karta hai.
- Dhyan rakhein:
  1. SET keyword zaroori hai, warna syntax error aata hai.
  2. WHERE lagana sabse zaroori hai — bina WHERE ke SQLite koi error nahi deta aur table ki saari rows silently overwrite kar deta hai.
  3. Tuple ke values left se right ? ke order se match hone chahiye: SET amount = ? WHERE id = ? ke liye (25, 1).
  4. UPDATE file badalta hai, isliye conn.commit() zaroori hai.
  5. Do columns ek saath badalne ke liye comma lagate hain: SET item = ?, amount = ? WHERE id = ?.
- Syntax: UPDATE expenses SET amount = ? WHERE id = ?
- Example:
```python
cur.execute("UPDATE expenses SET amount = ? WHERE id = ?", (25, 1))
conn.commit()
# sirf id 1 ka amount 20 se 25 hua; baaki rows same rahi
```

**(b) PowerShell Copy-Item (.db Backup aur Restore)**
- Kya karta hai: kisi file ki exact duplicate copy banata hai, aur ulta chalane par backup se original file wapas restore kar deta hai.
- Kab use karein: kisi bhi database file par risky UPDATE ya DELETE test karne se pehle.
- Aisa hi kyun (why not seedha live .db par test): bina WHERE ke UPDATE ya DELETE chalne par data turant overwrite ho jaata hai aur SQLite mein Ctrl+Z (undo) nahi hota. Backup hone se ek command mein purana data wapas aa jaata hai.
- Dhyan rakhein: pehla path source file hota hai aur doosra destination file. Restore karte waqt backup file pehle aur original file doosre number par likhte hain.
- Syntax:
  Backup: Copy-Item scratch/practice_update.db scratch/practice_update_backup.db
  Restore: Copy-Item scratch/practice_update_backup.db scratch/practice_update.db
- Example:
  Copy-Item scratch/practice_update.db scratch/practice_update_backup.db
  Copy-Item scratch/practice_update_backup.db scratch/practice_update.db

### Error log
1. **sqlite3.OperationalError: near "amount": syntax error**
   - Kya hua: UPDATE expenses amount = ? WHERE id = ? likha — SET keyword bhool gaye.
   - Fix: table ke naam ke turant baad SET likho: UPDATE expenses SET amount = ? WHERE id = ?.
2. **Silent bug — bina WHERE ke UPDATE (saari rows 999 ho gayi)**
   - Kya hua: UPDATE expenses SET amount = ? bina WHERE ke chalaya. SQLite ne koi error nahi diya aur sabhi 4 rows ka amount 999 kar diya.
   - Fix: UPDATE aur DELETE chalane se pehle hamesha WHERE check karo, aur risky test se pehle Copy-Item se backup banao.

### Questions to ask
- **Bina WHERE ke UPDATE par error kyun nahi aaya?** Kyunki bina WHERE ke UPDATE valid SQL hai — uska matlab hota hai "poore table ki har row badal do". Isliye ye typo se zyada khatarnak bug hai.
- **UPDATE karne par row ki id badalti hai kya?** Nahi, id wahi rehti hai; sirf SET mein likhe columns ki value badalti hai.
- **Kya UPDATE ke baad conn.commit() zaroori hai?** Haan — INSERT, UPDATE aur DELETE teeno file badalte hain, isliye teeno ke baad commit() lagta hai.

## Day 12 — Block 2: GROUP BY, SUM aur COUNT

### Cheat sheet

**(a) GROUP BY (SUM aur COUNT ke saath)**
- Kya karta hai: table ki rows ko ek column ki same value ke hisaab se buckets mein jorta hai, aur har bucket ke liye ek summary number nikaalta hai (jaise SUM ya COUNT).
- Kab use karein: jab har category ya item ka alag-alag total ya count ek hi query mein chahiye ho (jaise har item par kitna kharcha hua aur kitni baar hua).
- Aisa hi kyun (why not har item ke liye alag WHERE query ya Python loop): har item ke liye alag SELECT ... WHERE item = ? chalane se code lamba aur slow ho jaata hai. GROUP BY poori breakdown ek single query mein de deta hai.
- Dhyan rakhein:
  1. SQLite andar pehle FROM chalata hai, phir GROUP BY se buckets banata hai, aur aakhir mein SELECT chalata hai.
  2. SUM(amount) bucket ke saare numbers jodta hai; COUNT(*) bucket ki total rows ginta hai.
  3. Dono ek saath bhi chal sakte hain: SELECT item, COUNT(*), SUM(amount) FROM expenses GROUP BY item (3-item tuple milega: row[0], row[1], row[2]).
  4. SELECT mein koi extra column (jaise id) mat likho jo na GROUP BY mein ho aur na SUM/COUNT ke andar — SQLite bina error diye koi bhi ek value utha leta hai aur baaki chhod deta hai (misleading data).
- Syntax:
  SELECT item, SUM(amount) FROM expenses GROUP BY item
  SELECT item, COUNT(*) FROM expenses GROUP BY item
  SELECT item, COUNT(*), SUM(amount) FROM expenses GROUP BY item
- Example:
```python
cur.execute("SELECT item, COUNT(*), SUM(amount) FROM expenses GROUP BY item")
for row in cur.fetchall():
    print(row[0], "-> count:", row[1], "-> total:", row[2])
# tea -> count: 2 -> total: 45
```

**(b) SELECT Clauses ka Fixed Order (WHERE vs GROUP BY vs ORDER BY vs SET)**
- Kya karta hai: har SQL clause ka alag kaam aur fixed jagah hoti hai.
- Kab use karein: jab ek query mein filtering, grouping aur sorting mein se ek ya zyada kaam karne hon.
- Aisa hi kyun (why not koi bhi order): SQL fixed order expect karta hai — jagah badalne par syntax error aata hai. Aur SET sirf UPDATE ke saath aata hai, SELECT mein kabhi nahi.
- Dhyan rakhein:
  1. SET = value edit karna (sirf UPDATE mein).
  2. WHERE = rows filter karna / hatana (pehle chalta hai).
  3. GROUP BY = same values ko bucket mein merge karna (WHERE ke baad).
  4. ORDER BY = aakhiri output ko sort karna (sabse last mein).
- Syntax:
  SELECT item, SUM(amount) FROM expenses WHERE amount > 10 GROUP BY item ORDER BY SUM(amount) ASC
- Example:
```python
# Filter -> Squish -> Sort
cur.execute("SELECT item, SUM(amount) FROM expenses WHERE amount > 10 GROUP BY item ORDER BY SUM(amount) ASC")
```

### Error log
1. **Un-grouped column bug (SELECT id, item, SUM(amount) FROM expenses GROUP BY item)**
   - Kya hua: id na GROUP BY mein tha na SUM/COUNT mein. SQLite ne error nahi diya, balki tea ke dono ids (1 aur 3) mein se sirf 1 utha liya aur tuple ke index bhi shift ho gaye (1 -> total: tea print hua).
   - Fix: GROUP BY wali query ke SELECT mein sirf wahi columns rakho jo GROUP BY mein hain ya SUM()/COUNT() ke andar hain.
2. **sqlite3.OperationalError: near "item": syntax error**
   - Kya hua: GROUP BY item ki jagah GROUP item likh diya (BY bhool gaye).
   - Fix: hamesha poora keyword GROUP BY likho.

### Questions to ask
- **SELECT id, item, SUM(amount) ... GROUP BY item mein kya dono tea rows merge hui?** Haan — GROUP BY ne dono tea rows ko ek bucket mein merge karke amount 45 jod diya, par id merge nahi ho sakta isliye SQLite ne bina warning ke sirf ek id (1) dikha diya aur id 3 chhod diya.
- **WHERE, GROUP BY, ORDER BY aur SET mein kya farq hai?** SET sirf UPDATE mein value badalta hai; SELECT mein WHERE rows filter karta hai, GROUP BY unhe buckets mein merge karta hai, aur ORDER BY final list ko sort karta hai.

## Day 12 — Block 3: UNIQUE, None/NULL, String Cleaning aur day12_github_sql.py

### Cheat sheet

**(a) None (Python) <-> NULL (SQL) aur UNIQUE guard**
- Kya karta hai: missing values Python mein `None` aur SQLite mein `NULL` hote hain; `sqlite3` dono ke beech automatically convert karta hai. `UNIQUE` column par lagane se database khud duplicate row rokta hai aur `sqlite3.IntegrityError` deta hai.
- Kab use karein: jab koi value unique rehni chahiye (jaise GitHub `login`) ya blank fields save karni hon (jaise `bio`).
- Aisa hi kyun (why not Day 9 ka `found + break` loop): Python loop mein bug hone par duplicate chupchap save ho sakta hai. `UNIQUE` database ke andar guard rakhta hai — bhool jaane par bhi SQLite duplicate block kar deta hai.
- Dhyan rakhein:
  1. SQLite ka `UNIQUE` case-sensitive hota hai (`"torvalds"` aur `"Torvalds"` alag maane jaate hain).
  2. `NULL` jab `cur.fetchall()` se wapas aata hai to real Python `None` hota hai (quotes ke bina — string `"None"` ya `"NULL"` nahi).
- Syntax:
  CREATE TABLE IF NOT EXISTS profiles (id INTEGER PRIMARY KEY, login TEXT UNIQUE, name TEXT, bio TEXT, location TEXT)
- Example:
```python
cur.execute("INSERT INTO profiles (login, name) VALUES (?, ?)", ("ghost", None))
# DB mein name = NULL save hoga; fetchall() wapas ('ghost', None) dega.
```

**(b) .strip() aur .lower() (+ data.get("login", username).lower())**
- Kya karta hai: `.strip()` string ke dono kinaron ki extra spaces hataata hai (beech ki nahi); `.lower()` saare capital letters ko lowercase bana deta hai.
- Kab use karein: user ke `input()` par `.strip().lower()` aur GitHub API se aane wale `login` par `.lower()`.
- Aisa hi kyun (why not sirf `username.lower()` save karein): agar kisi ne account rename kiya ho aur redirect ho jaye, to `data.get("login")` GitHub ka asli naya username deta hai. Aur Choice 3 (Delete) aur Choice 4 (Confirm) mein API call nahi hoti, isliye wahan input par `.strip().lower()` lagana zaroori hai taaki DB ke lowercase `login` / `"y"` / `"n"` se match ho.
- Dhyan rakhein:
  1. `.strip()` aur `.lower()` original string nahi badalte — naya cleaned string return karte hain.
  2. `data.get("login", username)` mein `username` backup default hai taaki agar `"login"` key kabhi missing ho to `None.lower()` se `AttributeError` crash na ho.
- Syntax:
  clean = input("...").strip().lower()
  login = data.get("login", username).lower()
- Example:
```python
"  ToRvAlDs  ".strip().lower()   # -> "torvalds"
"   ".strip()                    # -> "" (empty input pakadne ke liye easy)
```

**(c) `or` fallback vs `if ... is None`**
- Kya karta hai: `or` left side check karta hai; agar wo `None` ya empty string `""` ho to right side wali default value return kar deta hai.
- Kab use karein: `data.get("bio")` jaise fields ko `"Not set"` mein clean karne ke liye (Day 9 ka `if bio is None:` bhi bilkul sahi hai — `or` bas shortcut hai jo `""` ko bhi pakad leta hai).
- Aisa hi kyun (why not sirf `data.get("bio", "Not set")`): GitHub JSON mein `"bio"` key present hoti hai par value `None` hoti hai, isliye `.get()` ka default ignore ho jaata hai.
- Syntax:
  bio = data.get("bio") or "Not set"
- Example:
```python
{"bio": None}.get("bio") or "Not set"   # -> "Not set"
{"bio": ""}.get("bio") or "Not set"     # -> "Not set"
```

**(d) `return` vs `continue` vs `break`**
- Kya karta hai:
  1. `return` — function (`def`) ko wahi rok kar seedha caller (menu) par wapas bhejta hai. Isse lambe `else:` block ki zaroorat nahi padti.
  2. `continue` — loop (`while`/`for`) ke bache hue code ko skip karke loop ke top par bhejta hai.
  3. `break` — poore loop ko band karke loop ke bahar nikal jaata hai (Day 9 line 35 `for`, line 79 `while True:`).
- Dhyan rakhein: `return` aur `continue` dono single-word statements hain (bina brackets ke). Loop ke bahar kisi `def` function mein seedha `continue` likhne par `SyntaxError: 'continue' not properly in loop` aata hai.
- Syntax:
  # function ke andar:
  if username == "":
      print("Invalid")
      return
  # loop ke andar:
  if username == "":
      print("Invalid")
      continue

**(e) `try INSERT / except sqlite3.IntegrityError -> UPDATE` vs `SELECT` first**
- Kya karta hai: `try` mein `INSERT` try karta hai; agar `login` pehle se DB mein ho to SQLite `IntegrityError` deta hai, jise `except` block `else:` ki tarah pakad kar us row ko `UPDATE` se refresh kar deta hai.
- Kab use karein: jab naya record save karna ho aur duplicate milne par skip (Day 9) karne ke bajaye fresh API data se update karna ho.
- Alternative (Method B — `SELECT` first + `if/else`): pehle `SELECT * FROM profiles WHERE login = ?` chalao — `rows == []` ho to `INSERT`, warna `UPDATE` (`UNIQUE` phir bhi safety net bana rehta hai). Dono methods same result dete hain; `try/except` naye user ke liye sirf 1 query mein kaam kar deta hai.
- Dhyan rakhein:
  1. `conn.commit()` `try` (`INSERT`) aur `except` (`UPDATE`) **dono** ke baad zaroori hai.
  2. `UPDATE` mein tuple ka order `?` ke left-to-right order se match hona chahiye (`login` aakhir mein agar `WHERE login = ?` last mein hai).
  3. Ye pattern yahan isliye kaam karta hai kyunki `id` auto-generate hota hai aur `login TEXT UNIQUE` hi akela manual constraint hai.
- Syntax:
  try:
      cur.execute("INSERT INTO profiles (login, name, bio, location) VALUES (?, ?, ?, ?)", (login, name, bio, location))
      conn.commit()
  except sqlite3.IntegrityError:
      cur.execute("UPDATE profiles SET name = ?, bio = ?, location = ? WHERE login = ?", (name, bio, location, login))
      conn.commit()

**(f) `cur.rowcount` aur `DELETE FROM` (WHERE ke saath vs bina WHERE)**
- Kya karta hai: `cur.rowcount` (attribute hai — bina `()` ke) batata hai ki aakhiri `DELETE` ya `UPDATE` ne kitni rows badli ya delete ki (`0` = kuch match nahi hua).
- Kab use karein: Choice 3 (ek delete) mein `WHERE login = ?` + `cur.rowcount == 0` check; Choice 4 (Clear all) mein bina `WHERE` ka `DELETE FROM profiles` sirf `y` confirmation ke baad.
- Aisa hi kyun (why not startup par `DELETE FROM profiles`): startup par rakhne se wo file mode `"w"` ki tarah har restart par poori history mita dega (jaise sirf `scratch_unique.py` mein clean testing ke liye rakha tha).
- Dhyan rakhein: 1-item tuple mein trailing comma zaroori hai — `(login,)`, warna Python string ke letters ko alag-alag items maan kar crash kar dega.
- Syntax:
  cur.execute("DELETE FROM profiles WHERE login = ?", (login,))
  conn.commit()
  if cur.rowcount == 0: ...

### Error log
1. **sqlite3.OperationalError: near ",": syntax error**
   - Kya hua: `CREATE TABLE` mein `id INTEGER PRIMARY` ke baad `KEY` bhool gaye.
   - Fix: poora `INTEGER PRIMARY KEY` likha.
2. **sqlite3.IntegrityError: UNIQUE constraint failed: profiles.login**
   - Kya hua: `scratch_unique.py` mein `try/except` hatane par duplicate `"torvalds"` ko SQLite ne block karke crash kiya.
   - Fix: `try / except sqlite3.IntegrityError:` lagaya.
3. **Case-sensitivity duplicate (`"Torvalds"` row 3 ban gaya)**
   - Kya hua: SQLite `UNIQUE` capital aur small letters ko alag maanta hai.
   - Fix: save karte waqt `data.get("login", username).lower()` aur delete/confirm input par `.strip().lower()` lagaya.
4. **Stacked errors `except` block ke andar**
   - Kya hua: `except sqlite3.IntegrityError:` ke andar `UPDATE` mein table `expenses` likh diya aur `SET` ki jagah `FROM`. Jab `except` ke andar naya error aata hai, Python pehla error (`IntegrityError`), phir `"During handling of the above exception, another exception occurred:"`, aur naya error — sab saath print kar deta hai.
   - Fix: `UPDATE profiles SET ... WHERE login = ?` likha.
5. **sqlite3.OperationalError: no such table: expenses (Choice 4, line 74)**
   - Kya hua: Day 11 ki aadat se `DELETE FROM expenses` likh diya, jabki `github.db` mein table ka naam `profiles` hai.
   - Fix: `DELETE FROM profiles` kiya.
6. **Choice 4 capital `"N"` / `"Y"` miss**
   - Kya hua: `confirm = input(...)` par `.strip().lower()` lagana reh gaya tha, to `"Y"` / `"N"` `else:` branch mein chale jaate.
   - Fix: `confirm = input(...).strip().lower()` lagaya aur `"N"` / `"Y"` dono test kiye.
7. **Live `ConnectionError` test (Step 4)**
   - Kya hua: `octocat` lookup par internet glitch aaya — app crash nahi hui, `"Check your URL/Internet connection again."` print karke wapas menu par aa gayi, aur retry par save ho gaya.

### Questions to ask
- **`scratch_unique.py` mein `DELETE FROM profiles` kya file mode `"w"` ki tarah kaam karta hai, aur kya real app mein bhi startup par hoga?** Haan — bina `WHERE` wala `DELETE FROM profiles` table ke saare rows saaf karta hai, bilkul `"w"` mode ki tarah. Real app (`day12_github_sql.py`) mein ye startup par **nahi** hota (warna restart par history mit jaayegi); ye sirf Choice 4 (`Clear all`) mein `"y"` confirmation ke baad chalta hai.
- **`cur.fetchall()` mein `NULL` kaisa dikhta hai — `"NULL"`, `"None"`, ya real `None`?** Real Python `None` (bina quotes ke). Database ke andar SQLite `NULL` store karta hai aur Python padhte waqt use automatically `None` mein convert kar deta hai.
- **Day 9 mein `"Torvalds"` match kaise hua aur Day 12 mein `.lower()` kyun chahiye?** Day 9 mein koi `.lower()` code nahi tha — GitHub API ne khud official casing (`"torvalds"`) `data.get("login")` mein wapas bhej di thi. Day 12 mein Choice 3 (Delete) bina API call ke seedha SQLite se match karta hai aur SQLite ka `UNIQUE` case-sensitive hai, isliye `.lower()` zaroori hai.
- **`or` fallback kyun bataya jab Day 9 mein `if ... is None` use kiya tha?** Day 9 wala `if bio is None:` bilkul valid hai aur use bhi rakh sakte ho. `or` sirf ek shortcut hai jo `None` ke saath empty string `""` ko bhi `"Not set"` bana deta hai; sirf `data.get("bio", "Not set")` akela kaam nahi karta kyunki GitHub JSON mein `"bio"` key maujood hoti hai (value `None` hoti hai).
- **`data.get("login", username).lower()` mein `username` kyun daala jab Day 9 mein `data.get("login")` tha?** Day 9 mein uske aage `.lower()` nahi tha, to `None` aane par bhi crash nahi hota tha. `.lower()` lagane par agar `"login"` key kabhi missing ho to `None.lower()` crash ho jaata — `username` backup default rakhne se `.get()` hamesha string return karta hai. (GitHub `200` response par `"login"` aata hi hai, to ye sirf defensive safety hai.)
- **`.lower()` ko `username` par kyun nahi laga sakte, `data.get("login")` par kyun lagate hain?** Normal accounts ke liye dono same result dete hain; par agar kisi ne account rename kiya ho aur GitHub redirect kare, to `username.lower()` purana naam save kar dega aur `data.get("login").lower()` GitHub ka asli current username save karega (no duplicate later).
- **GitHub `login` par `.strip()` kyun nahi lagate?** Human `input()` mein accidental spaces aa sakti hain, isliye wahan `.strip()` chahiye. GitHub username rules spaces allow nahi karte (par capital letters allow karte hain), isliye `login` par `.lower()` kaafi hai (`.strip()` laga bhi do to harmless hai).
- **Choice 1 ka code seedha `if choice == "1":` mein likhein ya `def check_profile():` function banayein?** Dono chalte hain, par ~25–30 lines ka code `def check_profile():` mein rakhne se menu loop clean aur readable rehta hai (Day 9 style). Function ke andar early exit ke liye `return` use hota hai; seedha `while True:` ke andar `continue` use hota hai.
- **`return`, `continue` aur `break` mein kya farq hai?** `return` function band karke caller par lautata hai; `continue` loop ki sirf current turn skip karke loop ke top par jaata hai; `break` poore loop ko band kar deta hai.
- **`scratch_unique.py` mein `except` mein `UPDATE` nahi tha, par yahan kyun?** Scratch test mein `"Fake Linus"` daal kar duplicate block check karna tha. Real app mein naya data seedha GitHub `200` response se aata hai, isliye duplicate milne par skip karne (Day 9) ke bajaye `except` ko `else:` ki tarah use karke row ko `UPDATE` se refresh karte hain.
- **`check_profile()` ke andar `id` kyun print nahi kar rahe? Kya zaroori hai?** Zaroori nahi hai. GitHub API `id` nahi bhejta — SQLite use `INSERT` ke waqt generate karta hai. Print karne ke liye extra `SELECT id ...` chalana padega, jabki Choice 2 (`SELECT *`) pehle se `id` dikha deta hai.
- **`except` ke andar `expenses` aur `FROM` likhne par extra errors kyun dikhe?** Python `except` block ke andar hue naye crash ko chhupata nahi — wo pehla `IntegrityError` + `"During handling of the above exception, another exception occurred:"` + naya error (`no such table: expenses` / syntax error) sab stack karke dikhaata hai.

