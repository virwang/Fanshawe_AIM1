class BasicAPI{
    constructor(baseURL) {
    this.baseURL = baseURL;
  }

  // 基本 GET API 呼叫，回傳 Promise
  getAPI(endpoint) {
    const url = this.baseURL + endpoint;
    return fetch(url)
      .then(res => {
        if (!res.ok) throw new Error("Network response was not ok: " + res.status);
        return res.json();
      });
  }
}