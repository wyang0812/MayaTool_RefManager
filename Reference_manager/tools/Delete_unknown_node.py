import maya.cmds as cmds

def delete_unknown_nodes():
    print("--- 開始清理未知節點 ---")
    
    # 1. 搜尋場景中所有類型的未知節點
    # unknown: 一般未知節點, unknownDag/Transform: 帶有層級關係的未知節點
    unknown_nodes = cmds.ls(type=['unknown', 'unknownDag', 'unknownTransform'])
    
    if not unknown_nodes:
        print("恭喜！場景中沒有發現未知節點 (Unknown Nodes)。")
        cmds.inViewMessage(amg='<hl>場景很乾淨</hl> 沒有發現未知節點', pos='midCenter', fade=True)
        return

    count = 0
    for node in unknown_nodes:
        # 檢查節點是否存在 (有時候刪除一個會連帶刪除其他的，所以要檢查)
        if cmds.objExists(node):
            try:
                # 2. 解鎖節點 (未知節點通常會被系統自動鎖定，必須先解鎖)
                cmds.lockNode(node, lock=False)
                
                # 3. 刪除節點
                cmds.delete(node)
                print(f"已刪除: {node}")
                count += 1
            except Exception as e:
                print(f"刪除失敗 {node}: {e}")

    # 4. 清理無用的插件紀錄 (這是引發錯誤的另一半原因)
    unknown_plugins = cmds.unknownPlugin(query=True, list=True)
    if unknown_plugins:
        for plugin in unknown_plugins:
            try:
                cmds.unknownPlugin(plugin, remove=True)
                print(f"已移除未知插件紀錄: {plugin}")
            except Exception as e:
                print(f"移除插件紀錄失敗 {plugin}: {e}")

    print(f"--- 清理完成，共刪除了 {count} 個未知節點 ---")
    print("現在請嘗試重新存檔。")
    cmds.inViewMessage(amg=f'<hl>清理完成</hl> 共刪除了 {count} 個未知節點', pos='midCenter', fade=True)

def run():
    delete_unknown_nodes()