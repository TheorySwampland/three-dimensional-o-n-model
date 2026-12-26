# 两枚同号标签取等时的整星替换

**研究推导，待复核。** 用[任意分量的球面锥定理](../../../ising-to-o-n/work/continuity/cone-source.md)中单球面逼近的各个二次因子，分别作径向和线性扰动。下文把一个给定参数处的等号传到单星的所有尺度。应用见[过点的严格亏量](deficit.md)。

## 陈述

固定 $N\ge3$。在一列有限铁磁球面图上取非负实场 $h_x X_x$，$X,Y$ 是两根正交轴，$\zeta=X+\mathrm iY$。取两点 $j,k$，允许重合，记 $m_b=\langle X_b\rangle$，假设 $m_jm_k>0$。另取点 $l\notin\{j,k\}$，假设
$$
          0<c\le h_l\le C,\qquad
          0<c\le A:=\sum_{u\sim l}J_{lu}\le C .
$$
令 $\langle\cdot\rangle_t$ 把 $l$ 的整星及 $h_l$ 同乘 $t\ge0$，未标 $t$ 时是原值一。记
$$
       U=\zeta_j/m_j-1,\qquad V=\zeta_k/m_k-1,\qquad R=UV .
$$
分母始终用原图。若
$$
             \langle R\rangle\longrightarrow0,
$$
则对于每个固定 $t\ge0$，
$$
 \boxed{\qquad
  \langle R\rangle_t,\quad
  \langle R\zeta_l\rangle_t,\quad
  \langle R\bar\zeta_l\rangle_t
                  \ \longrightarrow\ 0 .
             \qquad}                                                 \tag{1}
$$
图外部可任意变化，$m_j,m_k$ 可以同时趋零。结论没有说改后两处的磁化还等于原值，该步需要额外论证。

## 控制允许的插入

对 $W=1,U,V,R$，把 $l$ 暂时拿掉，置
$$
 H=h_l e_X+\sum_{u\sim l}J_{lu}s_u,\qquad z=H\cdot H,\qquad
 L_W[P]=\frac1Z\int W P(H)e^{\text{余图作用}}\prod_{u\ne l}ds_u .
$$
$Z$ 为原图配分。记 $\alpha=N/2$，
$$
 F(z)=\sum_{a\ge0}\frac{z^a}{4^a a!(\alpha)_a},\qquad
 F_0=F,\qquad F_1=2 F' .
$$
选 $v=e_X\pm\mathrm i e_Y$，置 $H_v=v\cdot H$。原图 $l$ 处的积分为 $F(z)$，若多插一枚 $v\cdot s_l$ 则为 $H_v F_1(z)$。有一致的常数 $B$ 使
$$
             |L_W[H_v^p z^a]|\le B^{a+1},
                \qquad p=0,1,\quad a\ge0.                           \tag{2}
$$

