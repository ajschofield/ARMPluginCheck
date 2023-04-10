import os
import argparse
from pathlib import Path

def find_plugin_files(plugin_dir):
    plugin_files = []
    for root, _, files in os.walk(plugin_dir):
        if '/Contents/MacOS' in root:
            plugin_files.extend(os.path.join(root, file) for file in files)
    return plugin_files

def write_log(plugin_files, log_file):
    with open(log_file, 'w') as f:
        for file in plugin_files:
            file_type = os.popen(f'file "{file}"').read().strip()
            
            # Extract plugin name and check for arm64 architecture
            plugin_name = Path(file).parents[2].name
            is_arm64 = "arm64" in file_type
            
            if is_arm64 is True:
                is_arm64 = "True " + "✅"
            else:
                is_arm64 = "False " + "❌"

            # Write plugin name and Apple Silicon native status to the log file
            f.write(f'Plugin: {plugin_name}\n')
            f.write(f'Apple Silicon native: {is_arm64}\n\n')

def main(vst3_dir, vst2_dir, au_dir):
    vst3_files = find_plugin_files(vst3_dir)
    write_log(vst3_files, 'VST3_Results.log')

    vst2_files = find_plugin_files(vst2_dir)
    write_log(vst2_files, 'VST2_Results.log')

    au_files = find_plugin_files(au_dir)
    write_log(au_files, 'AU_Results.log')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Analyze audio plugin files.')
    parser.add_argument('--vst3', default='/Library/Audio/Plug-Ins/VST3', help='VST3 plugin directory.')
    parser.add_argument('--vst2', default='/Library/Audio/Plug-Ins/VST', help='VST2 plugin directory.')
    parser.add_argument('--au', default='/Library/Audio/Plug-Ins/Components', help='AU plugin directory.')
    args = parser.parse_args()

    main(Path(args.vst3), Path(args.vst2), Path(args.au))
