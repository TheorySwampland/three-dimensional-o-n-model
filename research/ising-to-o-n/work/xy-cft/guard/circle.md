# 圆周私有数、后验速度和有限极点

**固定共形聚点上的推导，待复核。** 采用[有限极点](../modulus/finitepole.md)、[整表的共形链](../modulus/current.md)、[闭四形式 Wf64](../weakform/tetrahedron.md)及[光滑表 I45](../interior/switch.md)。给出固定字母表的精确连续编码。它可从原表的局部严格余量取得指数分隔，且能在全部读数的普通微分复形上工作。下节的连续编码也可把任意预定固定份数的同格副本合计为一枚字母来做。

## 单格光滑核

取圆周 $\mathbb T=\mathbb R/\mathbb Z$，用归一长度。对单格光滑正表 $T=(T_a)$，取若干光滑概率密度 $g_a\ge c_0>0$，各自在互离开弧中有至少 $1-\delta$ 的质量。取一份光滑正概率向量 $\kappa_x(y)$，在相应开弧上 $\kappa_a\ge1-\delta$，且所有概率有共同正底。可在取开弧时先使闭包互离。置
$$
        C_{xa}=\int\kappa_x g_a,\qquad T'=C^{-1}T,\qquad
        m(y\mid\Phi)=\sum_a T'_a(\Phi) g_a(y).
$$
$\delta$ 固定充分小，$C$ 离恒等阵 $O(\delta)$，故 $T'$ 仍为有正底的概率向量且各阶导数有界。直接有
$$
                  \int\kappa_x(y)m(y\mid\Phi)\,dy=T_x(\Phi).
                                                                    \tag{1}
