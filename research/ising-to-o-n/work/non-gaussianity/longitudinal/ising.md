# 一维块的真实增场就是时间衰减

**研究推导，待复核。** 在[中心矩保持](retain.md)的条件下令 $A$ 为一维块，$B$ 是任意其余 $N-1$ 维。$N\ge3$，两块的同向场强 $t_A,t_B$ 均趋于无穷，先送热力学和格距。沿用该文 $f,g,p,W_g,R,K_r$ 的记号，$0\le g\le C f$。给定 $r$ 后的 $A$ 图就是带实际半径的铁磁 Ising。对每个固定 $u\ge0$，
$$
    \boxed{\quad
       \log R(u)+uW_g\longrightarrow0,\qquad
                    R(u)-e^{-uW_g}\longrightarrow0
         \quad\text{在 }d\mathbb M\text{ 下依测度}.\quad}             \tag{1}
$$
第二项还在每个固定有限次范数都成立。可在 $u$ 的任意固定紧区间取上确界。这是关于**相同振幅及整条路径**的密度比；对另一块的维数不加限制。

## 真实参数下的均值

用[铁磁 Ising 的两侧比较 (1)](../../embedding/association/sandwich.md#两份不同场)。在初始平方半径 $r$ 的一维图上，从 $t_A f$ 沿非负 $t_A g$ 增场，普通磁窗 $X_g$ 的截断二点非负不增。实际半径只需同时乘进窗和耦合。故
$$
             0\le K_r(u)\le u^2 V_A(g;r)/2.                         \tag{2}
$$
同样，$m(f;r)$ 在这次增场中的变化绝对值至多
$$
         u t_A\operatorname{Cov}_{r,t_A f}(X_f,X_g)
                 \le\frac u{t_A}
                        \sqrt{V_A(f;r)V_A(g;r)} .
$$
沿 $r^+$ 读法，用原图振幅律平均，从而[变场均值 (4)](retain.md#两个边缘上的相同测试)第一式对真实的 $u$ 有
$$
          \int(1+uJ)R(u)\,d\mathbb M\to1,\qquad J=g(z)/f(z).
$$
第二式也对真实 $u$ 有 $\int(1+uJ)e^{-uW_g}d\mathbb M\to1$，用[大场下的势核公式](positive.md#结论)及
$(I+uG(g/p))p=G(f+ug)$。两式保留相同的真终端 $z$。

## 用两边缘消掉对数差

置 $D=D_A(g)$，
$$
       Z=\log R(u)+uW_g= u(W_g-D)+K_{r^-}(u)-K_{r^+}(u).
$$
按[给定振幅再开桥](sample.md#结论)，两种读法下 $(1+uJ)e^{-uW_g}$ 的未归一条件均值都趋于一。乘以 $K_r(u)$ 先截断再放开，用 (2) 和两份边缘下 $V_A$ 的高矩。结合[同一桥的磁化下降](drop.md#两份振幅)，得
$$
          \int(1+uJ)e^{-uW_g}Z\,d\mathbb M\to0 .
$$
因此
$$
    \int (1+uJ)e^{-uW_g}\big(e^Z-1-Z\big)d\mathbb M\to0 .
$$
$W_g$ 紧，括号严格非负且只在 $Z=0$ 取零，故 $Z$ 依测度趋零。这证明首式，无须把 $K_r$ 的原点级数求和到真实参数。

由 Ising Griffiths，增加平方半径时每一条正场磁化随之增加。因此 $\log R(u)$ 从零开始不增，$0<R(u)\le1$，遂得第二式各阶范数的结论。用有限网格、两份对数都单调及 $W_g$ 紧即可处理紧区间。

## 同一份图上的新场路径

例如给 $A$ 图的全部桥加乘子 $\exp[-L(w)]$，$w$ 是任意非负光滑紧支窗。用 (1) 和[保留振幅的抽样](sample.md#结论)，在按初始大场抽取的振幅律 $\mathbb P$ 下，
$$
   \int\left|\int e^{-L(w)}d\mu^{A,r,t_A(f+u g)}_{kl}
             -\langle k,G_{w+ug/(\alpha p)}l\rangle\right|
                                                        d\mathbb P\to0
$$
对 $0\le k,l\le C' f$ 成立。确实先按 $f,f$ 两端读旧场的桥，乘两份有界端窗比，换场只多乘 $R(u)$。此前可对未换场的路径使用任意一致有界的额外读数，而实际增场的误差仍趋零。这里新场只用于指定桥所在的一维图，没有重新抽取初始振幅。
