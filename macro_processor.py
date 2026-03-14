def process_macro(code):

    lines = code.split("\n")

    MDT = []
    MNT = []
    ALA_pass1 = {}
    ALA_pass2 = []

    macros = {}
    program = []

    i = 0

    # ---------------- PASS 1 ----------------

    while i < len(lines):

        line = lines[i].strip()

        if line == "MACRO":

            i += 1
            header = lines[i].strip()

            parts = header.split()

            # macro header
            if parts[0].startswith("&"):

                macro_name = parts[1]

                params = [parts[0]]

                if len(parts) > 2:
                    params += parts[2].split(",")

            else:

                macro_name = parts[0]

                params = []

                if len(parts) > 1:
                    params = parts[1].split(",")

            ala = {}

            for idx, p in enumerate(params):
                ala[p] = f"#{idx}"

            ALA_pass1[macro_name] = ala

            mdt_index = len(MDT)

            MNT.append({
                "name": macro_name,
                "mdt_index": mdt_index
            })

            body = []

            i += 1

            while lines[i].strip() != "MEND":

                body_line = lines[i]

                for k,v in ala.items():
                    body_line = body_line.replace(k,v)

                MDT.append(body_line)
                body.append(body_line)

                i += 1

            MDT.append("MEND")

            macros[macro_name] = {
                "params": params,
                "body": body
            }

        else:

            program.append(line)

        i += 1


    # ---------------- EXPANSION FUNCTION ----------------

    def expand(line):

        tokens = line.split()

        if len(tokens) == 0:
            return [line]

        label = None
        macro = None
        args = []

        # case 1 : label before macro
        if len(tokens) > 1 and tokens[1] in macros:

            label = tokens[0]
            macro = tokens[1]

            if len(tokens) > 2:
                args = tokens[2].split(",")

        # case 2 : normal macro call
        elif tokens[0] in macros:

            macro = tokens[0]

            if len(tokens) > 1:
                args = tokens[1].split(",")

        else:
            return [line]


        mapping = {}

        if label:
            mapping["#0"] = label

        for idx,arg in enumerate(args):

            if label:
                mapping[f"#{idx+1}"] = arg
            else:
                mapping[f"#{idx}"] = arg


        ALA_pass2.append({
            "macro": macro,
            "mapping": mapping
        })


        result = []

        first = True

        for body_line in macros[macro]["body"]:

            newline = body_line

            for k,v in mapping.items():
                newline = newline.replace(k,v)

            if first and label:
                newline = label + " " + newline
                first = False

            # recursive expansion for nested macros
            result.extend(expand(newline))

        return result


    # ---------------- PASS 2 ----------------

    expanded = []

    for line in program:

        expanded.extend(expand(line))

    return {
        "expanded": expanded,
        "MDT": MDT,
        "MNT": MNT,
        "ALA_pass1": ALA_pass1,
        "ALA_pass2": ALA_pass2
    }