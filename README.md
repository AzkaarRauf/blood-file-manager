# Files

A file manager for Windows, written in [Blood](https://github.com/anomalyco/blood) 0.0.26.

```sh
blood build -o files.exe   # then: files.exe [folder]
blood test
```

| Key | Does |
|---|---|
| Enter, Backspace, Alt+Left/Right | open, up, back/forward |
| Ctrl+L, Ctrl+F | edit the path, filter this folder |
| Ctrl+C / X / V, Del, F2 | copy, cut, paste, delete (Recycle Bin), rename |
| Ctrl+N, Ctrl+Shift+N | new file, new folder |
| Ctrl+A, Shift/Ctrl+click | select several |
| Ctrl+H, F5 | hidden files, reload |

- `files.blood`: listing, sorting, path helpers
- `shell.blood`: the Windows shell calls (open, copy, move, recycle)
- `state.blood`: state, messages and `update`
- `view.blood`: drawing and shortcuts
- `main.blood`: the window loop
