# 由正场传播测量任意铁磁外图的内区磁化率

## 结论

固定三维最近邻单位球面模型，$3\le N<\infty$，$\beta$ 在正紧区间内。记 $\chi$ 为零场偶周期极限的点积磁化率，$M(h)$ 为均匀正场的体磁化。取任意有限零场铁磁图 $\mathcal G$，它在根 $a$ 周围的 $Q_R=[-R,R]^3$ 内与该格点模型完全相同，$a$ 对应原点，只有 $Q_R$ 的边界点能接到外部。外图大小及强度自由。记
$$
 X^{\mathcal G}_{a,R}=\sum_{i\in Q_R}\langle s_a\cdot s_i\rangle_{\mathcal G}.
$$
则有
$$
 \boxed{\begin{aligned}
 \chi=\infty\quad &\Longrightarrow\quad
        X^{\mathcal G}_{a,R}\ge c\,R/\log R ,\\
 \chi<\infty\quad &\Longrightarrow\quad
        |X^{\mathcal G}_{a,R}-\chi|\le C_\beta e^{-c_\beta R}.
 \end{aligned}}                                                       \tag{1}
$$
第一行对全部充分大 $R$ 成立，常数及起始半径在所取正紧逆温区间内一致。第二行的速率依赖于有限的 $\chi$。特别适用于任意充分远离边界的自由盒内点。第一行也给出[偶周期盒下界](doubling.md)的另一种证明。两行只计内区，不对外图的额外体积求和。

## 横向核在磁化率尺度的指数尾

先取任一有限铁磁图，允许不均匀非负同轴场 $h_i X_i$。记 $m_i=\langle X_i\rangle$，取两个横坐标 $Y,Z$，$K_{ai}=\langle Y_a Y_i\rangle$。任意三个标号有
$$
 \begin{aligned}
 0\le\langle Y_a Y_i X_j\rangle+\langle Y_a Y_j X_i\rangle
        \le 2(K_{ai}m_j+K_{aj}m_i).                                 \tag{2}
 \end{aligned}
$$
两个三点项各自非负。确实配对展开中两枚 $Y$ 标号彼此相连，$X$ 标号接到场腿。取 $z=Y+\mathrm i Z$ 及 $z(h)=\sum_l h_l z_l$，有
$$
 \langle z_i z_j\bar z_a\overline{z(h)}\rangle
     =4(\langle Y_a Y_i X_j\rangle+\langle Y_a Y_j X_i\rangle).
