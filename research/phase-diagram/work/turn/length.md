# 计时前后两份实际削弱报告的二次距离

研究推导，待复核。取[两轴步数](tail.md)的有限周期。对 $j$ 处起步、另一头按整盒求和的 $X$ 路，同时抽一张实际削弱自旋图。写 $W(s)$ 为原实自旋指数，$Z$ 为配分，$s$ 在各点的单位球面先验为 $d\pi$。对顶点串 $\omega$ 记 $k_i$ 为其在各点的到访次数，含两端。用[球内正测度](../rim/ball.md)的记号，概率为
$$
   P_j(d\omega,dr,ds)=
      \frac{\gamma^{D(\omega)}}{S Z}\,
                 e^{W(rs)}\,d\pi(s)\prod_i dB_{k_i}(r_i),
  \qquad
      B_m(dr)=\frac{r^{N-1}(1-r^2)^{m-1}}{2^{m-1}(m-1)!}\,dr
                         \quad(m\ge1),\qquad B_0=\delta_1 .
$$
步数为 $D$。取实际时间和均值
$$
             L=\tfrac12\sum_i(1-r_i^2),\qquad a=A/S.
$$
这里 $L$ 与[计点证明](tail.md#在配对处切割)中的离散分母和在给出配对图后均值相同，不要求逐样本相等。对任意 $\sigma>0$ 读一份报告
$$
                       r_i Y_i+(\sigma/\sqrt2)\xi_i
                       \qquad(\text{全部 } i).
$$
$P$ 表 $P_0$ 的报告律，$Q$ 表改用 $L P_0/a$ 后的报告律，$P_*$ 表原自旋律不删路亦不缩短半径的同精度报告。下标 $0$ 在 $P_0$ 中为起点。则
$$
 \boxed{\begin{aligned}
          &E_{P_0}L=a,\qquad
       \tfrac12 E_{P_0} L^2
          \ \le\ 2a^2+\sigma^2 a+
              \frac{4S a^2}{\sigma^2}
                        \int\left(\frac{dQ-dP}{dP_*}\right)^2 dP_* .
 \end{aligned}}                                                       \tag{1}
$$
因此只观测一根真空轴时，若时间二次矩显著超过 $a^2+\sigma^2 a$，给开路按时间乘权对报告有必需的影响。

## 两个标记

一根路的质量及实际信号公式见[球内正测度](../rim/ball.md#球内的正测度)。在这里沿路只用 $X$ 色，普通边改为该色的 $\gamma$，其它边和场全部留给余下的自旋积分，因而允许本页的两组键。直接展开也可核对。若删去的路在 $i$ 用 $k$ 对，余下有 $m$ 对，则
$$
        \int r^{2m}\,dB_k(r)
             =\prod_{l=0}^{k-1}(N+2m+2l)^{-1} .
$$
这正是删掉 $k$ 个配对的分母比。记录只读 $Y$，记录的高斯似然也使用缩短后的 $r_iY_i$，可先展开成似然的多项式逼近。多条指定路只需把各自用的配对数相加。固定图上所有取项和微分均可按绝对收敛级数进行。

有 $\tfrac12(1-r^2)dB_k=k\,dB_{k+1}$。故乘 $L$ 相当于挑一处到访，拆成两条指定路，保持两段的先后顺序。再乘一次 $L$ 时，原本同点 $k$ 次到访给 $k(k+1)$ 个有号选择。除二即是允许选到同一次的两枚按先后排列的切口数。同一次时中间是零步路，其一对腿在原处直接配对。这一规则及给定两条指定端腿的接回均无额外颜色倍数。故
$$
           E_{P_0} L=A/S,\qquad
           \frac{VS}2 E_{P_0} L^2=\sum_{ij} T(i,j,\Sigma).
$$
对原自旋律和噪声记 $R'_i=Y_i+(\sigma/\sqrt2)\xi_i$。以 $P_j',Q_j'$ 表将 $P,Q$ 的起点移到 $j$。用[记录中的两条指定路 (3)](clock.md#与最优线性预测的差)有
$$
    \frac{dP_j'}{dP_*}(R')=\frac{E[X_jX_\Sigma\mid R']}{S},\qquad
    \frac{dQ_j'}{dP_*}(R')=\frac1{S a}\sum_i\mathcal H_{ij}(R').
$$
第二式按第一个切口在 $i$ 时，两条路恰分别从 $i$ 到 $j$ 及 $\Sigma$。各方向仍不读记录的 $Y$。

## 补一半噪声

将 $R=R'+(\sigma/\sqrt2)\xi'$，$\xi'$ 为新独立标准噪声。$U=X_\Sigma\sum_i X_i Y_i$。对光滑有界测试 $\phi(R)$，用[转动分部 (3)](clock.md#与最优线性预测的差)及对 $X_\Sigma$ 的同一转动有
$$
 E[(U-aY_\Sigma)\phi(R)]
       = Sa\sum_j E\left[
         \left(\frac{dQ_j'-dP_j'}{dP_*}\right)(R')\partial_j\phi(R)\right].
$$
在 $\xi'$ 上分部，把导数换成 $\sqrt2\,\xi'_j/\sigma$。独立性和条件 Jensen 给
$$
 E[E(U-a Y_\Sigma\mid R)^2]\le
      2\sigma^{-2} V S^2 a^2
                              \int\left(\frac{dQ-dP}{dP_*}\right)^2 dP_* .
$$
另有 $E[E(Y_\Sigma\mid R)^2]\le V S$。代入[三路估计 (1)](clock.md)即得 (1)。

## 狭窄时的分辨率

在[异常相界的中间参数](tail.md#低精度下的必要条件)，有 $a\asymp L_*$，且
$E_{P_0} L^2\ge c L_*/Q_L$。后一条由[计步与计点](tail.md#计步与计点)及条件 Jensen，因为给定开路、原配对图后，各点实际时间的条件均值为 $k_i/(N+2n_i)$。这也可由上面的 $B_k$ 径向积分比逐项读出。故取 $\sigma^2=c_0/Q_L$，$c_0$ 为足够小的固定常数，必须有
$$
      \int\left(\frac{dQ-dP}{dP_*}\right)^2dP_*
                         \ \ge\ \frac{c}{S L_* Q_L^2} .               \tag{2}
$$
分母中使用未改图的报告律，故不能把 (2) 当成两改图总变差的下界。这个判据未使用实际第三空轴。
