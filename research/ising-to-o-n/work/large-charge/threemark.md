# 三标记与临界 XY 荷二磁化率的发散

三维最近邻铁磁 XY，零外场，先取自由盒热力学极限，固定
$$
 \beta=\beta_\chi=\inf\{\beta>0:\sum_x\langle s_0\cdot s_x\rangle_{\beta,\mathrm{free}}=\infty\}.
$$
写 $z_x=e^{\mathrm i\theta_x}$，$G(x)=\langle z_x\bar z_0\rangle$，$K(x)=\langle z_x^2\bar z_0^2\rangle$，$g(r)=G(re_1),\ k(r)=K(re_1)$，$H_{ab}(x)=\langle z_x^2\bar z_a\bar z_b\rangle$。取最大范数 $|\cdot|$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，令
$$
 X_R=\sum_{Q_R} G,\qquad Y_R=\sum_{Q_R} K,\qquad
 s=3-\limsup_{R\to\infty}\frac{\log X_R}{\log R},\quad
 t=\liminf_{R\to\infty}\frac{-\log k(R)}{2\log R}.
$$

## 结论

记 $\mathcal B_R=\sum_{Q_R}G^2$。存在只依赖固定模型的 $c,C>0$，对所有整数 $R\ge2$ 有
$$
 \boxed{\quad
 Y_R\ge c\log(2+\mathcal B_R)\ge c'\log\log(3+R),\qquad X_R^2/R^3\le C\exp(CY_R).
 \quad}                                                             \tag{1}
$$
特别地 $s<3/2$ 时有 $Y_R\gtrsim\log R$ 沿无穷多个半径成立。无条件得到
$$
 \boxed{\qquad s\le t\le 3/2,\qquad
 \liminf_{R\to\infty}\frac{-\log d_R}{\log R}=0 .\qquad}            \tag{2}
$$
这里 $M_R=\sum_{Q_R}z_i/\langle|\sum_{Q_R}z_i|^2\rangle^{1/2}$，
$d_R=1-\langle |M_R|^4\rangle/2$。最后一式使用[荷二增长与亏损 (2)](chargegrowth.md)作为输入。此处把[正交分开与加权轴点](wirepower.md)的无条件 $t<19/10$ 改为 $t\le3/2$，也去掉了[加权轴点](weightaxis.md)中达到 $3/2$ 所需的普通二点和指数存在性。即使 $t=3/2$，仅知道指数并不能推出 (1)。

证明控制两条独立普通开迹在公共端点附近的相遇。反射投影留下的四点 Wick 项包含近端二点的平方，见[投影余项 (3)](projectionbridge.md)。跨尺度累加这一项有代价。下面改为在单条链上选三个标记。交换后两个标记付荷二二点，另一个保留为待估的一访。三次矩在小盒上的递推有严格的体积余量，再由三角不等式将壳平均转回点态，最后按普通平方泡图的增长选半径。

## 格点输入

写 $C(P)=\langle z^P\rangle$，点名在荷表中表示单位正荷。$G_{xy}=G(x-y), K_{xy}=K(x-y)$。常数 $C$ 可逐行变化。以下列出采用的研究稿输入。先在有限自由图做开链展开，固定所有点位、尺度及有限个标记再取穷竭极限，所有空间估计均作用于全空间自旋矩。

* [逐腿反射 (1)、(2)、(7)、(9)](pointmirror.md) 给出轴值正且不增，$g(|x|_1)\le G(x)\le g(|x|)$，$K$ 同理。取 $l\ge1,\ \kappa=k(\lfloor l/8\rfloor)$。距 $x$ 均至少 $l$ 的 $i,j$ 满足
$$
 H_{ij}(x)\le C\sqrt{\kappa G_{xi}G_{xj}} .
$$
若 $x,y,i,j$ 两两相距至少 $l$，$U=x-y,\ V=i-j$，则
$$
 \begin{aligned}
 C(2U+V)&\le C\kappa (G_{ij}+\sqrt{G_{xj}G_{yi}}),\\
 G_{xy}C(2U+V)&\le K_{xy} C(U+V)+H_{yj}(x)H_{xi}(y).
 \end{aligned}                                                     \tag{3}
