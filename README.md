# <img src="assets/logo.png" width="40" alt=""> Files

A file manager for Windows, written in [Blood](https://github.com/anomalyco/blood) 0.0.26.

```sh
blood build -o files.exe   # then: files.exe [folder]
blood test
```

Everything works from the keyboard; `?` lists the keys in the app.

| Key | Does |
|---|---|
| `j` `k`, `g` `G`, Ctrl+D/U | down/up, top/bottom, half a page |
| `h` `l`, `H` `L` | up a folder/open, back/forward |
| `1`-`9`, `0` | sidebar places |
| Space, `J` `K`, `a` | mark and step down, extend, select all |
| `y` `x` `p`, `r`, `d` | copy, cut, paste, rename, delete (Recycle Bin) |
| `n` `N` | new file, new folder |
| `/`, `:` | filter this folder (Enter returns to the list), edit the path |
| `s` `S`, `.`, `R` | next sort/reverse, hidden files, reload |
| Esc | clear the filter, then the selection |

With nothing selected, actions apply to the outlined cursor row. Arrows, Enter, Backspace,
Alt+arrows, Del, F2, F5 and Ctrl+A/C/X/V/F/L/H/N work too.

- `files.blood`: listing, sorting, path helpers
- `shell.blood`: the Windows shell calls (open, copy, move, recycle)
- `state.blood`: state, messages and `update`
- `view.blood`: drawing and shortcuts
- `main.blood`: the window loop
- `assets/make_icon.py`: draws the app icon (`files.ico`, `logo.png`)
