# 投稿

**繁體中文** · [English](CONTRIBUTING.md) · [Français](CONTRIBUTING.fr.md)

老師、圖書館員、社工，以及家人已經信任的人：補一筆出處。維護者用同一份清單。Repo 擁有者沒有較寬的路。

[地圖首頁](README.zh-Hant.md)。

## 收什麼

- 免費可讀。看建議不用付費，也不用註冊。
- 出處要有名字。只引用廠商的文章不是出處。出處是為那一頁負責的人。
- 一筆一種語言：`en`、`fr` 或 `zh-Hant`。法文版是另一筆。`lang` 是那一頁的語言。
- `reviewed` 是有人打開那一頁、並且願意交給一個家庭的日期。不是出版日。知道出版日就寫在 `source`。
- 365 天內要再打開一次。過期檢查會失敗，直到有人更新 `reviewed`。
- 加拿大政府、學區、公共圖書館、公共機構或加拿大非營利組織出版的，`canada: true`。其餘是 `false`。同一欄裡，加拿大資源排在前面。
- 頁面要對得上那一欄。寫給員工、IT 或資安團隊的備忘，除非同時告訴爸媽或孩子該做什麼，不然不進家庭欄。

## 不收什麼

- 付費牆，以及用來收集電郵的 PDF。
- 目的是叫人去開帳號的頁面。
- 含有真實家人姓名、照片、學校、健康或位置的截圖或例子。
- 你不會交到爸媽手上的頁面。

## 怎麼加一筆

放在代碼區塊外面、對的標題底下，並且三個語言版本都要有。標題可以翻譯。五個欄位不能有出入。

```
- **標題**
  - url: https://
  - source: 出版者 — 文件名（日期）
  - lang: zh-Hant
  - reviewed: YYYY-MM-DD
  - canada: true
```

同一份檔案的英文、法文、繁體中文版本要列出相同的 URL。一個 pull request 可以有好幾筆，只要它們屬於同一個角色或同一個痛點。`reviewed` 填你自己打開那個 URL 的日子。

同一個 URL 在 repo 任何地方，出處、語言、審核日期和 canada 必須相同。這五個欄位就長這樣。以後的 `data/` 檔用同一套，不另起格式。

## 放哪裡

- 角色清單：[爸媽](lists/parents.zh-Hant.md)、[孩子](lists/kids.zh-Hant.md)、[自己先搞懂](lists/self.zh-Hant.md)。
- 痛點在 [README.zh-Hant.md](README.zh-Hant.md)：詐騙與深偽、挑選 AI 工具、家庭隱私、辨認 AI 內容。
- 一筆可以同時出現在一份角色清單和對應的痛點欄。不必放進每個角色。

## 講義

PDF 放進 `handouts/` 時，三份 [講義說明](handouts/README.zh-Hant.md) 都要有 `human: true` 和審核日期。一頁，可列印。沒審過的檔案不放。

```
- **sheet.pdf**
  - file: sheet.pdf
  - source: 出版者 — 文件名（日期）
  - lang: zh-Hant
  - reviewed: YYYY-MM-DD
  - human: true
```

## 檢查

Pull request 跑兩項檢查：

- 死鏈
- 出處、語言、審核日期、加拿大資源在前、365 天期限，以及三個語言版本一致

不要把家人的個資上傳到任何 AI 工具，你加進來的例子也一樣。
