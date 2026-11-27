// shot.swift: render a local HTML or SVG file to a PNG, headless (no window is shown, no focus taken).
// usage: shot <file.html|file.svg> <width> <height> <out.png> [scale]
import Cocoa
import WebKit

let a = CommandLine.arguments
guard a.count >= 5, let w = Double(a[2]), let h = Double(a[3]) else {
    FileHandle.standardError.write("usage: shot <file> <width> <height> <out.png> [scale]\n".data(using: .utf8)!)
    exit(2)
}
let scale = a.count > 5 ? (Double(a[5]) ?? 1.0) : 1.0
// "file.html#2" keeps its fragment (the page may read location.hash to pick a screen).
let parts = a[1].split(separator: "#", maxSplits: 1, omittingEmptySubsequences: false)
let src = URL(fileURLWithPath: String(parts[0]))
let fragment = parts.count > 1 ? String(parts[1]) : nil
let out = URL(fileURLWithPath: a[4])

let app = NSApplication.shared
app.setActivationPolicy(.prohibited)

final class Nav: NSObject, WKNavigationDelegate {
    let done: () -> Void
    init(_ d: @escaping () -> Void) { done = d }
    func webView(_ v: WKWebView, didFinish n: WKNavigation!) { done() }
    func webView(_ v: WKWebView, didFail n: WKNavigation!, withError e: Error) { FileHandle.standardError.write("fail: \(e)\n".data(using: .utf8)!); exit(1) }
    func webView(_ v: WKWebView, didFailProvisionalNavigation n: WKNavigation!, withError e: Error) { FileHandle.standardError.write("fail: \(e)\n".data(using: .utf8)!); exit(1) }
}

let cfg = WKWebViewConfiguration()
let web = WKWebView(frame: NSRect(x: 0, y: 0, width: w, height: h), configuration: cfg)
web.setValue(false, forKey: "drawsBackground")
let win = NSWindow(contentRect: NSRect(x: -20000, y: -20000, width: w, height: h), styleMask: [.borderless], backing: .buffered, defer: false)
win.contentView = web
win.orderBack(nil)

let nav = Nav {
    // let CSS animations settle for a moment before the snapshot
    DispatchQueue.main.asyncAfter(deadline: .now() + 0.8) {
        let c = WKSnapshotConfiguration()
        c.rect = NSRect(x: 0, y: 0, width: w, height: h)
        c.snapshotWidth = NSNumber(value: w * scale)
        web.takeSnapshot(with: c) { img, err in
            guard let img = img, let tiff = img.tiffRepresentation, let rep = NSBitmapImageRep(data: tiff),
                  let png = rep.representation(using: .png, properties: [:]) else {
                FileHandle.standardError.write("snapshot failed: \(String(describing: err))\n".data(using: .utf8)!); exit(1)
            }
            do { try png.write(to: out) } catch { FileHandle.standardError.write("write failed: \(error)\n".data(using: .utf8)!); exit(1) }
            exit(0)
        }
    }
}
web.navigationDelegate = nav
var comps = URLComponents(url: src, resolvingAgainstBaseURL: false)!
comps.fragment = fragment
web.loadFileURL(comps.url ?? src, allowingReadAccessTo: src.deletingLastPathComponent())
DispatchQueue.main.asyncAfter(deadline: .now() + 20) { FileHandle.standardError.write("timeout\n".data(using: .utf8)!); exit(1) }
app.run()
