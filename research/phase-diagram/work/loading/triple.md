# 一个互补符号下的局部中性响应和极限

研究推导，待复核。三分量，$P=X+\mathrm iY=r e^{\mathrm i\theta}$，$Z=\sigma\sqrt{1-a}$，$a=r^2$。活动耦合 $\gamma$，被动耦合 $K$。先处理有限简单图，最大度有界，允许耦合不齐次，均在固定正紧区间，另可有一致有界的非负 $h_i X_i+u_i X_i^2$。

## 一个任意中性读数

固定连通 $D$ 和 $o\in D$。设
$$
 F=\left(\prod_j r_j^{m_j}\right)\cos(t\cdot\theta),\qquad
 U=f(a_D)\cos(p\cdot\theta)\prod_{j\in S}\sigma_j ,
$$
其中 $|f|\le1$，$p$ 为支于 $D$ 的零和整数表，$S\subset D$ 为偶集，$m$ 为非负整数表，$t$ 为任意整数表。则
$$
 \boxed{\qquad
     |\operatorname{Cov}(F,U)|\le C d_o\log^C(e/d_o),\qquad
                d_o=\operatorname{Cov}(F,a_o)\ge0 .
       \qquad}                                                       \tag{1}
$$
常数仅再读 $|D|,\|p\|_1,\sum_{j\in D}m_j$，零处按极限。

