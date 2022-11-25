# ARMPluginCheck (MacOS)
A broken, mostly useless script that outputs information regarding plugin (VST &amp; AU) architecture type. It basically spams the _find_ command recursively.

If anyone comes across this mess feel free to contribute in any way you can. AFAIK, a script like this doesn't exist at the moment.

**This is due to be remade in Python 3 instead of Bash**

# To-Do
- [x] Fix VST2 issue - probably something to do with _find_ or the _array_ not working correctly)
- [ ] Make log files more reader friendly - at the moment you'll have to search for **arm64**
- [ ] Clean up the code - I know it's ugly, but I've only recently started to learn bash...

# Very Basic Steps on Execution

1. Open Terminal
2. ```cd``` to where you've ```git clone```'d the repo
3. ```chmod +x script.sh``` to make file executable
4. ```./script.sh```

You'll find the output logs in the same area you ran the script.
