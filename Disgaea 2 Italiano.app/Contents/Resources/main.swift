import AppKit
let app = NSApplication.shared
app.setActivationPolicy(.regular)
app.activate(ignoringOtherApps: true)
func alert(_ title:String,_ body:String,_ buttons:[String]) -> NSAlert {
    let a = NSAlert()
    a.messageText = title
    a.informativeText = body
    for label in buttons { a.addButton(withTitle:label) }
    return a
}
let backup = FileManager.default.homeDirectoryForCurrentUser.appendingPathComponent("Library/Application Support/Steam/steamapps/common/Disgaea 2 PC/SUB_DATA.DAT.original-mac")
let restore = FileManager.default.fileExists(atPath:backup.path)
let intro = "Quit the game first. Only SUB_DATA.DAT in your Mac Steam installation changes. The Mac executable, opening movie and saves stay untouched."
let prompt = alert("Disgaea 2  ·  Italiano",intro + (restore ? "\n\nRestore the verified English backup?" : "\n\nKeep the original v1.0 EXE beside this app. Verify builds the translation in memory. Install also saves an English backup."),restore ? ["Cancel","Restore English"] : ["Verify only","Cancel","Install Italian"])
let choice = prompt.runModal().rawValue - 1000
if choice == (restore ? 0 : 1) { exit(0) }
let action = restore ? "restore" : choice == 0 ? "verify" : "install"
let filename = "Disgaea 2 PC - Traduzione italiana v1.0.exe"
var exe = Bundle.main.bundleURL.deletingLastPathComponent().appendingPathComponent(filename)
if action != "restore" && !FileManager.default.isReadableFile(atPath: exe.path) {
    // Gatekeeper can launch a downloaded app from an isolated directory.
    let picker = NSOpenPanel()
    picker.message = "Select the original " + filename + " from the folder containing this app."
    picker.canChooseDirectories = false
    picker.allowsMultipleSelection = false
    guard picker.runModal() == .OK, let selected = picker.url else { exit(0) }
    exe = selected
}
let task = Process()
task.executableURL = URL(fileURLWithPath:"/usr/bin/python3")
task.arguments = ["-I","-B",Bundle.main.path(forResource:"patch",ofType:"py")!,action,exe.path]
let pipe = Pipe()
task.standardError = pipe
task.standardOutput = FileHandle.nullDevice
let wait = alert("Disgaea 2  ·  Italiano",restore ? "Checking the backup…" : "Building and checking the Italian archive. This may take a few minutes. Keep the game closed.",[])
let bar = NSProgressIndicator(frame:NSRect(x:0,y:0,width:280,height:16))
bar.isIndeterminate = true
bar.startAnimation(nil)
wait.accessoryView = bar
wait.window.standardWindowButton(.closeButton)?.isEnabled = false
wait.window.center()
wait.window.makeKeyAndOrderFront(nil)
do {
    try task.run()
    while task.isRunning { RunLoop.current.run(until:Date(timeIntervalSinceNow:0.1)) }
    wait.window.orderOut(nil)
    let message = String(decoding:pipe.fileHandleForReading.readDataToEndOfFile(),as:UTF8.self)
    let done = action == "verify" ? "Verified the Italian archive. No changes made." : restore ? "Restored the original English archive." : "Installed Italian. Select English in the game. Open this app again to restore English."
    _ = alert(task.terminationStatus == 0 ? "Complete" : "Stopped",task.terminationStatus == 0 ? done : message,["OK"]).runModal()
} catch {
    wait.window.orderOut(nil)
    _ = alert("Could not start",error.localizedDescription,["OK"]).runModal()
}
