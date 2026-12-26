# Browser operation and recovery

Use the browser provider already bound to the user's Flow tab. Reconnect to the same tab after a tool reset; inspect its authoritative state before resubmitting anything.

In one session, the existing Chrome Flow tab remained listed but explicitly returned `Debugger unattached`; native Chrome accessibility exposed only part of the site and coordinate clicks failed. Opening the **same project in a fresh tab in that same Chrome browser** restored the supported browser controls. Before doing this, check that no unsaved composer content will be lost, and never interpret a disconnected view as a failed generation. The new tab showed all ready assets, and the user-facing project tab was retained.

## Composer missing from accessibility tree

In the observed interface the prompt appears as a container, not a textbox. Read-only DOM inspection found one `div[contenteditable="true"]` with class ProseMirror. The supported locator's fill operation successfully entered text. Reinspect if the page changes; do not assume uniqueness in an editor with multiple panes.

## Panels and model changes

The account panel persisted across route changes; Escape did not close it. A fresh screenshot revealed its top-right close icon. Close the observed panel and re-read the UI before continuing.

Switching from Omni to Veo Quality removed explicit resolution/duration selectors, while the composer summary still displayed the preceding values. Trust available controls cautiously and verify actual output metadata after download. Do not report inherited summary text as an independently confirmed model capability.

## Asynchronous work

Record the job/card/tool handle on submission. Observe progress with reasonable spacing; use the wait for independent local documentation work when safe. Keep an active tool-builder page open until it reaches a saved result. On an observation timeout, inspect the same handle. Retry only after a terminal failure or missing result is verified and the retry remains within authorization and budget.

## Download observation timeout

A tested 1K image download completed into Downloads even though the browser download-event wait timed out and reset the session. Check the site's download state or the specific newly downloaded file before clicking again. Where the environment permits local file inspection, verify name, timestamp, file signature, size and dimensions. Copy verified deliverables to the task artifact directory; do not sweep unrelated downloads into the task.

The video editor's download menu offered **720p 原始大小**, **1080p 已提升畫質** and a disabled 4K upgrade option. All experiment videos were downloaded through the original-size UI option. The single-clip scene export used **下載場景** and arrived directly as an MP4. A custom tool's JSON button produced no observed local file in the test; treat a click or enabled button as an attempted export, not a verified deliverable.

## Project ZIP fallback

In the 2026-10-06 case, original-size individual video downloads sometimes yielded no local file, while the visible project menu's **下載專案** produced a ZIP containing the ready assets. Treat this as an observed fallback, not a guaranteed current control. Before another click, inspect the site/file state to distinguish an already-completed download from a genuine missing result. If the individual route fails, inspect the live project menu and download the project archive when available and authorized. This recovers assets without generating them again.

Validate the ZIP signature, size and member list. Match selected entries to recorded asset titles/editor IDs and extract only the explicit task allowlist. Reject absolute paths, parent traversal and symlink entries; preserve unrelated Downloads. Do not extract the whole archive blindly or include unrelated project assets in deliverables. Record which local clip corresponds to which ready asset. A downloaded archive still needs media metadata/decode and creative review.

Use supported page URLs and current browser APIs. A rejected browser URL or private-endpoint access is not a reason to switch tools to bypass the restriction. A project-menu download is appropriate only when it is independently permitted and exposed in the live UI.

Use the browser's supported file download controls or media-download API. Do not scrape credentials or replay hidden service endpoints to work around the UI.

## Rejected operations

An automatic-review rejection of a 12-credit generation is an authorization gate, not a technical click failure. Preserve the prepared request, explain the exact rejected action and ask for the necessary explicit authorization. Do not submit it through another browser, agent mode, connector or hidden endpoint.
