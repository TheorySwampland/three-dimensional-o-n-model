# 用一段末尾的无序对估计整段协方差的变化

**研究推导，待复核。** 考虑[顺序时钟](clock.md)的单个时间段 $[a,b]$，时钟上界为 $u\le1$。本页把每张面上的 Schur 估计换为整个段的对偶估计。只在段末生成一对共同后验的独立副本。这样得到的二次变差界在一次项中保留了非负密度的初值。

## 条件上界

取两个有界原图量 $P,Q$，$\mathcal F_s$ 为报告信息。令
$$
     c_s=\operatorname{Cov}_s(P,Q),\qquad
         \kappa_j(s)=\operatorname{Cum}_s(P,Q,q_j),\qquad
     A_s=\int_a^s\sum_j\lambda_j\kappa_j^2\,dr.
$$
假定 $c_s$ 为非负超鞅，例如本段要用的两枚振幅。段末后验取两个独立副本，给出截至段末所有已经启用的信号在两副本间逐点的无序对 $\mathcal U$。设
$$
          Z=\tfrac12\mathbb E_b[(P-P')(Q-Q')\mid\mathcal U]\ge0 .
$$
特别 $\mathbb E_b Z=c_b$。原图上令 $P_0,Q_0$ 分别是 $P,Q$ 投影到截至段末允许使用的原图信号坐标后的条件均值。坐标集预定，也可以包含未用的信号。定义
$$
 \begin{aligned}
     F_s&=\widehat{|P_0|^4}_s^{1/4},\qquad
                 G_s=\widehat{|Q_0|^4}_s^{1/4},\\
     T_s&=\mathbb E[Z^2\mathbf1_{Z>K}\mid\mathcal F_s]
 \end{aligned}
$$
其中 $K>0$ 任意确定，最后一项同时对未来的报告及段末副本取均值。则
$$
       \boxed{\quad
      \mathbb E[A_b-A_s\mid\mathcal F_s]
             \lesssim u (K c_s+T_s)+u^2 F_s^2G_s^2,\qquad
                                            a\le s\le b .
        \quad}                                                     \tag{1}
$$
后面只在单个因子上使用 $P_0,Q_0$。特别没有将乘积 $PQ$ 的投影换成两个投影之积。

## 段末的对偶性

条件于 $\mathcal F_s$，将 $P,Q$ 各自减去时刻 $s$ 的后验均值，仍用原字母。下段所有范数和外层期望均条件于 $\mathcal F_s$，引用 (1) 右边的 $F_s,G_s$ 仍用未减均值的版本。写
$$
       V_L=\left(\int_s^b\sum_j\lambda_j
                         \operatorname{Cov}_r(L,q_j)^2\,dr\right)^{1/2}.
$$
由于任一时刻对 $P$ 的报告均值等于对其原图投影的报告均值，[高阶时钟 (3)](leg.md#一段时钟的高阶估计)给
$$
     \|V_P\|_4+\|\sup_{[s,b]}|\widehat P|\|_4\lesssim\sqrt u F_s ,
$$
$Q$ 同理。由
$\kappa_j=\operatorname{Cov}_r(PQ,q_j)-\widehat P_r\operatorname{Cov}_r(Q,q_j)-\widehat Q_r\operatorname{Cov}_r(P,q_j)$，故
$$
       \|(A_b-A_s)^{1/2}\|_2\le\|V_{PQ}\|_2+C u F_sG_s .
$$

取任意可预测实系数满足 $\mathbb E\int_s^b \sum_j x_j^2\,dr\le1$，令
$$
       W=\int_s^b\sum_j x_j\sqrt{\lambda_j}
                                     (q_j-\widehat q_j(r))\,dr.
$$
[伴随估计](clock.md#伴随估计)给 $\|W\|_2\le\sqrt u$，且 $\|V_{PQ}\|_2$ 等于 $\mathbb E[PQ W]$ 在这类系数上的上确界。段末将
$P^\circ=P-\widehat P_b,\ Q^\circ=Q-\widehat Q_b$。由独立副本展开，
$$
     \mathbb E_b[P^\circ Q^\circ W]
                =\mathbb E_b[ Z (W+W'-\widehat W_b)] .
$$
确实 $W+W'$ 只用段末历史及无序对，乘差的乘积后出现的项为 $\mathbb E_b[P^\circ Q^\circ W]+c_b\widehat W_b$。故取外层期望后绝对值至多 $3\sqrt u\|Z\|_2$。其余三项用
$$
      \mathbb E[P\widehat Q_b W]=\mathbb E[(P_0-\widehat P^{\rm old}_s)
                                                      \widehat Q_b W]
$$
和交换式，这里的 $\widehat P^{\rm old}_s$ 表减均值以前的值。因为 $W$ 与报告只用上述原图信号和独立噪声，可在这一项里直接投影。由 Hölder 界为 $C F_s(\sqrt u G_s)\sqrt u$，两个后验均值相乘的项至多 $C u^{3/2}F_sG_s$。合并后平方，用
$\|Z\|_2^2\le K\mathbb E c_b+T_s\le K c_s+T_s$，即得 (1)。

## 整段高矩

回到无条件范数。对 $p>2$，记 $C_*=\|\sup_{[a,b]} c_s\|_p$，有
$$
       \|A_b^{1/2}\|_p^2\lesssim_p
              u\big(K C_*+\|Z\mathbf1_{Z>K}\|_p^2\big)
                    +u^2\|P_0\|_{2p}^2\|Q_0\|_{2p}^2 .              \tag{2}
$$
事实上用[一段时钟的积分](leg.md#一段时钟的高阶估计)于 (1)。最大值的 $p/2$ 范数中，$T_s$ 用 Doob，$F_s^2G_s^2$ 用 Hölder 后对四阶条件矩分别用 $p/2$ 阶 Doob 即可。因 $c_s$ 的有限变差部分非增，段内超过起始值的上冲量的 $p$ 阶范数至多 $C_p\|A_b^{1/2}\|_p$。这一步不需要对所有时刻的无序对构造联合耦合。
