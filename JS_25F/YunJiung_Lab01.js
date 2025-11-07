console.log("JS is loaded");

function chekBalance() {
    // Retrieve form elements
    let fullnameInput = document.getElementById("fullname");
    let addressInput = document.getElementById("address");
    let cityInput = document.getElementById("city");
    let provinceInput = document.getElementById("province");
    let account_balanceInput = document.getElementById("acccount_balance");
    let owingInput = document.getElementById("owing");
    const owingDiv = document.querySelector("#owing").parentElement;
    let msgDiv = document.querySelector("#msg").parentElement;

    //set disabled
    fullnameInput.disabled = true;
    addressInput.disabled = true;
    cityInput.disabled = true;
    provinceInput.disabled = true;
    account_balanceInput.disabled = true;

    //show owing
    owingDiv.hidden = false

    // Get form values with defaults
    let formElementValue = {
        "fullname": setDefault(fullnameInput, "No Name"),
        "address": setDefault(addressInput, "No Address"),
        "city": setDefault(cityInput, "London"),
        "province": setDefault(provinceInput, "Ontario"),
        "account_balance": parseFloat(setDefault(account_balanceInput, "0.0")),
        "owing": 0.0
    };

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
        } else if (formElementValue.account_balance >= 1000) {
            owing = 1.03 * formElementValue.account_balance;
        }

        if (formElementValue.account_balance == 0) {
            owing = 0.0;
            msgDiv.hidden = false;
        }
        return owing;
    }

    formElementValue.owing = calculateOwing();
    owingInput.textContent ="Total Owing: $"+ formElementValue.owing

}