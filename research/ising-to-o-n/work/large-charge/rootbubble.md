# 平方泡图失控迫使两条触面迹的重叠达到 Markov 上界的量级

**研究稿，待复核。** 三维最近邻铁磁 XY，零场，$\beta=\beta_\chi$ 的自由态。用 $G(x)=\langle z_0\bar z_x\rangle$，$z_x=e^{\mathrm i\theta_x}$，$g(l)=G(le_1)$，$Q_l=\{|x|_\infty\le l\}$，置
$$
 X_l=\sum_{Q_l}G,\quad A_l=X_l/l^3,\quad
 D_l=X_l^2/l^3,\quad \mathcal B_l=\sum_{Q_l}G^2 .
$$
以下称各方差归一磁场标度子列的四点均满足 Wick 分解为假设 W。先固定全部位置及尺度，取关于 $x_1=0$ 对称的自由盒穷竭。取两份**独立**的[折叠真空及其单纯形权](../sector/residue/fold-moment.md)，镜面同为 $x_1=0$。以 $p$ 和 $q$ 分别标记两份中的触面迹。定义深部的窗和重叠
$$
 \begin{gathered}
 W_n=ne_1+Q_{\lfloor n/8\rfloor},\qquad
 Z_{pq}=\sum_{x\in W_n}L_p(x)\widetilde L_q(x),\\
 Z=\sum_{p,q}Z_{pq}=\sum_{x\in W_n}\Lambda_x\widetilde\Lambda_x,
 \qquad M=\max_{p,q} Z_{pq}.
 \end{gathered}
$$
没有触面迹时最大值取零。可一直用有限盒中的 $M$，不需要对无穷远处的接合作出选择。

## 结论

仅看合格尺度 $g(n)\ge\kappa A_n$，$\kappa>0$ 固定。常数允许依赖 $\kappa$ 和模型。无须 W 即有
$$
 \lim_{\rm box}\mathbb E Z\asymp D_n,\quad
 \limsup_{\rm box}\mathbb E Z^2\le C D_n\mathcal B_n,\quad
 \limsup_{\rm box}\mathbb E Z^3\le C D_n\mathcal B_n^2.                \tag{1}
$$
在 W 下有反向的同迹对估计
$$
 \boxed{\quad
  \mathcal B_n\le C\left(1+D_n+
   \frac{\liminf_{\rm box}\mathbb E\sum_{p,q} Z_{pq}^2}{D_n}\right).
 \quad}                                                             \tag{2}
$$
因而当 $n$ 充分大且 $\mathcal B_n\ge C_0 D_n$ 时，存在常数 $c>0$ 使
$$
 \boxed{\quad
 c\frac{D_n}{\mathcal B_n}\le
   \liminf_{\rm box}\Pr\{M\ge c\mathcal B_n\}
 \le \limsup_{\rm box}\Pr\{Z\ge c\mathcal B_n\}
 \le C\frac{D_n}{\mathcal B_n}.
 \quad}                                                             \tag{3}
$$
即便只考察一个样本中重叠最大的**单对**，也和总重叠有相同量级的这个尾概率。

特别地，存在模型常数 $\kappa>0$，使在 W 下，全尺度 $\mathcal B_R\lesssim D_R$ 等价于
$$
 \boxed{\quad
 \lim_{t\to\infty}\ \sup_{n:\ g(n)\ge\kappa A_n}
          t\limsup_{\rm box}\Pr\{M\ge tD_n\}=0 .
 \quad}                                                             \tag{4}
$$
所以独立证明 (4) 就能给出非高斯子列，见末节。这里只需统一地比 Markov 的 $1/t$ 省一个趋零的因子。也可用两个触面点集的交集基数代替 $M$ 来证明充分性，因每点份额至多一。本文未证明 (4)。

## 深窗的三个矩

