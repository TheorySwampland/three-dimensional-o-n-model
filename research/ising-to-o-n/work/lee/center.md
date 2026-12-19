# 截面中心的共同插入下界

采用[横放窄柱](tube.md)的临界自由方柱，记中心为 $o$，
$$
 a_j(x)=\langle\psi_j,z_x\psi_{j-1}\rangle,
 \quad d_j=E_j-E_{j-1},\quad L_R=\log(2R).
$$
所有首向量按 Fourier 系数为正选取单位向量。对所有 $j,R\ge1$ 有
$$
 \boxed{\displaystyle
 a_j(o)\ge
 \exp\{-C L_R[1+\log_+(R d_j/L_R)]\}.
 }                                                                      \tag{1}
$$
特别地，在 $d_{p+1}\le A L_R/R$ 时，对**同一个点**有 $a_j(o)a_{j+1}(o)\ge (2R)^{-C_A}$，$1\le j\le p$；对任意固定 $p$ 也有此结论，由[平铺界](../large-charge/packing.md#平铺控制边际能隙)即可。

## 同层传播

取 $a_j$ 的最大点 $x$，由[相邻电荷差线](line.md)，$a_j(x)\ge |B_R|^{-1/2}$。这里的两荷为 $(j,j-1)$，差方向恰有一条开迹，对这一条右末段反向是交换右侧两荷，故确有 $\sum_x a_j(x)^2\ge1$。在 $u=R d_j/L_R\le\sqrt R$ 且 $R$ 充分大时，取 $r=\lfloor R/(16\max(1,u))\rfloor$，按[窄柱的选取](tube.md#选取窄柱的宽度)得 $s$ 和 $\lambda$，$d_j\le\lambda/2$。令 $D$ 表示到最近角点的最大模距离。在 $D(x)<8(s-1)$ 时，取含 $x$ 的整个角区 $U=\{D<8(s-1)\}$ 中相应的一块，因其能平移嵌入 $B_{s-1}$，有 $m_U-d_j\ge\lambda/2$。由[越出估计 (3)](../large-charge/escape.md#带荷的一步越出比较)，存在 $D(y)\ge8(s-1)$ 的邻界点 $y$ 使
$$
 a_j(y)\ge c\frac{a_j(x)}{|U|(1+2/\lambda)}\ge(2R)^{-C}.
$$
若 $x$ 已在角区外，直接取 $y=x$。最后按[带荷同层三角比较 (7)](sparse.md#相邻扇区的共同估计)，
$$
 a_j(o)\ge a_j(y)G_{\rm cyl}((0,y),(0,o)).
$$
代入[窄柱连接 (7)](tube.md#窄柱的横向放置)即得 (1)。当 $u>\sqrt R$ 或 $R$ 属于余下的有限范围时，按同层三角比较直接用 $x$ 及[任意两点的下界](../large-charge/landing.md#临界几何)。

## 单条末段的边界系数

这里说明为何[单条末段](../large-charge/slow.md#单条末段)的有限柱切换不能直接代替 (1)。令两端到中层的距离均为 $n$，两端横向位置为同一点 $b$，记 $e_k=z_b^k$，$c_k=\langle\psi_k,e_k\rangle>0$。原来两份流的荷为 $j+1,j-1$。若只把一条从右端到中层点 $x$ 的段反向，两份流在右半柱的荷都成为 $j$。相应未归一积分的乘积除以原来的乘积为
$$
 \frac{
 \langle K^n e_{j+1},z_x K^n e_j\rangle
 \langle K^n e_{j-1},\bar z_x K^n e_j\rangle
 }{\|K^n e_{j+1}\|^2\|K^n e_{j-1}\|^2}
 \sim \frac{c_j^2}{c_{j+1}c_{j-1}}
        e^{n\gamma_j}\,a_j(x)a_{j+1}(x).
$$
因 $\gamma_j>0$，不能由该概率上界取极限得到 $\sum_x a_j(x)a_{j+1}(x)\ge1$。若[两条末段同时反向](../large-charge/landing.md#两个落点的平方和)，两份流右侧的荷只是交换，指数因子和边界系数则都相消。

一般连通截面上，$\sum_x a_1(x)a_2(x)\ge1$ 本身也可失效。取两点 $A,B$，横边强度为 $\epsilon>0$，时间键强度分别为 $t_A,t_B>0$。单点的荷能量为 $e_j(t)=\log[I_0(t)/I_j(t)]$。选 $t_A$ 和稍小的 $t_B$ 使
$$
 e_1(t_A)<e_1(t_B)<e_2(t_A)-e_1(t_A).
$$
例如固定 $t_A=1$，单点严格荷凸性给右侧的严格余量，而 $I_1/I_0$ 严格递增，因为导数是该实场下余弦的方差。取 $t_B$ 充分接近一即可。在 $\epsilon=0$ 时，零、一、二荷的唯一最小能量分配依次为 $(0,0),(1,0),(1,1)$，由两列整数凸性直接比较。对应首向量为这些指标的 Fourier 单项式，所以 $a_1=(1,0)$，$a_2=(0,1)$。各首值孤立且单重，随 $\epsilon\downarrow0$，首投影按算子范数连续，故正横边的连通图也能使上述和任意小。这个两点反例使用不同的时间耦合。还可保持所有时间边完全相同，改用三点截面。

具体地，将一根时间链的一荷能隙记为 $m$。把完全相同的两根链用小正横向强度 $J$ 连接，称为子柱 $A$，第三根链为 $B$。按[镜像柱的扇区微扰](../large-charge/coarea.md#边际能隙单调性的障碍)有
$$
 E_1(A)\le m-cJ+O(J^2),\qquad E_2(A)=2m+O(J^2).
$$
在零横边时，一荷有两个首向量 $z_1,z_2$，取其归一化和作试探，横边余弦的对角期望为 $1/2$。零荷与二荷的唯一首向量分别为 $1,z_1 z_2$，两者横边余弦的对角期望为零，故上述估计也由直接微扰得到。于是固定小的 $J>0$ 就有 $E_1(A)<m<E_2(A)-E_1(A)$。再把 $A$ 的一端与 $B$ 以正强度 $\epsilon$ 接成三点路径。当 $\epsilon\downarrow0$，一荷和二荷仍收敛到刚才的 $(1,0)$ 和 $(1,1)$ 分配。因此 $a_1$ 在 $B$ 上趋零，$a_2$ 在 $A$ 上趋零，点积和仍趋零。这里任意给定的齐次正时间耦合均可使用。这两个反例都没有对横向耦合也齐次的临界方柱断言同样的失效。

## 保留的激发谱结论

取任一固定有限连通截面，$x$ 为同层一点，令
$$
 A=a_j(x),\quad B=a_{j+1}(x),\quad D_x=A B,\quad
 O_{xx}=\langle\psi_{j+1},z_x^2\psi_{j-1}\rangle,\quad
 \gamma=\gamma_j.
$$
这里 $0<D_x\le1$。在第 $j$ 荷扇区中写 $P=K/\lambda_j$，$f=z_x\psi_{j-1}$，$g=\bar z_x\psi_{j+1}$，$r_h=\langle g,P^h f\rangle$。对 $0<\rho<1$ 记 $P_\rho$ 为其谱投影。当 $\langle g,P_\rho f\rangle\ne0$ 时称该值可见。写
$$
 \delta_x=\inf_{\rho\ \mathrm{可见}}(-\log\rho),\qquad
 \alpha_x=\min(1,\delta_x),
$$
空集的下确界取 $+\infty$。时间键有固定正下界时，
$$
 \boxed{\quad
 \delta_x\ge\gamma/2,\qquad
 O_{xx}\ge \frac{c D_x\alpha_x^2}{\log^2(2/D_x)}.
 \quad}                                                               \tag{2}
$$
进一步，若 $O_{xx}/D_x$ 小于固定正常数，则有可见本征值且其中最大的满足
$$
 \boxed{\quad
 \gamma/2\le\delta_x\le
 C\sqrt{O_{xx}/D_x}\,\log(2/D_x).
 \quad}                                                               \tag{3}
$$
因此由[分隔取样](../large-charge/landing.md#分隔取样)，
$$
 \boxed{\quad
 \gamma_j\ge
 \frac{c\min(1,\gamma_{j-1}) D_x^2\alpha_x^4}
      {\log^4(2/D_x)\log(2/(D_x\alpha_x))}.
 \quad}                                                               \tag{4}
$$
(4) 也允许以整个第 $j$ 扇区的激发间隙截到一来替代 $\alpha_x$。对临界自由方柱可在这三式都取中心 $x=o$，再用 (1) 两次。例如 $d_{j+1}\le A_0 L_R/R$ 时，$D_o\ge(2R)^{-C_{A_0}}$，且
$$
 \gamma_j\ge(2R)^{-C'_{A_0}}\alpha_o^4
       \min(1,\gamma_{j-1})/\log(2R/\alpha_o).
$$
只在 $O_{oo}$ 相对于实际乘积 $D_o$ 足够小时，(3) 才强制相应的慢模。

**证明。** 给出[双时间三角式](../large-charge/slow.md#时间层归一化)中不涉及单末段的论证。按[首投影矩阵](../large-charge/lorentz.md)保留时间为 $0,1,\ldots,h$ 的同一横向点 $x$，每个时间 $l$ 对应行列再同乘 $e^{l(d_j+d_{j+1})/2}$。固定 $h$ 再取长柱首投影，得
$$
 \mathcal A_l=A e^{l\gamma/2},\quad
 \mathcal B_l=B e^{-l\gamma/2},\quad
 \mathcal O_{lk}=e^{(k-l)\gamma/2}r_{k-l}\quad(l\le k),
 \qquad
 H=\mathcal A\mathcal B^{\mathsf T}
            +\mathcal B\mathcal A^{\mathsf T}-\mathcal O\succeq0.
$$
具体地，附加缩放前，两个端点列各含 $e^{-l d_j}$、$e^{-l d_{j+1}}$。两次中间插入从左到右依次经过 $j+1,j,j-1$ 扇区，因子为 $e^{-l d_{j+1}-k d_j}$。这一步没有改变两端的荷数分配。

$H$ 的对角恒为 $2D_x-O_{xx}$。对 $H_{0h}$ 使用 Cauchy–Schwarz 得
$$
 |r_h-D_x|\le3D_x e^{-h\gamma/2}.
$$
谱展开中非首项的绝对系数和至多为一，因为 $f,g$ 为单位向量。若存在大于 $e^{-\gamma/2}$ 的可见值，取最大的这一值，除以其 $h$ 次幂后送 $h\to\infty$ 即得矛盾。这里用正紧算子谱，且每个本征值已经按整个谱投影合并。故 $\delta_x\ge\gamma/2$。

另一方面，$\sqrt{\mathcal O_{lk}/(\mathcal A_l\mathcal A_k)}$ 的三角式给
$$
 \sqrt{r_h}\le\sum_{l=0}^{h-1}e^{-l\gamma/2}\sqrt{r_1}
       \le C h\sqrt{O_{xx}} .
$$
最后用相邻时间点的[落点乘积比较](../large-charge/landing.md#两个落点的平方和)，即 $e^{\gamma/2}r_1 G_{\rm cyl}((0,x),(1,x))\le O_{xx}$。这个比较是普通 Ginibre 的两点转移，时间不同仍成立，各自的行列倍率完全抵消；单边点积有统一下界。令 $h=\lceil\log(2/D_x)/\alpha_x\rceil$。由非首谱的绝对系数和上界，$r_h\ge D_x-e^{-h\delta_x}\ge D_x/2$，这就证明 (2)。反向取 $h=\lfloor c_0\sqrt{D_x/O_{xx}}\rfloor$，当比值足够大时 $h\ge(c_0/2)\sqrt{D_x/O_{xx}}$，而 $r_h\le D_x/2$。因此 $e^{-h\delta_x}\ge D_x/2$，有可见谱且 (3) 成立。

最后分隔取样给 $\gamma_j\ge c b\min(1,\gamma_{j-1})/\log(1+16/b)$，其中 $b=O_{xx}^2$。代入 (2) 即为 (4)。这部分没有将某一条指定末段的概率放大成未经归一化的首投影。

## 两个不同插入点保留一般截面的曲率界

对任意固定有限连通截面，不用 (1) 也能得到带 $|B|$ 的谱估计，只须允许两次插入的位置不同。设 $N=|B|$。写
$$
 A_x=a_j(x),\qquad B_y=a_{j+1}(y),\qquad
 f_y=z_y\psi_{j-1},\qquad g_x=\bar z_x\psi_{j+1},\qquad
 r_h(x,y)=\langle g_x,P^h f_y\rangle .
$$
记 $\delta_{xy}$ 为 $\langle g_x,P_\rho f_y\rangle\ne0$ 的非首本征值上 $-\log\rho$ 的下确界，空集取 $+\infty$。有一对点 $x,y$ 可使下式成立，取 $\alpha=\min(1,\delta_{xy})$，
$$
 \boxed{\qquad
 \gamma_j\ge
 \frac{c\min(1,\gamma_{j-1})\alpha^4}
      {N^2\log^4(2N)\log(2N/\alpha)} .
 \qquad}                                                             \tag{5}
$$
因此 (5) 同样适用于整个第 $j$ 扇区激发间隙截到一的读数。作为可见谱结论，这里容许两点不同；作为扇区间隙结论，(5) 保留了原来的尺寸依赖。没有要求 $\sum_x A_x B_x\ge1$。

若某个 $x$ 有 $D_x\ge1/(8N)$，取 $y=x$ 即由 (4) 得到 (5)。否则对所有 $x$ 有 $D_x<1/(8N)$。取 $A$ 的最大点 $x$ 和 $B$ 的最大点 $y$，由[单条差线](line.md)分别有 $\sum A_x^2\ge1$、$\sum B_y^2\ge1$，故
$$
 A_x B_y\ge1/N .
$$
将上一节的时间 $0,h$ 分别放在两个不同的位置 $x,y$，同一个正半定余项的非对角比较给
$$
 \boxed{\quad
 \left|e^{h\gamma/2}[r_h(x,y)-B_x A_y]
              -e^{-h\gamma/2} A_x B_y\right|
       \le 2\sqrt{D_xD_y} .
 \quad}                                                             \tag{6}
$$
这里第一插入 $x$ 邻近 $j+1$ 端，第二插入 $y$ 邻近 $j-1$ 端，故首态贡献是 $B_x A_y$。交换次序后出现的大乘积 $A_x B_y$ 是另一项。证明 (6) 只需把时间向量的第零项换成 $A_x,B_x$，第 $h$ 项换成 $A_y e^{h\gamma/2},B_y e^{-h\gamma/2}$，并用 $H_{00}\le2D_x$、$H_{hh}\le2D_y$。同前得 $\delta_{xy}\ge\gamma/2$。

若 $\gamma>1/2$，则 (5) 显然。若 $0<\gamma\le1/2$，取 $h=\lfloor1/\gamma\rfloor\ge1/(2\gamma)$。由 (6)，
$$
 e^{-h\delta_{xy}}\ge |r_h(x,y)-B_x A_y|
 \ge \frac{e^{-1}-1/4}{N}.
$$
因此存在可见的非首本征值，且
$$
 \boxed{\quad
 \gamma/2\le\delta_{xy}\le C\gamma\log(2N).
 \quad}                                                             \tag{7}
$$
这直接蕴含 (5)。若两组单荷插入的同点乘积都很小，(7) 给出了比 (5) 更直接的双点可见谱限制。
