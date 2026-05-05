class Writer:
    def write(self):
        print("Пишу текст...")

class Reader:
    def read(self):
        print("Читаю текст...")

class WriterReader(Writer, Reader):
    def do_both(self):
        self.write()
        self.read()

wr = WriterReader()
wr.do_both()
# Пишу текст...
# Читаю текст...