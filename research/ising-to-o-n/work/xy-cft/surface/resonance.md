# 任意荷在第一次线性处必须有精确的低能共振

**条件定理，研究推导待复核。** 取[整数荷的共形磁场](../convex.md)，$1/2<h<1$，$Z$ 为复荷一、维数 $h$ 的单位标量。设 $k\ge2$，相邻三个底层为单位标量初级态 $P,M,T$，各自单重，维数为

$$
 p=L_{k-1},\qquad m=L_k=p+d,\qquad t=L_{k+1}=m+d,
 \qquad d\ge h.
$$

要求 $\delta=L_{k-2}+m-2p>0$，即此处是从左边遇到的第一次线性等号，或任一段线性的左端。由[二阶行列式](determinant.md#谱底与第二个能量)有 $\delta\le1$。假设相邻的 $P Z\bar M$ 与 $M Z\bar T$ 系数分别为 $a,b>0$，端矩实。可参见[应力](atom.md)、[扭角或内部流](../pole/atom.md)与[单重性](simple.md)。

沿用[荷三的核及单边导数条件 (1)–(2)](../pole/spin.md)，将其中的 $Z,Y,T$ **端态**分别换成 $P,M,T$，普通磁腿仍为 $Z$。即令 $F_R(z,u)=\langle R;Z(z)\bar Z(u);R\rangle$，内端放 $R$，外端放共轭。另记 $H_+(z,u)=\langle P;Z(z)Z(u);T\rangle$ 和 $H_-(u,w)=\langle T;\bar Z(u)\bar Z(w);P\rangle$。置

$$
 \begin{aligned}
  K_u(z,w)={}&2F_M(z,u)F_M(u,w)-F_P(z,u)F_T(u,w)\\
             &-F_T(z,u)F_P(u,w)-H_+(z,u)H_-(u,w).
 \end{aligned}
$$

若在 $|u|=1,\ 0<|z|<1$ 上恒有

$$
                    K_u(z,z)=0,\qquad \nabla_1 K_u(z,z)=0,            \tag{1}
$$

则至少有以下一件事发生。**只看真正的本征态**，从上方贴近某能量的谱不算。下文的高度指能量减去该荷区谱底。

* 荷 $k$ 有高度恰为一的自旋一初级态，在 $PZ$ 的投影中可见。
* 两枚荷都是 $k$ 的正高度初级态，自旋相差一，高度和恰为一。
* 荷 $k+1,k-1$ 各一枚正高度初级态，高度和恰为一，荷 $k+1$ 的自旋恰多一。
* 荷 $k+2,k-2$ 各一枚初级态，能量和恰为 $2m+1$，荷 $k-2$ 的自旋恰多一。此时荷 $k-2$ 必为正高度，荷 $k+2$ 允许处于底层。

后三项中每一枚都必须在相邻的一个上述端态加一枚普通磁腿时可见。第二、三项的高度均严格小于一。第四项的两枚高度之和至多 $1-\delta$。由此，假定没有列出的精确共振就能在 (1) 的适用范围内逐荷排除等号。这比要求各荷低于一阶的谱只有底层弱。这里尚未在一般荷排除共振。

## 同一对导数的加权组合

取 $z=r n$，$c=n\cdot u$。在[磁腿的球谐谱展开](../pole/spin.md#同一低能量区间的两个导数)中用下表。$\lambda$ 指径向能量，$\nu$ 是所属函数中的 $r$ 次幂。

$$
 \begin{array}{c|c|c|c}
  &\text{函数}&\text{中间荷}&\nu\\\hline
 A&r^{h-d} F_M(z,u)&k+1&\lambda-t\\
 B&r^{h+d} F_M(u,z)&k-1&\lambda-p\\
 C&r^{h-d} F_P(z,u)&k&\lambda-m\\
 D&r^{h+d} F_T(u,z)&k&\lambda-m\\
 E&r^{h-d} F_T(z,u)&k+2&\lambda-t-d\\
 F&r^{h+d} F_P(u,z)&k-2&\lambda-p+d\\
 H&r^{h-d} H_+(z,u)=r^{h+d}H_-(u,z)&k&\lambda-m
 \end{array}
$$

所有 $\nu\ge0$，且 $F$ 中 $\nu\ge\delta$。各项为 Legendre 多项式 $P_\ell(c)$ 乘 $\int r^\nu\,d\mu_\ell(\nu)$ 之和，$P_\ell(1)=1$。除 $H$ 外测度非负，$H$ 用 $C,D$ 的两组向量作混合配对。(1) 使得

$$
          2(\partial A)B-(\partial C)D-(\partial E)F
                              -(\partial H)H=0                       \tag{2}
$$

对 $\partial=r\partial_r,\ \partial_c$ 同时成立。截取总次数 $\nu_{\rm left}+\nu_{\rm right}=1$ 的原子，由 Laplace 唯一性允许。各个有限能量带上只有有限种自旋，卷积在该原子只能由两份原子给出。可以有可数对贡献，各项的绝对和有限。

对径导式取 $P_1$ 系数，对角导式取 $\partial_c P_1$ 系数，后者按基底 $\partial_c P_\ell,\ \ell\ge1$ 展开。用第一式减去第二式的 $1-\delta$ 倍。若某项的左、右因子分别取自旋 $s,j$ 和次数 $\nu,1-\nu$，其总乘数为

$$
   g_{sj}\, w_s(\nu,j),\qquad
   g_{sj}=[P_1]\,P_s P_j,\qquad
   w_s(\nu,j)=\nu-(1-\delta)\,
                      \frac{s(s+1)-j(j+1)+2}{4}.                  \tag{3}
$$

事实上 $\partial_c P_\ell$ 在权 $1-c^2$ 下正交，故角导系数为 $\tfrac34\int_{-1}^1(1-c^2)P_s'P_j\,dc$。用 Legendre 方程分部积分，或在单位球面对 $\nabla P_s\cdot\nabla P_1$ 用乘积公式，可得 (3)。由 $cP_s$ 的三项递推，$g_{sj}$ 在 $|s-j|=1$ 时严格正，余者为零。特别，

$$
        j=s+1\ \Longrightarrow\ w_s=\nu+(1-\delta)s/2\ge0,
  \qquad
        s=j+1\ \Longrightarrow\ w_s=\nu-(1-\delta)(s+1)/2 .
                                                                    \tag{4}
$$

## 一级后裔有严格正余额

对于 $A,B,C,D,H$，次数零只有标量。若在 (2) 左因子取次数零，导数完全消失。右因子取次数零时，左因子只须看次数一自旋一，对应 $g_{10}=1,\ w_1(1,0)=\delta$。记下标 $0,1$ 分别表示这两种原子。假设第一种共振不出现，便有

$$
 \begin{gathered}
           B_0=a^2,\qquad D_0=b^2,\qquad H_0=ab,\\
           A_1\ge b^2\frac{(d+h)^2}{2t},\qquad
           C_1=a^2\frac{(d+h)^2}{2m},\qquad
           H_1=ab\frac{(d+h)(h-d)}{2m}.
 \end{gathered}
$$

这是[平移态的投影公式](../pole/spin.md#一级系数)。对 $H_1$，只需 $C$ 一侧没有额外的自旋一初级分量。于是这些项在 (2) 两式的组合中合计至少为

$$
 \begin{aligned}
   \delta(2A_1 B_0-C_1D_0-H_1H_0)
      &\ \ge\ \delta a^2b^2(d+h)
                        \left(\frac{d+h}{t}-\frac h m\right)\\
      &=\delta a^2b^2\frac{d(d+h)(m-h)}{tm}>0 .
 \end{aligned}                                                      \tag{5}
$$

为抵消 (5)，至少须另有一个严格负项。

* 对 $CD$ 或 $HH$，两侧次数都在 $(0,1)$ 内，只可能是初级态。由 (3) 得第二种共振。
* 对 $AB$，负权只能有 $s=j+1$，得第三种共振。事实上此时 $B$ 的次数至少 $\delta$，由[荷 $k-1$ 的谱隙](determinant.md#谱底与第二个能量)得到。
* 对带负号的 $EF$，因 $\nu\le1-\delta$，若 $s=j+1$ 则 $w_s\le0$，不能抵消。只余 $j=s+1$。两枚能量之和为 $t+d+p-d+1=2m+1$，故它们的高度之和为 $1-\delta-(L_{k+2}-2t+m)\le1-\delta$。更高自旋的一枚不能在底层，由[底层至多一维](simple.md)得知。这正是第四种共振。

若均不出现便与 (2) 矛盾。上述估计还给出了这些精确原子必须补足的最小总贡献 (5)，无需对任意连续能带引入清谱假设。
