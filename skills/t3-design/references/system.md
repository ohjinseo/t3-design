# Desktop system

Source snapshot [T3 Code 25887c9](https://github.com/pingdotgg/t3code/tree/25887c9f4121e258bfaa1f8065ffa85fccf30c13). These measurements assume a 16px root. If a source changes, check the corresponding role before changing a project. This is a design reference, independent of the T3 host.

|Where to look in the snapshot|Observed convention|
|---|---|
|packages/shared/src/themePalettes.ts · T3_CODE_DARK_THEME_COLORS|Black sidebar, #0a0a0a canvas, #111111 surface, #191919 rule, #346bf1 primary, #f5f5f5 text, #818181 secondary text, #1a1b1b active sidebar row|
|apps/web/src/index.css|System sans, Inter Variable fallback, SF Mono and Menlo for code. Control radius 8px, rail inset 8px, row inset 10px|
|apps/web/src/components/sidebar/SidebarThreadRow.tsx|Lucide icons, minimum 36px row, 14px type, 10px gap|
|apps/web/src/components/sidebar/SidebarProjectFolderHeader.tsx|32px group row, 16px folder, 12px chevron|
|apps/web/src/components/ui/button.tsx|Desktop default 32px, compact 28px, 14px compact icons|
|apps/web/src/components/ui/command.tsx|36rem max width, 8px list inset, rounded option, keyboard footer|

## Adaptation defaults

Use a 200–280px resizable rail if navigation is persistent. Start with 14px body and 12px secondary labels. Reserve monospace for identifiers, measurements and logs. Increase muted contrast where necessary. Give comparison columns common units. Accent the primary action and active tab, with color and text together for failures. Use separators between regions and avoid framing every value. Keep fine pointer icons 14–16px with a larger button target. Keyboard focus and persistent selection are distinct.

For narrow windows, collapse the rail first, preserve the search action and place the inspector below the list. For long traces render a window of rows and preserve the selected event ID. Dismiss menus on Escape with focus restoration. Don't intercept editing keys in text inputs.
