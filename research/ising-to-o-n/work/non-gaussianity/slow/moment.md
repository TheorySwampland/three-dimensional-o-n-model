# 二荷盒平均的各阶矩只付一次阶数

**研究推导，待复核。** 任意有限零场铁磁球面图，整数 $N\ge2$。置 $z_x=s_x^1+\mathrm i s_x^2$。取任意顶点概率 $\nu$，记
$$
  Q=\sum_x\nu_x z_x^2,\qquad
  H_x(y,y')=\langle z_x^2\bar z_y\bar z_{y'}\rangle,\qquad
  h_\nu=\max_{y,y'\in\operatorname{supp}\nu}\sum_x\nu_x H_x(y,y').
$$
则对任意整数 $k\ge1$，
$$
               \boxed{\quad\|Q\|_{2k}\le k\sqrt{h_\nu}.\quad}       \tag{1}
$$
复权时可用绝对值，归一后照用。与[二荷的平方和估计](../../large-charge/tensorhardy.md)相比，此处只要求一次阶数，代价是尺度读数中除二荷外还出现普通传播。

## 用同一反源盖住全部反端

按 $\nu$ 独立抽 $k$ 个位置 $y_1,\ldots,y_k$，设 $q=\sum_j\delta_{y_j}$，$z_q=\sum_j z_{y_j}$。先把各编号的腿分开，在
$$
       \bar z_q^{2k}/(2k)!
$$
的展开中只留各编号恰出现两次的项，即 $2^{-k}\prod_j\bar z_{y_j}^2$。与 $Q^k$ 相乘取期望，所有项非负，由给定平面振幅的角展开即知。再平均抽样，得
$$
      2^{-k}\langle|Q|^{2k}\rangle
          \le \mathbb E_q\,\langle Q^k\bar z_q^{2k}\rangle/(2k)! .
$$

固定这一份 $q$。对任意 $x_1,\ldots,x_k$，包括有重合的表，
$$
   \frac{\langle\prod_{j=1}^k z_{x_j}^2\,\bar z_q^{2k}\rangle}{(2k)!}
      \le \prod_{j=1}^k\frac{H_{x_j}(q,q)}2 .                     \tag{2}
$$
确实固定反号源 $q$ 后，
$P(t)=\langle\exp(\sum_j t_j z_{x_j}+\bar z_q)\rangle$
是非负系数实稳定多项式的紧一致极限，见[同号源的逐点比较](../reconnect/pin.md#钉点后的同号源)。对任一混合偏导 $A$ 都有 $A A_{ij}\le A_iA_j$ 于非负点，因而多加一组偏导只会减小随后再加每一根腿的比值。将两根同点腿作为一组，从 $P(0)=1$ 开始即可。由荷平衡，取完偏导后在零点的值恰是 (2) 中相应的带阶乘分母的矩。可以先令所有边严格正，最后取极限。

对 $x_j$ 逐个按 $\nu$ 求和，(2) 的右侧至多 $(k^2 h_\nu/2)^k$，对抽得的 $q$ 一致。代回得到 (1)。同一论证允许 $Q$ 是 $\sum_{x,x'}\nu_{xx'} z_x z_{x'}$，其中 $\nu$ 为点对上的概率。只须抽 $k$ 对位置、把 $2k$ 枚端点全部放入反源，保留每编号出现一次的项。此时 $h_\nu$ 用 $\sum\nu_{xx'}\langle z_x z_{x'}\bar z_y\bar z_{y'}\rangle$ 在两边缘支撑并集上取最大，(1) 右侧再乘 $\sqrt2$ 即够。

## 三维端点

取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态。设 $\nu$ 支在 $Q_R$，$\|\nu\|_\infty\le C R^{-3}$。记 $g_l=\langle z_0\bar z_{le_1}\rangle$，$b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle$。取
$$
 \begin{aligned}
 B(s)&=\max_{1\le l\le s}(l/s)^3 b_l,\qquad
 L_R=1+\sum_{\substack{s\le 2R\\s\ {\rm 二进}}}
                 s^3 B(s)g_{\lfloor s/8\rfloor},\\
 p&=\limsup_{j\to\infty}j^{-1}\log_2(2^{3j} b_{2^j}).
 \end{aligned}
$$
由[时钟包络](../twoplane/budget.md#包络和磁化率)，$1\le p\le2$。对每一固定 $\epsilon>0$，
$$
 \boxed{\qquad
      h_\nu\lesssim L_R/R^3,\qquad
      \|Q\|_{2k}\lesssim k\sqrt{L_R/R^3}
                      \lesssim_\epsilon k R^{(p-4)/2+\epsilon}.
         \qquad}                                                   \tag{3}
$$
确实以 $s\le \min(|x-y|_\infty,|x-y'|_\infty)<2s$ 划层，距离为零时另付常数。每层至多 $C s^3$ 个 $x$。当 $|y-y'|_\infty\ge s/2$ 时，[分离三点](../twoplane/envelope.md#分离多点)给 $H_x(y,y')\lesssim B(s) g_{\lfloor s/8\rfloor}$，其中 $\rho=3$。当 $|y-y'|_\infty<s/2$ 时，设 $y$ 是较近端，沿实现 $|x-y|_\infty$ 的一轴取距 $x$ 约 $s/4$ 的整镜面。两反端都在另一侧，且三点距面均至少 $s/8$，小 $s$ 另调常数。正侧反射范数至多 $C B(s)$，负侧两枚同号腿的反射平方只许跨面配对，由[四标签三角](../../large-charge/labelexchange.md#三角不等式)至多为 $C g_{\lfloor s/8\rfloor}^2$。故同一上界成立。按 $\nu$ 求和即得第一式。由轴值不增及 $p$ 的定义，$B(s)\lesssim_\epsilon s^{p-3+\epsilon}$，再用红外上界 $g_s\lesssim s^{-1}$ 和 $p\ge1$ 即得末式。

特别是 $p<2$ 时，$k=R$ 仍有幂降。对任一算子范数至多一的实对称无迹矩阵 $D$，(3) 同样上控 $\sum\nu_x s_x^{\mathsf T}D s_x$ 的 $2k$ 阶范数，常数可依赖 $N$。转到主轴后每项只需两轴平方差，即相应平面二荷的实部。
