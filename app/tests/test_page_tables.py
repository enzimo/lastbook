"""Chat reads a library page's tables row by row (engine/page_tables.py, assistant.page_body). The page text comes from
`pdftotext -layout`; squashing every run of spaces, as Chat did, ran some tables' rows together (Hesperian's bleach table
read "20 liters For a 200 liter 5 teaspoons", and a small model gave ten times the dose). Checks that each label keeps its
own value once a table is rebuilt, and that pages without such a table, and ordinary prose, read exactly as before.

Needs no library. Never packaged."""
import os, re, sys, unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from engine import page_tables as T   # noqa: E402


def old(text, cap):
    """Chat's reading before: every run of spaces squashed to one."""
    return re.sub(r'[ \t]{2,}', ' ', text).strip()[:cap]


# Two printings of Hesperian's bleach table, as `pdftotext -layout` gives them. In the first ("Water and Sanitation: Keys
# to Staying Healthy" p. 23) a column of prose runs beside it; in the second ("Protecting Community Water" p. 36) each
# amount sits between the two lines of its label.
BLEACH_BESIDE_PROSE = '\n'.join([
    '    If the water is cloudy or                     Water                 Add Bleach (5%)',
    'has a lot of solid matter in it,',
    '                                       For 1 liter or',
    'filter the water before adding                                                 2 drops',
    '                                         1 quart',
    'chlorine.',
    '   After adding the right              For 1 gallon or',
    'amount of chlorine, stir well              4 liters                            8 drops',
    'and wait at least 30 minutes',
    'before drinking. If the water',
    '                                       For 5 gallons or                     1/2 teaspoon',
    'does not smell or taste just               20 liters',
    'slightly of chlorine after',
    'adding the amount listed, add',
    'the same amount again. Stir            For a 200 liter',
    '                                                                            5 teaspoons',
    '                                           barrel',
    'and wait before drinking.'])
BLEACH_CENTRED = '\n'.join([
    'water is cloudy, use twice as much bleach as what is shown in the chart below.', '',
    '                            Water                   5% Chlorine Bleach', '',
    '                For 1 liter or',
    '                1 quart                                        2 drops', '', '',
    '                For 1 gallon or',
    '                4 liters                                       8 drops', '', '',
    '                For 5 gallons or',
    '                                                               1/2 teaspoon',
    '                20 liters', '', '', '',
    '                For a 200 liter',
    '                                                               5 teaspoons',
    '                barrel', '',
    '   Add these amounts of bleach to filtered or settled water and wait at least 30 minutes'])
BLEACH = {'For 1 liter or 1 quart': '2 drops', 'For 1 gallon or 4 liters': '8 drops',
          'For 5 gallons or 20 liters': '1/2 teaspoon', 'For a 200 liter barrel': '5 teaspoons'}

# A dose table whose cells wrap in several columns (Hesperian, "Where There Is No Dentist"): rows can't be told apart
# by the nearest amount, so it is kept as printed.
WRAPPED = '\n'.join([
    '     Name of medicine              Age                   Dose                  How to take',
    '         Metronidazole          1 to 2 years      50 mg, 3 times a day       By mouth for 5 to 7',
    '                                                                                   days.',
    '                                3 to 6 years      100 mg, 2 times a day',
    '                                                                            Do not give to people',
    '                                7 to 9 years      100 mg, 3 times a day       during the first 3',
    '                                                                            months of pregnancy.',
    '                               10 to 17 years     250 mg, 3 times a day', '',
    '                            18 years and older    500 mg, 3 times a day', '',
    'Once the area is clean and the infection is controlled, take out any teeth that'])
WRAPPED_DOSES = {'1 to 2 years': '50 mg, 3 times a day', '3 to 6 years': '100 mg, 2 times a day',
                 '7 to 9 years': '100 mg, 3 times a day', '10 to 17 years': '250 mg, 3 times a day',
                 '18 years and older': '500 mg, 3 times a day'}

