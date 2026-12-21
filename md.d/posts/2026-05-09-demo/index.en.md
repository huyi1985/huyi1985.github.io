## Lowercase to Uppercase

Take the bitwise complement of 32 to create a mask.

```
~ 0 0 1 0 0 0 0 0  (32)
-------------------
  1 1 0 1 1 1 1 1  (mask)
```

Apply bitwise AND to the character 'a' and the mask to turn it into 'A'.

```
  0 1 1 0 0 0 0 1  (97 = 'a')
& 1 1 0 1 1 1 1 1  (mask)
-------------------
  0 1 0 0 0 0 0 1  (65 = 'A')
```

If the letter is already an uppercase 'A', it stays the same.

```
  0 1 0 0 0 0 0 1  (65 = 'A')
& 1 1 0 1 1 1 1 1  (mask)
-------------------
  0 1 0 0 0 0 0 1  (65 = 'A')
```

## Uppercase to Lowercase

Apply bitwise OR to the character 'A' and 32 to turn it into 'a'.

```
  0 1 0 0 0 0 0 1  (65 = 'A')
| 0 0 1 0 0 0 0 0  (32)
-------------------
  0 1 1 0 0 0 0 1  (97 = 'a')
```

If the letter is already a lowercase 'a', it stays the same:

```
  0 1 1 0 0 0 0 1  (97 = 'a')
| 0 0 1 0 0 0 0 0  (32)
-------------------
  0 1 1 0 0 0 0 1  (97 = 'a')
```

## Toggling Letter Case

Use bitwise XOR with 32 to toggle between 'A' and 'a'.

```
  0 1 1 0 0 0 0 1  (97 = 'a')
^ 0 0 1 0 0 0 0 0  (32)
-------------------
  0 1 0 0 0 0 0 1  (65 = 'A')
  
  0 1 0 0 0 0 0 1  (65 = 'A')
^ 0 0 1 0 0 0 0 0  (32)
-------------------
  0 1 1 0 0 0 0 1  (97 = 'a')
```