用[被动符号展开 (2)](sign.md#一个符号怎样入球)，下文输入的 $\sigma$ 记第二份符号，$\delta$ 是两份之积，$\epsilon$ 是活动半径的次序号。固定 $\delta$ 和无序半径对。以 $\theta=\alpha+\omega,\ \theta'=\alpha-\omega$ 作双角变换。写 $\prod_{j\in S}\delta_j=(-1)^b$，$b=0,1$。两份 $U$ 的半差是下列项的和
$$
 c_A\left(\prod_{j\in S}\sigma_j\right)
       \left(\prod_{j\in A}\epsilon_j\right)
       T_v(p\cdot\alpha)T_v(p\cdot\omega),\quad
   |A|\equiv 1+b+v\pmod 2,\quad T_0=\cos,\quad T_1=\sin .
$$
$A\subset D$，$|c_A|\le1$。这是对 $f$ 作 Walsh 展开后交换两份所得的奇偶条件。

用[两平面的树上替换](../enhancement/word.md#在同一棵树上处理角和号)，只对活动块展开树上实角积分并平方，新增的正弦数模二为 $v$。对被动块用同一棵树上边界为 $S$ 的唯一模二链，每边加一份被动真边。新增的 $\sigma$ 奇次点集恰为 $S$，$\delta$ 不同的边数模二恰为 $b$。由被动符号展开，这部分新增的 $\epsilon$ 总次数也恰为 $b$ 模二。因此再加 $(a_o-a_o')/2$ 后，距指定的 $A$ 所余是偶集，仍沿活动树边翻转端点对即可。在每条活动树边上可事先乘 $\cos^2+\sin^2=1$ 以保证有可翻转的份数。角积分拼入右侧的平方，各项非负，包括额外单点势，因为 $X^2=(a/2)(1+\cos 2\theta)$。

大、小活动半径写作 $\cos x,\cos y$，$0<x<y<\pi/2$。此处密度是 $2\cos x\cos y$，两项仍分别非负凹，向内平移 $1/(n+2)$ 比例仍有[同一多项式费用](../enhancement/word.md#半径积分的费用)，其中 $n$ 是接触 $D$ 的 Taylor 次数。指派新增真边只增固定次，故阶乘和反向重数亦只损失多项式。超过截断次数部分先保留所有不接触 $D$ 的指数，按 $|F|,|U|\le1$ 和接触项的固定模上界估计，除以配分平方后是同一阶乘尾。按[次数求和](../enhancement/word.md#对次数求和)即得 (1)。

## 真实减轴带

在三维最近邻零场，写 $M$ 为真实活动场的体压强右导数。以下假定
$$
   \beta\in\mathcal D_3,\qquad 0<q_*<\beta,\qquad
                     M(\beta,\beta-q_*,0)=0 .                         \tag{A}
$$
温带内取 $\gamma=\beta,\ K=\beta-q,\ 0<q<q_*$。三分量也有[活动律的识别与位置估计 (1)–(4)](../enhancement/interior.md#结论)和[中性响应 (1)–(5)](../enhancement/budget.md#结论)，中性读数用上节的 $U$。具体地，几乎每个这样的 $q$，周期和自由半径表有同一极限 $\lambda_q$，给定表后中性活动词等于相应全格自由角值。记 $C^a(x,y)$ 为强度 $\beta r_i r_j$ 的自由角二点，$A^a(x,y)=r_xr_y C^a(x,y)$。真实二点 $G_q(y-x)=\lambda_q A^a(x,y)$ 有
$$
 \begin{aligned}
 c(1+|x|)^{-2}\le G_q(x)&\le C(1+|x|)^{-1},\\
 G_q(x)&=g_q(|x|)+O\big(|x|^{-5/2}\log^7(2+|x|)\big),\qquad |x|\ge1 ,
 \end{aligned}                                                        \tag{2}
$$
其中 $g_q$ 是轴向正转移插值。对 $F=\prod_{j=1}^{2l}X_{x_j}$，磁腿互距 $\asymp R$，固定 $B\ge1$，$V=x_1+Q_{\lceil R^B\rceil}$，任取局部词的各平移 $U_i$，有
$$
 \sum_{i\in V}\frac{|\operatorname{Cov}(F,U_i)|}{E F}
   +\sup_{i\in V}(1+\min_j|x_j-i|)^3
                \frac{|\operatorname{Cov}(F,U_i)|}{E F}
                  \le C\log^C(2R).                                  \tag{3}
$$
常数可依赖 $q$，分子中的 $F$ 亦可换为任一相应的带半径 $\pm1$ 荷表实部，分母不动。

列出移用上述证明的各处输入。

* 固定外半径时，各块的零场角图分别是圆周和符号。后一块的 Griffiths 不等式及用正边将所有外符号钉至同向，给与圆周完全相同的最大、最小半径比较。对两种齐向外界之间的场插值，[标量比较 (2)](../axis/comparison.md#标量比较)用于 $|Z|$ 及插值导数的反向条件均值，允许被动正场。因此对 $q$ 积分和去边所得的 $O(|\partial D|)$ 界保持，给半径上下差 $O_q(R^{-1}\log^2(2R))$。半径密度均相对 $\nu(da)=da/(2\sqrt{1-a})$ 一致可比。
* 有限自由角图的截断误差仍是 $O(R^{-\epsilon})$，把真实小场上界换成[三分量的 (1)](plane.md#结论)。正转移、面对角反射、盒和及旋转只用活动律和实际反射正性，各块耦合均正，盒和仍由零模消失及活动红外界控制。向 $q=0$ 比较用 $K$ 的反向单调，给 (2)。零点的 (2) 也适用。
* 真实磁词的配对下界由条件圆周和表的正关联，上界用[最强二切平面](../../../ising-to-o-n/work/phase-diagram/slot.md#二切平面与重复度)，允许余下只有一轴。对 $q$ 积分的半径响应和仍由[符号比较](sign.md#结论)第一行支付。随后[同时移动磁腿](../enhancement/budget.md#同时移动有限枚磁腿)只涉及活动词、$a_i$ 及反射，回到一般 $U$ 则用 (1)。有界可测 $f$ 按有限积 $\nu$ 作 $L^1$ 逼近，得到 (3)。

以上结论中的假设 (A) 强于单在发散点无磁化。并未由原温度的无磁化推出减轴带。