# A table laid across (MSF, nebulised epinephrine by weight): each weight's doses are down its column.
ACROSS = '\n'.join([
    '      Weight          4 kg        5 kg             6 kg       7 kg        8 kg         9 kg',
    '      Dosage in',
    '                      2 mg        2.5 mg           3 mg       3.5 mg      4 mg         4.5 mg',
    '      mg',
    '      Epinephrine',
    '      (1 mg/mL        2 mL        2.5 mL           3 mL       3.5 mL      4 mL         4.5 mL',
    '      ampoule)',
    '      0.9% NaCl',
    '      to add',
    '                      2 mL        2 mL             1 mL       1 mL               -            -'])

PROSE = '\n'.join([
    'Boiling is the surest way to kill germs in water.   Bring the water to a rolling boil',
    'for 1 minute.  At altitudes above 2,000 metres, boil for 3 minutes.',
    '',
    '   Let it cool,   then store it covered in a clean container.   Use 2 drops of bleach',
    'per litre only if you cannot boil it.',
    '        Wash your hands before touching stored water.'])
# Each label entirely above its amount (from review, invented): the nearest line to "1 kg" is "Second crate".
CRATES = '\n'.join([
    '    Crate                     Quantity',
    '    First crate',
    '    packed',
    '                                      1 kg',
    '    Second crate',
    '    packed',
    '                                      2 kg',
    '    Third crate',
    '    packed',
    '                                      3 kg'])
# The mirrored arrangement (review, invented): each label wholly below its amount, a blank line between them, so the
# line nearest to "2 kg" is "packed" (1 line up, the end of 1 kg's label), strictly nearer than "Second crate" (2 down).
CRATES_BELOW = '\n'.join([
    '    Crate                     Quantity',
    '                                      1 kg',
    '',
    '    First crate',
    '    packed',
    '                                      2 kg',
    '',
    '    Second crate',
    '    packed',
    '                                      3 kg',
    '',
    '    Third crate',
    '    packed'])
# Columns without a unit (a timetable), side-by-side prose columns, a list of numbers: no table to rebuild.
NO_AMOUNTS = '\n'.join([
    '   Day        Morning        Evening',
    '   Monday     6              18',
    '   Tuesday    7              19',
    '   Wednesday  6              18',
    '',
    'Signs of dehydration:              What to do:',
    '  - dry mouth                        - give small sips often',
    '  - little or dark urine             - keep giving breast milk',
    '  - sunken eyes                      - go for help if it gets worse'])


# A row whose value the amount pattern doesn't read ("do not give", "-", "a capful"), invented. Its cell sits on the
# line after "1/4 tablet", in the amount column, so it looked like the second line of that cell, and "Under 2 months"
# joined the 2 to 11 months row: "2 to 11 months Under 2 months | 1/4 tablet do not give", called sure.
AGE_HEAD = '    Age                            Dose'
INFANT = '    2 to 11 months                 1/4 tablet'
CHILD = ['    1 to 4 years                   1/2 tablet', '    5 to 9 years                   1 tablet']
AGES = {'2 to 11 months': '1/4 tablet', '1 to 4 years': '1/2 tablet', '5 to 9 years': '1 tablet'}


def unread_row(value, first=False):
    row = '    Under 2 months                 ' + value
    return '\n'.join([AGE_HEAD] + ([row, INFANT] if first else [INFANT, row]) + CHILD)


BLEACH_HEAD = '    Water                          Bleach'
BLEACH_ROWS = ['    For 1 liter                    2 drops', '    For 1 gallon                   8 drops',
               '    For 5 gallons                  1/2 teaspoon']
PLAIN = {'For 1 liter': '2 drops', 'For 1 gallon': '8 drops', 'For 5 gallons': '1/2 teaspoon'}


def bleach(*extra, after=0):
    """The plain bleach table with lines put in after its row `after` (0: under the last)."""
    body = BLEACH_ROWS[:after or None] + list(extra) + (BLEACH_ROWS[after:] if after else [])
    return '\n'.join([BLEACH_HEAD] + body)


