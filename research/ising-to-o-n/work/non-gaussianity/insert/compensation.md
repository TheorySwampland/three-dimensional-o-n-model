# 把零场时间势的误差全部移到另一平面的真空圈

**研究推导，待复核。** 这是[条件二点检验](conditional.md)以外的一条路线。下文不在磁桥上加大外场。先给 $N=3,4$ 的有限图恒等式，最后说明 W 下所需的**真空**比较。两种分量数都只需要一个 XY 角图的问题。沿[可积纪录](../polar/moment.md)检验时只用逐阶系数，不假定任意正数的张量指数矩一致有界。

## 两块同加标量势

零场有限球面铁磁图，初始平方半径为一。取二维块 $A$，余下 $e=N-2$ 维块 $B$，写 $\lambda=e/2$。两块的实际平方振幅为 $a_i,b_i$，$a_i+b_i=1$。用 $\mu$ 表 $a$ 的振幅律。
在 $B$ 取实色 $Y$，含 $\sqrt2$，$g,h\ge0$ 是端窗，写
$$
        F(a)=\mathbb E[Y(g)Y(h)\mid a],\qquad
        U=\sum_i v_i(\lambda a_i-b_i),\qquad v_i\ge0 .
$$
格点系数均已含各自单位。$U$ 是无迹二次型，$F$ 递减。令 $K_u$ 为原图一条零场普通桥上加时间势后的未归一读数
$$
                   K_u=\int e^{-u v T}\,d\mu_{gh},\qquad u\ge0 .
$$
这里和下文 $vT=\sum_i v_iT_i$。给定 $a$，令 $H_A(a)$ 表 XY 角配分，$H_B(b)$ 表另一块角配分乘 $\prod b_i^{\lambda-1}$，零延拓到正正交象限以外。即 $\mu(da)$ 的密度正比于 $H_A(a)H_B(1-a)$。只需定义一个与磁窗无关的函数 $R_u(a)$
$$
 R_u(a)=
    \frac{(\Phi_{\lambda,u}*H_A)(a)}
                   {e^{\lambda u v a}H_A(a)},\qquad
 \widehat\Phi_{\lambda,u}(s)
       =\left(\frac{\det(C+uV)}{\det C}\right)^\lambda ,
 \quad C=\operatorname{diag}s-J/2,\quad V=\operatorname{diag}v.
                                                                    \tag{1}
