# 一次特殊共形移动的点表重叠

**研究推导，待复核。** 三维临界自由 XY，取一份归一零场磁聚点 $\Phi$ 及其[单位强度过程](activity.md) $N$。用 $t=t_0$、$\chi$、$B_R=[-R,R]^3$、$K_e,\phi_b,\Omega_b$ 如[单方向 Ward 恒等式](special.md)，特别 $t p_\Phi'(t)=1$。先取数
$$
          \delta=3-3/\chi,\qquad V=|B_R|,\qquad b=\eta/\sqrt V ,
$$
固定一个 $\eta\ne0$ 和一个方向 $e$。不预设 $\Phi$ 伸缩协变，不预设 $\delta$ 是真实维数。

## 一枚重叠

对 $B_R$ 内有序荷表 $Q=((x_i,\sigma_i))_{i=1}^n$，$W(Q)$ 为[裸零场磁矩](midpoint.md#只用裸磁矩的一个符号)，定义
$$
       W_b(Q)=W(\phi_{-b}Q)\prod_i\Omega_{-b}(x_i)^\delta ,
       \qquad d\nu_R(Q)=\frac{(t/2)^n}{n!}\,d^n x .
$$
积分包含一切 $n$ 和标号的求和。令 $P_b$ 为 $W_b\,d\nu_R$ 归一的律。$P_0$ 与 $P_b$ 的亲和度记为
$$
             A_R=\frac{\int\sqrt{W W_b}\,d\nu_R}
                   {\sqrt{\int W\,d\nu_R\int W_b\,d\nu_R}} .
$$
则
$$
 \boxed{\begin{aligned}
    \limsup_R A_R=1
       &\quad\Longleftrightarrow\quad \Phi\ \text{共形协变},\\
    \Phi\ \text{非伸缩不动}
       &\quad\Longrightarrow\quad A_R\longrightarrow0 .
 \end{aligned}}                                                     \tag{1}
$$
若伸缩不动，仍有
$$
 \boxed{\quad
     \limsup_R A_R
       \le\exp\left(-\frac{\eta^2}{8}
               \sup_F\frac{|\mathfrak K_e(F)|^2}{v(F)}\right).
 \quad}                                                            \tag{2}
$$
这里 $F$ 和 $\mathfrak K_e$ 按[单方向判据 (1)](special.md#一条判据)，$v(F)$ 为[整数平移方差](equality.md#平移方差给出的上界)。$0/0$ 取零，非零平方除以零为无穷。共形时 $W_b=W$，所有充分大的 $R$ 有 $A_R=1$。尚未给出实际磁聚点的重叠下界。

## 移到每个观察中心

记 $\gamma=3/\chi$。按 $y=\phi_{-b}(x)$ 换元，$P_b$ 是只在 $\phi_{-b}B_R$ 中给剂量
$$
                       q_b(y)=t\Omega_b(y)^\gamma                  \tag{3}
$$
的有向表，再将各位置作 $\phi_b$ 移动。确实正向体积因子为 $\Omega_b(y)^3$，而 $\Omega_{-b}(\phi_b y)=\Omega_b(y)^{-1}$。这也证明各配分有限。因 $|b|R\to0$，两方向的导数范数均一致有界，(3) 在整个域中趋于常数 $t$。

令 $F_k(\xi)=F(\xi-k)$，$k\in\mathbb Z^3\cap B_{R-\sqrt R}$。写
$$
       y_k=\phi_{-b}(k),\quad c_k=\log\Omega_b(y_k)
                  =\log(1+2b e\cdot k+b^2 |k|^2),
             \quad u_k=e^{\gamma c_k}.
$$
记 $E_u$ 为剂量 $ut$ 的齐次过程 $N_u$ 期望，$D_a$ 为位置乘 $a$，设
$$
          L_F(c)=E_{e^{\gamma c}}F(D_{e^c} N_{e^{\gamma c}})
                         -E_1 F(N).
$$
则一致地
$$
      E_{P_b}F_k-E_{P_0}F_k
                  =L_F(c_k)+b\,\mathfrak K_e(F)+o(|b|).             \tag{4}
$$
保留完整的 $L_F$ 很重要，$c_k^2$ 在盒边可大于 $|b|$。

给出误差证明。对固定有界的 $z$，有旋转 $U_k=1+O(|b|R)$，使
$$
     \phi_b(y_k+z)-k
             =e^{c_k}U_k z+b K_e(z)+O_F(b^2 R).
$$
确实在 $y_k$ 线性化，保角性给首项，二阶导数是 $b\nabla^2 K_e+O(b^2 R)$。读 $F$ 只用固定半径的 $z$，因逆变换在盒内一致 Lipschitz。剂量在观察中心附近有
$$
       \log q_b(y_k+z)-\log(tu_k)
             =2\gamma b\,e\cdot z+O(b^2 R |z|),
                         \qquad |z|\le L=\log^2 R .
$$
由[局部比较](special.md#由零场共形协变返回单位过程)，先改成只在此 $L$ 球保留原剖面、其余全空间给常剂量 $tu_k$，误差 $O(e^{-cL})$。对球内的对数剂量差作一次计数变权展开。二阶余项由局部读数和两枚带权球计数的累积量上盖，至多 $C_F b^2(1+L)^8$，因为每单位盒的固定阶矩一致。线性项的剖面误差至多 $C_F b^2 R(1+L)^4$，两者都是 $o(|b|)$。

零阶项在齐次剂量 $tu_k$ 下，首个线性位置变化给 $E_{u_k}F(D_{e^{c_k}}N_{u_k})$，已用旋转不变性。$b K_e$ 给 $b\,E_1\mathcal X_{K_e}F+o(|b|)$，由局部矩、$u_k\to1$ 和 $U_k\to1$。剂量一阶项除以 $b$ 后趋于
$$
       2\gamma\sum_j
               \operatorname{Cov}_1(F,N((e\cdot x)\mathbf1_{Q_j})).
$$
先在固定紧集传极限，再用[齐次半空间界 (2)](activity.md#整个半空间的最大相关系数)去掉线性权的远尾。$P_0$ 的局部均值距 $E_1 F$ 仅 $O(e^{-c\sqrt R})$。故 (4) 成立。

## 内部和的波动

在 $P_b$ 或 $P_0$ 中读全部上述 $F_k$。对有界实权 $\omega_k$，
$$
                 \operatorname{Var}\Big(\sum_k \omega_k F_k\Big)
                              \le C_F V\max_k|\omega_k|^2 .
$$
权为一时，居中并除以 $\sqrt V$ 的和趋向方差 $v(F)$ 的中心正态。证明如下。

在 (3) 的域内，读数支撑离外部至少 $c\sqrt R$，各读数由一致有界大小的盒决定，任两组盒的距离在逆变换后至多损失一个常数倍及固定加数。由[非齐次分离 (5)](dependence.md#多组与非齐次背景)及其盒内版本，固定 $j\ge2$ 个读数的联合累积量绝对值至多
$$
            C_{j,F}\big(e^{-c_{j,F} D}+e^{-c_{j,F}\sqrt R}\big),
$$
$D$ 是这些中心的直径。具体在跨度最大的坐标上找一处长至少 $D/(2j)$ 的间隙，把两侧读数换成独立的两组。全变差误差由 (5) 给出，各混合矩以 Cauchy 和一致高阶矩比较，独立后累积量为零。小直径可直接上盖。于是求和后任意固定阶累积量均为 $O_{j,F}(V)$，特别有方差界。对固定的整数中心差，协方差统一趋向原齐次值，由 (4) 的局部比较证明施于两个固定相对位置的读数之积。可和尾及边缘比例趋零给方差极限。更高阶在归一后消失，矩收敛给正态极限。

## 先判伸缩，再判特殊共形

由[伸缩导数 (6)](activity.md#伸缩生成元)，$L_F'(0)=-\mathcal L F$。若 $\Phi$ 伸缩轨道不固定，则[一处取等的传递](equality.md#一处取等传到全部剂量)给某个 $L_F'(0)\ne0$。在两种律下读
$$
                  V^{-1/2}\sum_k\frac{e\cdot k}{R}F_k .
$$
由 (4) 和 $c_k=2b e\cdot k+O(b^2R^2)$，均值之差为
$$
                   \tfrac23\eta R L_F'(0)+o(R).
$$
方差均有界。在两均值中点分组，一份概率趋于一时另一份趋于零，亲和度被该二元读数的亲和度上盖，故趋零。

若伸缩固定，$L_F(c)$ 对所有 $c$ 恒零，由[单位强度定标 (5)](activity.md#伸缩生成元)。此时只读 $V^{-1/2}\sum_k F_k$ 并减去在 $P_0$ 下的均值，两种极限为方差 $v(F)$、均值分别为零和 $\eta\mathfrak K_e(F)$ 的正态。按[投影亲和度](equality.md#平移方差给出的上界)对极限正态用有限区间分割，得到 (2)。若上极限为一，则 (1) 中所需的特殊共形 Ward 恒等式全部成立，由[单方向判据](special.md)得共形协变。反向由零场核的变换律直接成立。
