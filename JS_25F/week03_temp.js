let PlanType = function(name,price,space,transfer,pages,discountMonths){
    this.name = name
    this.price = price
    this.space=space
    this.transfer = transfer
    this.pages = pages
    this.discountMonths = discountMonths
}

PlanType.prototype.cancellable = false

PlanType.prototype.calcAnnual = function(percentIfDiscount){
    let bestPrice = this.price
    let currentDate = new Date()
    let theMo = currentDate.getMonth()

    PlanType.prototype.cancellable = false
}

function startMeUp(){
    let arr =[]
    for( i=0;i<3;i++){
        let an = 30+i
        let obj = new PlanType("Jin",an,an,an,an,an)
        arr[i] = obj
        // document.write(obj)
    }
    // let v1 = new PlanType("Jim",100,"102","123",2,"12")
    // console.log(v1)

    // document.write('name: '+v1.name+';\nprice:'+v1.price+";\nspace:"+v1.space+";\ntransfer:"+v1.transfer+";\npages:"+v1.pages+";\ndiscountMonths:"+v1.discountMonths)

    console.log(JSON.stringify(arr))
    document.write(JSON.stringify(arr))

}