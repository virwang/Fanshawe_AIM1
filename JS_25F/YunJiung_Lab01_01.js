console.log("JS is loaded");

function chekBalance() {
    // Retrieve form elements
    let name = prompt("Please enter your name:");
    let address = prompt("Please enter your address:");
    let city = prompt("Please enter your city:");
    let province = prompt("Please enter your province:");
    let account_balance = prompt("Please enter your account balance:");

    /*
    let fullnameInput = document.getElementById("fullname");
    let addressInput = document.getElementById("address");
    let cityInput = document.getElementById("city");
    let provinceInput = document.getElementById("province");
    let account_balanceInput = document.getElementById("acccount_balance");
*/

    // Get form values with defaults
    /*
    let formElementValue = {
        "Full Name": setDefault(name, "No Name"),
        "Address": setDefault(address, "No Address"),
        "City": setDefault(city, "London"),
        "Province": setDefault(province, "Ontario"),
        "account_balance": parseFloat(setDefault(account_balance, "0.0")),
        "owing": 0.0,
        "showMsg": false
    };
*/
    let formElementValue = {
        "Full Name": setDefault(name, "No Name"),
        "Address": address,
        "City": city,
        "Province": province,
        "account_balance": account_balance,
        "owing": 0.0,
        "showMsg": false
    };


    console.log(JSON.stringify(formElementValue));
    // Helper function: if input is empty, set to default value
    function setDefault(inputEl, defaultValue) {
        if (!inputEl.value) {
            inputEl.value = defaultValue;
        }
        return inputEl.value;
    }

    //Calculate total owing
    function calculateOwing() {
        let owing = 0.0;
        if (formElementValue.account_balance < 1000 && formElementValue.account_balance >= 0) {
            owing = 1.02 * formElementValue.account_balance;
        }

        if (formElementValue.account_balance >= 1000) {
            owing = 1.03 * formElementValue.account_balance;
        }

        if (formElementValue.account_balance == 0) {
            formElementValue.showMsg = true;
        }
        return owing;
    }

    formElementValue.owing = calculateOwing();

    // Display results
    for (m in formElementValue) {
        switch (m) {
            case "owing":
                document.write("Total Owing: $" + formElementValue[m] + "<br>");
                break;
            case "showMsg":
                if (formElementValue[m] == true) {
                    document.write("<br>Thank-you for your payment.<br>");
                }
                break
            case "account_balance":
                document.write("Account Balance: $" + formElementValue[m] + "<br>");
                break;
            default:
                document.write(m + ": " + formElementValue[m] + "<br>");
                break;

        }
    }
}