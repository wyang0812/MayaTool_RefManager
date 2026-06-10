import maya.cmds as cmds
import os

def Batch_create_reference_ui():
    window_name = "Batch_create_reference_UI"
    if cmds.window(window_name, exists=True):
        cmds.deleteUI(window_name)
    
    window = cmds.window(window_name, title="Batch Create Reference", widthHeight=(500, 400))
    
    cmds.columnLayout(adjustableColumn=True, rowSpacing=5)
    
    cmds.text(label="Add files from different folders, then Create Reference All:", align="left", height=30)
    
    cmds.textScrollList("refFileList", numberOfRows=15, allowMultiSelection=True)
    
    cmds.button(label="+ Add Files", command=add_files_to_list, height=40, backgroundColor=[0.3, 0.5, 0.3])
    cmds.button(label="- Remove Selected", command=remove_selected_items)
    cmds.separator(height=10, style="in")
    cmds.button(label=">>> Create Reference All <<<", command=execute_batch_reference, height=50, backgroundColor=[0.8, 0.5, 0.2])
    
    cmds.showWindow(window)

def add_files_to_list(*args):
    file_paths = cmds.fileDialog2(fileMode=4, caption="Add Files", okCaption="Add")
    
    if file_paths:
        for path in file_paths:
            cmds.textScrollList("refFileList", edit=True, append=path)

def remove_selected_items(*args):
    selected_items = cmds.textScrollList("refFileList", query=True, selectItem=True)
    
    if selected_items:
        for item in selected_items:
            cmds.textScrollList("refFileList", edit=True, removeItem=item)

def execute_batch_reference(*args):
    all_files = cmds.textScrollList("refFileList", query=True, allItems=True)
    
    if not all_files:
        cmds.warning("List is empty!")
        return
    
    success_count = 0
    
    print("--- Start Batch Reference ---")
    for path in all_files:
        try:
            file_name = os.path.basename(path)
            namespace_name = os.path.splitext(file_name)[0]
            
            cmds.file(path, reference=True, namespace=namespace_name)
            print("Reference Created: {}".format(namespace_name))
            success_count += 1
        except Exception as e:
            print("Failed {}: {}".format(path, e))
            
    cmds.confirmDialog(title="Done", message="Created Reference for {} files successfully!".format(success_count), button=["OK"])

# 執行主程式
def run():
    Batch_create_reference_ui()