def rows(text):
    """The rebuilt tables of a page as the model reads it: {label: value}."""
    lines = text.split('\n')
    out = {}
    for i, l in enumerate(lines):
        if l == 'Table (one row per line, columns split by |):':
            for row in lines[i + 2:]:   # the line after the marker is the header
                if ' | ' not in row:
                    break
                label, value = row.split(' | ')
                out[label] = value
    return out


class LabelsKeepTheirValues(unittest.TestCase):
    def test_bleach_rows(self):
        """Squashed, "20 liters" sat next to "5 teaspoons". Rebuilt, each quantity of water has its own amount, and each
        amount appears once, in its row."""
        self.assertIn('20 liters\nslightly of chlorine after\nadding the amount listed, add\n'
                      'the same amount again. Stir For a 200 liter\n 5 teaspoons', old(BLEACH_BESIDE_PROSE, 9999))
        for page, head in ((BLEACH_BESIDE_PROSE, 'Water | Add Bleach (5%)'), (BLEACH_CENTRED, 'Water | 5% Chlorine Bleach')):
            text = T.for_model(page)
            self.assertEqual(rows(text), BLEACH, text)
            self.assertIn('Table (one row per line, columns split by |):\n' + head + '\n', text)
            for amount in ('2 drops', '8 drops', '1/2 teaspoon', '5 teaspoons', '20 liters', '200 liter'):
                self.assertEqual(text.count(amount), 1, amount)

    def test_prose_beside_a_table_stays_whole(self):
        text = T.for_model(BLEACH_BESIDE_PROSE)
        self.assertIn('If the water is cloudy or\nhas a lot of solid matter in it,\nfilter the water before adding\n'
                      'chlorine.\nAfter adding the right\namount of chlorine, stir well\nand wait at least 30 minutes', text)
        self.assertIn('before drinking. If the water\ndoes not smell or taste just\nslightly of chlorine after\n'
                      'adding the amount listed, add\nthe same amount again. Stir\nTable (', text)
        self.assertTrue(text.endswith('\n\nand wait before drinking.'), text)

    def test_wrapped_table_kept_as_printed(self):
        """Rows that can't be told apart safely keep their printed columns (blank columns dropped), so each age stays on
        the line of its dose, and the dose column still lines up."""
        text = T.for_model(WRAPPED)
        self.assertIn('Table as printed', text)
        self.assertEqual(rows(text), {})
        lines = text.split('\n')
        for age, dose in WRAPPED_DOSES.items():
            [line] = [l for l in lines if re.search(r'(?<!\d)' + dose, l)]
            self.assertIn(age, line)
        at = {m.start() for l in lines for m in re.finditer(r'(?<!\d)\d+ mg, \d times a day', l)}
        self.assertEqual(len(at), 1, text)   # the dose column still lines up
        self.assertLess(max(map(len, lines)), max(map(len, WRAPPED.split('\n'))))
        self.assertTrue(text.rstrip().endswith('take out any teeth that'))

    def test_labels_above_their_amounts_not_paired_one_row_off(self):
        """When each label sits wholly above its amount, the nearest line to an amount is the next row's label. Such a
        table is either paired right or not called sure, and then kept as printed, where each label stays over its own
        amount."""
        [t] = T.tables(CRATES)
        right = {'First crate packed': '1 kg', 'Second crate packed': '2 kg', 'Third crate packed': '3 kg'}
        text = T.for_model(CRATES)
        if t['sure']:
            self.assertEqual(rows(text), right, text)
        else:
            self.assertEqual(rows(text), {})
            self.assertIn('Table as printed', text)
            lines = [l.strip() for l in text.split('\n')]
            for label, amount in (('First crate', '1 kg'), ('Second crate', '2 kg'), ('Third crate', '3 kg')):
                at = lines.index(label)
                self.assertEqual(lines[at + 1:at + 3], ['packed', amount], text)
        self.assertNotRegex(text, r'Second crate[^\n]*\| 1 kg|Third crate[^\n]*\| 2 kg')   # never one row off

    def test_labels_below_their_amounts_not_paired_one_row_off(self):
        """The mirrored arrangement: each label sits wholly below its amount, so the line nearest to an amount is the
        end of the label above it. Such a table is either paired right or kept as printed, where each amount stays over
        its own label. Either way each amount appears exactly once, so a second block pairing it otherwise fails."""
        [t] = T.tables(CRATES_BELOW)
        right = {'First crate packed': '1 kg', 'Second crate packed': '2 kg', 'Third crate packed': '3 kg'}
        text = T.for_model(CRATES_BELOW)
        lines = [l.strip() for l in text.split('\n') if l.strip()]
        for amount in right.values():   # one line carries each amount: its pipe row, or its place in the printed table
            self.assertEqual(len([l for l in lines if re.search(rf'(?<![\d.]){amount}\b', l)]), 1, (amount, text))
        if t['sure']:
            self.assertEqual(rows(text), right, text)
            self.assertEqual(text.count('Table (one row per line'), 1, text)
        else:
            self.assertEqual(rows(text), {})
            self.assertEqual(text.count('Table as printed'), 1, text)
            for label, amount in (('First crate', '1 kg'), ('Second crate', '2 kg'), ('Third crate', '3 kg')):
                at = lines.index(amount)
                self.assertEqual(lines[at + 1:at + 3], [label, 'packed'], text)
        self.assertNotRegex(text, r'(?m)^packed[^\n]*\| [23] kg|First crate[^\n]*\| 2 kg')   # never one row off

    def test_table_laid_across_read_down_each_column(self):
        down = T._down(T._segments(ACROSS.split('\n')))
        text = T.for_model(ACROSS)   # the model gets the read-down lines too, not only the helper that builds them
        for col, cells in ((1, '4 kg, 2 mg, 2 mL, 2 mL'), (3, '6 kg, 3 mg, 3 mL, 1 mL'), (4, '7 kg, 3.5 mg, 3.5 mL, 1 mL'),
                           (6, '9 kg, 4.5 mg, 4.5 mL, -')):
            self.assertIn(f'Column {col}: {cells}', down)
            self.assertIn(f'Column {col}: {cells}', text)


