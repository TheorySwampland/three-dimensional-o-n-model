# 直接分部估计时间轴试轨道

**研究推导，待复核。** 对[复时间试轨道](../modular/axis.md)给出只用一次能量谱的累积上界、无需其密度的证明。它允许奇异能量谱。取 $1<q<2$，$\Delta=q/2$，$0<\epsilon<\min(q,2-q)$。设 $\sigma$ 为 $[0,\infty)$ 上的正测度，
$$
         \sigma([0,r])\le C(r^{q-\epsilon}+r^{q+\epsilon})
                              \qquad(r>0).                         \tag{1}
$$
若 $\int e^{-rE}d\sigma(E)=r^{-q+o(1)}$ 在两端成立，则 (1) 由直接截断得到。实际轴上二点谱以及乘任一模至多一的空间涂抹因子的平方后均可这样控制。

## 闭带上的逐点界

用[试轨道的记号](../modular/axis.md#试轨道)。取 $A,B>R$，$g\in C_c^\infty((-R,R))$，$z=e^\zeta$，$0\le\Im\zeta\le\pi$，
$$
 \begin{aligned}
     m_z(u)&=\frac{(Bz+A)u+AB(z-1)}{(z-1)u+Az+B},\
     C_z&=\frac{Az+B}{A+B},\qquad D_z=\frac{z-1}{A+B},\
     M_z&=|C_z|+|D_z|,\qquad
     h=\frac{|z|}{M_z^2},\qquad d(u)=\frac{C_z+D_z u}{M_z},\qquad
     \theta=\Im\zeta .
 \end{aligned}
$$
则 $m'_z=e^{i\theta}h d^{-2}$，且在开带 $\Im m_z(u)>0$。对 $E>0$ 记
$$
             x(\zeta,E)=e^{i\Delta\theta} h^\Delta
                          \int g(u)d(u)^{-q} e^{iE m_z(u)}du .       \tag{2}
$$
复幂取 $\arg d\in[0,\pi]$，在上边遇到极点时按开带极限定义。对任意整数 $N\ge2$，
$$
  |x(\zeta,E)|\le C_{g,N} h^\Delta
        \begin{cases}
                (Eh)^{1-q}, &0<Eh\le1,\\
                (Eh)^{-N},  &Eh\ge1 .
        \end{cases}                                                 \tag{3}
$$
常数与 $A,B,z,E$ 均无关。

**证明。** 先在开带。设 $\lambda=Eh$。对被积函数中除指数外的因子 $v$，分部一次相当于作用
$$
          v\longmapsto -\frac{(d^2 v)'}{i\lambda e^{i\theta}}.
$$
每次分部后 $d$ 的幂至少增一，系数只含 $g$ 的导数、常数及模至多一的 $d'$ 的幂。故分部 $N$ 次后，所有幂至少是 $N-q>0$，在支撑上均匀有界，而指数的模至多一。这给大 $\lambda$ 界。固定 $E>0$ 让 $\zeta$ 到达闭带任一点，两次分部后的被积函数除至多一个实点外逐点收敛，局部一致有界。故 (2) 在上边亦有连续极限。

证小 $\lambda$ 界。若 $|d'|\le 1/(2+2R)$，则在支撑上 $|d|\ge1/2$，直接成立。否则
$$
          |\{u\in[-R,R]:|d(u)|\le s\}|\le C_R s
$$
由线性得出。在 $|d|\ge\lambda$ 按二进带粗积分 $|d|^{-q}$，结果为 $O(\lambda^{1-q})$。取光滑截断 $\chi(|d|/\lambda)$，在 $[0,1]$ 上为一，在 $[2,\infty)$ 上为零。其余近极点部分分部一次，绝对值至多
$$
     \frac C\lambda\int_{|d|\le2\lambda}
         \big(|d|^{1-q}+(1+\lambda^{-1})|d|^{2-q}\big)du
                   \le C'\lambda^{1-q}.
$$
最后一步对第一项用 $1-q>-1$ 及上述长度界。传至上边即得 (3)。

## 任意能量谱的范数

按 $Eh\in[2^j,2^{j+1})$ 分段，在 (3) 平方后用 (1)。对 $j<0$ 只需求和 $2^{j(2-q\pm\epsilon)}$，对 $j\ge0$ 只需求和 $2^{j(q\pm\epsilon-2N)}$。于是
$$
          \|x(\zeta)\|_{L^2(d\sigma)}^2
                      \le C_{g,\epsilon}(h^\epsilon+h^{-\epsilon}). \tag{4}
$$
同一支配在任一紧子带段成立，因 $M_z>0$。结合逐点连续、开带全纯及 Morera 定理，给出闭带连续与开带向量值全纯。对固定 $A,B$，$h+h^{-1}\le C_{A,B}e^{|\Re\zeta|}$，故 (4) 可直接接[模形式带下界](../modular/strip.md)。两端指数只用于 (1)。特别地，(4) 对 $A,B$ 和相同累积上界下的一族变化谱都有统一常数，可用于[大双锥的边界极限](../modular/axis.md#大双锥的边界极限)。
