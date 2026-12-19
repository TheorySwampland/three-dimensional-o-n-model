# 横向四点中恰由命中产生的部分

取有限铁磁 XY 图，纵场 $b=u+v+w\ge0$，三个标签各自非负，可有重叠。记 $X_i=\cos\theta_i$，$Y_i=\sin\theta_i$，$Y_f=\sum_i f_iY_i$，$K(i,j)=\langle Y_iY_j\rangle$，$m_i=\langle X_i\rangle$。设
$$
 F=u^{\mathsf T}K v>0,\quad U=K u,\quad V=K v,\quad
 C_z=\operatorname{Cov}(Y_uY_v,Y_z^2),\qquad
 \mathcal J_z=-\partial_{w_z}F .
$$
按[标记开路](../lee/screen.md)的计数从 $u$ 到 $v$ 抽一条路径，归一化为概率。若顶点序列为 $x_0,\ldots,x_n$，置 $j_z=\#\{k:x_k=z\}$。两端均计入，一个零步路在其唯一顶点计一次。令 $p$ 为**整条路删减后**的参数，包括末次标记。$K_p,m_p$ 的普通边为 $p_i p_j J_{ij}$，场为 $p_i b_i$。

## 三个精确读数

对任意 $z$ 都有
$$
 \begin{aligned}
 C_z/F&=\mathbb E\left[1-p_z^2+p_z^2 K_p(z,z)-K(z,z)\right],\\
 \mathcal J_z/F&=m_z-\mathbb E[p_z m_{p,z}],\\
 D_z/F&:=\mathbb E[K_p(z,z)-K(z,z)]
     =\tfrac12\mathbb E[\langle\cos(2\theta_z)\rangle-
                           \langle\cos(2\theta_z)\rangle_p]\ge0 .
 \end{aligned}                                                         \tag{1}
$$
$D_z$ 包括从未命中 $z$ 的路也会引起的二荷响应变化。相减后写 $L_z=C_z-D_z$。若 $b_z+\sum_i J_{zi}\le B$，则
$$
 \boxed{\quad c_B F\Pr(j_z\ge1)\le L_z\le C_B F\Pr(j_z\ge1).\quad}      \tag{2}
$$
特别地，$C_z$ 本身也给命中质量的上界。只有 $L_z$ 自动去掉了未命中造成的贡献。

**证明。** 用实分量的内积展开，每点 $2k$ 条腿的指定配对系数为 $1/(2^k k!)$。闭圈求颜色给二，其余开路给两端内积。标记 $Y_u,Y_v$ 两腿时它们必须互连，其余端都沿 $X$。给定路和剩余配对，$z$ 处有 $j=j_z$ 对属于此路，另有 $k$ 对属于余图。局部系数可写为
$$
 \frac1{2^{j+k}(j+k)!}
 =\frac{2^{-j}}{2^k k!}\int t^k\,d\lambda_j(t),\qquad
 d\lambda_j(t)=\frac{(1-t)^{j-1}}{(j-1)!}\,dt\quad(j\ge1),\quad
 \lambda_0=\delta_1.
$$
$t=p_z^2$，余图每条半边及源腿得 $p_z$。在所有点取此表示，对余图求和，得到给定几何路的标记律正比于
$$
 Z_p\prod_y d\lambda_{j_y}(p_y^2).
$$
这也是逐次削弱的末态律，见[单点删减 (3)](deletion.md)的证明。

插入一条或两条 $X_z$ 腿时，$Y_u,Y_v$ 仍须互连。故
$$
 \langle Y_uY_v X_z^k\rangle/F=\mathbb E[p_z^k\langle X_z^k\rangle_p],
 \qquad k=1,2 .
$$
用 $Y_z^2=1-X_z^2$ 和纵场微分得 (1)。其中 $D_z$ 非负，因为将纵场接到公共幽灵点 $g$ 后，$\cos(2\theta_z)$ 对应 $\cos(2\theta_z-2\theta_g)$，Ginibre 给出增边单调。又
$$
 \frac{L_z}F=\mathbb E[(1-p_z^2)(1-K_p(z,z))],
 \qquad \frac12\le1-K_p(z,z)\le1.                                     \tag{3}
$$
若直接插入两条有编号的 $Y_z$ 腿，$Y_u,Y_v$ 互连部分是 $\mathbb E[p_z^2 K_p(z,z)]$。另外两种配对共给 $\mathbb E[1-p_z^2]$。事实上，将两条分开的路接回，在指定的一次访问处按两种次序切开便是逆操作。若 $z$ 原来还有 $k$ 对不在路上，交叉部分的系数比为 $2j/[2(j+k+1)]$，恰等于 $t^k d\lambda_j(t)$ 归一化后 $1-t$ 的均值。

