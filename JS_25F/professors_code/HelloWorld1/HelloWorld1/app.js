'use strict';

const prompt = require("prompt-sync")();

let obj = {
	first: "Sherlock",
	last: "Holmes",
	address: "221 B Baker Street"
}
console.log(obj.first + " " + obj.last + " " + obj.address);

let friend = require("./friend.js");
console.log(friend.watson.first + " " + friend.watson.last + ", " + friend.watson.address);

const name = prompt("What is your name? ");
console.log(name);
