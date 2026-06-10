import maya.cmds as cmds

def remove_unloaded_references():
    # 獲取場景中所有的 reference nodes
    refs = cmds.ls(references=True)
    
    removed_count = 0
    
    for ref in refs:
        # 忽略系統預設的 sharedReferenceNode
        if ref == "sharedReferenceNode":
            continue
            
        try:
            # 檢查是否已載入 (isLoaded)
            if not cmds.referenceQuery(ref, isLoaded=True):
                # 獲取該 reference 對應的檔案路徑
                ref_file = cmds.referenceQuery(ref, filename=True)
                
                # 執行移除指令
                cmds.file(ref_file, removeReference=True)
                print(f"已移除 Unloaded Reference: {ref}")
                removed_count += 1
        except Exception as e:
            print(f"無法移除 {ref}: {e}")
            
    print(f"--- 清理完成，共移除了 {removed_count} 個未載入的 Reference ---")
    cmds.inViewMessage(amg=f'<hl>清理完成</hl> 共移除了 {removed_count} 個未載入的 Reference', pos='midCenter', fade=True)

def run():
    remove_unloaded_references()