def write_file(binary_file, output_file):
    """Write the binary file to the output file after the header."""
    output_file.seek(0xC0)
    output_file.write(binary_file.read())