$$
帽是对平方半径的 Laplace 变换，先取充分大的 $s$。$\Phi_{\lambda,u}$ 正，按[单轴删圈](../twoplane/tilt.md#历史的正核)叠加 $e$ 份相同的核即可。则
$$
        \boxed{\quad
                \mathbb E_\mu[e^{uU}R_u]=1,\qquad
                K_u=\mathbb E_\mu[e^{uU}R_u F].
            \quad}                                                 \tag{2}
$$
证明只要先对 $B$ 块每根轴给相同衰减。其余图配分恰好是 $e^{-uvb}H_B(b)$。对所有半径取 Laplace 变换，乘 $\widehat\Phi_{\lambda,u}$ 后，真空分母的 $e$ 份变化全部约去。若插两端，给定的 $B$ 轴两点多出的逆阵元是 $(C+uV)^{-1}_{gh}$，恰给原图选中桥的真实时间指数。再与 $A$ 的角配分卷积即可把 $\Phi_{\lambda,u}$ 移到 $A$ 上。等价地，(2) 中将 (1) 代回后只留下
$e^{-uvb}H_B(b)(\Phi_{\lambda,u}*H_A)(a)$，有端点时乘 $F(a)$。变换的唯一性和逐点连续性同[单纯形积分](../twoplane/tilt.md#负二次势和两条路)。

## 仅在条件 XY 图中读一个正概率

令 $\mathcal L(dL)$ 为[裸闭圈](../driven/loop.md#指定圈)的时间测度，含每点的零步圈 $d\tau/\tau$。其强度归一为
$$
    \int (1-e^{-uvL}) e^{-sL}\,\mathcal L(dL)
             =\log\det(C+uV)-\log\det C .
$$
在固定 $a$ 的 XY 角图上抽取条件圈集 $\{\ell\}$。具体将独立 Poisson 圈强度取为 $e^{-sL}\mathcal L(dL)$，给定总时间表恰为 $a$，各圈时间为 $T^\ell$。下文 $\mathbb E_a^\circ$ 表此条件。该定义不依赖所选的充分大 $s$。更明确地，总时间表的密度正比于 $e^{-sa}H_A(a)$，因其 Laplace 变换为两行列式的比。插入指定的有限个不同编号圈后，只需乘
$H_A(a-\sum T^\ell)/H_A(a)$，并对这些裸圈积分。用这个公式可逐阶定义所有下文的条件矩，亦足以在 $\mu$ 几乎处处使用条件概率。零步圈的小时间总量可积，非零步圈在上述指数权下强度有限。

令 $l_\ell=vT^\ell$，有
$$
 \boxed{\quad
       R_u(a)=\mathbb E_a^\circ\prod_\ell\phi_\lambda(ul_\ell),\qquad
       \phi_\lambda(x)=(1+\lambda)e^{-\lambda x}
                                      -\lambda e^{-(1+\lambda)x}.
         \quad}                                                     \tag{3}
$$
因为 $R_u H_A$ 的 Laplace 变换是
$\det(C+\lambda uV)^{-(1+\lambda)}
 \det(C+(1+\lambda)uV)^\lambda$，与逐圈放入右端函数所得变换相同。这里使用 $H_A$ 的归一常数为一。对 $x\ge0$ 有 $0<\phi_\lambda(x)\le1$，且一次项为零。即
$$
  1-\phi_1(x)=(1-e^{-x})^2,\qquad
  1-\phi_{1/2}(x)=(1-e^{-x/2})^2(1+\tfrac12e^{-x/2}) .
$$
四分量时可给每圈各放两种独立的均值为 $u l_\ell$ 的 Poisson 标记，$R_u$ 恰是没有一枚圈同时收到两种标记的概率。三分量时 $\phi_{1/2}(ul_\ell)$ 是速率分别为 $3l_\ell/2$ 和 $l_\ell/2$ 的两次独立指数等待之和超过 $u$ 的概率，零速率时取一。

## 二阶真空读数

记 $L_j=\sum_\ell l_\ell^j$，$J_j(a)=\mathbb E_a^\circ L_j$。在 $A$ 内用实轴 $X,Z$ 含 $\sqrt2$，记 $D=\sum_i v_i(X_i^2-Z_i^2)/2$。角度配分的两轴分别用正、负势，得到
$$
       \langle e^{zD}\rangle_A
           =\mathbb E_a^\circ\prod_\ell\cosh(z l_\ell),\qquad
                           J_2(a)=\langle D^2\rangle_A.              \tag{4}
$$
也是在 Laplace 变换中对两轴各取一份行列式负二分之一次幂。特别 $J_2$ 关于 $a$ 递增。事实上对两枚平面二荷取同角度平均后，用点幅度和非负 Fourier 字符的 Ginibre 即得。由 (3)，
$$
 \begin{aligned}
    0\le 1-R_u(a)&\le\tfrac12\lambda(1+\lambda)u^2 J_2(a),\\
    R_u(a)&=1-\tfrac12\lambda(1+\lambda)u^2 J_2(a)
        +\tfrac16\lambda(1+\lambda)(1+2\lambda)u^3 J_3(a)+\cdots .
 \end{aligned}                                                       \tag{5}
$$
上界用 $-\phi'_\lambda(x)=\lambda(1+\lambda)e^{-\lambda x}(1-e^{-x})$。

在可积纪录上，取 $v_i=v(i/R)/m_R$。$R_u$ 的每个固定阶系数都有一致的任意有限阶矩。确实在固定圈表上，$k$ 阶系数绝对值至多 $C_k L_2^{k/2}$，因为每枚出现的圈至少取两次，且 $L_j\le L_2^{j/2}$ 对 $j\ge2$。$L_2$ 的任意固定阶矩由 (4) 对应的正偶阶矩控制。例如给圈独立公平符号，条件平方均值为 $L_2$，再用 Jensen。均匀高矩由[二荷矩 (1)](../../large-charge/tensorhardy.md#结论)得到。对 $u\ge0$ 截于 $k$ 阶，余项也以 $C_k u^{k+1}\mathbb E_a^\circ L_2^{(k+1)/2}$ 上控。一个直接证明是在 $\phi_\lambda$ 展开点 $z\in[0,u]$，一阶导数满足 $|\phi_\lambda'(x)|\le C\min(1,x)$，高阶导数有界。在 $u\sqrt{L_2}\le1$ 上逐项求 $k+1$ 阶导数，孤立的一次项以 $uL_2$ 计费即可。其余情形直接用乘积至多一和有限个低阶项。先对有限圈作此估计再取极限。

## 剩余的真空比较

写 $\mu_u$ 为 $\mu$ 乘 $e^{uU}$ 后归一的振幅律。这里的 $F$ 也可取为 $B$ 块中任意两个固定实磁窗的条件二点。由 (2) 有
$$
           K_u-\mathbb E_{\mu_u}F
                         =\frac{\operatorname{Cov}_{\mu_u}(F,R_u)}
                                {\mathbb E_{\mu_u}R_u}.             \tag{6}
$$
对固定 $u$ 的有限图成立，亦可对 $u$ 逐阶读。由[全部含磁腿的词](../polar/all.md#恢复全部含磁腿的词)，在 W 下 $\mathbb E_{\mu_u} F$ 的各阶极限正是
$\langle g,G_{uv}h\rangle$ 的同阶系数。因为 $U$ 的矩阵在 $B$ 上为负单位阵，真空项在除配分时全部消掉。$(6)$ 右端分母常数项为一，其余各固定系数一致有界。因此**完整零场时间律等价于**对每个固定 $n$ 有
$$
                 [u^n]\operatorname{Cov}_{\mu_u}(F,R_u)\to0 .
                                                                    \tag{7}
$$
从各阶到 Laplace 变换用参考矩唯一性，同[重插判据 (2)](conditional.md#只留一块条件角变量)。只要求所有非负磁窗与时间窗时，(7) 已足够。

同一磁链还给出
$$
                 [u^n]\operatorname{Cov}_{\mu_u}(F,J_2)\to0
                       \qquad(n\ge0).
$$
确实在 (4) 的 $D$ 上再放一份张量源，$D$ 消去 $B$，含磁端的全部项与它无关。下面的[排序比较](order.md)说明怎样从这一项转到 (7)。目前不能只凭 (5) 中的单侧上界完成这一步。
