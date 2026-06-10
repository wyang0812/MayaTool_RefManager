import maya.cmds as cmds
import os

# Global dictionary to temporarily store paths pending replacement
pending_refs = {}

def browse_file(ref_node):
    """Open file browser to select a new file, but do not load it yet."""
    current_path = pending_refs[ref_node]['current']
    
    # Default open location is the original file's folder, else project root
    start_dir = os.path.dirname(current_path) if current_path else cmds.workspace(q=True, rd=True)

    # Call Maya's built-in file dialog
    files = cmds.fileDialog2(fileFilter="Maya Files (*.ma *.mb);;All Files (*.*)", 
                             dialogStyle=2, 
                             startingDirectory=start_dir, 
                             fileMode=1, 
                             caption=f"Select new file for {ref_node}")

    if files and len(files) > 0:
        new_path = files[0]
        # Update pending dictionary
        pending_refs[ref_node]['new'] = new_path
        
        # Update UI text field and change background color (greenish) to indicate change
        text_field = pending_refs[ref_node]['textField']
        cmds.textField(text_field, edit=True, text=new_path, backgroundColor=[0.2, 0.4, 0.2])

def apply_all_changes(*args):
    """Execute the actual replacement."""
    updated_count = 0
    cmds.warning("Starting batch update, please wait...")
    
    for ref_node, data in pending_refs.items():
        # Get the latest path from the text field (allows manual tweaking)
        new_path = cmds.textField(data['textField'], query=True, text=True)
        current_path = data['current']

        # Only update if the path has changed
        if new_path and new_path != current_path:
            try:
                # Execute Reference update
                cmds.file(new_path, loadReference=ref_node)
                print(f"[SUCCESS] Updated: {ref_node} -> {new_path}")
                updated_count += 1
                
                # After update, reset UI color and update current path in memory
                cmds.textField(data['textField'], edit=True, backgroundColor=[0.2, 0.2, 0.2])
                data['current'] = new_path
            except Exception as e:
                print(f"[FAILED] Could not update {ref_node}. Error: {e}")

    print(f"--- Batch update complete! {updated_count} files updated. ---")

def build_ui():
    """Build the UI."""
    global pending_refs
    pending_refs = {} # Clear pending cache on open

    window_name = "BatchReplaceRefUI"
    if cmds.window(window_name, exists=True):
        cmds.deleteUI(window_name)

    # Set up the window (Increased width to 1000 to fit long names)
    window = cmds.window(window_name, title="Batch Replace References", widthHeight=(1000, 400))
    cmds.columnLayout(adjustableColumn=True)

    # Top Instructions
    instructions = (
        " 1. Click [Browse] to set new paths (Rows will turn green, but files are NOT loaded yet).\n"
        " 2. Once all paths are ready, click [Execute All Updates] at the bottom."
    )
    cmds.text(label=instructions, align='left', font='boldLabelFont', height=40, backgroundColor=[0.15, 0.15, 0.15])
    cmds.separator(height=10, style='in')

    # Create scroll layout area
    scroll_layout = cmds.scrollLayout(childResizable=True, height=300)

    # Only get top-level reference files matching the Native Editor
    top_level_refs = []
    ref_files = cmds.file(query=True, reference=True) or []
    
    for f in ref_files:
        try:
            node = cmds.file(f, query=True, referenceNode=True)
            if node:
                top_level_refs.append(node)
        except:
            continue

    # Build the UI list
    for ref_node in top_level_refs:
        try:
            current_path = cmds.referenceQuery(ref_node, filename=True, unresolvedName=True)
        except:
            continue

        # [修正點] 將 columnWidth4 的第一個數值(節點名稱寬度) 從 120 增加到 250
        cmds.rowLayout(numberOfColumns=4, columnWidth4=(250, 250, 250, 80), adjustableColumn=3, columnAttach4=['both', 'both', 'both', 'both'])

        # 這裡把文字對齊從 'right' 改成 'left'，這樣即使名字超長，也會優先顯示開頭
        cmds.text(label=ref_node, align='left', font='obliqueLabelFont')
        cmds.textField(text=current_path, editable=False, backgroundColor=[0.12, 0.12, 0.12])
        new_path_field = cmds.textField(text=current_path, backgroundColor=[0.2, 0.2, 0.2])
        cmds.button(label="Browse", command=lambda x, rn=ref_node: browse_file(rn))

        cmds.setParent('..') # End rowLayout

        pending_refs[ref_node] = {
            'current': current_path,
            'new': current_path,
            'textField': new_path_field
        }

    cmds.setParent('..') # End scrollLayout

    cmds.separator(height=10, style='in')
    
    # Bottom Action Button
    cmds.button(label="Execute All Updates", height=50, backgroundColor=[0.8, 0.4, 0.1], command=apply_all_changes)
    print(f"--- Batch update complete! {updated_count} files updated. ---")
    cmds.confirmDialog(title="替換完成", message=f"成功替換了 {updated_count} 個參考檔案！", button=["OK"])

    cmds.showWindow(window)

# Run UI
def run():
    build_ui()