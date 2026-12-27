# 停时后外次数的集中与少量定位点

**研究推导，待复核。** 三维最近邻 XY，$0<\beta\le\beta_c$。采用[可自适应的容量记录](../radial/tilt.md)、[停时外多项式](../radial/port.md)及[外次数的两列条件律](../interface/posterior.md)。本页先只在每份有限历史上给出比较，最后用[内孔增长](hole.md)于 $\beta_\chi$。

## 从一列后验得到下界

以 $h$ 表一份有限停止历史，所到点集为 $R$，外邻为 $F$，外多项式为
$$
          P(w)=\sum_{a\in\mathcal A} u_a w^a,\qquad
                  u_a>0,\quad a\in\mathbb N^F,\quad |a|=o(R).
$$
$o(R)$ 为出容量。合并同一个单项式后再形成 $\mathcal A$。令 $\pi',\eta'$ 为删去 $R$ 及触边后的外部律，$\pi$ 是全格自由态，$\eta$ 为任意 Gibbs 态。写 $Z=\pi'(|P|^2)$，$\rho=e^{-12\beta}$。在 $\pi$ 下给出 $h$ 后，第一列外次数向量的边缘为
$$
           p_a=\frac{u_a}{Z}\sum_{b\in\mathcal A}
                       u_b\pi'(w^{a-b}).
$$
非负性由删点后的自由图展开。令
$$
          t(a)=\min\{|T|: T\subset F,\
                 b\in\mathcal A,\ b_T=a_T\ \Longrightarrow\ b=a\}.
$$
允许每个 $a$ 选自己的 $T$。有 $t(a)\le |\operatorname{supp}a|\le o(R)$，因为各表同次。则
$$
       \boxed{\qquad
       E_\pi\!\left[\mathbf1_{\{\text{有限停}\}}L_\eta(R)
                   \sum_{a\in\mathcal A}\rho^{t(a)}p_a^2\right]
                        \le 1 .
        \qquad}                                                   \tag{1}
$$

事实上每个 $a$ 用 Cauchy 得 $p_a^2\le u_a^2/Z$。另一方面，
$$
                    \eta'(|P|^2)\ge\sum_a \rho^{t(a)}u_a^2.
$$
同[最高次项的孤立点论证](../radial/port.md#最高次的代价只取决于次数)，对各边把作用拆成 $e^{-\beta}$ 和非负余项，给定自旋后独立选择。称在第一种项下隔离的点为孤立点。每组 $T$ 同时孤立的概率至少为 $\rho^{|T|}$。给出选择及非孤立点的自旋后，对孤立点积分。若对应 $a$ 的最小定位集 $T(a)$ 全部孤立，则该单项式在孤立坐标上的字符和其余各项都不同，故单独贡献 $u_a^2$。同一次选择下这些项彼此也正交，因而可以同时相加。最后按[逐历史的配分](../interface/posterior.md#证明)有
$$
        \Pr_\eta(h)= L_\eta(R)\,
                        \frac{\eta'(|P|^2)}{Z}\,\Pr_\pi(h).
$$
对停止历史求和得到 (1)。其实 (1) 可将 $p_a^2$ 换回 $u_a^2/Z$，这时还保留两列取同一次数的真实质量。

## 条件熵的必要代价

记 $H_2(p)=-\log\sum_a p_a^2$。若 $\beta=\beta_\chi$ 有 $\eta\ne\pi$，令 $D_r=c_\eta(\log r)^{5/2}$ 如[内孔 (2)](hole.md#单次预测)。对任意规则、充分大 $r$ 和任意 $u\ge0$，
$$
 \boxed{\begin{aligned}
  \Pr_\pi\big\{\text{有限停},\ Q_r\subseteq R,\
                  12\beta o(R)+H_2(p)\le D_r-u\big\}&\le e^{-u},\\
  \Pr_\pi\big\{\text{有限停},\ Q_r\subseteq R,\
          \exists a:\ 12\beta t(a)-2\log p_a\le D_r-u\big\}&\le e^{-u}.
 \end{aligned}}                                                   \tag{2}
$$
确实 $L_\eta(R)\ge L_\eta(Q_r)$，用[删点单调性](../interface/flow.md#结论)，再在 (1) 中分别取全和与最大项即可。这两式未对 $R$ 的直径设限，也不再询问隐藏净流是否过截面。第二式即使总出容量很大仍可在一列的某个值有小定位集且后验质量不太小时使用。

特别固定 $A\ge1$，则存在 $b_{\eta,A}>0$ 使
$$
      \Pr_\pi\big\{\text{有限停},\ Q_r\subseteq R\subseteq Q_{r^A},
                         \ o(R)\le b_{\eta,A}(\log r)^{3/2}\big\}
                    \le e^{-D_r/2}.
                                                               \tag{3}
$$
因 $H_2(p)\le\log|\mathcal A|\le o(R)\log(1+|F|)$，$|F|\le C r^{3A}$。若只问 $o(R)=0$ 则不需直径限制。固定任一列逐尺度选择的试验，在二进 $r$ 上违反这些容量下界的有限停时几乎必然只有有限次。不表示可以同时对不可数的全部探索规则或读入隐藏净流后的规则取并。

反过来，只要在某一无界 $r$ 列上找到允许的试验，使 (3) 中出容量为 $o((\log r)^{3/2})$ 时成功率至少为 $\exp(-o((\log r)^{5/2}))$，即可排除任意 Gibbs 反例。还允许用 (2) 的相应定位代价代替出容量。没有证明存在这种试验。