class AmbiguousAmountColumnsKeepTheirLayout(unittest.TestCase):
    # Invented workshop quantities, not instructions or clinical doses (#558).
    TWO_AMOUNTS = '\n'.join([
        '   Batch                Resin                         Water to mix it in',
        '   First crate          125 ml, 2 pours per batch     2 cups',
        '   Second crate         250 ml, 2 pours per batch     1 cup',
        '   Third crate          250 ml, 3 pours per batch     2 cups',
        '   Fourth crate         500 ml, 2 pours per batch     1/4 cup',
        '   Fifth crate          500 ml, 3 pours per batch     1/2 cup',
        '   packed'])

    def assertPrintedOnce(self, page):
        text = T.for_model(page)
        self.assertNotIn('Table (one row per line', text)
        self.assertEqual(text.count('Table as printed'), 1, text)
        # Nothing is dropped, duplicated, or moved onto a neighbour's line.
        body = text.split(':\n', 1)[1].strip()
        words_by_line = lambda s: [' '.join(line.split()) for line in s.splitlines()]
        self.assertEqual(words_by_line(body), words_by_line(page))
        return body

    def test_long_amount_column_is_not_dropped_or_repeated(self):
        body = self.assertPrintedOnce(self.TWO_AMOUNTS)
        self.assertEqual(body.count('125 ml, 2 pours per batch'), 1)
        # Spaces still distinguish the long amount column from the water column.
        positions = [(line.index('ml,'), re.search(r'\d+(?:/\d+)? cups?$', line).start())
                     for line in body.splitlines() if 'ml,' in line]
        self.assertEqual(len(set(positions)), 1)

    def test_indented_amount_leading_shop_prose_is_not_bound_to_rows(self):
        notes = ['Batch notes', '5 liters of varnish cover a panel', '4 liters of paint cover the frame',
                 '3 liters of oil coat the hinges', '2 liters of glue bond the lining',
                 '1 liter of wax seals the surface']
        batches = ['Batch', 'First crate', 'Second crate', 'Third crate', 'Fourth crate', 'Fifth crate']
        nuts = ['Nuts', '1 kg', '2 kg', '3 kg', '4 kg', '5 kg']
        page = '\n'.join(' ' * 12 + f'{a:<40}{b:<17}{c}' for a, b, c in zip(notes, batches, nuts))
        self.assertPrintedOnce(page)

    def test_first_amount_wrapped_above_its_water_keeps_both_lines(self):
        page = self.TWO_AMOUNTS.replace(
            '   First crate          125 ml, 2 pours per batch     2 cups',
            '   First crate          125 ml, 2 pours per\n'
            '                        batch                         2 cups')
        self.assertPrintedOnce(page)

    def test_middle_amount_continuation_is_not_given_to_next_batch(self):
        page = self.TWO_AMOUNTS.replace(
            '   Second crate         250 ml, 2 pours per batch     1 cup',
            '   Second crate         250 ml, 2 pours per batch     1 cup\n'
            '                        for a complete coat\n'
            '                        of the whole panel')
        self.assertPrintedOnce(page)

    def test_separate_tables_can_still_be_rebuilt(self):
        table = '\n'.join(['   Batch             Nuts', '   First crate       1 kg',
                           '   Second crate      2 kg', '   Third crate       3 kg'])
        page = table + '\n' * 12 + table.replace('crate', 'box')
        text = T.for_model(page)
        self.assertEqual(text.count('Table (one row per line'), 2, text)
        self.assertNotIn('Table as printed', text)
        self.assertEqual(text.count('First crate | 1 kg'), 1)
        self.assertEqual(text.count('First box | 1 kg'), 1)


