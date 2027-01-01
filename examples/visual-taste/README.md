# Original native SwiftUI teaching fixture

This standalone example renders two static versions of the same fictional recap. It is an intentionally simplified visual demonstration, not a production app, not an iPhone screenshot, and not proof of interaction or accessibility behavior. Both panels show the same duration, distance, average pace, missing heart rate, and two route sections with a gap. The route is invented and zero real health or location data is used.

On macOS 13 or later with Xcode and SwiftUI available:
```sh
swiftc -parse-as-library examples/visual-taste/render.swift -o /tmp/render-taste
/tmp/render-taste /tmp/taste-before-after.png
cp /tmp/taste-before-after.png assets/readme/taste-before-after.png
```

Compare the grouping and font roles. For real app changes use native iOS simulator captures and tests, including large text, light/dark, missing GPS, failed-save and actual Details navigation. This specimen is not a complete app UI and its Details button is illustrative.
