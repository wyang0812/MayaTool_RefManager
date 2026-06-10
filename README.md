# Maya Reference Manager (參考檔案管理工具集)

本工具使用Gemini協助製作  
這是一套專為 Maya 動畫與場景整理流程設計的 Python 工具包。  
透過自動化的批次操作與節點清理腳本，大幅減少手動整理場景的時間。  
工具集內建標準的「建立參考 (Create Reference)」邏輯，而不是傳統的直接匯入 (Import) 方式，  
藉此確保大型動畫專案中的場景整潔度與節點關聯性的完整。

---

## 🛠️ 安裝方法 (Installation)

1. 下載專案後，將內部的 `Reference_manager` 資料夾完整放入 Maya 的腳本目錄中：
   * `Documents\maya\scripts\`
2. 打開 Maya 軟體。
3. 將最外層的 `Install.mel` 檔案，直接用滑鼠拖曳進 Maya 的 3D 視圖 (Viewport) 中放開。
4. 您的 `Custom` 工具列 (Shelf) 上會自動生成四個帶有專屬圖示的按鈕，點選即可使用！

*(備註：本工具包支援 Maya 2020 至 2025 版本，並內建熱重載模組機制，方便開發與更新)*

---

## 🌟 核心功能 (Features)

本工具包包含以下四個獨立模組，涵蓋了輕度與重度運算的場景整理需求：

### 1. Batch Create Reference (批次建立參考)
* **圖示標籤**：`B-Create`
* **功能說明**：開啟視覺化清單，可從不同資料夾選取多個檔案，並一鍵批次將它們以 Reference 的形式載入場景。

### 2. Batch Replace Reference (批次替換參考)
* **圖示標籤**：`B-Replace`
* **功能說明**：自動列出目前場景中所有的頂層參考檔案。使用者可以先透過 [Browse] 預覽並指定新的替換路徑，確認無誤後再一鍵全部替換。

### 3. Delete Unknown Nodes (清理未知節點)
* **圖示標籤**：`DelUnkown`
* **功能說明**：一鍵解鎖並清除場景中殘留的未知節點 (`unknown`, `unknownDag`, `unknownTransform`)，同時移除無用的外掛殘留紀錄，解決無法正常存檔或報錯的問題。

### 4. Remove Unloaded References (移除未載入參考)
* **圖示標籤**：`RmUnload`
* **功能說明**：掃描場景，一鍵將所有狀態為「未載入 (Unloaded)」的殘留 Reference 節點徹底刪除，保持 Reference Editor 的乾淨。