class RowsWhoseValueIsNotRead(unittest.TestCase):
    """A row whose value isn't an amount the pattern knows is either rebuilt as its own row or the table isn't called
    sure. Never folded into a neighbour, where a model could give an infant under 2 months the 1/4 tablet."""

    def test_value_between_rows_never_joins_the_row_above(self):
        for value in ('do not give', '-', 'a capful'):
            page = unread_row(value)
            [t] = T.tables(page)
            text = T.for_model(page)
            self.assertNotRegex(text, r'2 to 11 months[^\n]*Under 2 months|Under 2 months[^\n]*1/4 tablet', value)
            if t['sure']:
                self.assertEqual(rows(text), dict(AGES, **{'Under 2 months': value}), text)
            else:
                self.assertEqual(rows(text), {}, text)
                lines = text.split('\n')
                for label, dose in dict(AGES, **{'Under 2 months': value}).items():
                    [line] = [l for l in lines if label in l]
                    self.assertRegex(line, re.escape(label) + r'\s+' + re.escape(dose) + '$', text)

    def test_value_on_the_first_row_not_taken_for_the_header(self):
        """"Under 2 months  -" has cells in both columns, as a header has. With "Age  Dose" above it, it can't be told
        from a header, so the table isn't sure; the old reading had each row whole on its line, so the page reads as
        before."""
        page = unread_row('-', first=True)
        [t] = T.tables(page)
        self.assertFalse(t['sure'], t['rows'])
        self.assertEqual(T.for_model(page), re.sub(r'[ \t]{2,}', ' ', page))

    def test_value_under_the_last_row(self):
        page = bleach('    For a cup                      -')
        text = T.for_model(page)
        self.assertEqual(rows(text), PLAIN, text)
        self.assertIn('\nFor a cup -', text)

    def test_footnote_under_the_last_amount(self):
        """A note right under the last amount or the last label, or both, stays out of the last row."""
        for note, kept in (('                                   Note: use unscented bleach', 'Note: use unscented bleach'),
                           ('    * boiled water is better       Note: use unscented bleach', 'Note: use unscented bleach'),
                           ('    * boiled water is better', '* boiled water is better')):
            text = T.for_model(bleach(note))
            self.assertEqual(rows(text), PLAIN, text)
            self.assertIn(kept, text.split('Table (')[1].split('\n\n', 1)[1])


