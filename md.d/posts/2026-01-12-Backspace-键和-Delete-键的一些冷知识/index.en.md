https://en.wikipedia.org/wiki/Backspace
https://zh.wikipedia.org/wiki/%E9%80%80%E6%A0%BC%E9%8D%B5
https://ja.wikipedia.org/wiki/%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%E3%83%9A%E3%83%BC%E3%82%B9%E3%82%AD%E3%83%BC

https://ja.wikipedia.org/wiki/%E5%89%8A%E9%99%A4%E3%82%AD%E3%83%BC
https://zh.wikipedia.org/wiki/%E5%88%AA%E9%99%A4%E9%8D%B5
https://en.wikipedia.org/wiki/Delete_key

# A Few Bits of Backspace and Delete Trivia

### Backspace was _not_ originally meant to delete characters

On early **typewriters**, the Backspace key simply moved the carriage back one space so you could type over a character or strike it again. It didn’t actually “erase” anything already on the page.  
It wasn’t until modern computers came along that Backspace came to delete the character before the cursor.

### The ASCII **Delete character (127 / DEL)** originally had nothing to do with keyboards

It’s the last control character in the ASCII table. Back in the **punched tape era**, it meant “this character is no good; skip it.”

- If you made a mistake anywhere on the tape, you could punch out every hole in that position (setting every bit to 1), and the character would be ignored.
    
- That’s why it was called _rubout_.[Wikipedia](https://en.wikipedia.org/wiki/Delete_character?utm_source=chatgpt.com)

### Backspace can send two different ASCII codes

On computer terminals, Backspace sometimes sends **ASCII 8 (^H)** and sometimes **ASCII 127 (^?)**.  
Here’s why:

- Some early terminals sent `^H` when you pressed Backspace.
    
- Other terminals or systems mapped Backspace to ASCII 127 (DEL, or `^?`).
    
- That’s why `stty` can show the erase character as `^?` even though the key you actually press is Backspace.  
    This legacy of terminal compatibility also gave Unix culture a running joke: typing `^H` in plain text to pretend to delete something.[Wikipedia](https://en.wikipedia.org/wiki/Backspace?utm_source=chatgpt.com)

## Quick recap

| Bit of trivia | What it means |
| --- | --- |
| What Backspace originally did | It just moved the carriage back on a typewriter, without actually erasing anything.[Wikipedia](https://en.wikipedia.org/wiki/Backspace?utm_source=chatgpt.com) |
| Why there’s both `^H` and `^?` | A holdover from early terminals: different implementations used different mappings.[Wikipedia](https://en.wikipedia.org/wiki/Backspace?utm_source=chatgpt.com) |
| The Mac’s curious Delete key | On a Mac, Backspace is labeled Delete, but it doesn’t delete forward.[Wikipedia](https://en.wikipedia.org/wiki/Delete_key?utm_source=chatgpt.com) |
| What Delete originally meant | ASCII DEL marked a character on punched tape as discarded.[Wikipedia](https://en.wikipedia.org/wiki/Delete_character?utm_source=chatgpt.com) |
| What the keys do in GUIs | Delete can also remove objects; Backspace used to double as the browser’s Back button.[Mado no Mori](https://forest.watch.impress.co.jp/docs/news/1003596.html?utm_source=chatgpt.com) |

^H epanorthosis gikun (義訓, ぎくん) ateyomi (当て読み, あてよみ)

### What is epanorthosis?

- It’s a **figure of speech**.
    
- It’s when you **correct yourself, take something back, or put it more strongly** in mid-sentence.

In English, you can say:

- semantic reading
    
- meaning-based furigana
    
- gikun (a direct romanization commonly used in academic writing)