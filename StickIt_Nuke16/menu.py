# ============================================================
#  Hagbarth Tools - StickIt  (adicione estas linhas ao seu menu.py)
# ============================================================
toolbar = nuke.toolbar("Nodes")
m = toolbar.addMenu("Hagbarth Tools", icon="h_tools.png")
m.addCommand("StickIt", "nuke.createNode(\"h_stickit\")", icon="h_stickit.png")
