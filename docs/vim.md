# Vim
For the first time I have finally tried Vim!
Here is what I have learned!

- Navigation with h (left) j (down) k (up) l (right)
- To start a vim command, use `:`
- To open a file, type `:edit {file}`. It will automatically create the file if it doesn't exist yet!
- To use a Linux command inside Vim, type `:!command`, to chain multiple commands, type `:!command1 | command2`
- To edit a file's content, press 'I' key on your keyboard. Which will show `--INSERT--` on the bottom.
- To exit, type `:q`, to write the file, type `:w`, to write the file and quit Vim, type `:wq`.
- To delete the text while not editing (the buffer), type `:bdelete`
- You can only save a file's content in `--NORMAL--` mode!
- When in `--NORMAL--` mode, pressing I will start inserting before the rectangle, pressing A will start after it!
- Jumping to the start of the line can be done with **Home**, jumping to the end can be done with **End**. (before and after character)

## Not Vim Specific
- To run an html file in Vim or just in general terminal, type `xdg-open {html file}`
