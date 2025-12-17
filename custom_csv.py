class CustomCsvReader:
    def __init__(self, file_path):
        self.file = open(file_path, 'r', encoding='utf-8')
        self.eof = False

    def __iter__(self):
        return self

    def __next__(self):
        if self.eof:
            raise StopIteration

        row = []
        field = ""
        in_quotes = False

        while True:
            char = self.file.read(1)

            if char == "":
                self.eof = True
                break

            if char == '"':
                next_char = self.file.read(1)
                if in_quotes and next_char == '"':
                    field += '"'
                else:
                    in_quotes = not in_quotes
                    if next_char:
                        self.file.seek(self.file.tell() - 1)

            elif char == ',' and not in_quotes:
                row.append(field)
                field = ""

            elif char == '\n' and not in_quotes:
                row.append(field)
                return row

            else:
                field += char

        if field or row:
            row.append(field)
            return row

        self.file.close()
        raise StopIteration


class CustomCsvWriter:
    def __init__(self, file_path):
        self.file = open(file_path, 'w', encoding='utf-8')

    def _escape_field(self, field):
        field = str(field)
        if '"' in field:
            field = field.replace('"', '""')
        if ',' in field or '\n' in field or '"' in field:
            return f'"{field}"'
        return field

    def writerows(self, rows):
        for row in rows:
            escaped = [self._escape_field(f) for f in row]
            self.file.write(",".join(escaped) + "\n")

    def close(self):
        self.file.close()
