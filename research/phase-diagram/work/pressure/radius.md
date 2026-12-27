# 高斯半径上的零场能量界

研究推导，待复核。取零场有限简单铁磁图，整数 $N\ge2$，单位球面自旋。对有界度数、键强有界的区域内一批真键取实系数 $f_i$，这些键的强度有固定正下界。两端写成 $u_i,v_i$，$E_i=s_{u_i}\cdot s_{v_i}$。取辅助实数 $d_i>0$，令
$$
        G_{xy}=\mu(s_x^1 s_y^1),\qquad
        a=\sum_i d_i(\delta_{u_i}+\delta_{v_i}),\qquad
                     A=a^{\mathsf T}G a .
$$
则
$$
 \boxed{\qquad
       \operatorname{Var}_\mu\sum_i f_i E_i
                 \le C A^{1/3}\sum_i f_i^2 d_i^{-2/3}.
       \qquad}                                                       \tag{1}
$$
常数仅用 $N$、局部上下界。若端点均在 $S$ 中，取 $d_i=1$ 得
$$
        \operatorname{Var}_\mu\sum_i f_i E_i
             \le C\left(\sum_{x,y\in S}G_{xy}\right)^{1/3}
                                  \sum_i f_i^2 .                    \tag{2}
$$
此处只在零场用未投影的原二点。所需局部界是每个被测试端点的度数及入边强度界，图的其它部分可不一致。

## 只给新增点加场

按有界批匹配分组。每组单独使用其相应的 $a$ 只会降低 $A$，故用方差平方根三角即可。先假设只取一组匹配。

