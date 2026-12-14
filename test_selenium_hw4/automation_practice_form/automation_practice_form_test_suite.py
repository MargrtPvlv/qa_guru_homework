import os
import automation_practice_form_po


class AutomationPracticeFormTestSuite:
    def __init__(self):
        self.automation_practice_form = automation_practice_form_po.AutomationPracticeFormPO("https://qa-guru.github.io/one-page-form/automation-practice-form.html")

    def setup(self):
        self.automation_practice_form.setup()
        self.tmp_file_name = self._create_tmp_file()

    def _create_tmp_file(self):
        file_path = os.path.abspath('test_file.jpg')
        with open(file_path, 'w') as file:
            file.write("Test")
        return file_path

    def _check_practice_form_title(self):
        practice_form_title = self.automation_practice_form.find_practice_form_title()
        assert practice_form_title == "Practice Form", "Заголовок страницы не совпадает"
    
    def test_form_positive01(self):
        self._check_practice_form_title()
        self.automation_practice_form.fill_in_form(self.tmp_file_name, "Dmitry","Bugaev",
                                                   "bugaev@example.com", "Male","1234567890",
                                                   ("1988", "4", "22"),("Maths", "English"), ("Sports", "Music"),
                                                   "г. Санкт-Петербург, ул. Невский проспект, д 101", "NCR",  "Noida")
        self.check_result_form(self.tmp_file_name, "Dmitry","Bugaev",
                                                  "bugaev@example.com", "Male","1234567890",
                                                  ("1988", "4", "22"),("Maths", "English"), ("Sports", "Music"),
                                                  "г. Санкт-Петербург, ул. Невский проспект, д 101", "NCR",  "Noida")

    def test_form_positive02(self):
        # TODO: придумай другой набор тестовых данных - done
        self.automation_practice_form.fill_in_form(self.tmp_file_name, "Milosh","Buchich",
                                                   "Buchich@example.com", "Other","3561234567",
                                                   ("1988", "4", "22"),("Maths", "English", "Chemistry"),
                                                   ("Sports", "Reading"), "г. Санкт-Петербург, ул. Невский проспект, д 101", "Rajasthan",  "Jaipur")
        self.check_result_form(self.tmp_file_name, "Milosh","Buchich",
                                                  "Buchich@example.com", "Other","3561234567",
                                                  ("1988", "4", "22"),("Maths", "English", "Chemistry"), ("Sports", "Reading"),
                                                  "г. Санкт-Петербург, ул. Невский проспект, д 101", "Rajasthan",  "Jaipur")

    def test_form_positive03(self):
        self.automation_practice_form.fill_in_form(self.tmp_file_name, "Мария", "Бугаевa",
                                                   "123_bug@example.com", "Female", "1234567890",
                                                   ("2000", "2", "28"), "History", ("Sports", "Reading", "Music"), "195334, Саратов, Ленинский пр.",
                                                   "Uttar Pradesh", "Lucknow")
        self.check_result_form(self.tmp_file_name, "Мария", "Бугаевa",
                                                  "123_bug@example.com", "Female", "1234567890",
                                                  ("2000", "2", "28"), "History", ("Sports", "Reading", "Music"), "195334, Саратов, Ленинский пр.",
                                                  "Uttar Pradesh", "Lucknow")

    def check_result_form(self, file_name=None, first_name=None, last_name=None,
                          email=None, gender=None, user_number=None,
                          birth_day=None, subjects=None, hobbies=None,
                          current_address=None, state=None, city=None):

        result_text = self.automation_practice_form.get_result_text()

        expected_data = {
            "Student Name": f"{first_name} {last_name}",
            "Student Email": email,
            "Gender": gender,
            "Mobile": user_number,
            "Date of Birth": birth_day,
            "Subjects": subjects,
            "Hobbies": hobbies,
            "Picture": "test_file.jpg",  # file_name,
            "Address": current_address,
            "State and City": f"{state} {city}"
        }

        # AssertionError: Значения *\test_file.jpg из строки Picture не совпадают!
        for key, value in expected_data.items():
            if isinstance(value, tuple):
                value = value[0]
            assert key in result_text and value in result_text, f"Значения {value} из строки {key} не совпадают!"

    def tear_down(self):
        if os.path.exists(self.tmp_file_name):
            os.remove(self.tmp_file_name)
        self.automation_practice_form.tear_down()


test_suite = AutomationPracticeFormTestSuite()

# TODO: в общем виде работать не будет, и в нашем виде работать не будет, так как setup и tear_down должны вызываться перед каждым тестом ...
#  так же в идеале перед каждым тестом создается PO - подумайте как решить малой кровью (в будущем через Test Runner)
try:
    test_suite.setup()
    test_suite.test_form_positive01()
finally:
    test_suite.tear_down()

try:
    test_suite.setup()
    test_suite.test_form_positive02()
finally:
    test_suite.tear_down()

try:
    test_suite.setup()
    test_suite.test_form_positive03()
finally:
    test_suite.tear_down()

