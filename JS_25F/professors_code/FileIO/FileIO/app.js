let fs = require("fs");

let buf = "I'm going to write this text to a file.\n";
fs.writeFile("main.txt", buf, function (err) {
    if (err) {
        console.log(err);
    }
    else {
        console.log("wrote text to file");
        appendSomeText();
    }
});

function appendSomeText() {
    buf = "I'm going to add more text to this file.";
    fs.appendFile("main.txt", buf, function (err) {
        if (err) {
            console.log(err);
        }
        else {
            console.log("appended text to our file.");
            readSomeText();
        }
    });
}

function readSomeText() {
    fs.readFile("main.txt", { encoding: "utf8" }, function (err, data) {
        if (err) {
            console.log(err);
        }
        else {
            console.log(data);
            doSynchDemo();
        }
    });
}

function doSynchDemo() {
    //buf = "I'm going to write this text to a file.\n";
    fs.writeFileSync("main1.txt", buf);

    let data = fs.readFileSync("main1.txt", { encoding: "utf8" });
    console.log(data);
}
