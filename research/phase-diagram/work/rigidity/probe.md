# 任意两个远窗响应的球面梯度公式

研究推导，待复核。沿用[单键方向系数](transport.md)的三维最近邻单位球面图、$N\ge2$ 固定及有序紧区间 $J$，严格零场。$\nu_n$ 为磁化方向 $n\in S^{N-1}$ 的纯态，$\pi_0=\int\nu_n\,dn$ 为均匀取向的态，$dn$ 是球面概率。两枚固定有限窗实读数 $F,G$ 可以只是先验可积，范数按各自窗的球面乘积先验取。$F_x,G_y$ 表示平移。定义
$$
 \begin{gathered}
    u_F(n)=\nu_n F,\qquad
    \mathcal I(F,G)=\int\nabla_S u_F\cdot\nabla_S u_G\,dn,\qquad
    q(x)=x/|x|^3,\quad E_v=s_0\cdot s_{\mathbf e_v},\quad
    D=E_v-\pi_0 E_v,\qquad
    P(x,y)=\sum_\alpha d_{v\alpha}q_\alpha(x)q_\alpha(y).
 \end{gathered}
$$
$\Delta_S$ 取非正号。下式中误差常数只用固定窗、$J,N$ 和距离的比较常数，允许另乘各测试先验一阶范数的乘积。测试随温度改变时仅把它当前的值放入协方差。

## 结论

$|x|,|y|,|x-y|$ 都在 $[cR,CR]$ 时，对某个固定 $\sigma>0$，
$$
 \boxed{\quad
  \pi_0(D F_x G_y)
      =\frac{\mathcal I(F,G)}{32\pi^2\rho^2}
          \sum_{\alpha=1}^3 d_{v\alpha}
                    (q_\alpha(x)-q_\alpha(y))^2 +O(R^{-4-\sigma}).
      \quad}                                                        \tag{1}
$$
若将短键改为半颗星 $U=\tfrac12\sum_{|a|=1}s_0\cdot s_a$，右边求和改为 $\rho'|q(x)-q(y)|^2$，$D=U-\pi_0 U$。特别地所有 $\mathcal I(F,F)>0$ 的局部探针都可读取同一个符号。也允许读一个固定窗内按局部核抽取的额外变量，只需两远窗条件独立且不共用噪声，$u_F$ 等随之包括局部核的期望。

在纯态有如下两个分别成立的式子，记 $[F]_n=F-\nu_n F$，
$$
 \boxed{\begin{aligned}
   \nu_n(D F_x)&=-\frac{\Delta_S u_F(n)}{32\pi^2\rho^2}P(x,x)
                                      +O_\epsilon(R^{-9/2+\epsilon})
                                      +O(R^{-4-\sigma}),\\
   \nu_n(D [F_x]_n [G_y]_n)
        &=-\frac{\nabla_S u_F(n)\cdot\nabla_S u_G(n)}
                         {16\pi^2\rho^2} P(x,y)
                                      +O(R^{-4-\sigma}).
 \end{aligned}}                                                     \tag{2}
$$
第一式中若 $u_F$ 局部 Laplace 算子在 $n$ 的值为零，则仅需 $O_\epsilon(R^{-9/2+\epsilon})$ 那一项。特别地 $\pi_0(D F_x)=O_\epsilon(R^{-9/2+\epsilon})$，按球面平均时标量项相消。

## 先验一阶范数足够

