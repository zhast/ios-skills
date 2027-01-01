// Original, local-only native screenshot compositor.
// swift compose_screenshot.swift capture.png panel.png recipe.json
import CoreGraphics
import CoreText
import CryptoKit
import Foundation
import ImageIO

struct Recipe: Decodable {
    let width: Int
    let height: Int
    let background: String
    let foreground: String
    let headline: [String]
    let accent: String?
    let subtitle: String?
}

struct Failure: Error, LocalizedError {
    let message: String
    var errorDescription: String? { message }
    init(_ message: String) { self.message = message }
}

func color(_ hex: String) throws -> CGColor {
    let s = hex.hasPrefix("#") ? String(hex.dropFirst()) : hex
    guard s.count == 6, let value = UInt32(s, radix: 16) else {
        throw Failure("Use six-digit RGB colors, e.g. #101214.")
    }
    return CGColor(srgbRed: CGFloat((value >> 16) & 255) / 255,
                   green: CGFloat((value >> 8) & 255) / 255,
                   blue: CGFloat(value & 255) / 255, alpha: 1)
}

func textLine(_ s: String, font: CTFont, color: CGColor) -> CTLine {
    let attributes: [NSAttributedString.Key: Any] = [
        NSAttributedString.Key(kCTFontAttributeName as String): font,
        NSAttributedString.Key(kCTForegroundColorAttributeName as String): color
    ]
    return CTLineCreateWithAttributedString(NSAttributedString(string: s, attributes: attributes))
}

func width(_ line: CTLine) -> CGFloat {
    CGFloat(CTLineGetTypographicBounds(line, nil, nil, nil))
}

func fit(_ strings: [String], _ fontName: String, _ size: CGFloat, _ maxWidth: CGFloat, _ ink: CGColor) -> CTFont {
    var font = CTFontCreateWithName(fontName as CFString, size, nil)
    let widest = strings.map { width(textLine($0, font: font, color: ink)) }.max() ?? 0
    if widest > maxWidth {
        font = CTFontCreateWithName(fontName as CFString, size * maxWidth / widest, nil)
    }
    return font
}

// ImageIO can add an EXIF orientation record even to a freshly rendered canvas.
// Remove optional text/EXIF chunks from the new PNG, preserving color profile,
// IDAT, CRCs of retained chunks, and actual image pixels.
func cleanPNG(_ data: Data) throws -> Data {
    let signature: [UInt8] = [137, 80, 78, 71, 13, 10, 26, 10]
    guard data.starts(with: signature) else { throw Failure("Expected PNG data.") }
    var cleaned = Data(signature)
    let remove: Set<String> = ["eXIf", "tEXt", "zTXt", "iTXt"]
    var cursor = 8
    while cursor + 12 <= data.count {
        let count = data[cursor..<cursor+4].reduce(0) { ($0 << 8) | Int($1) }
        let end = cursor + count + 12
        guard end <= data.count else { throw Failure("Truncated PNG.") }
        let kind = String(decoding: data[cursor+4..<cursor+8], as: UTF8.self)
        if !remove.contains(kind) { cleaned.append(data[cursor..<end]) }
        cursor = end
        if kind == "IEND" {
            guard cursor == data.count else { throw Failure("Unexpected bytes after PNG end.") }
            return cleaned
        }
    }
    throw Failure("Incomplete PNG.")
}

