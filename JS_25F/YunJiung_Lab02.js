/**
 * 
 * @param {string} title 
 * @param {string} category 
 * @param {string[]} cast 
 * @param {number} price 
 */
function VideoType(title, category, cast, price) {
  this.title = title;
  this.category = category;
  this.cast = cast;
  this.price = price;
  this.numRents = 0;
  this.vidRevenue = 0.0;
}

/**In addition to these object level properties, create a prototype level numeric variable called totRevenue which is attached to the VideoType constructor function.
As such, this single variable will be visible to all objects created using the construct function. 
*/
VideoType.prototype.totRevenue = 0.0;

/**Step 5:
  Create a standard Method called procRental which takes no parameters. 
  The purpose of this method is to process a video rental transaction which includes:
  1. Incrementing the total number of rentals for the video (numRents)
  2. Incrementing the total rental revenues for the video (vidRevenue)
  3. Incrementing the total rental revenuse for all videos (totRevenue)
 */
VideoType.prototype.procRental = function () {
  this.numRents++;                  //  numRents
  this.vidRevenue += this.price;    // video Revenue
  VideoType.prototype.totRevenue += this.price; // total Revenue
}

//action function
function startMeUp() {
  console.log("Page loaded, running startMeUp");

  //step 8
  let videoArr = [
    new VideoType("Rogue One", "SciFi", ["Felicity Jones", "Mads Mikkelsen", "Riz Ahmed"], 17.95),
    new VideoType("Arrival", "SciFi", ["Amy Adams", "Jeremy Renner"], 17.95),
    new VideoType("No Time to Die", "Adventure", ["Daniel Craig", "Lea Seydoux", "Rami Malek", "Lashana Lynch"], 28.95)
  ]

  // outer loop -> 5 customers
  for (let i = 0; i < 5; i++) {
    //inner loop -> call to the procRental
    for (let j = 0; j < videoArr.length; j++) {
      videoArr[j].procRental();
    }
  }

  //show result
  document.write("<title>Lab02_Fanshawe College 25F JavaScript Programming</title>")
  document.write("<h2 align='center'>Video Rental Report</h2>");
  document.write("<table border='1' cellpadding='5' align='center'>");
  document.write(`<tr align='left'>
    <th align='center'>Title</th>
    <th align='center'>Category</th>
    <th align='center'>Price</th>
    <th align='center'>Video Revenue</th>
    <th align='center'>Cast</th>
    </tr>`);

  videoArr.forEach(it => {
    document.write(`<tr>
      <td>${it.title}</td>
      <td> ${it.category}</td>
      <td align='right'>$${it.price.toFixed(2)}</td>
      <td align='right'>$${it.vidRevenue.toFixed(2)} </td>
      <td>${it.cast.join(",<br>")}</td>
      </tr>`)

  })

  //Show result with table
  document.write(`
    <tr>
    <td align='left'>Total Revenue:</td>
    <td align='right' colspan='4'>$${VideoType.prototype.totRevenue.toFixed(2)}</td>
    </tr>`)
  document.write("</table>");
}

window.onload = startMeUp;