class GuardsKeepRowsApart(unittest.TestCase):
    def test_second_line_of_an_amount_cell(self):
        text = T.for_model(bleach('                                   (if cloudy 4)', after=1))
        self.assertEqual(rows(text), dict(PLAIN, **{'For 1 liter': '2 drops (if cloudy 4)'}), text)

    def test_label_line_as_far_from_two_rows_not_given_to_either(self):
        """"(cold)" is two lines from 2 drops and two from 8 drops."""
        text = T.for_model(bleach('', '    (cold)', '', after=1))
        self.assertEqual(rows(text), {}, text)
        self.assertNotRegex(text, r'\(cold\)[^\n]*\||\|[^\n]*\(cold\)')

    def test_amount_a_line_below_its_label(self):
        """"8 drops" printed a line under "For 1 gallon": the nearest-line rule gives that label to 2 drops and leaves
        8 drops a row without a label. A row with an empty cell is never called sure."""
        page = '\n'.join([BLEACH_HEAD, BLEACH_ROWS[0], '    For 1 gallon', '                                   8 drops',
                          BLEACH_ROWS[2], '    For a barrel                   5 teaspoons'])
        text = T.for_model(page)
        self.assertEqual(rows(text), {}, text)
        self.assertNotRegex(text, r'For 1 gallon[^\n]*\| 2 drops')

    def test_a_line_below_the_table_after_a_gap_stays_out(self):
        text = T.for_model(bleach('', '    Keep bleach away from children'))
        self.assertEqual(rows(text), PLAIN, text)
        self.assertIn('\nKeep bleach away from children', text)

    def test_two_amounts_of_one_column_in_one_row(self):
        """"1 g" sits between the Paracetamol and Ibuprofen rows: which one it belongs to can't be told."""
        page = '\n'.join(['    Medicine         Adult         Child',
                          '    Paracetamol      500 mg        250 mg',
                          '                     1 g',
                          '    Ibuprofen        400 mg        200 mg',
                          '    Amoxicillin      500 mg        250 mg'])
        [t] = T.tables(page)
        self.assertFalse(t['sure'], t['rows'])
        self.assertNotIn('500 mg 1 g', T.for_model(page))

    def test_two_columns_run_into_one(self):
        """A long cell bridges the label column and a second one, so "For 1 liter" and "cold" land in one column."""
        page = bleach('    For 1 gallon of warm water     8 drops', after=1).replace(
            'For 1 liter                    2 drops', 'For 1 liter     cold           2 drops')
        [t] = T.tables(page)
        self.assertFalse(t['sure'], t['rows'])

    def test_printed_table_takes_its_header_lines_above(self):
        """A header of two lines over a table kept as printed is printed with it, so its columns stay over theirs."""
        page = '     Medicine'.ljust(WRAPPED.index('How to take')) + 'Way to give' + '\n' + WRAPPED
        text = T.for_model(page)
        block = text.split('several lines):\n')[1].split('\n')
        self.assertRegex(block[0], r'^\s*Medicine {2,}Way to give$', text)
        self.assertEqual(block[0].index('Way'), block[1].index('How to take'), text)

    def test_grid_with_two_cells_under_one_column_not_read_down(self):
        grid = ['      Weight          4 kg        5 kg        6 kg        7 kg',
                '      Dose            2 mg        3 mg        4 mg        5 mg',
                '      Water           1 mL     2   3 mL       4 mL        5 mL']
        self.assertEqual(T._down(T._segments(grid)), [])

    def test_clip_cuts_mid_line_when_the_last_line_end_is_far(self):
        self.assertEqual(T.clip('x\n' + 'y' * 1000, 500), 'x\n' + 'y' * 498)