按[高斯长度替换](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md#一同时替换互不相交的边)，把匹配边删去，给每条边一枚新增标准 $N$ 维高斯 $B_i$，加入指数
$$
       B_i\cdot\big(\gamma_i(s_{u_i}+s_{v_i})+\epsilon d_i e_1\big),
                       \qquad \gamma_i=\sqrt{J_i} .
$$
原点不加场。记 $x_i=|B_i|^2/2$，$\epsilon>0$ 充分小使全部 $\epsilon d_i\le1$。给定所有 $x$ 后，对实际长度的自旋，记第一、二根坐标为 $X,W$，$z=X+\mathrm i W$，
$m_i=\langle X_i\rangle_x$，$M_{ij}=\langle X_i X_j-W_iW_j\rangle_x$。以 $\mathbb E_\epsilon$ 记该图期望，$p$ 为长度变量密度。

对 $w_i=\partial_i\psi$，$\mathcal L\psi=-p^{-1}\sum_i\partial_i(p m_i w_i)$，[径向平方 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md#二长度变量的两次分部)及[高维推广](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#一一般半径的平方公式)给
$$
     \mathbb E_\epsilon(\mathcal L\psi)^2
      \ge c\,\mathbb E_\epsilon\sum_i M_{ii}
           \left[(\partial_i w_i)^2+\mathbf1_{[1,2]}(x_i) w_i^2\right]. \tag{3}
$$
这些式中共同的新增场换成 $\epsilon d_i$，即线性项 $q$ 换成 $\sum_i\epsilon d_i w_i$。两次分部的代数不变。直接场只需非负，像稠密性用到的 $m_i/(2x_i)>0$ 在新增点由其自身的严格正场保证。对角项用[独立点的全矩阵下界 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/lift.md#结论)。在 $x_i\in[1,2]$ 时新增点和两邻点有一致局部界，因匹配性，两邻点都没有接其它新增点。故不需要其它高斯的长度有界。
## 一处的费用

固定其它 $x$，删去第 $i$ 枚高斯及其两条边，写 $\langle\cdot\rangle_{-,\epsilon}$ 记余图角均值，设
$$
       H=\epsilon d_i+\gamma_i(z_{u_i}+z_{v_i}),\qquad
       b(\epsilon)=\langle H\rangle_{-,\epsilon},\quad
       D(\epsilon)=\langle H^2\rangle_{-,\epsilon}.
$$
这两个数均正。写 $p_i$ 为给定其它长度后的 $x_i$ 密度，$\alpha=N/2$。由[两种条件矩](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#二两个条件矩)，
$$
       p_i M_{ii}\ge c e^{-x_i}x_i^{\alpha+1}D(\epsilon),\qquad
       p_i m_i\le C e^{-x_i+C\sqrt{x_i}}x_i^\alpha b(\epsilon).
$$
上界中用反射耦合的两个端点仍是单位自旋，直接场改成 $\epsilon d_i$ 不影响常数。若余图有其它长度，反射只对第一轴的符号作铁磁 Ising 耦合，任意固定非负长度均可。照[一维积分](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md#三一维积分)，用 $[1,2]$ 中一点与此点至 $x_i$ 的导数积分，有
$$
 \left|\int p_i m_i w_i\,dx_i\right|^2
       \le C\,\frac{b(\epsilon)^2}{D(\epsilon)}
       \int p_i M_{ii}\left[(\partial_i w_i)^2+
                             \mathbf1_{[1,2]}(x_i) w_i^2\right]dx_i .
$$
用 (3) 与 Cauchy 估计 $\mathbb E_\epsilon[(\sum_i t_i x_i)\mathcal L\psi]=\sum_i t_i \mathbb E_\epsilon m_i w_i$，再由像稠密性得
$$
     \operatorname{Var}_\epsilon\sum_i t_i x_i
              \le C\sum_i t_i^2 \mathbb E_\epsilon
                                  \frac{b_i(\epsilon)^2}{D_i(\epsilon)} . \tag{4}
$$
下标表示各自删去的高斯。

## 零场保留整个辅助窗

在这份删点图中令 $F=\sum_{k\ne i}d_k z_k$，只含其它新增点。取零场二点量
$$
   C_i=\langle |\operatorname{Re} F|^2\rangle_{-,0},\qquad
   l_u=\langle X_u\operatorname{Re} F\rangle_{-,0}.
$$
有
$$
 \begin{aligned}
     B&=\lim_{\epsilon\downarrow0} b_i(\epsilon)/\epsilon
           =d_i+\gamma_i(l_{u_i}+l_{v_i}),\\
     D_0&=\lim_{\epsilon\downarrow0} D_i(\epsilon)/\epsilon^2\\
        &=d_i^2+2d_i\gamma_i(l_{u_i}+l_{v_i})
           +\tfrac{\gamma_i^2}8
                \langle(z_{u_i}+z_{v_i})^2\bar F^2\rangle_{-,0}.
 \end{aligned}                                                       \tag{5}
$$
这是总荷取零后的 Taylor 系数。每项非负，故 $D_0\ge d_i B$。对任一原端点 $u$ 有
$$
         C_i\langle z_u^2\bar F^2\rangle_{-,0}\ge 8 l_u^4 .
$$
用[对角下界的双角证明](probe.md#对角的下界)即可。该证明在这里同样适用，因只限制重复位置 $u$ 的半径至多一，$F$ 端在两边带完全相同的半径，允许每一处有任意非负系数。$N=2$ 时直接在给定长度的图上使用。故 $B^4\le C(d_i^2+C_i)D_0$。两界给
$$
      \frac{B^2}{D_0}
         \le C\min\{B/d_i,(d_i^2+C_i)/B^2\}
         \le C\left(1+C_i/d_i^2\right)^{1/3}.                       \tag{6}
$$
## 撤场及还原匹配

在每份固定有限图、固定 $d$ 用 (5) 取 (4) 的极限是合法的。事实上 $D_i(\epsilon)\ge\epsilon d_i b_i(\epsilon)$ 由圆周角的非负系数，而 $b_i(\epsilon)/\epsilon\le d_i+C\sum_{k\ne i}d_k\sqrt{2x_k}$，后者在删点图沿场积分一次，用原端点有界即可。所有长度密度由固定图常数乘 $\prod x_k^{\alpha-1}e^{-x_k+C\sqrt{x_k}}$ 支配。

在 $\mathbb E_0$ 的其它长度边缘中，$C_i$ 的期望至多是删点图自身平均的固定倍，因为积分掉第 $i$ 枚高斯只给两原端点补回 $e^{J_i(1+E_i)}$，上下界一致。删点图再给定所有原自旋，各新增向量独立，均值为 $\gamma_k(s_{u_k}+s_{v_k})$，单色方差为一。因此
$$
    \mathbb E_0 C_i\le C\Bigg[\sum_{k\ne i}d_k^2+
       \mu\bigg[\bigg(\sum_{k\ne i} d_k\gamma_k(X_{u_k}+X_{v_k})\bigg)^2\bigg]\Bigg]
                         \le C' A .
$$
恢复原图仍只补一条有界边。最后用 $G\ge0$ 逐项成立及 $G_{xx}=1/N$，也给 $d_i^2\le C A$。

在完整的零场新增图上给定原自旋，$\mathbb E_0[x_i\mid s]=N/2+J_i(1+E_i)$。对 (4) 取 $t_i=f_i/J_i$，用 (6) 和 Jensen 得 (1)。
