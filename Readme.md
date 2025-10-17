# PicToPdf

This application is used to combine pictures in a folder into one PDF.

## Requirements

```cmd
pip install pillow fpdf2
```

## Implementation Logic

1. Change the current working directory to the target folder's path.
2. Combine all the pictures in the target folder into a long image, according to its maximum width and total height.
3. Convert this long image into a PDF.

## Attention

1. You should name all the target pictures with numbers in sequence before you run the script.
2. You can change the target path or the name of the output file by modifying the values of `path` and `filename` in the `main()` function.