$$
只要求 $|x-y|\ge l$ 就有 $K_{xy}/G_{xy}\le C\kappa/g(l)$。
* [开迹交换 (3)](dipole.md) 给出 $C(P)C(Q)\le\sum_j C(P-x+j)C(Q+x-j)$，从 $P-Q$ 中指定的正腿 $x$ 出发，$j$ 遍历负腿。与真空交换时也可同时抽出一枚双荷和它的两个伙伴，按所有伙伴选择求和作上界。四点上界为 $C(U+V)\le G_{xy}G_{ij}+G_{xj}G_{yi}$。由[背景矩阵](../switch/background.md)，
$$
 \delta_x(i,j)=\sqrt{H_{ij}(x)/(G_{xi}G_{xj})}
$$
满足三角不等式，且 $\delta_x(i,j)\le1$。事实上 $1-\delta_x(i,j)^2$ 是单位球内向量的 Gram 矩阵，可给链上各位置加互相正交的分量补成单位向量。
* [两条普通单流开迹 (1)](twotrail.md) 给出
$$
 \log\frac{2G_{ab}^2}{K_{ab}}\le C\sum_{x\in\mathbb Z^3} p_{ab}(x)^2,
 \qquad p_{ab}(x)=H_{ab}(x)/G_{ab}.                                 \tag{4}
$$
这是单条链的访问概率的平方和。该比较使用合并两条独立开迹时的阶乘损失和真空配分比的乘性下界。
* 临界性用于[滑动红外及位置估计](../infrared/scale.md)与[反射尺度下界 (3)](../os/reflection.md)，即
$$
 g(r)\le C X_r/r^3,\qquad X_d/d^2\le C X_r/r^2\quad(d\ge r\ge1),
 \qquad \mathcal B_R\ge c\log(2+R).                                \tag{5}
$$
末式用到临界磁化率发散，滑动红外使用高温侧逼近。以下估计不把有自发磁化的相包含在内。

## 三个局部标记与一根远腿

固定 $a=0,\ b=Re_1,\ R=2^n$，记 $g_R=g(R)$。先要求
$$
 X_R\le C_0 R^3 g_R .                                               \tag{6}
$$
以下隐常数可依赖固定的 $C_0$。由 (5)、单调性和位置比较，只要 $|u|\le R/4$，就有 $G_{ub}\le C g_R$。取 $x,y,z$ 在这个内区，距 $a$ 均至少是三点直径的四倍，三点互距至少 $l\ge1$。设
$$
 P_*=\max\{p_{ab}(v),\,H_{ub}(v)/g_R:
                 u,v\in\{x,y,z\},\ u\ne v\}.
$$
下证
$$
 C(2x+2y-2z-a-b)\le C g_R\,\kappa(P_*+\sqrt\kappa).                  \tag{7}
$$
三个标记与 $a$ 的二点均不超过任意两标记之间的二点。这是因为三点间一范数距离至多是直径的三倍。这里无须 $g(l)$ 与任一实际标记间二点可比。

将左端与 $C(x-z)$ 相乘。从差荷中的 $x$ 交换，可能终端恰是 $z,b,a$，除去 $G_{xz}$ 后三项为
$$
 \begin{aligned}
 &\frac{K_{xz}}{G_{xz}} C(x+2y-z-a-b),\\
 &\frac{H_{zb}(x)}{G_{xz}} C(2y-2z+x-a),\\
 &\frac{H_{za}(x)}{G_{xz}} C(2y-2z+x-b).
 \end{aligned}
$$
首项中抽出 $2y$，剩余估计为
$$
 C(x+2y-z-a-b)
 \le C\big(H_{ab}(y)G_{xz}+H_{az}(y)G_{xb}+H_{bz}(y)G_{xa}\big)
 \le C g_R g(l)(P_*+\sqrt\kappa).
$$
用荷比界消掉 $g(l)$。第二项由 (3) 第一行，
$C(2y-2z+x-a)\le C\kappa(G_{xa}+\sqrt{G_{ya}G_{zx}})\le C\kappa G_{xz}$。
第三项由 (3) 第二行，
$$
 C(2y-2z+x-b)\le C\kappa g_R+
               H_{zb}(y)H_{yx}(z)/G_{yz}.