$$
因为同号不能配对，$a$ 须接到 $i,j$ 之一，另一端与抽出的一枚场腿连接。每段的双线性内积是二，指定场腿的选择抵消相应阶乘之差。其余所有场腿和闭环权保持不变。对左边用[四标签的配对上界 (2)](../phase-diagram/slot.md#二切平面与重复度)，系数至多二，且
$\langle z_i\bar z_a\rangle=2K_{ai}$，
$\langle z_i\overline{z(h)}\rangle=2m_i$，即得 (2)。这一上界对所有 $N\ge3$ 成立，$N=3,4$ 时[逐键响应](../phase-diagram/tilt.md)还可去掉二。

对任意非负函数 $f$，由[加权旋转的恒等式](../ising-ii/positive.md#加权旋转)，
$$
 \sum_i f_i h_i K_{ai}
 \le f_a m_a+2\sum_i K_{ai}\sum_j J_{ij}m_j |f_i-f_j| .              \tag{3}
$$
这是将净流的绝对值用 (2) 的总流控制。若场为常数 $h>0$，磁化各点至多 $m$，耦合度至多 $D>0$，取任意沿边变化至多一、在 $a$ 为零的距离函数 $d$，则
$$
 \boxed{\quad
 \sum_i e^{\lambda d(i)}K_{ai}\le 2m_a/h,\qquad
 \lambda=\log(1+h/(4Dm)).
 \quad}                                                             \tag{4}
$$
事实上取指数权，每一邻差至多 $(e^\lambda-1)f_i$，吸收即得。对齐次偶周期盒取 $m=m_a$，再取局部极限并用非负性，得到体横向核的同式，$D=6\beta$，$m=M(h)$。正场局部极限及体磁化见[正场收敛](../ising-ii/positive.md)。

## 只给内区加场

在 $\mathcal G$ 的 $Q_R$ 内加常数场 $h X$，外面保持零场，记根磁化为 $m_R(h)$。取
$$
                   S=S(h)=M(h)/h .
$$
对 $0<h\le1$、$R\ge8$，有
$$
 \boxed{\qquad
 \frac{|m_R(h)-M(h)|}{\sqrt{m_R(h)M(h)}}
             \le \frac C{hR}\exp\{-c R/S(h)\}.
 \qquad}                                                            \tag{5}
$$
同时
$$
                     \frac{m_R(h)}h\le X^{\mathcal G}_{a,R}/N .       \tag{6}
$$
证明 (5) 时，先以充分大周期盒与本图应用[两图比较 (4)](metric.md#共同内区)，取最大范数的半径 $\lfloor R/2\rfloor$，如此无需限制 $Q_R$ 边界点的耦合度。周期盒的一侧用 (4) 控制对应环带的核总和，取周期极限后上界为 $2 S(h)\exp(-c R/S(h))$。这里 $S(h)\ge c_0>0$，由横向 Ward 行和保留对角项及有界单点条件密度比即知。另一侧的核总和直接用 Ward 行和 $\sum_{i\in Q_R}K_{ai}=m_R(h)/h$。对两者取几何平均，得到 (5)。

对 (6)，在同一图上比较零场与内区加场。由[两组实场的点态比较](../ising-ii/semicircle.md#两个不同背景的点态比较)，
$$
 m_R(h)\le h\sum_{i\in Q_R}\sqrt{K_{ai}(0)K_{ai}(h)}
 \le h\sqrt{\frac{X^{\mathcal G}_{a,R}}N\,\frac{m_R(h)}h} .
$$
约去正因子即得。这里没有假定单点磁化随所有外场的逐点单调性。

## 不可和一侧

当 $\chi=\infty$，有对 $0<h\le1$ 一致的
$$
                    M(h)\ge c\sqrt h,\qquad S(h)\ge c/\sqrt h .      \tag{7}
$$
这是[零场盒涨落下界 (1)](field.md#盒子比较)取半径 $\lceil h^{-1/2}\rceil$，用[不可和时的切面下界](chord.md#一轴向读数和标签链)对各半径边界和求和得到 $X_l\ge c l$。这里 $X_l$ 是体极限中的盒内点积和。也可由每个半径都不能发生严格切面收缩直接得到该线性下界。

固定充分小的 $\epsilon>0$，对每个充分大的 $R$ 选择 $0<h\le1$ 使
$$
                         S(h)=\epsilon R/\log R .
$$
由正场连续性、$S(1)\le1$ 及 (7)，这样的 $h$ 存在。由 (7) 反推 $h\ge c/S(h)^2$，因此 (5) 的右边至多
$$
                   C\,S(h)^2 R^{-1} R^{-c/\epsilon}=o(1).
$$
这给 $m_R(h)/M(h)\to1$，一致于外图和所取的不可和温度。代入 (6) 证明 (1) 第一行。通过减小 $\epsilon$ 可令该相对误差至多为 $R$ 的任意指定负次幂。这里的 $h$ 可随温度与 $R$ 变化，(1) 本身是零场结论。

## 可和一侧

若 $\chi<\infty$，由[切面收缩](../continuity/cut.md#切面)得体二点 $g(i)\le C_\beta e^{-c_\beta|i|_\infty}$。对 $d(a,b)\le R/4$ 的点，按[零场两图比较 (5)](metric.md#零场)与充分大零场周期盒比较，取共同半径 $\lfloor 3R/4\rfloor$，再取周期极限。环带总和在本图上至多 $C R^3$，在体极限里至多 $C_\beta R^3 e^{-c_\beta R}$，故
$$
 \left|\langle s_a\cdot s_b\rangle_{\mathcal G}-g(b-a)\right|
       \le C_\beta e^{-c'_\beta R}.
$$
对 $Q_R$ 中更远的 $b$，取小于 $R/4$ 的切面，具体取半径 $\lfloor R/8\rfloor$ 至 $\lfloor R/6\rfloor$。给本图外部的 $b$ 加单位实场，按[共同内区的构造](metric.md#共同内区)，另一图也保留这套外部及其场，但不把它接入。另一图的根磁化为零，本图的根磁化为孤立点单位场磁化乘零场 $a,b$ 点积。在 (3) 型的两图切面和中，对本图的新横向核只用上界一，另一图接入的周期部分仍取零场，故由其环带指数小性得到同样的指数上界。此论证也适用于所有 $b\notin Q_R$，逐点常数与外图无关。对内区求和、用体指数尾即得第二行。

所以对于某个无界半径列，若存在上述外图使 $X^{\mathcal G}_{a,R}=o(R/\log R)$，就能断定 $\chi<\infty$。这里还未能仅从无序温区的存在构造这样的外图。