当 $j=0$ 时 $p_z=1$。当 $j\ge1$，固定几何路和其它标记，只改变 $p_z$ 使 $Z_p$ 至多相差 $e^{2B}$ 倍。归一化 $\lambda_j$ 下 $1-t$ 均值为 $j/(j+1)\ge1/2$。因此 (2) 成立，常数可取 $e^{-2B}/4$ 和一。这个结论控制命中事件，未把重访次数当成独立命中。

## 两个指定配对终点

还有一个不用条件余图的读法。令 $e_z$ 为 $z$ 处的单位向量。在原实配对展开中额外添两条有编号的腿，都取复向量 $(1,\mathrm i)$。两腿互配的贡献为零，因为这里取双线性内积。其余非零项中，它们各接到一条普通纵场腿，内积因子恰为一。第一条所接纵场腿的强度按 $f$ 读，第二条按 $g$ 读，定义这些项除以原配分后的总权为 $\mathcal B_z(f,g)$。其中 $0\le f,g\le b$，选到的两条场腿要求为不同副本。此量是非负系数的对称双线性型。

直接有
$$
 \begin{aligned}
 \mathcal B_z(b,b)&=\langle\cos(2\theta_z)\rangle,\\
 \mathcal B_z(f,b)&=\langle Y_z X_z Y_f\rangle
       =m_z(Kf)_z+\partial_{b_z}(Kf)_z,\\
 2\mathcal B_z(u,v)&=F\mathbb E(1-p_z^2),\qquad
 \mathcal B_z(u,v)\le L_z\le2\mathcal B_z(u,v).
 \end{aligned}                                                        \tag{3a}
$$
在微分中保持 $f$ 固定。第一式来自两条复腿的定义和角反射。第二式把第一条根腿和它所接的场腿改为 $Y$，另一根腿改为 $X$，这两条 $Y$ 腿必须互配。标记一条场腿时指数级数的选择数消去对应阶乘，恰产生 $Y_f$ 插入。第三式把两条根腿及两条指定终点腿全改为 $Y$，保留指定的互配次序。对两种次序求和就是 (3) 证明中的交叉项。这里没有重复计数来自同一点的两个不同副本。

由横向核随场下降，$\mathcal B_z(f,b)\le m_z(Kf)_z$。因此已有
$$
 L_z\le2\min\big\{\langle\cos(2\theta_z)\rangle,\ m_z U_z,\ m_z V_z\big\}.
$$
相应地，下文的修正估计可理解为只对前往两个不同硬端的指定配对求上界。这个表述不需要假定两次配对条件独立。

## 为什么需要减去背景

在两个点 $x,z$ 各加正纵场 $h_x,h_z$，只用一条边 $J$，取 $u,v$ 两个单位向量都在 $x$（例如 $h_x=2$）。独立点处
$$
 \left.\partial_J\operatorname{Cov}(Y_x^2,Y_z^2)\right|_{J=0}
   =\operatorname{Cov}_{h_x}(Y_x^2,X_x)
    \operatorname{Cov}_{h_z}(Y_z^2,X_z)>0 .
$$
正弦项因奇性消失。两个因子都是单点 $\langle Y^2\rangle_t=I_1(t)/(t I_0(t))$ 的导数，对 $t>0$ 严格负，由 $I_0$ 的 [Bessel 乘积](../lee/response.md) 即知。另一方面 $K(x,z)^2=O(J^2)$。所以一般正场下 $C_z\le C U_z V_z$ 连允许任意固定倍数也不成立。这里从 $x$ 回到 $x$ 且访问 $z$ 至少用两次边，(2) 中的 $L_z$ 只有 $O(J^2)$。反例的一阶项全出自 $D_z$。

## 修正估计会怎样改变临界幂

以下给出一个**尚未证明**的充分条件，并保留可求和的误差。取三维最近邻 XY 的 $\beta_\chi$，$T=\mathcal T_R$ 是原自由侧壁柱的纪录，长度 $2R+2$，横截面 $[-4R,4R]^2$，两端全固定。采用[同档访问](congestion.md)的环带 $D$、内外固定端场 $u,v$、中段 $I\subset D_*$。令 $w=t\mathbf1_{D_*}$，上文各量以下标或括号标明场值 $t$。假定[二阶矩体积](frequency.md) $Q$ 在零附近有界，取 $1/2<\alpha<1$ 使全格自由零场点积 $G(x)\le C(1+|x|_\infty)^{\alpha-2}$。写
$$
 \theta=2-1/\alpha,\quad b_*=R/(aT),\quad h M(h)=b_*^{-3},\quad
 \chi=M(h)/h,\quad Y=\chi/b_* .