对 $x\in W_n$，由 $g(\lfloor n/2\rfloor)\lesssim A_n$、合格性和轴向对数凸性有 $G(x-x')\asymp A_n$，$x'$ 表镜像。窗内所有跨面二点也有同一比较。这里及下文用[自由态位置和尺度比较](../infrared/scale.md)。一阶矩由 $\mathbb E\Lambda_x=G(x-x')$ 与独立性即得。由[触面二点 (8)](../sector/residue/fold-moment.md)，
$$
             \mathbb E\Lambda_x\Lambda_y
        \lesssim A_n^2+A_nG(x-y).
$$
有关有限盒的上界均指取上极限，固定窗时下界对充分大的自由盒可损失因子二。因 $D_n\lesssim\mathcal B_n$，平方求和给出二阶矩。

对三点，置 $d$ 为最大两点距离，可重排使 $x$ 距 $y,z$ 均至少 $d/2$。取 $h(d)=g(\lfloor d/2\rfloor)$。于是 $G(x-y),G(x-z)\le h(d)$，且 $h(d)\gtrsim A_n$。由[三标记 (10)](../sector/residue/third.md)，含重合点在内，
$$
 \mathbb E\Lambda_x\Lambda_y\Lambda_z
       \le C A_n h(d)\big(h(d)+G(y-z)\big).
$$
平方后 $h(d)^4$ 和 $h(d)^2 G(y-z)^2$ 两项都至多 $h(|x-y|)^2 h(|y-z|)^2$。而 $\sum_{u\in Q_n}h(|u|)^2\le C\mathcal B_n$，因为按各坐标绝对值除以六向下取整再还原符号，所得位移一范数不超过 $\lfloor |u|/2\rfloor$，重数有界。对三点求和，乘排列数，即得第三个界。三阶界中不能直接丢去三标记公式对近对平方项的消去。

## 哪些壳承担平方泡图

令 $r_i=2^i,\ d_i=r_i^3 g(r_i)^2$，取[单壳根迹](rootring.md)的下降纪录集合 $\mathcal R$。对任意固定大 $d_0$、固定起点 $r_0^*$，有
$$
 \mathcal B_n\lesssim_{d_0,r_0^*}
       1+D_n+\sum_{\substack{r_i\in\mathcal R\\
                        r_0^*\le r_i\le n/d_0}}d_i.                 \tag{5}
$$
事实上，逐壳上界给 $1+C\sum_{r_i\le n}d_i$。$n/d_0$ 以上的固定多个壳用 $g(r_i)\le C X_n/r_i^3$ 得 $O_{d_0}(D_n)$。对余下前缀，先将非纪录指标归给最近的前一个 $r^{5/2}g(r)$ 历史纪录 $j$。该段中 $d_i\le 2^{-2(i-j)}d_j$。再在历史纪录表中，若 $j$ 不满足下降条件，则 $j+1$ 仍是纪录且 $d_{j+1}\ge 2^{2/5}d_j$。沿这段向前归给首个满足下降的纪录，或所取前缀末项，两次代价均为常数。前缀末项同样是 $O_{d_0}(D_n)$，固定初段有界。这证明了 (5)，无需假设每壳 $g(r_i)$ 与 $A_{r_i}$ 可比。

## 保留同一对迹

令
$$
 J(x,y)=\mathbb E\sum_p L_p(x)L_p(y).
$$
有限盒上，独立性直接给
$$
            \mathbb E\sum_{p,q} Z_{pq}^2
                =\sum_{x,y\in W_n}J(x,y)^2.                        \tag{6}
$$
对 $x\in ne_1+Q_{\lfloor n/16\rfloor}$，按 $L_p(x)$ 在 $x$ 选根，分母为 $G(x-x')$ 的有限盒版本。合格性给 $g(2x_1)\asymp A_{x_1}\asymp A_n$。在 W 下用[单壳根迹 (1)](rootring.md)，平行于镜面平移根，取 $d_0,r_0^*$ 充分大。对 (5) 和中的每个半径 $r=r_i$，令 $V_r(x)=\{y:r/2\le |x-y|\le 3r\}$，有
$$
 V_r(x)\subset W_n,\qquad
 \liminf_{\rm box}\sum_{y\in V_r(x)}J(x,y)\ge c A_n X_r .
$$
该结论针对选中那一条迹的份额。故由 Cauchy–Schwarz，
$$
 \liminf_{\rm box}\sum_{y\in V_r(x)}J(x,y)^2
       \ge c A_n^2 X_r^2/r^3\ge c' A_n^2 d_i.
$$
最后用一范数内球位置下界。各二进环带重数有界，求和 (6) 并代 (5)，即得 (2)。常数对 $n$ 及所用格点一致，有限盒逼近的起始大小可依赖 $n$。

## 尾概率与全部尺度

[临界反射下界](../os/reflection.md)给 $\mathcal B_n\to\infty$。取 $C_0$ 足够大，在 (3) 条件下 (2) 给出 (6) 至少为 $c_1 D_n\mathcal B_n$，有限盒充分大时也成立。在 $M<t\mathcal B_n$ 上，平方和至多为 $t\mathcal B_n Z$。由 (1) 取小的固定 $t>0$，此部分的期望不超过下界的一半。因此
$$
 c_2 D_n \mathcal B_n
 \le\mathbb E[Z^2\,;\ M\ge t\mathcal B_n]
 \le (\mathbb E Z^3)^{2/3}\Pr(M\ge t\mathcal B_n)^{1/3}.
$$
代入 (1) 即得 (3) 的左侧，右侧只用一阶矩。调整 $c$ 时可同时减小门槛和概率下界。

若 $\mathcal B_n\lesssim D_n$，则 (1) 直接给 (4)，甚至给总重叠的 $O(t^{-2})$ 界。反过来，全尺度比较若失败，取 $\mathcal B_R/D_R\to\infty$。从 $R$ 开始不断加倍，取首个 $n$ 使 $X_{2n}\ge(3/2)X_n$。它必存在，否则与 $X_l\gtrsim l$ 矛盾。此前每步 $D$ 都下降，故 $D_n\le D_R$，且 $\mathcal B_n\ge\mathcal B_R$。新增壳上 $G\le g(n)$，所以 $g(n)\ge\kappa A_n$，其中 $\kappa>0$ 是绝对常数。在 W 下对这列取 $t=c\mathcal B_n/D_n\to\infty$，(3) 否定 (4)。这一步特别允许原来的坏尺度不合格。

最后说明 (4) 的用途。若能独立建立 (4)，在 W 下刚证的比较给 $D_R\gtrsim\mathcal B_R$。一方面由 $X_s^2\le C s^3\mathcal B_s$ 得
$X_s/X_R\le C(s/R)^{3/2}$。另一方面取固定大整数 $K$ 使 $X_{KR}\ge 2X_R$，则
$$
 \mathcal B_{KR}-\mathcal B_R
 \ge \frac{(X_{KR}-X_R)^2}{|Q_{KR}|}
 \ge c D_{KR}\ge c'\mathcal B_{KR}.
$$
迭代使 $\mathcal B_R$ 至少有正幂增长，从而 $\limsup\log X_R/\log R>3/2$。这与[普通增长和远端传递 (2)–(3)](outerleg.md)在 W 下的结论矛盾，按该文所引重构判据得到非高斯子列。

(3) 将剩余问题落在两份**未选根**的独立真空上。单独控制任一份触面总质量的高矩并不直接控制这些质量在相同点上的乘积。尤其按共同点偏置后，两条迹发生大量重叠的下界与未偏置时的 (4) 是不同方向的要求。
