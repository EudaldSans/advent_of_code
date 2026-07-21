import re
from typing import List


class Decrypter:
    basic_rule_regex = r'(\d+): "(.+)"'
    complex_rule_regex = r'(\d+): ([\d+ |]+)'
    def __init__(self, rules: List[str]):
        self.rule_dict = dict()

        basic_rules = [rule.rstrip() for rule in rules if re.match(self.basic_rule_regex, rule)]
        complex_rules = [rule.rstrip() for rule in rules if not re.match(self.basic_rule_regex, rule)]

        for rule in basic_rules:
            self.process_basic_rule(rule)

        pending_rules = complex_rules

        while len(pending_rules) != 0:
            processing_rules = pending_rules
            pending_rules = list()

            for rule in processing_rules:
                added = self.process_complex_rule(rule)
                if not added:
                    pending_rules.append(rule)

        print(self.rule_dict)

    def process_basic_rule(self, rule: str):
        rule_id, rule_match = re.match(self.basic_rule_regex, rule).groups()

        self.rule_dict[rule_id] = rule_match

    def process_complex_rule(self, rule: str) -> bool:
        rule_id, rule_match = re.match(self.complex_rule_regex, rule).groups()

        required_ids = set(re.findall(r'\d+', rule_match))

        for id in required_ids:
            if id not in self.rule_dict.keys():
                return False

        sub_rules = list()

        for sub_rule in rule_match.split('|'):
            required_ids = re.findall(r'\d+', sub_rule)
            sub_rule = ''.join([self.rule_dict[id] for id in required_ids])

            sub_rules.append(sub_rule)

        new_rule = '|'.join(sub_rules)
        new_rule = f'(?:{new_rule})'

        self.rule_dict[rule_id] = new_rule

        return True

    def decrypt_message(self, message: str) -> bool:
        rule = self.rule_dict['0']

        return re.fullmatch(rule, message) is not None


if __name__ == '__main__':
    with open('satellite_log.txt', 'r') as rule_set:
        lines = rule_set.readlines()

    rules = list()
    messages = list()

    delimiter_found = False

    for line in lines:
        if line == '\n':
            delimiter_found = True
            continue

        if delimiter_found:
            messages.append(line)
        else:
            rules.append(line)

    decrypter = Decrypter(rules)
    matches = 0

    for message in messages:
        message = message.rstrip()
        if decrypter.decrypt_message(message):
            print(f'Message {message}, MATCHES rule 0')
            matches += 1
        else:
            print(f'Message {message}, DOES NOT MATCH rule 0')

    print(f'{matches} messages match rule 0')
