# 所有方向的一访平移比与反向单臂的相对极限

三维最近邻零场铁磁 XY 取自由立方盒热力学极限。写 $I=[\beta_\chi,\beta_m]$，以 $s\in I$ 表示逆温度。用位置字母表示一枚正荷，$0$ 也表示原点的一枚正荷。记
$$
 \begin{gathered}
 c_s(U)=\langle e^{{\rm i}U\cdot\theta}\rangle_s,\quad
 G_s(y)=c_s(y-0),\qquad K_s(y)=c_s(2y-2\cdot0),\\
 a_P(s)=\lim_{|b|\to\infty}\frac{c_s(P-b)}{G_s(b)}
                \quad(\textstyle\sum P=1),\qquad A_s(y)=a_{2y-0}(s).
 \end{gathered}
$$
$A_s(y)$ 是普通无限臂访问 $y$ 的概率。$|y|=|y|_\infty$。下述推导待复核。

## 结论

对任意固定 $z$ 和固定有限支撑的一荷整数表 $P$，沿 $s\to\beta\in I,\ |y|\to\infty$，有
$$
 \boxed{\qquad
      \frac{A_s(y-z)}{A_s(y)}\to1,\qquad
      \frac{a_{2y-P}(s)}{A_s(y)}\to a_P(\beta),\qquad
      \frac{K_s(y)}{G_s(y)A_s(y)}\to0 .
 \qquad}                                                            \tag{1}
$$
前两条去掉了[相对单臂极限](../../embedding/association/relative.md)的全部附加条件。第三条在[零融合](../zero.md)给出的 $K=o(G^2)$ 中多保留一个趋零的 $A/G$ 因子。以上极限对闭温带一致，第二条的目标值可换成 $a_P(s)$。

在有向流语言中，$\mathcal Q_{2y-0}^s/A_s(y)$ 的全部箭头反向后，在任何固定窗上按总变差趋于 $\mathcal Q_0^\beta$。因此第二条还可把分子和右侧同时换成固定有限处正耦合削弱后的系数，两个远端归一都用对应的未削弱图 $G$，式中 $A_s(y)$ 不改。

## 一个位移极限的向内锥