把 $F$ 换为它在固定支撑上给定外部的 Gibbs 条件均值。它仅用相邻外点且各固定阶光滑范数至多 $C\|F\|_1$，由有限边作用和分母下界直接得到。各 $\nu_n$ 的 $u_F$ 保持相同。三处窗互离时，上述替换保持所需全部配对，对 $G$ 同理。因而可直接使用[两阶共同旋转 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md#两阶共同旋转导数和局部涨落的大小)，同时 $u_F$ 是光滑函数。此处理也允许取测试为固定窗先验上的有限实测度，此时用测度积分定义条件均值并以总变差范数计。

## 单窗先取轴对称部分

在 $\nu_n$ 中记纵向为 $T$，横向向量为 $z$。短键 $D$ 对内部转动不变，故可先将 $F$ 绕 $n$ 平均，写作 $F^\circ$。此时 $u_{F^\circ}$ 在 $n$ 处的梯度为零，Hessian 为 $\Delta_S u_F(n) I/(N-1)$。因 $u_{T_0}$ 的 Hessian 等于 $-m I$，读数
$$
       F^\circ+\frac{\Delta_S u_F(n)}{(N-1)m}T_0
$$
的两阶共同旋转导数均值全为零。其中心化宽 $l$ 平均的二阶范数至多 $C l^{-3/2}\sqrt{\log(2l)}$，用上节所引结果。取 $l\asymp R^{1-\delta}$，$\delta>0$ 任意小，作[高阶实平均](dipole.md#回到两个确定点)。在中间空面用 $D$ 的[半空间预测](harmonic.md)上界 $C_\eta R^{-3+\eta}$，将平均误差和 $D$ 配对。撤平均另付 $C_k(l/R)^k$，$k$ 可任意大。这样得
$$
        \nu_n(D F_x)=-\frac{\Delta_S u_F(n)}{(N-1)m}
                             \nu_n(D T_x)+O_\epsilon(R^{-9/2+\epsilon}).
                                                                    \tag{3}
$$
用[零场纵向单腿](../thresholdshell/cusp.md#结论)代入，得到 (2) 首式，且 (3) 保留了球面平均的较小误差。

## 两窗只留各自的一次项

将 $[F]_n$ 分解成 $m^{-1}\nabla_S u_F(n)\cdot z_0$ 和余项。余项的第一阶转动导数均值为零，故宽 $l$ 平均的各固定阶范数至多 $C_p l^{-1}$。一次项的相应上界为 $C_p l^{-1/2}$。$G$ 同理。于是含至少一份余项的配对满足
$$
                |\nu_n(D A_x B_y)|\le C_\epsilon R^{-9/2+\epsilon}.
                                                                    \tag{4}
$$
说明几何。两窗在同一侧且距空面有固定比例的间隔时，在宽 $R^{1-\delta}$ 作高阶平均，两窗四阶范数相乘给 $O(R^{-3(1-\delta)/2})$，再用半空间预测及撤平均。其余方向沿[互离点粗界 (6)](harmonic.md#互离点的粗界)的证明即可。该证明中同指数的乘积 $(dL)^{-b}$ 改为此处的 $R^{-b_1-b_2}$，$b_1,b_2$ 分别为两窗范数所给的 $1$ 或 $1/2$。初始带用两份二阶范数，换到同侧时各窗用固定的高阶范数，另得到 $R^{-3+\eta}$。遗漏弧占比、$\delta,\eta$ 可依 $\epsilon$ 任意小。固定窗占据的有限层从每段空带扣掉，仍有相同的比例间隔。带内插入固定窗时可视为首末层之间加有界读数的条件转移，$L^p$ 估计用条件 Jensen 及读数的相应高阶范数，原来的横移插值未动窗内相对位置。

两枚一次项的配对由[严格零场横向双腿 (1)](transport.md#结论)给出，异轴严格为零。与 (4) 合用得 (2) 第二式。最后在
$$
    \nu_n(D F_x G_y)=u_G(n)\nu_n(D F_x)+u_F(n)\nu_n(D G_y)
                                      +\nu_n(D [F_x]_n [G_y]_n)
$$
中对 $n$ 积分，两次球面分部即得 (1)。单枚自旋沿所有坐标求和时 $\sum_a\mathcal I(s_0^a,s_0^a)=(N-1)m^2$，与[真实点积](transport.md#结论)一致。

## 两个直接读数

取单位内轴 $X$，设 $a=\nu_T(T_0^2-Y_0^2)>0$，$Y$ 是任意单位横轴。正性和 $a\ge m^4$ 见[二阶方向校正 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md#三体极限中的条件)。则
$$
  u_{X_0^2}(n)=1/N+a((X\cdot n)^2-1/N),\qquad
  \mathcal I(X_0^2,X_0^2)=\frac{4(N-1)}{N(N+2)}a^2 .
$$
因此可仅看一根轴的平方。也可仅看符号 $F=\operatorname{sign}X_0$。其球谐一次分量为 $N m c_N(X\cdot n)$，$c_N=\int|X\cdot n|\,dn>0$。实则在 $dn\,\nu_n(ds)$ 中给定 $s_0$ 时 $n$ 的均值必为 $m s_0$，由共同旋转及 $\nu_n s_0=m n$ 得到。于是
$$
                 \mathcal I(F,F)\ge N(N-1)m^2 c_N^2 .
$$
以下[符号和开边检验](cluster.md)将这个符号读数用于真实键的温度方向。
