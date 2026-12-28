# 欧氏应力涂抹的局部极限定理

**研究推导，待复核。** 取三维最近邻零场 XY 在 $\beta_\chi$ 的全格自由态。用[应变白噪声定理 (2)](../ward/white.md#结论)与[条件点对 (7)](investigation.md#同一模板的普通欧氏涂抹不紧)。下面把联合弱收敛提升为应力坐标的密度收敛，允许以有限个磁窗的矩加权。沿磁场任一聚点使用，无须全格距唯一。

## 结论

取 $k$ 个固定实局部磁对和
$$
 X_j(x)=\sum_{d,r} c_{j,d,r}\,s_{x+r}\cdot s_{x+r+d},
       \qquad C_{j,d}=\sum_r c_{j,d,r}.
$$
非零位移 $d$ 每对正负只留一个代表，所有和有限。假定 $X_j$ 属于[类别二](../ward/parity.md#三类块)，即无迹应力的两种立方类型所满足的反射条件或其线性组合。均值为零。取实紧支光滑窗 $f_j$，令
$$
           Y_{a,j}=\sum_x f_j(ax) X_j(x),\qquad W_a=a^{3/2}Y_a .
$$
施加以下易检验的非退化条件
$$
       \left(\forall d,\quad
              \sum_{j=1}^k h_j C_{j,d} f_j=0\right)
                      \quad\Longrightarrow\quad h=0 .               \tag{1}
$$
一圈的 $J,F_{12}$ 与固定六对的 $D,F$ 四个读数可各自使用任一非零窗并同时测量。前两枚使用长度 $1,\sqrt2$，后两枚的长度为 $2\sqrt2$ 的正整数倍。同一宽度的六对中，对角型对面对角的符号取偶，非对角型取奇。故这四枚满足 (1)。

取有限个实紧支光滑磁窗组成 $M_a$，按[方差单位](../os/field.md)沿所取列收敛到 $M$。$\lambda$ 为相应维数的复向量，点积不共轭。记 $p_a(w;\lambda)$ 为以下复测度的 Lebesgue 密度
$$
                 E[e^{\lambda\cdot M_a}\mathbf1_{\{W_a\in dw\}}] .
$$
置
$$
         V_{ij}=\sum_{x\in\mathbb Z^3} E[X_i(0)X_j(x)]
                        \int_{\mathbb R^3} f_i(y) f_j(y)\,dy .
$$
此和绝对收敛，$V$ 严格正定。记 $\gamma_V$ 为中心高斯密度。对任意固定多重指标 $\alpha,\rho$，$a$ 足够小时有相应的连续密度及导数，且
$$
  \boxed{\quad
    \partial_w^\alpha\partial_\lambda^\rho p_a(w;\lambda)
       \longrightarrow (\partial_w^\alpha\gamma_V)(w)
                        E[M^\rho e^{\lambda\cdot M}] .
       \quad}                                                       \tag{2}
$$
收敛对全部 $w\in\mathbb R^k$ 一致，对 $\lambda$ 在每个紧集上一致。允许 $a$ 的门槛依赖阶数。

因此即使取任意正 Lebesgue 体积的 Borel 集 $D_a$，只要 $a^{3/2}D_a$ 留在固定紧集内，就有
$$
 \Pr(Y_a\in D_a)=(1+o(1))\,a^{3k/2}
                       \int_{D_a}\gamma_V(a^{3/2}y)\,dy ,
 \qquad
        \mathcal L(M_a\mid Y_a\in D_a)\ \Longrightarrow\ \mathcal L(M) .
                                                                    \tag{3}
$$
条件下所有固定阶磁矩也收敛。特别地 $D_a$ 可任意缩小，选集无需有光滑边界。(3) 只在白噪声的有界取值区使用下界。它不给原格应力的长距投影定号。

## 一组可独立积分的点对

给定 $|h|=1$，由 (1) 有一个 $d$ 和一个开球，使球内 $\left|\sum_j h_j C_{j,d} f_j\right|\ge 2c>0$。缩球后同样适用于 $h$ 的一个邻域，减小 $c$ 即可。对单位球面取有限覆盖，所有常数可一致取。依[条件点对的选法](investigation.md#同一模板的普通欧氏涂抹不紧)在球内选 $\ge c' a^{-3}$ 个 $ax$，各留下 $\{x,x+d\}$，不同点对间无最近邻边和模板磁对。给定其余自旋后，这些点对相互独立。$h\cdot Y_a$ 为常数与下式的独立和
$$
        B_x(u,v)=\kappa_x u\cdot v+p_x\cdot u+q_x\cdot v,\qquad
       \kappa_x=\sum_{j,r} h_j c_{j,d,r} f_j(a(x-r)).
$$
其中 $u=s_x,v=s_{x+d}$，$|\kappa_x|\ge c$，且全部系数一致有界。条件方差下界给 $\operatorname{Var}(h\cdot W_a)\ge c''>0$。由[五次相关界 (1)](../ward/parity.md#三类块)及平移求和，协方差矩阵收敛到 $V$，证明其严格正定。

## 带磁窗的高频上界

记 $\Psi_a(t;\lambda)=E[e^{it\cdot W_a+\lambda\cdot M_a}]$，取 $|t|\ge1$，$h=t/|t|$，$s=a^{3/2}|t|$。先按实权 $e^{\Re\lambda\cdot M_a}$ 倾斜。归一化常数在 $\lambda$ 的每个紧集上一致有界，由[磁窗次高斯尾](../os/field.md)。单点磁窗系数为 $O(a^{3/2})$，这从方差单位的磁化率盒和至少为正的常数即得。实部的改动仍保持条件独立，点对密度相对于二重 Haar 有一致正下界和一致一阶导数界。虚部给每个 $B_x$ 增加两项实线性函数，系数为 $O(a^{3/2}/s)=O(1)$，双线性系数不变。仍写作 $B_x$。

考察一个这样的点对，以下期望指其条件律。

* 对 $0<s\le s_0$，用一致有界性及方差下界，有 $|E e^{isB_x}|\le e^{-c_1 s^2}$。
* 在任意 $0<s_0\le s\le S<\infty$，有 $|E e^{isB_x}|\le 1-c_2$。确实密度有统一正的 Haar 部分。该部分的模在紧参数集上达最大值，取一将使 $e^{isB_x}$ 为常数。两圆的积连通，$|\kappa_x|\ge c$ 排除这种可能。
* 对 $s\ge1$ 有 $|E e^{isB_x}|\le C s^{-1/2}$。先在 $v$ 上积分，一阶光滑幅度给 $C(1+s|\kappa_x u+q_x|)^{-1/2}$。这个圆积分界可在频率 $l>1$ 时删去两个驻点各 $l^{-1/2}$ 的邻域，再在其余弧上分部积分一次得到。对 $u$ 积分时，$|\kappa_x u+q_x|<r$ 的弧长至多 $C r$，由弦长和 $|\kappa_x|\ge c$ 得到，故负半次幂可积且一致有界。

相乘再撤去条件。取 $S$ 使 $C S^{-1/2}<1/2$，对每个固定 $N$、每个紧参数集及足够小的 $a$，有
$$
            |\Psi_a(t;\lambda)|\le C_N (1+|t|)^{-N}.                \tag{4}
$$
小 $s$ 时得 $e^{-c|t|^2}$，中段得 $e^{-c a^{-3}}$，大 $s$ 段留 $2N$ 对给出 $C_N s^{-N}$，其余仍付 $e^{-c a^{-3}}$，吸收 $a^{-3N/2}$。

## 密度与条件律

[白噪声及独立性](../ward/white.md#结论)给每个固定 $t$ 的极限 $e^{-t^{\mathsf T} Vt/2}E[e^{\lambda\cdot M}]$。复指数可先截断，次高斯上界给一致可积和参数紧集上的等度连续性。由 (4) 对 $t$ 反演及支配收敛，先得 (2) 的 $\rho=0$，再以复参数的 Cauchy 公式取导数。紧集上 $\gamma_V$ 远离零，积分并相除即得 (3) 的条件特征函数和条件矩。

在 W 下，若取上列四枚应力读数，相应的 $Y_{a,j}$ 对固定磁窗多项式的混合一阶读数仍有[常数定标的应力极限](unit.md)。它在 $W_a$ 坐标中只占 $a^{3/2}$ 阶。(2) 的主项与任何这样的有号常数相容。