沿任意指定的 $s\to\beta,\ |y|\to\infty$ 取子列。由[固定步移荷](../../embedding/energy.md#有界电荷的局部换位)，对每个固定 $u$，$A_s(y-u)/A_s(y)$ 有依赖于 $u$ 的两侧正界。可同时取极限
$$
                 f(u)=\lim A_s(y-u)/A_s(y),\qquad f(0)=1 .
$$
再取子列及一个固定的带号坐标置换，令 $y_1=|y|$，其它坐标非负，每一坐标或趋于无穷、或保持固定。

$A_s$ 在绝对坐标逐项减小时不减。还可把两坐标 $(a,b)$ 换为 $(a-l,b+l)$，其中 $a\ge b\ge0$、$0\le l\le a-b$，此时 $A_s$ 也不减。后一比较用面对角面 $x_1-x_2=a-b-l$。说明这两种反射均适用于此处。用正场 $h$ 下 $c_{s,h}(2x-0)/M_s(h)$ 送 $h\downarrow0$ 表示 $A_s(x)$。在[同侧折叠](../../infrared/reflection.md#折叠)中，把两个不同次数的端头放在同侧，差项为 $2\cos(2a_x-a_0)\sin(2b_x)\sin b_0$，齐场给成对项 $2h\cos a_i\cos b_i$。逐项角积分非负，由[三组链的比较 (3)](../../infrared/reflection.md#三组未配对链)即得。端头在面上时为相等。与[单轴比较](../../embedding/association/relative.md#以访问概率抽点)相同，按对称有限盒再取极限即可。

取锥内的一组格点
$$
   D_r=\{z:r/2\le z_1\le 3r/4,\quad
                        r/64\le z_2,z_3\le r/32\}.
$$
对每个固定 $u$，一切充分大的 $r$ 及任意 $z\in D_r$，有 $f(z)\ge f(u)$。事实上先固定这样的 $r,z$ 再送 $y$ 远去。趋于无穷的坐标只须由 $|y_i-u_i|$ 减小到 $|y_i-z_i|$。若某个横坐标保持固定且需要增大，就从第一坐标分出该增量。至多两个增量之和小于 $z_1-u_1$，且分给的是原来有界的坐标，故满足上述拆分条件。第一坐标最后再降到 $y_1-z_1$。得到所需比较。因此
$$
                   f(z)\longrightarrow M:=\sup_u f(u)
           \quad\text{在 }D_r\text{ 上一致，暂许 }M=\infty .         \tag{2}
$$

## 带背景开迹识别所有平移比

背景取 $B=b-y$，核记作 $D(i,j)=c_s(B+i-j)/c_s(B)$。在[背景开迹](../../switch/background.md#定理)中从固定 $u$ 走到 $y$，把开迹测度除以 $A_s(y)$ 得 $\nu$。以下只用总质量与有限多个访问矩，所有估计先在有限盒成立，依次取自由极限、$b\to\infty$ 和所选的 $s,y$ 子列。$I_z$ 为访问指示。由[远处一荷与固定中性团](../../embedding/association/source-tail.md#远处带源时的固定窗口)，
$$
 \begin{aligned}
  D(v,w)&\longrightarrow G_\beta(v-w) &&(v,w\text{ 固定}),\\
  D(v,y)/A_s(y)&\longrightarrow f(v),\\
  \nu(1)&\longrightarrow f(u),\qquad
  \nu(I_z)\longrightarrow G_\beta(z-u) f(z).
 \end{aligned}                                                       \tag{3}
$$
第一行在 $b$ 送远后是 $a_{y-v+w}(s)$，与 $c_s(w-v)$ 之差为 $O_{v,w}(G_s(y))$，由[中性团交换](../separation.md#固定局部更改下的短程项)得到。第二行在 $b$ 送远后恰是所定义的比。由[两访的有序上界](../separation.md#保留顺序的二访界)，在相同顺序的极限下，省下标的 $G$ 均取极限温度 $\beta$，
$$
   \limsup\nu(I_z I_w)\le
     \left(\sqrt{G(z-u)G(z-w)f(w)}
                 +\sqrt{G(w-u)G(w-z)f(z)}\right)^2.                  \tag{4}
$$

在[好壳](../separation.md#二点的固定平移和好壳)的无穷列半径上，写 $m_r=\sum_{D_r}G(z)\asymp\sum_{Q_r}G(z)$，$V_r=m_r^{-1}\sum_{D_r} I_z$。由 (3)，
$$
      d_r:=\lim\nu(V_r)=\frac1{m_r}\sum_{D_r}G(z-u)f(z).
$$
因固定平移比趋一，$d_r\to M$。另一方面，(4) 放大成两项平方和的两倍，再用 $G(z-u)\lesssim m_r/r^3$ 及 $\sum_{z\in D_r}G(z-w)\lesssim m_r$，得 $\limsup\nu(V_r^2)\lesssim d_r$。故 $d_r^2\lesssim f(u)d_r$，于是 $M<\infty$。

对两个所选壳，先固定 $r$，再令 $t\to\infty$。取 $z\in D_r,w\in D_t$，(4) 中第一项的平方按两壳求和、除以 $m_r m_t$ 后，因 $G(z-w)/G(w)\to1$，其极限为
$$
                 M\,m_r^{-1}\sum_{D_r}G(z-u).
$$
第二项的平方至多付 $C_r\sum_{D_t}G(w)^2/m_t=o_t(1)$，交叉项由 Cauchy–Schwarz 也消失。再送 $r$ 远去，异壳二阶矩上极限至多为 $M$。给定 $\varepsilon>0$，依次选择 $k$ 个充分分离的这样的壳，令 $V$ 为相应 $V_r$ 的算术平均，则
$$
     f(u)=\lim\nu(1)\ge\frac{(M-\varepsilon)^2}{M+\varepsilon+C/k}.
$$
只需将 $\varepsilon$ 取小于 $M$。先送 $k\to\infty$，再令 $\varepsilon\downarrow0$，故 $f(u)\ge M$。这对每个固定 $u$ 都成立，$f(0)=1$ 便迫使 $f$ 恒等于一。初始子列任意，证得 (1) 第一条。

## 中性团误差只需固定位置

由[同号交换三角式 (3)](../../embedding/association/three-shell.md#不同根的一次损失)取两个相同的近端，有
$$
                         K_s(y)\le2 A_s(y)G_s(y).                    \tag{5}
$$
下述改进只用这条非严格界。撇号指在固定有限处把耦合削弱到仍有统一正下界的值。对固定中性表 $U$、其支撑外的固定 $z$，有
$$
 \left|a'_{2y-z-U}(s)-c'_s(U)a'_{2y-z}(s)\right|
     \le C_U G_s(z)A_s(y)+C_{U,z} K_s(y).                            \tag{6}
$$
这一步沿用[反向单臂的中性团交换](../../embedding/association/relative.md#一枚中性团的影响)。具体地，在带 $2y-z-b-U$ 的流和真空之间，若 $-U$ 的所有开迹都在该团内部配对，反转这一整组给出乘积项的上界。若有跨团配对，$-U$ 内一枚正腿 $v$ 必接到 $z$ 或 $b$。前者付 $G_s(z-v)$，余荷送远后按固定路径移荷至 $2y-0$，即得第一误差。后者付 $G_s(b-v)$，余荷为 $2y-z-U-v$。把 $z+U+v$ 这份**固定**二荷沿有限路径移到 $2\cdot0$，代价允许依赖 $z$。由 Ginibre 去掉削弱，便至多付 $C_{U,z}K_s(y)$。除以 $G_s(b)$ 并送远，固定平移比使第二误差如式。换 $U$ 的符号并用 Ginibre 得下侧。

这样除以 $A_s(y)$ 后，(6) 的第二误差对固定的 $z$ 总是趋零，无需假设 $G_s(y)^2/A_s(y)\to0$。沿固定改动插值，导数由两种单键荷的协方差给出，(6) 在插值中一致，故同样有
$$
  \big|a'_{2y-z}(s)-A_s(y-z)\big|
     \le C G_s(z)A_s(y)+C_z K_s(y).
$$
可先在有限盒对固定远端积分，再送远，移荷只用未改图的上界。

## 反向单臂

说明如何把上述改进用于[相对极限的多壳证明](../../embedding/association/relative.md#带远端背景的多壳下界)。先把容纳原点和 $P$ 支撑的一组有限连通键减半，记撇号。取 $U=P-0,\ B=U+b-y,\ D(v,w)=c'_s(B+v-w)/c'_s(B)$，令 $d=c'_\beta(U)>0$。取与 (3) 一样的极限次序。对固定 $z,w$，
$$
 \begin{aligned}
 \lim_b c'_s(B)/G_s(b)&\longrightarrow d,\qquad
 \lim_b D(0,y)=a'_{2y-P}(s)/a'_{y-U}(s),\\
 D(0,z)&\longrightarrow c'_\beta(P-z)/d,\\
 D(z,w)&\longrightarrow G_\beta(z-w)+O(G_\beta(z)G_\beta(w)),\\
 D(z,y)/A_s(y)&=1+O(G_\beta(z))+o(1).
 \end{aligned}                                                       \tag{7}
$$
前几项只要把 $b,y$ 视为远处的一对，用[固定小团分离](../separation.md#固定局部更改下的短程项)和[温度联合极限](../coherence.md#固定壳只用极限温度)。末行来自 (1) 第一条、(5) 和 (6)。这里 $O$ 的常数不依赖于 $z,w$，$o(1)$ 只需对每个固定 $z,w$ 在上述极限次序下成立。

由 (7)，开迹测度从 $0$ 走到 $y$，除以 $A_s(y)$。取极限温度的好壳，以整壳的 $\sum G_\beta$ 归一化其访问和。因 $c'_\beta(P-z)/G_\beta(z)\to a'_P(\beta)$，如 (3)–(4) 之后的多壳推导，壳一阶矩极限为 $a'_P(\beta)/d$，同壳二阶矩有界，异壳二阶矩的迭代上极限至多为 $a'_P(\beta)/d$。在主顺序中 (7) 第三行的额外误差除以 $G_\beta(w)$ 后只多 $O(G_\beta(z))$，在内壳送远时消失。于是
$$
                  \liminf \frac{a'_{2y-P}(s)}{A_s(y)}
                                 \ge a'_P(\beta).
$$

令 $w_s(U)$ 为恢复所减一半键的 Gibbs 因子的中性 Fourier 系数，$B_s$ 为恢复前后真空配分之比。由[预留键取等](../separation.md#预留的键迫使所有下界取等)，
$$
  1=B_s\sum_U w_s(U)\frac{a'_{2y-0-U}(s)}{A_s(y)},\qquad
  1=B_\beta\sum_U w_\beta(U)a'_{0+U}(\beta).
$$
每个局部中性表的系数为正，且 $B_s\to B_\beta,\ w_s(U)\to w_\beta(U)$。刚证的下界和 Fatou 迫使每一项都达到下界。对任意有限窗，在归一化流上读固定有向重数模式，可用[降阶乘换荷及减半权](../../embedding/association/relative.md#下界取等)。具体地，反向流在该窗乘 $2^{-\text{总重数}}$ 后的每个缩放降阶乘矩，正是 $B_s$ 乘上式所用的相应比值，故趋于 $\mathcal Q_0^\beta$ 的同一加权矩。加权的局部指数矩一致有界，故精确模式逐一收敛；各模式的权严格正，去权后也收敛。因目标为概率，得总变差收敛。未加权的固定降阶乘矩由[定荷重数矩界](../../switch/visit/mark.md#余荷固定时的边占用矩)一致可积，换荷给 (1) 第二条。再乘任意局部削弱的有界重数权并除以真空配分比即得指定削弱的结论。

## 比 $A G$ 更小

固定 $z$，令 $w=y+z$。在[六点交换 (7)](../../large-charge/pointmirror.md#两个方向的六点交换)取偶极 $w-z$ 和 $0-b$。除以 $G_s(b)$ 后送远，得
$$
        K_s(y)a_{0+w-z}(s)
          \le G_s(y)a_{2w-2z+0}(s)
              +A_s(y)c_s(2z-w-0).                                   \tag{8}
$$
第一条极限和中性团分离给 $a_{0+w-z}(s)\to G_\beta(z)$。由前两条极限和一荷秩一，
$$
   \frac{a_{2w-2z+0}(s)}{A_s(y)}\to A_\beta(z),\qquad
   \frac{c_s(2z-w-0)}{G_s(y)}\to A_\beta(z).
$$
把 (8) 除以 $G_s(y)A_s(y)$，所求比的上极限至多为 $2 A_\beta(z)/G_\beta(z)$。最后令 $|z|\to\infty$，由[零融合](../zero.md#定理)得到零。这就证明了 (1)。整个论证只需先固定 $z$ 再令 $y$ 远去。

同样由非负性与 $V_R\to\infty$，有
$$
              \sum_{Q_R}K=o\!\left(\sum_{Q_R}A G\right)
$$
在每个固定温度成立。这里用 $A\le G$ 及[一访平方和发散](../../embedding/association/arm-square.md)。尚未得到 $K\lesssim A^2$ 或[足够作弱信号检测的相反比较](hardy.md#结论)。