确实只需考虑从 $j,k$ 选至多两枚 $\zeta$ 标签的单项，除以被选各端的 $m_b$。未归一分子在星伸缩 $t$ 中的系数非负，这是球面实配对展开。原来的分子再除以 $Z$ 和这些 $m_b$ 后至多一，由同号 Rayleigh 不等式。按[星占用 (2)](../doubling/occupancy.md#正交钉点的带源图)，按该分子加权的星腿数受 $4+2B(1,A+h_l)$ 随机支配，此处右边用所引页的记号。因此系数的总质量有界，$n$ 次系数至多 $C_1^{n+1}/n!$。若在 $l$ 另插一枚 $v\cdot s_l$，把它改成一枚指定的 $X$ 场腿。任何非零收缩至多损失因子二，反向指定该场腿至多付星腿数再除以 $h_l$。因此系数仍有同一形式的界。此处变换只用 $h_l$ 的正下界，两种 $v$ 均适用。对照 $H_v^p t^p F_p(t^2z)$ 的 $2a+p$ 次系数即得 (2)。同理在 $l$ 插入固定枚数的 $\zeta_l,\bar\zeta_l$ 时，归一分子作为 $t$ 的整函数在复紧集上一致有界。

## 二次因子

沿任意子列再取子列，使 $A$ 及 (2) 的全部矩收敛。记极限仍为 $A,L_W$。对下文的径向或一次插入，用 (2) 按级数理解。原图给出
$$
       L_1[F]=1,\qquad L_U[F]=L_V[F]=L_R[F]=0.                     \tag{3}
$$

$F$ 有无限多个互异负零点 $-1/\rho$，其中 $\rho>0$ 趋零。确实[单点逼近](../../../ising-to-o-n/work/continuity/cone-source.md#单点逼近)给出负实根多项式的紧集一致极限，而 $F$ 为阶至多 $1/2$ 的非多项式整函数，Hadamard 分解排除只有有限多个零点。因而 $F/(1+\rho z)$ 有非负 Taylor 系数，且逐项不超过 $F$。

把 $Y$ 取为锥定理中的时间轴，$H_Y=-\mathrm i x_0$，其余分量不变。对上面任一 $\rho$，可以将单点 $F$ 换成
$$
   P=F+\delta\,\frac{F}{1+\rho z}\,Q,\qquad
          Q=z\ \text{或}\ H_v ,
$$
其中实数 $\delta$ 在零的某个双侧邻域。第一种是改一枚二次因子的正系数，第二种把这枚因子的自变量 $H$ 平移 $\delta v/(2\rho)$，因 $v\cdot v=0$ 正好只有线性变化。它在上述实坐标中是实平移。在多项式逼近时取趋向目标零点的一枚零点作同样替换，对齐次化变量 $s$ 将平移量乘以 $s$。于是仍有锥稳定性。

对替换后的图，读出的单点函数是
$$
              T P=\exp(A\Delta_H/2)P ,
$$
这里 $\Delta_H$ 是普通欧氏 Laplace 算子。确实[锥定理的一条边](../../../ising-to-o-n/work/continuity/cone-source.md#一条边)在两端各加本点的半份平方项。其它点的平方项只是共同常数，而 $l$ 处的平方项合成 $T$，必须保留。与其它点的交叉项平移自变量至上面的 $H$。多项式极限成立，因为去掉一枚因子的径向系数受原 $F$ 支配，再乘固定次数多项式后，任意阶实偏导在给定紧集上的界至多比原单球面绝对级数界多一个导数阶数的固定次幂。故边算子级数仍绝对可控。由 (2) 也可以传至图列极限，下节给出相应的积分表示。

在实基点上沿 $j,k$ 两枚同向闭锥导数用[实稳定二阶不等式](../disorder/stable.md#实稳定多项式的两个局部界)，得到
$$
          L_U[TP] L_V[TP] - L_R[TP] L_1[TP]\ \ge0 .
$$
这里插入 $\zeta$ 取的是同一个过去锥方向，两次符号抵消。中心化只减去了常数。$\delta=0$ 时 $TF=e^{A/2}F$，故由 (3) 取等。对 $\delta$ 求一次导数，两种扰动都给出
$$
            L_R\!\left[T\left(Q\frac{F}{1+\rho z}\right)\right]=0 .
$$
用 $F-F/(1+\rho z)=\rho zF/(1+\rho z)$，可将第一种 $Q$ 改为一。因此
$$
  L_R\!\left[T\left(H_v^p\frac{F}{1+\rho z}\right)\right]=0,
                  \quad p=0,1 .                                      \tag{4}
$$

## 实半轴上的矩

为说明 (4) 可以传到任意指定星尺度，取 $r=|y|$，记 $\gamma_A$ 为协方差 $AI_N$ 的中心高斯分布的半径律。直接在高斯卷积中积掉方向得
$$
 T\big(H_v^p f(z)\big)
     =\int_0^\infty f(r^2)e^{-z/(2A)}
            (r^2/A)^p H_v^p F_p(r^2 z/A^2)\,d\gamma_A(r) .
$$
由 (2)，对右边除 $f,\gamma_A$ 外的函数作用 $L_R$，绝对值至多 $C_2(1+r^2)e^{C_2r}$。这是把 $z$ 的级数逐项取模后代入 $B$ 得到的，图列上同样成立。这说明固定 $\rho$ 或固定 $t$ 时，可将 $L_W$ 移入积分并通过子列极限，包括上面的 $Q=z$ 情形。

对每个 $p,v$，在此表示中施加 $L_R$，乘 $F(r^2)$ 并按 $u=r^2$ 推前，所得有限符号测度 $\nu$ 在正半轴有某个正指数矩。式 (4) 说
$$
      \int\frac{d\nu(u)}{1+\rho u}=0
$$
对趋于零的一列 $\rho>0$ 成立。先取极限得零次矩为零，再逐次用有限几何级数，除以 $\rho$ 的相应幂并取极限，所有矩都为零。正指数矩给 $\nu=0$。由于 $F(u)>0$，上面的积分式对 $f(u)=F_p(t^2u)$ 也给零。$H_v^p F_p(t^2z)$ 是固定半径 $t$ 的单球面积分去掉 $t^p$，故为 $\Delta_H$ 的本征值 $t^2$ 的本征函数，$T$ 只乘 $e^{At^2/2}$。于是
$$
            L_R[H_v^p t^p F_p(t^2z)]=0 .
$$
改后配分与原配分之比由有界局部作用两侧控制。回到实际期望并用子列任意性，证明 (1)。