class PagesWithoutTablesUnchanged(unittest.TestCase):
    def assertUnchanged(self, text):
        self.assertEqual(T.for_model(text), re.sub(r'[ \t]{2,}', ' ', text))
        for cap in (3200, 3500, 4000, 40, 1):
            self.assertEqual(T.page_text(text, cap), old(text, cap), cap)

    def test_prose(self):
        self.assertUnchanged(PROSE)

    def test_columns_without_amounts(self):
        self.assertUnchanged(NO_AMOUNTS)

    def test_empty_and_blank(self):
        for text in ('', '\n', '   \n\f\n  ', 'one line'):
            self.assertUnchanged(text)

    def test_long_page_cut_where_it_was(self):
        """A page longer than the cap is cut at the same character as before, not at a line end."""
        self.assertUnchanged((PROSE + '\n') * 60)

    def test_cap_on_a_table_page(self):
        """With a table the cap counts characters as the old squashed text did. The table comes first, so it is inside
        the cut: the page must keep it and, counted squashed, be filled to the cap (a half-size cap, or a cut before the
        table, fails here). A rebuilt table has no padding; a printed one keeps its spaces, which count as one, so the
        page runs past the cap in raw characters."""
        for table, kept, padded in ((BLEACH_CENTRED, r'For a 200 liter barrel \| 5 teaspoons', False),
                                    (WRAPPED, r'18 years and older {2,}500 mg, 3 times a day', True)):
            text = T.page_text(table + '\n' + 'word ' * 900, 3200)
            self.assertIn('Table as printed' if padded else 'Table (one row per line, columns split by |):', text)
            self.assertRegex(text, kept)
            squashed = len(re.sub(r'[ \t]{2,}', ' ', text))
            self.assertGreaterEqual(squashed, 3100)
            self.assertLessEqual(squashed, 3200)
            if padded:
                self.assertGreater(len(text), 3200)
        self.assertEqual(T.clip('a' + ' ' * 50 + 'b\n' + 'c' * 10, 4), 'a' + ' ' * 50 + 'b')


class ChatReadsThroughPageBody(unittest.TestCase):
    def setUp(self):
        self.fresh = [n for n in ('assistant', 'retrieval') if n not in sys.modules]

    def tearDown(self):
        for n in self.fresh:
            sys.modules.pop(n, None)

    def test_read_pages_and_switch(self):
        """read_pages (and "ask about this page" and the first search's pages, which call the same page_body) gives the
        table by row; LASTBOOK_AI_TABLES=0 gives the old squashed text; a page without a table is as before."""
        import assistant
        rec = {'id': 'hes', 'kind': 'pdf', 'notes': ''}
        S = mock.Mock(catalog=lambda: {'by_id': {'hes': rec}}, page_texts=lambda r: [PROSE, BLEACH_CENTRED],
                      public=lambda r: {'title': 'Protecting Community Water', 'publisher': 'Hesperian', 'year': '2011',
                                        'trust': 'reviewed', 'pages': 2})
        sess = assistant.Session()
        read = lambda p: assistant.run_tool('read_pages', {'doc_id': 'hes', 'pages': [p]}, sess, [])[0]
        with mock.patch.object(assistant, 'S', S, create=True), mock.patch.dict(os.environ, {'LASTBOOK_AI_TABLES': ''}):
            self.assertIn('\nFor 5 gallons or 20 liters | 1/2 teaspoon\n', read(2))
            self.assertIn(old(PROSE, 3500), read(1))
            self.assertEqual(assistant.page_body(PROSE, 3500), old(PROSE, 3500))
            os.environ['LASTBOOK_AI_TABLES'] = '0'
            out = read(2)
            self.assertNotIn('Table (', out)
            self.assertIn(old(BLEACH_CENTRED, 3500), out)

    def test_read_pages_on_a_document_without_text(self):
        """A document with no extracted text (scanned pictures) answers the model instead of raising IndexError."""
        import assistant
        rec = {'id': 'scan', 'kind': 'pdf', 'notes': ''}
        S = mock.Mock(catalog=lambda: {'by_id': {'scan': rec}}, page_texts=lambda r: [],
                      public=lambda r: {'title': 'Scanned', 'publisher': 'P', 'year': '', 'trust': 'x', 'pages': 0})
        with mock.patch.object(assistant, 'S', S, create=True):
            out, _ = assistant.run_tool('read_pages', {'doc_id': 'scan', 'pages': [1]}, assistant.Session(), [])
        self.assertIn('no text', out)


if __name__ == '__main__':
    unittest.main()
