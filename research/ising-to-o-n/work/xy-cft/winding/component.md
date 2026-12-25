# 强端角响应在振幅中的比例

**研究推导，待复核。** 在任意有限铁磁 XY 图取一组非负同向外场 $h_i$。以场方向和垂直方向为轴，写自旋为 $(X_i,Y_i)$，$K_{ij}=\langle Y_iY_j\rangle$。转动坐标轴，使正向场成为两条新轴的角平分线。只读一个分量的平方等价于读
$$
  q_i=2X_iY_i,\qquad
  (X_i,Y_i)=\tfrac1{\sqrt2}(a_i\sigma_i+b_i\tau_i,
                       b_i\tau_i-a_i\sigma_i),\quad
     a_i=\cos t_i,\quad b_i=\sin t_i,\quad0\le t_i\le\pi/2 .
$$
确实 $q_i=b_i^2-a_i^2$。任取顶点集 $A$，写 $P_A$ 为给定 $(q_i)_{i\in A}$ 后的条件期望。取 $D$ 为最大加权度，不含外场。

## 有限图不等式

有只依赖 $D$ 的 $c,C>0$ 使得若 $i\in A$，则对一切 $j$ 有
$$
 \boxed{\quad
  \max\{c\min(1,h_i^2),\ 1-C/(1+h_i)\}\,K_{ij}
      \le \langle(P_A Y_i)(P_A Y_j)\rangle\le K_{ij}.
       \quad}                                                        \tag{1}
$$
甚至只在 $i$ 读一枚 $q_i$ 也可。这里没有说从给定的 $i$ 同时读出另一点 $j$ 的磁化。

给定全部 $t$ 后，两个符号系统为独立铁磁 Ising，第一色耦合 $J_{ij}a_i a_j$、场 $h_i a_i/\sqrt2$，第二色把 $a$ 换成 $b$。相应的均值记为 $M_i,N_i$。整张 $t$ 的密度满足 FKG 格条件，给定部分坐标后的密度也满足，并对给出的坐标单调回归。见[两套符号的偏导](../../continuity/scalar-variance/field.md)。因此
$$
     m_i(t)=\mathbb E[Y_i\mid t]=(b_iN_i-a_i M_i)/\sqrt2
$$
单调递增。两色条件截断二点非负，故 $\operatorname{Cov}(Y_i,Y_j\mid t)\ge0$，再用 $m_i,m_j$ 的单调性，即得 (1) 上界。更一般地，$\langle(P_A Y_i)(P_A Y_j)\rangle$ 在 $A$ 加大时单调增加，对任意 $i,j$ 都成立。

沿 $t_i$ 求导，给定振幅的两个符号均值仅保留各自单点场作下界，得
$$
  \partial_{t_i}m_i\ge
    [a_i\tanh(h_i b_i/\sqrt2)+b_i\tanh(h_i a_i/\sqrt2)]/\sqrt2
         \ge \tfrac12\tanh(h_i/2)\partial_{t_i}q_i .
$$
后一步因 $x\mapsto\tanh(c\sqrt x)/\sqrt x$ 凸。在 $z>0$，$\tanh z/z=\int_0^1\operatorname{sech}^2(uz)\,du$。每个被积函数对 $z^2$ 凸，因为两次求导的符号由 $\tanh w-w+3w\tanh^2 w\ge0$ 决定，$w=uz$，且 $w-\tanh w\le w\tanh^2w$。对 $a_i^2,b_i^2$ 用 Jensen 即得。于是 $m_i-\tfrac12\tanh(h_i/2)q_i$ 仍沿所有坐标递增。条件回归及正关联给
$$
  \langle(P_A Y_i)(P_A Y_j)\rangle\ge
      \tfrac12\tanh(h_i/2)\langle q_iY_j\rangle
        =\tanh(h_i/2)\langle X_iY_iY_j\rangle.                       \tag{2}
$$

## 同点三腿的下界

现在回到原来的 $X,Y$ 坐标。与[端层碰撞中的上界](../../ising-ii/force.md#有限场逼近全固定的相对误差)配合，有
$$
   \frac{\langle X_iY_iY_j\rangle}{K_{ij}}
        \ge\max\{c\min(1,h_i),\ 1-C/(1+h_i)\},                       \tag{3}
$$
只在 $K_{ij}>0$ 时取比。

先给定全部 $|X|$。两组符号独立，$X_i$ 条件均值至少是 $|X_i|\tanh(h_i|X_i|)$，而 $\mathbb E[Y_iY_j\mid |X|]\ge0$。下面说明按后一读数倾斜时，单点 $x=|X_i|$ 的密度与
$$
         \sqrt{1-x^2}\,\cosh(h_i x)\,dx,\qquad 0\le x\le1,            \tag{4}
$$
在分别归一后之比有只依赖 $D$ 的双边界。只须在其余 $|X|$ 固定时证明。第一色符号在 $i$ 处求和，给出 $\cosh(x(h_i+P))$，$|P|\le D$，故与 $\cosh(h_i x)$ 可比。

第二色为零场。写 $r=\sqrt{1-x^2}$，$B=\sum_k J_{ik}Y_k$。若 $j=i$，对 $i$ 求和得到 $r^2\cosh(rB)$。否则得到 $rY_j\sinh(rB)$。在余图第二色零场律中，
$$
    r^2\mathbb E^{(i)}[Y_j B]
        \le r\mathbb E^{(i)}[Y_j\sinh(rB)]
        \le C_D r^2\mathbb E^{(i)}[Y_j B].
$$
在余图的 FK 开边下，写 $B=\sum_C b_C\epsilon_C$，$b_C\ge0$ 且总和至多 $D$，$\epsilon_C$ 为独立公平号。若 $j$ 所在分量为 $C_*$，则条件下的中间项为 $r|Y_j|\sinh(r b_{C_*})\prod_{C\ne C_*}\cosh(r b_C)$，两端的比较量为 $r^2|Y_j| b_{C_*}$。这也处理零系数。再乘先验密度 $2/(\pi r)$ 得 (4)。

由 (4)，$x\ge1/2$ 的概率有统一正下界。且 $\mathbb E(1-x)\le C_D/(1+h_i)$，因 $h_i\ge1$ 时置 $u=h_i(1-x)$，去掉共同因子后权与 $u^{1/2}e^{-u}du$ 在 $[0,h_i]$ 可比。用 $x[1-\tanh(h_i x)]\le C/(1+h_i)$ 得 (3)，代入 (2) 即证 (1)。

## 两组端场

取 $u,v\ge0$，$h=u+v$，$F=\sum_i u_iY_i$、$G=\sum_i v_iY_i$，$T=u^{\mathsf T}Kv$。若 $A$ 含 $u$ 的支撑且其上 $u_i\ge b>0$，则
$$
     0\le T-\mathbb E[(P_A F)(P_A G)]
                 \le \min\{1-c\min(1,b^2), C/(1+b)\}\,T.
$$
标准柱删去固定端层后有 $b=\beta$。也可以把两整层的场都升到 $b\to\infty$。由[端场比较](../../ising-ii/force.md)在两端各用一次，所测振幅投影趋于直接固定两层时的角曲率，误差相对量 $O_D(1/b)$，与尺寸一致。

此处允许观测支撑贴着源。若仅给出远离两源的中层振幅，(2) 中的 $q_i$ 不再是所给信息，上述比较并不证明中层保留同一比例。
