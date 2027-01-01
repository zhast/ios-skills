import SwiftUI
import AppKit

// Original synthetic teaching fixture. Renders locally on macOS with SwiftUI's
// ImageRenderer. No iPhone simulator, live data, accounts, or app submission.
private let bg = Color(red: 0.055, green: 0.067, blue: 0.072)
private let panel = Color(red: 0.115, green: 0.132, blue: 0.14)
private let accent = Color(red: 0.69, green: 0.94, blue: 0.36)
private let secondary = Color(red: 0.66, green: 0.70, blue: 0.70)
private let blue = Color(red: 0.38, green: 0.77, blue: 0.92)

struct RouteSketch: View {
    var body: some View {
        GeometryReader { g in
            let points: [CGPoint] = [
                .init(x: 0.13, y: 0.70), .init(x: 0.24, y: 0.29),
                .init(x: 0.53, y: 0.24), .init(x: 0.78, y: 0.40)
            ]
            let last: [CGPoint] = [
                .init(x: 0.87, y: 0.58), .init(x: 0.67, y: 0.76),
                .init(x: 0.43, y: 0.74)
            ]
            let scale = min(g.size.width / 280, g.size.height / 155)
            let plotWidth = 280 * scale
            let plotHeight = 155 * scale
            let projected: (CGPoint) -> CGPoint = { point in
                CGPoint(x: (g.size.width - plotWidth) / 2 + point.x * plotWidth,
                        y: (g.size.height - plotHeight) / 2 + point.y * plotHeight)
            }
            ZStack {
                RoundedRectangle(cornerRadius: 22).fill(panel)
                Path { p in
                    for x in stride(from: 0.08, to: 1.0, by: 0.12) {
                        for y in stride(from: 0.12, to: 1.0, by: 0.16) {
                            p.addEllipse(in: CGRect(x: x * g.size.width, y: y * g.size.height, width: 1.8, height: 1.8))
                        }
                    }
                }.fill(.white.opacity(0.12))
                Path { p in
                    for part in [points, last] {
                        p.move(to: projected(part[0]))
                        for point in part.dropFirst() {
                            p.addLine(to: projected(point))
                        }
                    }
                }.stroke(blue, style: StrokeStyle(lineWidth: 3.6, lineCap: .round, lineJoin: .round))
                Circle().strokeBorder(blue, lineWidth: 2).background(Circle().fill(panel))
                    .frame(width: 11, height: 11).position(projected(points[0]))
                RoundedRectangle(cornerRadius: 2).fill(accent).frame(width: 9, height: 9)
                    .position(projected(last[2]))
            }
        }
        .accessibilityLabel("Illustrative route, two recorded sections with a gap")
    }
}

struct FixturePanel: View {
    let refined: Bool
    private func pill(_ title: String) -> some View {
        Text(title).font(.system(size: 10, weight: .bold, design: .rounded))
            .padding(.horizontal, 9).padding(.vertical, 5)
            .foregroundStyle(secondary).background(panel, in: Capsule())
    }
    private func detail(_ title: String, _ value: String) -> some View {
        VStack(alignment: .leading, spacing: 4) {
            Text(title).font(.system(size: 12, weight: .medium, design: refined ? .rounded : .default)).foregroundStyle(secondary)
            Text(value).font(.system(size: refined ? 25 : 18, weight: .semibold, design: refined ? .rounded : .default)).monospacedDigit()
        }.frame(maxWidth: .infinity, alignment: .leading)
    }
    var body: some View {
        VStack(alignment: .leading, spacing: refined ? 17 : 10) {
            HStack {
                Text("9:41").font(.system(size: 13, weight: .semibold))
                Spacer()
                Image(systemName: "wifi")
                Image(systemName: "battery.100")
            }.font(.system(size: 13))
            HStack {
                Text(refined ? "Walk summary" : "Workout details")
                    .font(.system(size: refined ? 20 : 16, weight: .semibold, design: refined ? .rounded : .default))
                Spacer()
                pill("DEMO")
            }
            if refined {
                VStack(spacing: 5) {
                    Text("28:14").font(.system(size: 64, weight: .semibold, design: .rounded)).monospacedDigit()
                    Label("No heart rate recorded", systemImage: "heart.slash")
                        .font(.system(size: 14, weight: .medium, design: .rounded)).foregroundStyle(secondary)
                }.frame(maxWidth: .infinity).padding(.vertical, 16)
                HStack(spacing: 8) { detail("Distance", "1.70 mi"); detail("Avg pace", "16:36/mi") }
                RouteSketch().frame(height: 210)
                HStack {
                    Text("2 sections · GPS gap").font(.system(size: 12, weight: .medium, design: .rounded)).foregroundStyle(secondary)
                    Spacer()
                    Text("Details  ›").font(.system(size: 13, weight: .semibold, design: .rounded)).foregroundStyle(blue)
                }
                Spacer(minLength: 5)
            } else {
                Text("Walk details and recording").font(.system(size: 15, weight: .semibold))
                Text("Session duration").foregroundStyle(secondary).font(.system(size: 12))
                Text("28:14").font(.system(size: 44, weight: .regular)).monospacedDigit()
                VStack(alignment: .leading, spacing: 10) {
                    Text("Recording details").font(.system(size: 15, weight: .semibold))
                    HStack { detail("Distance", "1.70 mi"); detail("Average pace", "16:36/mi") }
                    Text("Average pace uses recorded sections, excluding pauses.")
                        .font(.system(size: 12)).foregroundStyle(secondary).fixedSize(horizontal: false, vertical: true)
                }.padding(14).background(panel, in: RoundedRectangle(cornerRadius: 14))
                VStack(alignment: .leading, spacing: 5) {
                    Text("Route details").font(.system(size: 15, weight: .semibold))
                    RouteSketch().frame(height: 106)
                    Text("This recording has two GPS sections and a gap.").font(.system(size: 12)).foregroundStyle(secondary).fixedSize(horizontal: false, vertical: true)
                }
                VStack(alignment: .leading, spacing: 3) {
                    Text("Heart readings").font(.system(size: 14, weight: .semibold))
                    Text("No heart rate was recorded for this session.").font(.system(size: 12)).foregroundStyle(secondary)
                }.padding(10).frame(maxWidth: .infinity, alignment: .leading)
                    .background(panel, in: RoundedRectangle(cornerRadius: 12))
                Spacer(minLength: 3)
            }
            Text("Done").font(.system(size: 17, weight: .semibold, design: refined ? .rounded : .default))
                .foregroundStyle(bg).frame(maxWidth: .infinity).frame(height: 48)
                .background(.white, in: Capsule())
        }
        .padding(20)
        .frame(width: 322, height: 676)
        .foregroundStyle(.white)
        .background(bg, in: RoundedRectangle(cornerRadius: 29))
    }
}

