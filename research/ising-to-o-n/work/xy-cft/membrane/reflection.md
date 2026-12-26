# 从有框变分得到反射空间上的对称型

**条件定理，研究推导待复核。** 取[整面预测](limit.md)的三维自由 XY、$\beta_\chi$、W、U，$1<2\Delta<3/2$。使用[逐缝公式](generator.md#整张磁词的逐缝公式)。以下同时用几何变分和得分变分构造一个确定的对称型。它与等时磁乘子的交换差由相应几何速度精确给出。其与正传播的交换差还多出 $B_t$。这给[单窗交换](../coboundary/affine.md#一枚窗的检验)的对应型，两个交换关系同时闭合仍待证明。

## 词及约定

固定 $e$ 为法向，写三维位置 $(x,z)$，$x\in\mathbb R^2$。正侧磁词 $F$ 在反射空间的向量为 $f=E[F\mid\mathcal J_{z=0}]$。与[整面极限](limit.md#单侧磁词与结论)的向量约定等价，只须对下侧代表作反射。反射为 $\vartheta$，内积在实空间上记为
$$
                       \langle f,g\rangle=E[F\vartheta G] .
$$
$\mathscr T$ 表在非负高度的有限个平面放置磁迹多项式得到的向量的实线性包，$\mathscr D$ 要求所有所用平面高度严格为正。两者都含常数 $\Omega=1$。窗光滑紧支，允许单层内各窗重叠。$P_t=e^{-tH}$ 将正侧整体沿正方向平移，$U_\lambda$ 放大空间并乘相应磁权，$\mathsf D$ 表 $U_{\exp v}$ 在 $v=0$ 的伸缩生成元。$M_a$ 为单层线性磁迹 $\Phi(a)$ 乘法。下文固定窗时所有乘积均有任意有限阶矩。

对 $F$ 所在平面均有正高度时，写 $JF$ 为对 $F$ 所有腿作
$$
                  K_e(x,z)=(2zx,z^2-|x|^2)
$$
并带上场权 $2\Delta z$ 的几何导数，先在反射空间中取。只需用到各高度一枚磁迹时，该导数可直接由分离核的反射 Gram 矩定义。为容许同层多项式，也可对各腿所在高度作同步运动，按下文说明取极限。$JF$ 的记号保留代表 $F$，没有假定它下降到反射商。

设 $F$ 的正高度依次为 $a_1<\cdots<a_m$，$a_0=0$，$d_i=a_i-a_{i-1}$，各层多项式为 $A_i$。输入任意 $g\in\mathscr T$，定义
$$
 \begin{aligned}
     g_0&=g,\quad g_i=A_i P_{d_i}g_{i-1},\\
     f_m&=A_m,\quad f_i=A_i P_{d_{i+1}} f_{i+1}\quad(i=m-1,\ldots,1),\\
     R(F;g)&=\sum_{i=1}^m B_{d_i}(g_{i-1},f_i).
 \end{aligned}
$$
$f=P_{d_1}f_1$，空词时 $R=0$。对代表作线性延拓。$R(F;g)$ 只用 $g$ 本身，右端各项依次是零面到最上层的各个间隙。乘法及传播因[整面 Markov 性](../mask/cantor.md#取交)都在同一空间上实现。

## 对称型

对 $f\in\mathscr D,\ g\in\mathscr T$ 置
$$
               \boxed{\quad Q(f,g)=\langle JF,g\rangle-R(F;g).\quad} \tag{1}
$$
在 $\mathscr D\times\mathscr D$ 上为对称型，且在上述整个定义域上只依赖两个向量。可按对称性再定义于 $\mathscr T\times\mathscr D$。有
$$
               Q(\Omega,g)=0,\qquad
               Q(U_\lambda f,U_\lambda g)=\lambda Q(f,g).
$$
实际计算时先将 $\mathscr D$ 上的 $f,g$ 分别置于正侧与负侧，整体词为 $(\vartheta G) F$。法向 $K_e$ 在反射下变号，故几何导数为 $\langle JF,g\rangle-\langle f,JG\rangle$。在零面插入空磁词，按[加法公式](limit.md#单侧磁词与结论)，其两边的得分变分恰为 $R(F;g)-R(G;f)$。这就给 (1) 的对称性。若 $f=0$，由对称性 $Q(f,g)=0$ 对全部 $g\in\mathscr D$ 成立。对于 $g\in\mathscr T$，先将它改成 $P_vg$，$v>0$，再送 $v\downarrow0$。逐层的 $g_i$ 在二阶收敛，且代表保持窗和位置的一致上界，故[极限型连续性](limit.md#连续性与两面的特殊情形)适用。于是 $Q(0,g)=0$，得到良定义。常数及伸缩两式由空词及各间隙的伸缩性质即得。这里的独立性只针对两个量之差。

说明几何导数的取法。若同侧词的标签均在互离高度，反射空间中的正距离点词向量具有[实解析 Gram 核](../coboundary/graph.md#反射正空间中的局域性)。同层标签可能接近时，先去掉切向距离小于 $u$ 的所有同层对，再取 $u\downarrow0$。在两个有正距的反射词之间，分别以两个实参数作 $K_e$ 的有限运动，任一固定阶的参数导数均有可积上界。确实同侧各对距离在相应运动下保持可比，异侧有严格正间距。固定次数时，[同步复邻域](../../ward/motion.md#直接推论)给两个参数各固定复半径和最小距离负幂的粗界。实轴有 Wick 和上界。按[最近对估计 (2)](equal.md#先扣切向最近的一对)的 Chebyshev 截断，只须支付最小距离的对数幂。每条同层边权 $|x_i-x_j|^{-2\Delta}$ 在二维可积且有余量，故固定对数幂仍可吸收。于是对两个参数各一次求导后，去掉区域上的反射 Gram 积分趋零。导数向量在反射范数中 Cauchy，差商也可按相同上界收敛。伸缩和共同时间平移的导数同理。用 $\mathscr T$ 中的 $g$ 配 $JF$ 时，$F$ 留有正间距，也可直接用相同积分。特别是公式没有用 $H$ 作用在触面的单枚磁腿上。

## 等时磁乘子

对于 $f,g\in\mathscr D$ 及光滑紧支双色窗 $a$，
$$
   \boxed{\quad
      Q(M_a f,g)-Q(f,M_a g)
         =\langle M_{|x|^2 a} f,Hg\rangle
                   -\langle Hf,M_{|x|^2 a}g\rangle .
      \quad}                                                       \tag{2}
$$
证明在 $(\vartheta G)F$ 中间增加零面磁迹 $M_a$。两边的得分项为 $R(F;M_a g)-R(G;M_a f)$。几何项除两端的 $\langle JF,M_ag\rangle-\langle M_af,JG\rangle$ 外，只增加零面腿速度 $-|x|^2 e$ 的贡献。对 $b=|x|^2a$，此贡献为
$$
      -\left.\partial_v\langle P_vg,M_b P_{-v}f\rangle\right|_{v=0}
           =\langle Hg,M_b f\rangle-\langle M_b g,H f\rangle .
$$
$P_{-v}f$ 仅指将 $F$ 的各高度同时减少 $v$，仍取正高度。微分可先移到分离核，或在改变一侧时将 $M_b$ 留在另一侧，利用该侧与触面磁迹的乘积向量连续性。按逐缝公式和 (1) 代入即得 (2)。此式未对同一间隙的得分作小时间展开。

## 正时间传播

对 $f\in\mathscr D,\ g\in\mathscr T,\ t>0$，有
$$
    \boxed{\quad
       Q(P_t f,g)-Q(f,P_tg)
          = 2t\langle P_t\mathsf D f,g\rangle
                -t^2\langle H P_t f,g\rangle-B_t(g,f).
       \quad}                                                       \tag{3}
$$
确实，将 $F$ 移高 $t$，得到的第一段可从高度 $t$ 分开，所以
$$
                R(\tau_t F;g)=B_t(g,f)+R(F;P_tg).
$$
另一方面 $K_e(y+t e)-K_e(y)=2t y+t^2 e$，场权多 $2\Delta t$。故
$$
               J(\tau_t F)=P_t JF+2t P_t\mathsf D f-t^2 H P_t f .
$$
代入 (1) 即得。前两项也可写成 $2\int_0^t\langle\mathsf D P_{t-u} f,P_u g\rangle\,du$，由 $\mathsf D P_v=P_v\mathsf D-v H P_v$。

两个正侧模板各在共同高度平移上取紧支光滑平均，支撑保持正高度时，对 $Q$ 逐模板积分可定义同一个对称型。对称性、下降到商空间和 (2)、(3) 均按总变差积分及逐模板证明保持。特别对这样的 $f,g$，在 (3) 沿 $t\downarrow0$ 求导，得到[无穷小反对称型](generator.md#平移光滑的测试)的表达式
$$
           \boxed{\quad
                 D(g,f)=2\langle\mathsf D f,g\rangle
                             +Q(Hf,g)-Q(f,Hg).
                   \quad}                                          \tag{4}
$$
这里 $H$ 落到平移核的一次导数，故不需假定 $Q$ 在能量图范数下闭。对于有正间距的固定未平均词，保留 (3) 即可。

## 与对称型判据相接

写 $C_*$ 为[时间仿射群的正型](../coboundary/affine.md#由时间仿射群确定的正型)，定义
$$
                           E=Q-C_* .
$$
$E$ 在两槽至少一槽为正高度的上述词上对称，消去真空，伸缩时乘长度。由 (3) 和 $C_*$ 的交换公式，
$$
                   E(f,P_tg)-E(P_t f,g)=B_t(g,f).                   \tag{5}
$$
因此全部磁共形等价于这个确定的 $E$ 与所有正传播交换。若 (5) 左边在 $\mathscr D$ 上为零，先将触面词往正侧移动再取极限，得 $B_t$ 在全部 $\mathscr T$ 上为零，逐缝公式恢复全部磁 Ward 恒等式。反向直接用共形时的零得分。

(2) 使[单一磁窗的交换检验 (5)](../coboundary/affine.md#一枚窗的检验)在取 $C=Q$ 时精确为零。该检验另需的正传播交换正是 (5) 的剩余量。因此目前只能把两个交换条件中的磁窗部分严格满足，仍需控制正传播部分。这里并未声称 $Q$ 是正型或由一个已定义的自伴算子给出。