$$
这里四点的两个配对至多 $C g_R g(l)$，再用荷比界。逐腿反射给出
$$
 \frac{H_{za}(x)}{G_{xz}}\le C\sqrt\kappa,\qquad
 \frac{H_{za}(x) H_{yx}(z)}{G_{xz}G_{yz}}
 \le C\kappa\sqrt{G_{xa}/G_{yz}}\le C\kappa .
$$
三项合起来即 (7)。后一项需把两个三点一起估计，单独放大它们会损失标记间二点的比值。

## 从局部三次矩到一访的平方和

设 $n\ge12$。对 $0\le i\le n-4$ 置 $r=2^i$，
$$
 \begin{aligned}
 p_i&=\sup_{\substack{r\le |u|<2r\\ |v-b|\le R/4}}
            H_{uv}(0)/g_R,\qquad U_i=r^{3/2}p_i,\\
 b_i&=2^{3i}g(2^i)^2,\qquad w_i=2^{3i}k(2^i),\qquad
 B_n=1+\sum_{j=0}^n b_j .
 \end{aligned}
$$
后两种壳读数对所有 $i\ge0$ 定义。令 $S=\sum_{i=0}^{n-4}U_i^2$。要证
$$
 \boxed{\qquad S\le C\left(Y_R+\frac{B_n}{b_n} w_{n-4}\right).\qquad} \tag{8}
$$
固定小 $i$ 时 $p_i\le C$，因为 $H_{uv}(0)\le G(u)G(v)$ 且 $G(v)\le C g_R$。对 $i\ge4$ 令
$$
 A_i=\{x:r/8\le |x|<r/4\},\qquad
 m_i=|A_i|^{-1}\sum_{x\in A_i}p_{ab}(x).
$$
对任一 $x\in A_i$ 连接 $u,-x,b-x,v$，在 $\delta_0$ 的三角不等式中用 $G(-x)\ge g(r)\ge G(u)$，$G(b-x),G(v)\asymp g_R$。后一个下界由 $g(R/2)\le C g_R$ 和轴值反射对数凸推出 $g(2R)\ge c g_R$，再由一范数比较得到。平方后乘 $G(u)G(v)/g_R$，首段由逐腿反射至多付
$C\sqrt{k(\lfloor r/64\rfloor)G(u)/G(-x)}$，中段至多付 $C p_{ab}(x)$，末段两腿长度都至少 $R/2$。故平均给
$$
 p_i\le C\left(\sqrt{k(\lfloor r/64\rfloor)}+m_i+
                     \frac{g(r)}{g_R}\sqrt{k(R/16)}\right).         \tag{9}
$$
特别地，远端移动产生的普通二点比完整保留在最后一项。由 $K(v)\ge k(|v|_1)$，不交的一范数二进壳给 $1+\sum_{i\le n} w_i\le C Y_R$。于是只需控制 $r^{3/2} m_i$ 的平方和。

在有限自由盒中按[单链的次序恒等式 (3)、(4)](orderhit.md)取 $a,b$ 各一枚第一色外腿的球面配对图，用该两点归一为概率律。令 $P_x=L_x/(2+2d_x)$，其中 $L_x$ 是唯一开链在 $x$ 经过的接合数，$d_x$ 是该点总接合数。则 $0\le P_x\le1/2$，$\lim_{\rm vol}\mathbb E P_x=p_{ab}(x)/4$。对满足 (7) 几何条件的三个标记，
$$
 \limsup_{\rm vol}\mathbb E P_xP_yP_z
 \le C\kappa(P_*+\sqrt\kappa).                                      \tag{10}
$$
确实，在开链上各选一个接合切开，沿链次序交替换成第一、第二色，切口各插一对异色腿，球面权比正是三个分母的倒数。接回可复原，舍去连接要求得到
$\langle s_a^1s_b^2\prod_{v=x,y,z}s_v^1s_v^2\rangle$ 除以 $G_{ab}/2$ 的有限盒版本。取极限，展开 $s^1s^2=(z^2-\bar z^2)/(4\mathrm i)$。三枚双荷的总荷只能是 $\pm2$ 才能配平两根普通腿。因此取绝对值后只需 (7) 及其共轭和标记排列。这一步保留了三标记在同一条开链上的要求所给的正上界。