struct Board: View {
    var body: some View {
        VStack(alignment: .leading, spacing: 15) {
            Text("Same data. Better hierarchy.")
                .font(.system(size: 33, weight: .heavy, design: .rounded))
            Text("Original SwiftUI teaching fixture · synthetic data · macOS-rendered")
                .font(.system(size: 14, weight: .medium)).foregroundStyle(.secondary)
            HStack(alignment: .top, spacing: 20) {
                VStack(alignment: .leading, spacing: 9) {
                    Text("BEFORE  ·  every detail competes").font(.system(size: 12, weight: .bold, design: .rounded)).foregroundStyle(.secondary)
                    FixturePanel(refined: false)
                }
                VStack(alignment: .leading, spacing: 9) {
                    Text("AFTER  ·  one glanceable result").font(.system(size: 12, weight: .bold, design: .rounded)).foregroundStyle(.secondary)
                    FixturePanel(refined: true)
                }
            }
            Text("Same duration and route values. Missing heart rate and route gaps remain visible.").font(.system(size: 13, weight: .medium)).foregroundStyle(.secondary)
        }
        .padding(25)
        .frame(width: 714, alignment: .leading)
        .background(Color(red: 0.96, green: 0.96, blue: 0.94))
        .environment(\.colorScheme, .light)
    }
}

// Strip optional EXIF/text chunks without decoding or changing any pixels.
private func removeOptionalMetadata(_ source: Data) throws -> Data {
    let metadata: Set<String> = ["eXIf", "tEXt", "zTXt", "iTXt"]
    guard source.count >= 8 else {
        throw NSError(domain: "RenderTasteFixture", code: 3)
    }
    var result = Data(source.prefix(8))
    var index = 8
    while index + 12 <= source.count {
        let length = source[index..<(index + 4)].reduce(0) { ($0 << 8) | Int($1) }
        let end = index + 12 + length
        guard end <= source.count else {
            throw NSError(domain: "RenderTasteFixture", code: 4)
        }
        let type = String(decoding: source[(index + 4)..<(index + 8)], as: UTF8.self)
        if !metadata.contains(type) {
            result.append(source[index..<end])
        }
        index = end
    }
    guard index == source.count else {
        throw NSError(domain: "RenderTasteFixture", code: 5)
    }
    return result
}

@main struct RenderTasteFixture {
    @MainActor static func main() throws {
        guard CommandLine.arguments.count == 2 else {
            throw NSError(domain: "RenderTasteFixture", code: 1, userInfo: [NSLocalizedDescriptionKey: "Usage: render-taste <output.png>"])
        }
        let renderer = ImageRenderer(content: Board())
        renderer.scale = 2
        guard let image = renderer.cgImage,
              let bytes = NSBitmapImageRep(cgImage: image).representation(using: .png, properties: [:]) else {
            throw NSError(domain: "RenderTasteFixture", code: 2, userInfo: [NSLocalizedDescriptionKey: "Unable to render PNG"])
        }
        try removeOptionalMetadata(bytes).write(to: URL(fileURLWithPath: CommandLine.arguments[1]), options: .atomic)
        print("Rendered \(image.width) × \(image.height)")
    }
}