$$
这份实验和 $T$ 可双向私有模拟。反向用 $x\mapsto g_x$，给定真场后单格总变差 $O(\delta)$。在 $Y$ 已读后再独立解码，再从解码字母按 $g_x$ 生成一份新圆周数，其与真场的联合律也只差上述量。故每个预定有限局部检验中的端点和条件可用[条件总变差的换元](../interior/mask.md#条件总变差)。具体地，$T'$ 的本地实验相对 $T$ 只付逐格 $O(\delta)$，保留 $T'$ 的实际抽样和由它生成的 $Y$，从 $Y$ 解回这次 $T'$ 的错误概率至多 $C\delta$。可在共同实验中分别投影，无需使用条件变差对遗忘的单调性。按 I45 取严格余量后再选 $\delta$，真实检测及多盒删边给 $Y$ 的整环指数分隔。固定核先在相应原格试验中使用，固定表阵的极限沿 I45 取。连续读数亦可先有限分箱，使用同一余量，再以条件期望极限放开。

给各格独立均匀私有数 $u_i$，按
$$
      u_i=\int_0^{Y_i}m_i(y\mid\Phi)\,dy
$$
生成 $Y_i$。每个真场下都是圆周的保向光滑微分同胚。固定 $u_i$ 沿任一共形生成元 $X$ 求速度，
$$
       W_i(X)=X Y_i=
           -\frac{\int_0^{Y_i} X m_i(y\mid\Phi)\,dy}
                         {m_i(Y_i\mid\Phi)} .                       \tag{2}
$$
分子在两端为零，接缝各阶导数相合。作为真窗和所在圆周坐标的函数，速度、各固定阶坐标导数与共形微分有任意固定阶矩，按位置只付多项式。这由 I45 的磁窗导数矩及 $m_i\ge c_0$ 即得。每次独立抽样的真场边缘不变。

## 散度和插入点

在 $\Lambda=B_{10N}$ 读 $Y$，记真实边缘为 $\mu$，密度光滑严格正。取固定空隙点 $z=(1/2,1/2,1/2)$，[点态代表](../modulus/finitepole.md#空隙中的点态) $Z_*$，$D=D_z$，$L_i=K_i^z$，$\xi_z=D\wedge L_1\wedge L_2\wedge L_3$。用 $d$ 表圆周乘积的外微分，$\partial$ 为相对 $\mu$ 的伴随，作用于向量是负加权散度。设
$$
 \begin{aligned}
        F_X&=E[W(X)\mid Y],&
        g&=E[Z_*\mid Y],\\
        G_X&=E[Z_* W(X)\mid Y]-g F_X,&
        V&=E[(\bigwedge\nolimits^4 W)\xi_z\mid Y],\\
        M&=E[Z_*\,(\bigwedge\nolimits^4 W)\xi_z\mid Y].
 \end{aligned}
$$
沿 $X$ 的导数在固定私有数下取。由保测及点态恒等式，
$$
  \boxed{\quad
     \partial F_X=0,\qquad
     \partial G_D=-3g+F_D g,\qquad
     \partial G_{L_i}=F_{L_i}g,\qquad \partial M=0 .
        \quad}                                                     \tag{3}
$$
这里 $F_X g$ 是向量场作用。前几项与标量测试配对，使用
$\partial(g F_X)=-F_X g$。末式把三形式沿 $Y$ 拉回，应用 $J_z(d_\Phi\beta)(\xi_z)=0$。原点 $z$ 与所有真窗有固定间隔，私有数不影响点态公式。

下式用 $\|\cdot\|_a$ 表任一固定有限阶真实矩，$i,j$ 均在 $B_{4N}$ 中，指标 $r$ 以最大模距离计。有
$$
 \begin{aligned}
   \|(G_X)_i\|_a+\|\partial_{y_i}g\|_a
             &\le C_a N^{C_a} e^{-c_a|i-z|},\\
   \|\partial_{y_j}(F_X)_i\|_a
             &\le C_a N^{C_a} e^{-c_a|i-j|}.
 \end{aligned}                                                      \tag{4}
$$
第一行在 $i$ 靠外时仍用以 $z$ 为心的完整环。确实求导后，$g$ 的导数就是 $Z_*$ 与 $\partial_{y_i}\log m_i$ 在后验下的协方差。$i\ne j$ 时第二行是 $W_i(X)$ 与 $\partial_{y_j}\log m_j$ 的后验协方差，同格还要加 (2) 的局部导数。按前节分隔，用全部实际读数作条件，局部变量取到固定端点。先在 $e^{\epsilon r}$ 截断，再用任意固定高阶矩插值，即得 (4)。同理
$$
     \|(M-gV)_I\|_a
          \le C_a N^{C_a}
                 \exp\{-c_a\min_{i\in I}|i-z|\},
                       \qquad |I|=4.                               \tag{5}
$$
这里取位置外积坐标，只需使 $Z_*$ 与四个目标一起隔开。

## 两个隔开的位置

取 $a_N=N e_1$。在 Wf64 的四形式中把体积中心移到 $a_N$。由[有限极点 (2)](../modulus/finitepole.md#空隙中的点态)及 (1)，有某个 $s>1$ 和只用 $a_N+B_{\lfloor N/3\rfloor}$ 内圆周数的一个标量 $f_N$，满足
$$
 \boxed{\quad
       \|f_N\|_{s}\le C N^C,\qquad
       E_\mu[g f_N]=-J(H)/3+O(e^{-cN}) .
       \quad}                                                      \tag{6}
$$
特别这里的 $g$ 使用固定半径的球面读数。

以 $\kappa(Y_i)$ 代入四形式各格概率，微分也取在这一层。每个活动位只给出一次 $d\kappa$，其余各位至多一个概率因子，故给定场后平均并按 (2) 拉回，逐项正好恢复原式。先把四点限在 $a_N+B_{\lfloor N/16\rfloor}$，各根系数再用半宽 $\lfloor N/16\rfloor$ 的局部层逼近。在有更远点的非零体积项中直径至少为 $N/16$ 的固定倍，故指数尾吸收系数个数和位置幂。圆周上的系数范数可由解码后按真实字母的条件 Jensen 控制，活动位改值只付共同正底。所得局部四形式记为 $\eta$，则
$$
             E_\mu\langle M,\eta\rangle
                    =-J(H)/3+O(e^{-cN}).
$$
按 (5) 把 $M$ 换成 $gV$。令 $\mathcal A$ 只给出上述半宽 $N/3$ 的内表，把 $V$ 改成 $E[V\mid\mathcal A]$。每个所用坐标只需局部四个速度的条件平均，在两半径之间仍有完整分隔环，故任意固定阶的费用指数小。取 $f_N=\langle E[V\mid\mathcal A],\eta\rangle$ 即得 (6)。在有限维上所有系数均可取光滑函数。常数允许依赖所选 $s$，用对偶矩时可先略降该指数。

## 允许加上保测扩散

令 $1<s\le2$ 如 (6)。在全部圆周上可选任意光滑正定对称阵 $A(y)$。对每个固定 $N$ 定义
$$
      \mathcal L_A u=-F_D u-\partial(A\nabla u),\qquad
                         u_A=(3-\mathcal L_A)^{-1}f_N .
$$
在给定的紧环面 $\mu$ 严格正，$F_D$ 加权散度为零。弱方程的实二次型为 $3\|u\|_2^2+E_\mu|\sqrt A\nabla u|^2$，故解唯一存在，由椭圆正则性光滑。与 (3) 配对得到
$$
    \boxed{\quad
     E_\mu[g f_N]=E_\mu\langle A\nabla g-G_D,\nabla u_A\rangle ,
      \qquad
      \|u_A\|_s+\|\sqrt A\nabla u_A\|_s\le C_s\|f_N\|_s .
             \quad}                                                \tag{7}
$$
第一式直接展开 $f_N=3u_A+F_D u_A+\partial(A\nabla u_A)$，用 $E[g F_Du_A]=-E[(F_D g)u_A]$。第二式以 $u_A|u_A|^{s-2}$ 测弱方程。可先用 $u_A(u_A^2+\epsilon)^{s/2-1}$，一阶流项积分为零，导数至少 $(s-1)(u_A^2+\epsilon)^{s/2-1}$。放开后得
$$
        3\|u_A\|_s^s+(s-1) E_\mu |u_A|^{s-2}|\sqrt A\nabla u_A|^2
                      \le\|f_N\|_s\|u_A\|_s^{s-1}.
$$
再作 Hölder。常数与 $A$ 无关，无需控制长时间的流导数。

例如 $A$ 为对角阵，$N^{-C_0}\le A_{ii}\le N^{C_0}$，且靠近 $z$ 的各位可统一取 $A_{ii}=1$。在 (4) 第一行可把 $N^{C_a}$ 改成常数并略降指数。确实用以 $z$ 为心的环，$D$ 在位置 $i$ 的一阶代价至多 $C(1+|i-z|)$，两端都是单个固定测试。故取固定充分大 $C_1=C_1(s,C_0)$，若 $A_{ii}=1$ 于 $|i-z|\le C_1\log N$，有
$$
  |J(H)|/3\le
     C_s\left\|\left(\sum_{|i-z|\le C_1\log N}
                                  |\partial_{y_i}u_A|^2\right)^{1/2}
                                                          \right\|_s+o(1).
                                                                    \tag{8}
$$
把 (7) 配对中的两因子写成 $\sqrt A\nabla g-A^{-1/2}G_D$ 和 $\sqrt A\nabla u_A$，在外侧对第一因子用指数尾、第二因子用 (7) 的多项式上盖即可。$A$ 可以随 $N$ 选择，任一列使 (8) 右边趋零即够。这里局部量来自固定矩的后验，尚未证明这一列存在。