取足够大的固定二次幂 $L=2^h$。用边长 $d=L^j$ 的半开格子作嵌套分格，从 $d=1$ 开始，止于不超过 $r/64$ 的最大这样的 $d$。只需处理 $r\ge64$。令
$$
 T_D=\sum_{x\in D\cap A_i}P_x,\qquad
 F_i(d)=\limsup_{\rm vol}\sum_{D:\,\text{边长 }d}\mathbb E T_D^3.
$$
当 $d\ge L$，令 $l=d/L$，$V_D$ 为 $D\cap A_i$ 内互距至少 $l$ 的有序三元组的 $P_xP_yP_z$ 之和。逐图有绝对常数 $C_1$ 使
$$
 T_D^3\le C_1\sum_{D'\text{ 直接子格}}T_{D'}^3+2V_D .
$$
当 $T_D>0$，按 $P_x/T_D$ 独立抽三点。若合格概率至少一半，第二项足够。否则某一对过近的并集概率大于一半，又至多 $3\cdot27\max_{D'}T_{D'}/T_D$，第一项足够。

记 $l=2^j$ 时
$$
 v_j=2^{3j/2}\sqrt{k(\lfloor 2^j/8\rfloor)},\qquad
 W_j=\sum_{e=j}^{n-4}2^{-3(e-j)/2}U_e .
$$
在 (10) 中，格子直径不超过 $r/64$，各点距 $a$ 至少 $r/8$，故满足 (7)。把被访问点移到零，两根普通腿中远腿落在 $b+Q_{R/4}$，近腿距离在 $[l,r/2]$ 内，故 $P_*\le l^{-3/2}W_j$。至多 $C(r/d)^3$ 格与 $A_i$ 相交，每格至多 $d^9$ 个三元组，所以
$$
 F_i(d)\le C_1 F_i(d/L)
   + C_L r^3 d^{3/2} v_j^2 (W_j+v_j),\qquad l=d/L=2^j.              \tag{11}
$$
这里 $d^{3/2}$ 来自 $d^9 d^{-3}d^{-9/2}$。这项正幂使得同格聚集可以迭代。底层 $F_i(1)\le C r^3$。

固定 $L$ 使 $C_1\le L^{1/2}$。最上层边长 $d_*$ 在 $(r/(64L),r/64]$，只有 $O_L(1)$ 格。由 Jensen 及这些格上的幂平均，
$(r^{3/2}m_i)^3\le C_L r^{-9/2} F_i(d_*)$。迭代 (11)，每层放大至多 $(r/d)^{1/2}$，因此
$$
 (r^{3/2}m_i)^3\le C_L\left(2^{-i}+
           \sum_{j=0}^i 2^{j-i} v_j^2(W_j+v_j)\right).
$$
将右侧取 $2/3$ 次幂用次可加性，再对 $i$ 求和。由几何卷积 $\sum W_j^2\le C S$，又有 $\sum_{j\le n-4}v_j^2\le C Y_R$。于是
$$
 \sum_{i=4}^{n-4} (2^{3i/2}m_i)^2
 \le C\left(1+\sum_{j\le n-4} v_j^{4/3}(W_j+v_j)^{2/3}\right)
 \le C(Y_R+Y_R^{2/3} S^{1/3}).
$$
固定的最小几层增大常数纳入。代入 (9) 后用 Young 不等式吸收 $S^{1/3}$ 项，得到 (8)。这部分估计只对有限个格子和标记取热力学极限，不要求无限体积开链的存在性。

## 盒外访问

令 $d=\min(|x-a|,|x-b|)$。在 $d<R/8$ 的部分，(4) 右侧的平方和由 (8) 及两个端点项控制，另一端使用坐标反向。若 $R/8\le d<8R$，由 (5)、(6) 和逐腿反射得 $p_{ab}(x)^2\le C k(R/64)$，此区至多付 $C Y_R$。

