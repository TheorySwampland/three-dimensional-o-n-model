# 荷二纪录自动给出磁化率的幂次增长窗口

取三维零场最近邻铁磁 XY 自由态，$\beta_\chi\le\beta\le\beta_m$。用[大信号的尺度密度](peak.md)的记号
$$
   r_i=2^i,\quad D_i=r_i^{-3/2}X_{r_i},\quad
   \alpha_i=r_i^{3/2}A(r_i e_1),\quad
   M_i=\max_{l\le i}2^{-\lambda(i-l)}\sqrt{r_l^3 k(r_l)},\quad
                               0<\lambda<1/2.
$$
这里 $g(r)=G(re_1)$，$k(r)=K(re_1)$。以下估计不需要 Wick 极限或任何初始增长假设。

## 比较

对所有 $0\le i\le j$ 都有
$$
 \boxed{\qquad
             D_i\alpha_j\ \le\ C M_i D_j .
 \qquad}                                                           \tag{1}
$$
特别地，若 $M_j\le C_0\alpha_j$，则对所有 $1\le r\le R=r_j$，
$$
 \boxed{\qquad
       \frac{X_r}{X_R}\le C'\,(r/R)^{3/2-\lambda},\qquad
       \frac{g(r)}{g(R)}\le C'\,(R/r)^{3/2+\lambda}.
 \qquad}                                                           \tag{2}
$$
由[驻留时间的合格壳比较](../../xy-threshold/dormant/residence.md#结论)，凡 $M_j\le C_1\sqrt{r_j^3 k(r_j)}$ 的指标都满足 (2)，常数只需依赖于温度、$\lambda,C_1$。于是[尺度密度结论 (3)](peak.md#结论)的正比例指标都同时有 (2)，即使把其中的大信号门槛取到 $2^{c m_n}$ 也一样。

## 证明

取 $y=r_j e_1$，$x=(r_i/L)e_1$，其中 $L$ 为[内壳分母估计 (4)](../../xy-threshold/dormant/budget.md#所有内壳同时付费)所用的固定大二次幂，先取 $r_i\ge L$。在该估计的横截线上取横坐标零、纵坐标为下端点，用其指数 $\eta=\lambda$，得
$$
                   H_{oy}(x)\le C\frac{X_{r_j}}{r_j^3}
                                              r_i^{-3/2} M_i .
$$
由[交换三角式 (3)](three-shell.md#不同根的一次损失)，
$$
 \begin{aligned}
        g(r_i) A(y)
        &\le G(x) A(y-x)\\
        &\le G(y-x) A(x)+ H_{oy}(x)
         \le C\frac{X_{r_j}}{r_j^3}\,r_i^{-3/2}M_i .                 \tag{3}
 \end{aligned}
$$
最后一步用 $G(y-x)\lesssim X_{r_j}/r_j^3$，以及[近腿的上界 (2)](../../xy-threshold/dormant/hardy.md#取有足够信号的尺度)在半径 $r_i/L$ 的应用，因 $M_{i-\log_2L}\le L^\lambda M_i$。第一步只用轴向单调。对 $r_i<L$ 用 $A(y)\le G(y)\lesssim X_{r_j}/r_j^3$，把有限项并入常数。因此
$$
                  r_i^{3/2}g(r_i)\,\alpha_j\le C M_i D_j .
$$
按壳求和并使用 $M_l\le 2^{\lambda(i-l)}M_i$ 及 $\lambda<3/2$，
$$
 D_i\alpha_j\lesssim
      \sum_{l\le i}2^{-3(i-l)/2}r_l^{3/2}g(r_l)\alpha_j
                    \lesssim M_i D_j .
$$
这就给出 (1)。

若 $M_j\le C_0\alpha_j$，代入 $M_i\le 2^{\lambda(j-i)}M_j$ 即得 (2) 第一式的二进版。任意中间半径用单调性。由此 $g(R)\asymp X_R/R^3$，见[固定倍率比较](../../xy-threshold/record.md#纪录上的固定倍率)，再用 $g(r)\lesssim X_r/r^3$ 即得第二式。

等价地，$P_j=\max_{i\le j}D_i/M_i$ 这个不减序列满足
$$
        \frac{\alpha_j}{D_j}\le C/P_j,\qquad
        \frac{\alpha_j}{D_j}\asymp 1/P_j
                         \quad(M_j\lesssim\alpha_j).
$$
所以大荷二信号的正规壳同时接近 $D_i/M_i$ 的历史最大值。(2) 的外端须是指定的这类指标，不能将 $R$ 换成任意中间半径。