$$
$a>0$ 是固定的充分小常数，$M$ 取全格自由极限的纵场磁化。若对每个充分大的纪录及 $h/2\le t\le h$ 有
$$
 \boxed{\qquad
 \sum_{z\in I} L_z(t)\le C\sum_{z\in I} U_z(t)V_z(t)
            +C M(h)^2\sum_{z\in D_*}\mathcal J_z(t),
 \qquad}                                                             \tag{4}
$$
则
$$
 \boxed{\qquad
 T^{3+\alpha+1/\theta}\le C(\log(2R))^{C_\alpha}R^\alpha .
 \qquad}                                                             \tag{5}
$$
在 (4) 中可将第一项的范围扩大到离 $I$ 有界格距的邻域，也可让两个因子相差有界格距。还可将 (4) 换成只对 $t$ 积分后的不等式。

为证条件推论，先固定 $a$ 再让纪录半径趋大。由[同档访问 (4)](congestion.md)及其证明，$b_*$ 按正幂趋大，且
$$
 cT^3\le Y\le C b_*^\alpha,\qquad
 M(h)^2=Y/b_*^2\le C b_*^{\alpha-2}.
$$
在整个场区间，$R\rho(t)\le R\rho(h)\le c_0T$，因此 $F(t)\ge cT$，并由[固定盒两次缩小](budget.md)得 $U_z(t)+V_z(t)\le C T/(hR^3)$ 于 $I$ 及所述邻域。又 $F(0)-F(h)\le CT$，见[硬端比较](enhancement.md)，且 $-F'(t)=\sum_{z\in D_*}\mathcal J_z(t)\ge0$。按 (4) 对 $t$ 积分再取一点，可以选定某个 $t\in[h/2,h]$，使
$$
 \frac1{R F(t)}\sum_{z\in I}L_z(t)
 \le C\left[\frac{T}{h^2 R^4}+\frac{M(h)^2}{hR}\right]
 \le C\left[\frac{Y}{T^3}+\frac{Y M(h)}T\right].                      \tag{6}
$$

令 $N=\sum_{z\in I}j_z$。由 (2) 和 Markov，不同访问点数以高概率至多为 (6) 右边乘 $CR$。最大重访次数以高概率至多为 $C\log(2R)$。确实，固定 $z\in I$，入射普通边加倍，因两个端场都不在 $z$，每条路的显式边因子乘 $4^{j_z}$。分子、分母的配分比变化均在固定倍数内，新图的 $F$ 至多为 $\|u\|_1\|v\|_1\le CR^4$。于是 $\mathbb E4^{j_z}\le CR^4/F(t)$，对 $z$ 作并集估计即可。故
$$
 N/R\le C\log(2R)\left[Y/T^3+Y M(h)/T\right] .                        \tag{7}
$$

在该场值用[同档访问 (7)](congestion.md)的证明。具体地，平面和初值仍取 $s=\lfloor c b_*\rfloor$，只用 $M(t)\le M(h)$ 及 $W\le C M(h)$ 吸收误差。所有 $1/(tR)$ 因子至多加倍。将实际 $U_n(v)$ 按 $A\le U_n(v)<2A$ 分档，档内次数为 $N_A$，$S_A=A/(tR)\le C Y/T$。以高概率有
$$
 Y\le C\log^2(2R)\sum_A S_A(N_A/R)^\theta
   \le C\log^2(2R)(Y/T)(N/R)^\theta .
$$
这里 $S_A$ 是二进级数。取各事件的失效概率之和小于一，即可与 (7) 同时使用。因而
$$
 T^{1/\theta}\le C(\log(2R))^{C_\alpha}
 \left[\frac{b_*^\alpha}{T^3}
       +\frac{b_*^{(3\alpha-2)/2}}{T}\right].
$$
若第一项占优，直接代入 $b_*=R/(aT)$ 即得 (5)。若第二项占优，用
$$
 \frac{3\alpha-2}{2(1+1/\theta)}\le\frac{\alpha}{3+1/\theta},
$$
当 $3\alpha\le2$ 时直接得到对数幂上界。两种情况均足够。小的纪录值只需调整常数。

式 (1)–(3) 是有限图恒等式和估计，不需要临界性。(5) 的临界输入是全格点态幂及纪录处正场的两尺度比较。还缺 (4)，一般纵场的四点协方差不能直接代替其中的 $L_z$。
