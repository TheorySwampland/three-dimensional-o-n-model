# 一步实核的局部估计和齐次抵消

**研究推导，待复核。** 在[质量插入](insertion.md)中固定 $i=h+1$，$a=a_h$，$g=g_i$，$P=K^2\ell_i^8$。$U$ 是高度 $h$ 的实小数据。以 $D(U,y)$ 表示其经典解在高度 $i$ 的归一数据加 $g L y$，其中 $L$ 是[步标签提升](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L71-L99)。取无移除的[步积分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L115-L134)归一为 $\mathbb P_U$，坐标是标量二维圆盘、实键区间上的标签 $y$。记 $B(q)$ 为 $q$ 下的 $125$ 站，定义
$$
 \begin{aligned}
 P_h(q,U;f)&=\mathbb E_U\sum_{x\in B(q)} C_i(x,D(U,y);f),\\
 L_h(q,U;f)&=P_h(q,U;f)-\sum_{x\in B(q)} C_i(x,D(U,0);f).
 \end{aligned}                                                       \tag{1}
$$
这里 $P_h$ 作函数使用，窗口半径单记 $P$。两份读数均在小实数据间规范不变。确实[步作用的规范变换](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepOneProof.lean#L2315-L2360)由每站的正交变换吸收，保持窗口和 Lebesgue 测度，子层读数保持不变。

## 统一凸性与局部协方差

在同一窗口中依[辅助位移](contraction.md#带辅助耦合的实步积分)，把 $g$ 换成实 $w$，$|w|\le g$。记归一前负对数密度减零标签值为 $V(U,w,y)$，允许加任意常数。对所有充分大的 $h$、小实数据球和全窗口，
$$
       \nabla_y^2V\ge c I,\qquad
       |\partial_u\partial_v V|\le C e^{-c d(u,v)}.                \tag{2}
$$
$d$ 用第 $i$ 高度的坐标距离。它们由[一步经典能的二阶界](vacuum.md#一步经典能量与实积分)得到。经典部分先在 $U=0,w=0$ 取正下界。对 $U$ 的小变动和 $wP$ 的小位移用同节局部导数界。相互作用只付 $O(w^2)$ 的 Hessian 算子范数。

还有以下局部形式。$V=\sum_z V_z$，这里 $z$ 取第 $h$ 层的块。各 $V_z$ 和固定有限阶的 $w$、标签、数据偏导在窗上至多 $C\ell_i^C$，有坐标偏导时还乘到最远坐标的指数衰减。两层距离只差固定倍，用较小的正速率即可。具体将经典各站项的零次及一次 Taylor 项各自扣掉，因[经典总和一阶消失](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVaci.lean#L36-L41)，总式没变。连续除以 $w^2$ 后，$k$ 阶导数最多再付固定个 $P$ 的幂。相互作用只扣零次。各项先由[单开关](fluctuation.md#内部的-hessian-比较)取指数尾，再于固定数据小球内取各阶偏导，最后将角和标量位移的局部提升代入。经典项与相互作用对 $D$ 求导都允许此作法。$\partial_w$ 涉及全表时，多求和的指标由最远坐标的指数尾支付。

对任意子集的完整标签因子，可固定其余标签在窗口中，条件律仍有 (2)。在这些律上有
$$
 |\operatorname{Cov}(A,B)|
       \le C\sum_{u,v} e^{-c' d(u,v)}
                     \|\partial_u A\|_\infty\|\partial_v B\|_\infty .
                                                                    \tag{3}
$$
**证明。** 以 $\mathcal L=-\Delta+\nabla V\cdot\nabla$ 记窗上 Neumann 算子，解 $\mathcal L b=A-\mathbb E A$。固定坐标 $v$，取 $w_u=\exp(-\delta d(u,v))$，同一圆盘的两分量权相同。以 $\sum_u w_u^2\partial_u b\,\partial_u\mathcal L b$ 作加权的[二次分部积分](pressure.md#带窗实积分的统一二次界)。二阶平方项非负，边界项为所在凸因子的第二基本形式乘该因子权的平方，非负。其余项为
$$
        \mathbb E\,(W\nabla b,\ W\nabla^2 V W^{-1} W\nabla b),
                     \qquad W=\operatorname{diag}(w_u).
$$
由 (2) 及 $|w_u/w_{u'}-1|\le e^{\delta d(u,u')}-1$，行列绝对和值控制加权前后算子范数差为 $O(\delta)$。故取固定小 $\delta$ 得
$\|W\nabla b\|_{L^2}\le C\|W\nabla A\|_{L^2}$。在 $\operatorname{Cov}(A,B)=\mathbb E(\nabla b,\nabla B)$ 中逐 $v$ 用此式即得 (3)。

在圆盘和区间的直积上，上述积分可先对各因子 Neumann Laplace 本征函数的有限张量和作。它们构成直积算子的图范数稠密子空间，因为展开后按特征值平方求和。固定有限维内 $V$ 光滑，漂移是一阶有界系数项，按分部积分相对 Laplace 算子有任意小的相对界。故 Neumann 解可在相同图范数内逼近，也可直接在普通 $L^2$ 由弱方程 $\Delta b=\nabla V\cdot\nabla b-(A-\mathbb E A)$ 推得。无权的二次分部积分控制逼近的二阶导数。左边对 $\partial_u\mathcal L b$ 再分部一次，移到 $w_u^2\partial_u b$，边界项按因子 Neumann 条件消失，故可按图范数传递。右边舍去非负边界项即可。这些逼近中只需固定有限格，最终 (3) 的常数仍只依赖 (2) 及每站维数。

**两个后果。** 对固定个数、各自及其一阶导数都以某站为中心具有上述局部界的函数，联合累积量由各自界的乘积再乘中心直径的指数衰减控制。把中心在最大坐标跨度中沿最大空隙分成两组，在分拆公式的每个混合矩中换为两组矩的乘积，所得独立累积量为零。每个误差用 (3) 对两组的乘积估计即可。另在距一个中心大于 $R$ 的窗外部坐标任意固定时，该中心局部函数的条件均值与原均值相差至多自身界乘 $C(1+P)e^{-c R}$。逐个固定外部坐标的取值作连续变化，导数为读数的偏导均值减与 $\partial_v V$ 的条件协方差。由 (2)–(3) 对所有外部坐标求尾，随后按原律平均外部取值即得。

## 单步修正

对任意 $\|f\|_\infty\le1$ 有
$$
 \begin{aligned}
 |L_h(q,U;f)| &\le C a g^2\ell_i^C,\\
 |\partial_{U_z} L_h(q,U;f)| &\le C a g^2\ell_i^C e^{-c d_T(q,z)} .
 \end{aligned}                                                       \tag{4}
$$
读数只用 $q$ 下的测试，所以上界也可乘这些测试的实际最大模。用 $w$ 代替 $g$ 后，(1) 第二式在 $w=0$ 为零，且由 $y\mapsto-y$ 关于 $w$ 偶。在 $|w|\le g$ 上，对 $w$ 求两次导数，或再对 $U_z$ 求一次导数。每次对期望求导等于对读数求导减去与 $V$ 的相应导数的协方差。重复求导得到有限个联合累积量，每项包含一份 $C_i$ 的块和或其导数，其余因子为 $V$ 的导数。前者的局部界为 $C a\ell_i^C$，见[插入界 (3)](insertion.md#定义与场界)。后者先拆成站项。上节的累积量界使所有中心求和绝对有界。含 $U_z$ 偏导的因子另保留到 $z$ 的指数衰减，卷积后仍有 $e^{-c d_T(q,z)}$。单因子项由原局部界直接给出。沿 $w$ 积分两次得 (4)。

## 齐次抵消与平滑测试

令
$$
 D_h(q,U;f)=P_h(q,U;f)-P_h(q,0;f)-C_h(q,U;f).
$$
由[插入定义 (1)](insertion.md#定义与场界)及零标签时解保持不变，
$$
 D_h(q,U;f)=L_h(q,U;f)-L_h(q,0;f)-f_h(q)\sigma_h(q,U).
$$
而
$$
                    \boxed{\quad \sum_q D_h(q,U;1)=0 .\quad}         \tag{5}
$$
事实上实际步积分的负对数对 $u$ 的导数是
$\mathbb E_U\sum_x\dot W_i(x,F_i(D(U,y)))-\sum_x\dot W_i(x,F_h(U))$。按[总和恒等式 (2)](insertion.md#定义与场界)，这恰等于 $\sum_q L_h(q,U;1)$。步积分的同一负对数由[步密度和](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepW.lean#L81-L95)给出，减去 $U=0$ 的导数即得 (5)。

若 $f_j(y)=f(a_j y)$，$f$ 为固定紧支光滑函数，放在充分大环面的中心并周期化，则当 $\|U\|_\infty\le C a^{1/5}$ 时有
$$
                 \left|\sum_q D_h(q,U;f)\right|
                                  \le C_f a^{1/10}.                 \tag{6}
$$
先将每个 $q$ 下的所有值换成 $f_h(q)$，每个差至多 $C_f a$。在 $L_h(q,U)-L_h(q,0)$ 中沿 $0$ 到 $U$ 积分 (4)，每站误差至多 $C_f a^{3+1/5}\ell_i^C$，只有 $O_f(a^{-3})$ 站。再看 $\sum_q f_h(q)D_h(q,U;1)$。因 $D_h(q,0;1)=0$，沿同一直线积分，对每个 $U_z$ 导数将系数改成 $f_h(q)-f_h(z)$，由 (5) 总和不变。按 (4) 与[步密度导数 (4)](insertion.md#单步密度的平方小量)，所得上界为
$$
 C a^{1/5+2-1/12}
        \sum_{q,z}|f_h(q)-f_h(z)| e^{-c d_T(q,z)}
        \le C_f a^{1/5-1/12}.
$$
最后一步至少一个站在支撑内，以 $C_f a d_T(q,z)$ 估差。两项合并即得 (6)。这里利用同一份**全环面小实数据**，尚未假设物理构形能取到这样的规范。局部读数之间如何实现这次抵消见[质量场恢复](reconstruct.md)。