func run() throws {
    guard CommandLine.arguments.count == 4 else {
        throw Failure("Usage: swift compose_screenshot.swift capture.png panel.png recipe.json")
    }
    let input = URL(fileURLWithPath: CommandLine.arguments[1])
    let output = URL(fileURLWithPath: CommandLine.arguments[2])
    let config = URL(fileURLWithPath: CommandLine.arguments[3])
    let recipe = try JSONDecoder().decode(Recipe.self, from: Data(contentsOf: config))
    let fm = FileManager.default
    guard output.pathExtension.lowercased() == "png", !fm.fileExists(atPath: output.path) else {
        throw Failure("Choose a fresh .png output path; existing files are never overwritten.")
    }
    guard (200...8192).contains(recipe.width), (200...8192).contains(recipe.height),
          recipe.width * recipe.height <= 32_000_000,
          (1...3).contains(recipe.headline.count),
          recipe.headline.allSatisfy({ !$0.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty && !$0.contains("\n") }),
          !(recipe.subtitle?.contains("\n") ?? false) else {
        throw Failure("Use reasonable canvas dimensions, 1–3 nonempty headline lines, and an optional one-line subtitle.")
    }
    let background = try color(recipe.background)
    let foreground = try color(recipe.foreground)
    let accent = try recipe.accent.map(color) ?? foreground
    let sourceData = try Data(contentsOf: input)
    guard let source = CGImageSourceCreateWithData(sourceData as CFData, nil),
          CGImageSourceGetCount(source) == 1,
          let type = CGImageSourceGetType(source) as String?,
          ["public.png", "public.jpeg"].contains(type),
          let image = CGImageSourceCreateImageAtIndex(source, 0, nil),
          image.width > 0 && image.height > 0 else {
        throw Failure("Use one actual PNG/JPEG capture, not a document or animation.")
    }
    let properties = CGImageSourceCopyPropertiesAtIndex(source, 0, nil) as? [CFString: Any]
    if let orientation = properties?[kCGImagePropertyOrientation] as? Int, orientation != 1 {
        throw Failure("Normalize capture orientation first; this compositor does not silently rotate native captures.")
    }
    guard [.none, .noneSkipFirst, .noneSkipLast].contains(image.alphaInfo) else {
        throw Failure("Use an opaque RGB capture; remove an alpha channel on a verified copy first.")
    }

    let w = CGFloat(recipe.width), h = CGFloat(recipe.height)
    guard let ctx = CGContext(data: nil, width: recipe.width, height: recipe.height,
        bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpace(name: CGColorSpace.sRGB)!,
        bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) else {
        throw Failure("Cannot allocate canvas.")
    }
    ctx.setFillColor(background)
    ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
    ctx.textMatrix = .identity
    let margin = (min(w, h) * 0.058).rounded(.up)
    let textWidth = w - 2 * margin
    let headlineFont = fit(recipe.headline, "AvenirNext-Bold", min(w * 0.105, h * 0.095), textWidth, foreground)
    guard CTFontGetSize(headlineFont) >= min(w,h) * 0.043 else {
        throw Failure("Headline is too long for a legible panel. Use shorter copy or explicit line breaks.")
    }
    var top = h - margin
    func draw(_ s: String, _ font: CTFont, _ ink: CGColor) {
        let line = textLine(s, font: font, color: ink)
        let ascent = CTFontGetAscent(font), descent = CTFontGetDescent(font)
        ctx.textPosition = CGPoint(x: (w - width(line)) / 2, y: top - ascent)
        CTLineDraw(line, ctx)
        top -= ascent + descent + CTFontGetLeading(font)
    }
    for (i, s) in recipe.headline.enumerated() {
        draw(s, headlineFont, i == recipe.headline.count - 1 ? accent : foreground)
    }
    if let subtitle = recipe.subtitle, !subtitle.isEmpty {
        top -= margin * 0.35
        let subFont = fit([subtitle], "AvenirNext-Medium", min(w * 0.043, h * 0.04), textWidth, foreground)
        guard CTFontGetSize(subFont) >= min(w,h) * 0.027 else {
            throw Failure("Subtitle is too long; shorten it rather than shrinking it into illegibility.")
        }
        draw(subtitle, subFont, foreground)
    }
    let pictureTop = (top - margin * 0.65).rounded(.down)
    let pictureHeight = pictureTop - margin
    guard pictureHeight > h * 0.45 else {
        throw Failure("Not enough room for the real UI. Shorten copy or choose a suitable canvas.")
    }
    let scale = min(1, textWidth / CGFloat(image.width), pictureHeight / CGFloat(image.height))
    let iw = (CGFloat(image.width) * scale).rounded(.down)
    let ih = (CGFloat(image.height) * scale).rounded(.down)
    guard iw >= 1 && ih >= 1 else { throw Failure("Empty image fit.") }
    let rect = CGRect(x: ((w - iw) / 2).rounded(.down),
                      y: (margin + (pictureHeight - ih) / 2).rounded(.down),
                      width: iw, height: ih)
    ctx.interpolationQuality = .high
    ctx.draw(image, in: rect)
    guard let result = ctx.makeImage() else { throw Failure("Canvas render failed.") }
    let buffer = NSMutableData()
    guard let destination = CGImageDestinationCreateWithData(buffer, "public.png" as CFString, 1, nil) else {
        throw Failure("PNG destination unavailable.")
    }
    CGImageDestinationAddImage(destination, result, nil)
    guard CGImageDestinationFinalize(destination) else { throw Failure("PNG encoding failed.") }
    let png = try cleanPNG(buffer as Data)
    try png.write(to: output, options: .withoutOverwriting)
    // Coordinates are top-left pixel positions for an independent readback.
    let receipt: [String: Any] = [
        "source_sha256": SHA256.hash(data: sourceData).map { String(format: "%02x", $0) }.joined(),
        "output_sha256": SHA256.hash(data: png).map { String(format: "%02x", $0) }.joined(),
        "source_pixels": [image.width, image.height],
        "output_pixels": [recipe.width, recipe.height],
        "ui_rect_top_left": [Int(rect.minX), Int(h - rect.maxY), Int(rect.width), Int(rect.height)],
        "scale": Double(scale), "cropped": false, "color_space": "sRGB"
    ]
    let receiptData = try JSONSerialization.data(withJSONObject: receipt, options: [.prettyPrinted, .sortedKeys])
    print(String(decoding: receiptData, as: UTF8.self))
}
do {
    try run()
} catch {
    FileHandle.standardError.write(Data(("Error: " + error.localizedDescription + "\n").utf8))
    exit(1)
}
