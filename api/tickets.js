/**
 * 车票接口
 */

const apiTickets = {
  /**
   * 车票列表
   */
  get: (params) => {
    return uni.$u.http.get("/tickets", {
      params: {
        state: 1, // 已出票（订单已支付）
      },
    });
  },
};

export default apiTickets;
