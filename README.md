# ARMPluginCheck (MacOS)
~A broken, mostly useless script that outputs information regarding plugin (VST &amp; AU) architecture type. It basically spams the _find_ command recursively.~

~If anyone comes across this mess feel free to contribute in any way you can. AFAIK, a script like this doesn't exist at the moment.~

Finally, it's been written in Python.

# To-Do
- [x] Fix VST2 issue - probably something to do with _find_ or the _array_ not working correctly)
- [x] Make log files more reader friendly - at the moment you'll have to search for **arm64**
- [x] Clean up the code - I know it's ugly, but I've only recently started to learn bash...

# Usage

## Python Script (New)

You can now specify custom directories for VST2, VST3 and AU plugins.

```python3 ./script_new.py --help```

```
Analyze audio plugin files.

options:
  -h, --help   show this help message and exit
  --vst3 VST3  VST3 plugin directory.
  --vst2 VST2  VST2 plugin directory.
  --au AU      AU plugin directory.
```

## Bash Script (Old)

4. ```./script.sh```

You'll find the output logs in the same area you ran the script for both scripts.
