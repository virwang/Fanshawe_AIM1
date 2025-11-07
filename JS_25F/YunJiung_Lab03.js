const paragraph = `The nefarious thing about performance bugs is that the user may never know they are there - the program appears to work correctly, carrying out the correct operations, showing the right thing on the screen or printing the right text. It just does it a bit more slowly than it should have. It takes an experienced programmer, with a reasonably accurate mental model of the problem and the correct solution, to know how fast the operation should have been performed, and hence if the program is running slower than it should be.`;

let index = 0;
let currentLineLength = 0;
const lineLength = 100; // 100 char each line

const output = document.getElementById('content');

document.getElementById("btnPrint").onclick = function printString() {

    let content = paragraph.replace(/\r/g, '');

    if (index < content.length) {
       output.innerHTML += content[index];
        index++;
        currentLineLength++;

        // add "<br>" on each 100 word
        if (currentLineLength >= lineLength) {
            output.innerHTML += '<br>';
            currentLineLength = 0;
        }

        setTimeout(printString, 10); // print 1 char per 10 min sec
    }
}
