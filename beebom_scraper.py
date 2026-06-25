import requests, csv
from bs4 import BeautifulSoup
from bs4.element import ResultSet

class BeebomScraper():
    def __init__(self) -> None:
        self.all_codes: ResultSet
        self.working_codes: list
        self.expired_codes: list

    def scrape(self) -> None:
        self.all_codes: ResultSet = self._get_all_codes()
        self.working_codes: list = self._get_working_codes()
        self.expired_codes: list = self._get_expired_codes()

    def _get_all_codes(self) -> ResultSet:
        html = requests.get("https://beebom.com/haikyuu-legends-codes/").text
        soup = BeautifulSoup(html, "html.parser")
        all_codes: ResultSet = soup.find_all(class_="wp-block-list")

        return all_codes

    def _get_working_codes(self) -> list:
        unparsed_working_codes: list = self.all_codes[0].text.split("\n")
        unparsed_working_codes.pop(0)
        unparsed_working_codes.pop(len(unparsed_working_codes) - 1)

        working_codes = []
        for element in unparsed_working_codes:
            working_codes.append(element.split(":")[0])
        
        return working_codes
    
    def _get_expired_codes(self) -> list:
        expired_codes: list = self.all_codes[2].text.split("\n")
        expired_codes.pop(0)
        expired_codes.pop(len(expired_codes) - 1)
        
        return expired_codes

    def write_codes_to_csv(self) -> None:
        with open("codes.csv", "w", newline="") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["code", "is_expired"])

            for working_code in self.working_codes:
                writer.writerow([working_code, False])
                
            for expired_code in self.expired_codes:
                writer.writerow([expired_code, True])

    def read_codes_from_csv(self) -> None:
        with open("codes.csv", "r") as csv_file:
            codes = csv.DictReader(csv_file)

            for row in codes:
                is_expired = row["is_expired"]
                if is_expired == "False":
                    is_expired = False
                elif is_expired == "True":
                    is_expired = True

                if is_expired == False:
                    print(row)
                # if is_expired == True:
                #     print(row)


if __name__ == "__main__":
    scraper = BeebomScraper()
    
    # Run if scrape needed.
    # scraper.scrape()
    # scraper.write_codes_to_csv()

    # Run to show codes.
    # print(scraper.working_codes)
    # print(scraper.expired_codes)

    # Run to read from CSV file and not using above code.
    # scraper.read_codes_from_csv()