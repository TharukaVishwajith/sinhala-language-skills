import AppKit
import CoreText
// Visual check tool. Build: swiftc -O render_compare.swift -o /tmp/render_compare
// usage: [RSIZE=46] render_compare <out.png> <fontA> <fileA> <fontB> <fileB>
//   draws line N of fileA (black, fontA) above line N of fileB (blue, fontB)
//   font = PostScript name (e.g. FMAbhayax) or a .ttf/.otf file path
//   e.g. render_compare out.png SinhalaSangamMN-Bold uni.txt FMAbhayax uni.txt.fm
// or:    render_compare --cmap <font>   (list code points the font covers)
func mkFont(_ name: String, _ size: CGFloat) -> CTFont {
  if name.hasSuffix(".ttf") || name.hasSuffix(".otf") {
    let dp = CGDataProvider(url: URL(fileURLWithPath: name) as CFURL)!
    return CTFontCreateWithGraphicsFont(CGFont(dp)!, size, nil, nil)
  }
  return CTFontCreateWithName(name as CFString, size, nil)
}
let a = CommandLine.arguments
if a[1] == "--cmap" {
  let f = mkFont(a[2], 40)
  print(CTFontCopyFullName(f))
  let cs = CTFontCopyCharacterSet(f) as CharacterSet
  var out: [String] = []
  for u in 0x20...0x2FFF { if let s = Unicode.Scalar(u), cs.contains(s) { out.append(String(format:"%04X", u)) } }
  print(out.joined(separator:" ")); exit(0)
}
let out = a[1]
var cols: [(String,[String])] = []
var i = 2
while i+1 < a.count { cols.append((a[i], (try! String(contentsOfFile:a[i+1], encoding:.utf8)).components(separatedBy:"\n").filter{!$0.isEmpty})); i += 2 }
let size: CGFloat = CGFloat(Double(ProcessInfo.processInfo.environment["RSIZE"] ?? "40")!), rowH: CGFloat = size * 1.55
var items: [(CTLine, Bool)] = []
var maxW: CGFloat = 0
for ri in 0..<cols[0].1.count { for (ci,(fname,lines)) in cols.enumerated() where ri < lines.count {
  let font = mkFont(fname, size)
  let attr = NSAttributedString(string:lines[ri], attributes:[.init(kCTFontAttributeName as String):font, .init(kCTForegroundColorAttributeName as String):(ci==0 ? CGColor(red:0,green:0,blue:0,alpha:1) : CGColor(red:0.1,green:0.2,blue:0.7,alpha:1))])
  let l = CTLineCreateWithAttributedString(attr); maxW = max(maxW, CGFloat(CTLineGetTypographicBounds(l,nil,nil,nil)))
  items.append((l, ci == cols.count-1)) } }
let W = Int(maxW+30), H = Int(rowH*CGFloat(items.count)+20)
let cs = CGColorSpaceCreateDeviceRGB()
let ctx = CGContext(data:nil,width:W,height:H,bitsPerComponent:8,bytesPerRow:0,space:cs,bitmapInfo:CGImageAlphaInfo.premultipliedLast.rawValue)!
ctx.setFillColor(CGColor(red:1,green:1,blue:1,alpha:1)); ctx.fill(CGRect(x:0,y:0,width:W,height:H))
ctx.setStrokeColor(CGColor(red:0.6,green:0.6,blue:0.6,alpha:1))
for (k,(l,last)) in items.enumerated() {
  ctx.textPosition = CGPoint(x: 15, y: CGFloat(H) - 10 - rowH*CGFloat(k+1) + 18); CTLineDraw(l, ctx)
  if last { let y = CGFloat(H)-10-rowH*CGFloat(k+1); ctx.stroke(CGRect(x:0,y:y,width:CGFloat(W),height:0.5)) }
}
let img = ctx.makeImage()!
let rep = NSBitmapImageRep(cgImage:img)
try! rep.representation(using:.png, properties:[:])!.write(to:URL(fileURLWithPath:out))