当 $d\ge8R$ 时，(5)、(6) 给出 $g(d)\le C g_R R/d$。由逐腿反射和荷比比较（对 $\lfloor d/8\rfloor\ge R$ 使用），
$$
 p_{ab}(x)^2\le C k(\lfloor d/8\rfloor)\frac{g(d)^2}{g_R^2}
 \le C k(R/8)(R/d)^3 .
$$
另一方面 $H_{ab}(x)\le G_{xa}G_{xb}$ 给 $p_{ab}(x)^2\le C g_R^2(R/d)^4$。因此第 $j$ 个外壳 $2^jR\le d<2^{j+1}R$ 的和至多
$C\min(w_{n-4},2^{-j}b_n)$。合并 (4)、(8) 得在每个满足 (6) 的半径上
$$
 \log\frac{2b_n}{w_n}\le C\left[
 Y_R+\frac{B_n}{b_n}w_{n-4}
 +w_{n-4}\big(1+\log_+(b_n/w_{n-4})\big)\right].                   \tag{12}
$$
这里 $\log_+ t=\max(0,\log t)$。保留外壳的两种估计使 (12) 仅依赖半径 $R$ 以内的数据。

## 按普通平方泡图的增量选半径

取整数 $M\ge12$，写 $B=B_M,\ Y=Y_{2^M}$。由位置比较和二进壳求和，$B\asymp\mathcal B_{2^M}$。上界对不交的一范数壳用 $G(x)\ge g(|x|_1)$，下界对最大范数壳用 $G(x)\le g(|x|)$。可设 $B$ 充分大，其余由 $Y\ge1$ 覆盖。

对 $\lambda_n=b_n/B_n$，由于 $b_n\le8b_{n-1}$，有
$$
 \lambda_n\le\log(B_n/B_{n-1})\le9\lambda_n\qquad(n\ge1).
$$
故满足 $12\le n\le M,\ B_n\ge\sqrt B$ 的 $\lambda_n$ 之和至少 $c\log B$。还可同时要求 (6)。事实上分壳及 Cauchy–Schwarz 给
$$
 \frac{X_{2^n}^2}{2^{3n}}\le C\sum_{j=0}^n 2^{-3(n-j)/2} b_j .
$$
这里原点由固定的 $g(1)>0$ 吸收。除以 $B_n$ 后求和，因 $B_n\ge B_j$，结果至多 $C\log B$。若 (6) 失败，$\lambda_n$ 小于该项的 $C_0^{-2}$ 倍。先把 $C_0$ 固定得足够大，合格尺度仍有至少 $c_1\log B$ 的总权。

由于 $\sum_{12\le n\le M}w_{n-4}\le C Y$，可在合格尺度中选一个使
$$
 \frac{w_{n-4}}{\lambda_n}\le \frac{C Y}{\log B}.
$$
于是 $w_{n-4}\le C Y/\log B$，且 $w_n\le 2^{12}w_{n-4}$。利用 $b_n\le B$ 和 $u\log_+(1/u)\le 1$，(12) 的右侧至多 $C Y$。左侧则至少
$$
 \log\frac{c B_n\log B}{Y}\ge \tfrac12\log B-\log Y-C .
$$
故 $\log B\le C Y$。一般整数半径取下方相邻二进半径，使用 $B_{M+1}\le9B_M$ 和 $Y_R$ 单调性，即得 (1) 的第一项。第二项由 (5) 得到。

最后，$X_R^2/R^3\le C\mathcal B_R$ 由 Cauchy–Schwarz，若 $s<3/2$ 则该比值沿一列有正幂增长。由 $k\le g^2$ 和 (5) 得 $t\ge s$，而 $t>3/2$ 会使 $K$ 可和，故有 (2)。所有极限均先对固定格点配置取自由穷竭，再让 $M$ 或 $R$ 增大。

## 尚缺的严格增益

由[荷二增长判据](chargecriterion.md)，$t<3/2$ 已给出非高斯重构子列，因一范数内球给 $Y_R\ge c R^3 k(R)$。式 (1) 证明二点和发散，仍容许 $t=3/2$ 和 $Y_R=R^{o(1)}$ 同时成立。例如仅按增长量级看，$k(r)\asymp r^{-3}$ 给出的对数增长并不违反 (1)。这里没有证明临界固定端扭转刚度的一致上界。
