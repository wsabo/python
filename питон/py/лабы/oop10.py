class Writer:
    def write(self, text):
        print(f"Writing: {text}")

class Reader:
    def read(self, text):
        print(f"Reading: {text}")

class WriterReader(Writer, Reader):
    def process(self, text):
        self.write(text)
        self.read(text)
wr = WriterReader()
wr.process("Hello")