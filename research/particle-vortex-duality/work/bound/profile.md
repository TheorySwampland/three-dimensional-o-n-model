# 大点荷背景中的实际磁通

**研究推导，待复核。** 在[固定格距的大点荷极限](macroscopic.md#结论)中直接以带荷真实概率读取磁通，含所有整数分支。用 $\mathbb P_{q_L}$ 表该律，其分母为带同一荷表的配分。$a$ 遍历正向对偶边，$x_a$ 为边中点，$i(a)$ 为方向。给定紧支光滑向量窗 $F$，记
$$
    Y_L(F)=L^{-3}\sum_a X_a F_{i(a)}(x_a/L),\quad
    V_L(F)=L^{-3}\sum_a (X_a-g_L(a)) F_{i(a)}(x_a/L),
          \qquad g_L=-D G_{\rm lat}q_L .
$$
$V_L$ 是从真磁通中扣去确定的全格 Coulomb 场。两者均为随机分布。此处 $L$ 改变距离和荷量，不改变模型参数。

## 结论

在 $\mathbb P_{q_L}$ 下，$V_L$ 在全空间分布拓扑满足速度 $L^3$ 的好大偏差原理，率函数为
$$
   \boxed{\quad
      \mathcal J_f(v)=
        \begin{cases}
        \displaystyle \frac{\|v\|_2^2}{2c}
                      +\int R(g_f+v)-\mathscr A(f),
                               &v\in L^2,\quad\operatorname{div}v=0,\\
        +\infty, &\text{其它}.
        \end{cases}
    \quad}                                                         \tag{1}
$$
强、弱拓扑均可。$Y_L$ 的率函数是 $\mathcal J_f(y-g_f)$。因此
$$
       \lim_{L\to\infty}L^{-3}
          \log\mathbb E_{q_L}e^{L^3 Y_L(F)}
              =\langle g_f,F\rangle+
                     \sup_v\{\langle v,F\rangle-\mathcal J_f(v)\}.
                                                                    \tag{2}
$$
特别在 $\mathcal J_f$ 的零点唯一时，任意固定平滑窗的均值收敛到该最小场加 $g_f$ 的配对，偏离任意固定正距离的概率指数小。没有在一般参数上假定唯一性。若 $f=0$，即使原格上存在各自为 $O(L^2)$ 的电荷，式 (1) 也回到[无荷长波率](../insertion/induction.md#结论)。

## 紧性和确定场

由[分出梯度后的高斯界 (5)](../lattice/maxwell.md#定理二分出-coulomb-自能)，任一有限实边表 $B$ 满足
$$
      H_{q_L}\,\mathbb E_{q_L}e^{(B,X-g_L)}
                                      \le e^{c\|B\|_2^2/2}.
                                                                    \tag{3}
$$
先在固定 $L$ 送周期，把有限格梯度和自能换成全格极限。由[完整能余项 (1)](macroscopic.md#结论)，$-\log H_{q_L}=O(L^3)$。于是[按盒 Fourier 系数的指数紧性](../insertion/induction.md#指数紧性和率上界)直接给 $V_L$ 的强分布指数紧性，阈值常数中只多一个有界的归一对数。具体地在每个固定盒乘紧支截断后的每一枚实 Fourier 测试，原格平方和至多 $C_{\rm box}L^3$，故各系数可取上界 $C'_{\rm box}(1+|j|)\sqrt{a+\operatorname{rad}(\mathrm{box})}$，盒常数取得足够大即可将尾和压到 $e^{-aL^3}$。各盒由 $H^{-3}$ 有界性在 $H^{-4}$ 相对紧。又因 $\partial(X-g_L)=0$，实际离散梯度与光滑采样之差用 (3) 控制，任何有限率极限均闭。

$Y_L-V_L\to g_f$ 强分布收敛。在各点邻域外见[确定场的极限 (2)](macroscopic.md#将大荷移到一层光滑的散度)，而每枚点的贡献在半径 $\zeta L$ 内的绝对值和至多
$C |b_{i,L}|(1+\zeta L)$，由格梯度的平方反比衰减即可。使点的邻域缩小并在固定有界测试族上一致使用，给出该结论。故只须证明 (1)。

## 率上界

用[大点荷的紧支位移](macroscopic.md#将大荷移到一层光滑的散度) $U_L,U,f_*$ 和 $\mathcal L_x$，先看 $W_L$，即把 $V_L$ 定义中的 $g_L$ 换成 $U_L$。两者之差强分布趋到 $g_f-U$，故有限率时
$$
                w=v+g_f-U,\qquad \operatorname{div}w=f_* .
$$
带位移 $U_L$ 的归一概率仍为 $\mathbb P_{q_L}$，因为位移是梯度。对任意紧支光滑 $F$，用[带位移局部压强估计 (6)](macroscopic.md#局部压强上界)，再扣除带荷分母，得
$$
       \limsup_L L^{-3}\log \mathbb E_{q_L}e^{L^3W_L(F)}
            \le \int\mathcal L_x^*(F(x))\,dx
                   +\inf_{\operatorname{div}z=f_*}\int\mathcal L_x(z).
$$
此处 (6) 的棋盘和开盒步骤允许任意平滑 $F$，其原梯度假设只在将左端改写成已知荷表时才用。取任意有限组测试的指数上界，按紧集有限覆盖和指数紧性，率至少为 $\int\mathcal L_x(w)$ 减去其受约束最小值。共轭的识别见[变分式与光滑逼近](macroscopic.md#变分式与光滑逼近)，非 $L^2$ 的分布由共轭侧的二次上界排除。代入 $w=v+g_f-U$，利用 $v$ 与 $g_f-U$ 正交，即为 (1)。

## 率下界和极限

只需对光滑紧支 $w$ 且 $\operatorname{div}w=f_*$ 的任一弱邻域。使用[整数背景与局部试探律](macroscopic.md#局部试探律)，先固定外部。给出把原配分下界附上事件的步骤，以免在两个不同的闭性约束之间使用相对熵。

在试探律 $\mathbb Q$ 中，$W_L$ 落入指定邻域的概率趋于一，次序为先送 $L$，再依次送宏观网格宽、过渡层比例和遗漏区半径到零。确实每个保留核心的平均按[近似平稳律 (3)](../insertion/repair.md#局部自由能)在二阶均值趋向目标，减 $U_L$ 后给 $w$ 的局部值；测试换为盒心值的误差由外区二阶矩和振荡界控制。接合带按试探律的平方和估计及 Cauchy–Schwarz，点邻域按修复整数减 $U_L$ 后的一致界。$db$ 的整体配对作格上分部求和只付 $O_F(L^{-1})$。这些估计对有限个测试可同时用。

为控制参考熵，使用在盒内外同一底层测度的原无荷律，先把内部一根有限整数串平移，使它实现 $q_L$，记所得律为 $\widetilde P$。闭性约束与 $\mathbb Q$ 相同。以原无荷律的盒外边际为共同边际，给定外部时将内部有位移的未归一核除以原无荷条件配分，所得有限正测度记为 $\Lambda$。它的总质量即 $Z_L^\sharp$，归一后是 $\mathbb P_{q_L}$。确实相对 $\widetilde P$ 的密度是平移后原作用和有位移作用之差的指数，由固定串换元即知。于是
$$
    D(\mathbb Q\mid\mathbb P_{q_L})
       =\log Z_L^\sharp+
         \mathbb E_{\mathbb Q}
                   \log\frac{d\mathbb Q}{d\Lambda}.
$$
第二项正是[条件试探律](macroscopic.md#局部试探律)中分子所付的参考熵、位移作用和原无荷条件对数配分之和。除以 $L^3$ 按上述次序其上极限至多 $\int\mathcal L_x(w)$。第一项按[位移极限 (4)](macroscopic.md#将大荷移到一层光滑的散度)给负的受约束最小值。因此对所选邻域事件 $E$，
$$
          -\mathbb Q(E)\log \mathbb P_{q_L}(E)
                         \le D(\mathbb Q\mid\mathbb P_{q_L})+\log 2
$$
给出所需弱下界。按[有限代价逼近](macroscopic.md#变分式与光滑逼近)去掉光滑紧支限制。强指数紧性把弱下界传给强开集。率的水平集在闭 $L^2$ 球内，凸下半连续性和弱 $L^2$ 紧性给好率。最后由 (3) 的任意实倍数控制线性测试的指数尾，遂得 (2) 及均值断言。

[更高阶点差](dipole.md#结论)也可对 $V_L$ 使用相同证明。此时以 $g_{k,w},D_k(w)$ 代替 $g_f,\mathscr A(f)$，只在点外读入余项。$W_L-V_L$ 仍由点外的平方可积梯度给出。这里不把点外的强奇性直接作为未减场的积分密度。
