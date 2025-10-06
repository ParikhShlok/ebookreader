# file_chooser.py
from kivy.uix.filechooser import FileChooserIconView

class CustomFileChooser(FileChooserIconView):
    def is_hidden(self, fn):
        # List of system files to exclude
        system_files = ['hiberfil.sys', 'pagefile.sys', 'swapfile.sys', 'DumpStack.log.tmp']
        
        # If the file is in the system files list, return True (hide it)
        if any(fn.endswith(f) for f in system_files):
            return True
        
        # Otherwise, proceed with normal behavior
        return super().is_hidden(fn)
