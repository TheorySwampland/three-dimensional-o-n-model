# 给定平面表后的桥端配对涨落

**研究推导，待复核。** 在[旋转选择平面](lock.md)的三维临界设定中取偶周期磁化率端点的周期热力学极限。固定有限 $N\ge3$，W 和可积二荷纪录。以下按物理场取表，条件图上改变纵窗，不再改变表律。与[全竖边端点表](../largefield/list.md)不同，这里不打乱配对，既读一条场路的两端，也保留抽表的资料。

## 端点计数与条件协方差

沿用 $m=t_c$ 和 $g>0$ 的[条件图](lock.md#平面中仍有足够大的场)。这里 $m$ 是场强，$g$ 是主窗倍率。记当前表为 $a$，$\mathbb E^a$ 表在该平面上乘 $e^{m X^e_g}$ 归一后的期望，或由它得到的正桥展开。具体地，按[强场展开](../continuation/hidden/flow.md#图与记号)取全部场路，在原来的主窗 $f$ 上逐点再乘 $g$。该展开允许确定半径，无需重新归一，每条有编号的桥有剂量 $m^2/2$，总数的阶乘在分母。以 $i,j$ 记同一条桥的两端位置，$\sum_{ij}$ 在本页仅对实际抽出的桥求和，每条一次。窗在下标处均取格点采样值。

取固定实连续窗 $v,\phi$。记
$$
 \begin{gathered}
   S(v)=\frac1m\sum_{ij}(v_i+v_j),\qquad
   Z(\phi)=\frac2m\sum_{ij}\phi_i\phi_j,\qquad
   q=T_g(g\phi),\qquad d\pi_g=g\,d\pi,\\
   \mathbb E^a S(v)=\mathbb E^a X^e_{gv},\qquad
   \mathbb E^a Z(\phi)=m T^{(c)}_{R,g}(g\phi,g\phi).
 \end{gathered}
$$
最后两式为有限图精确等式，见下文。用 $\delta$ 表各减去这份条件均值。记 $C_g(q)$ 为[四次响应](jump.md#跳跃项)，因 $q=P(g\phi-(g-1)q)$ 符合该文要求。

在任一[条件压强](profile.md)的联合极限上，$\delta S(v),\delta Z(\phi)$ 给定表的极限是中心高斯，协方差为
$$
 \boxed{\quad
 \begin{aligned}
    \operatorname{Var}(\delta S(v))&=\int v^2\,d\pi_g,\\
    \operatorname{Cov}(\delta S(v),\delta Z(\phi))
        &=\int v(2\phi q-q^2)\,d\pi_g,\\
    \operatorname{Var}(\delta Z(\phi))
        &=2\langle g\phi^2,T_g(g\phi^2)\rangle_\pi-C_g(q)/3 .
 \end{aligned} \quad}                                                 \tag{1}
$$
具体地，条件律作为随机概率测度，连同全部固定阶条件矩和条件压强一起取分布极限，右端只通过 $C_g(q)$ 允许随机。可以同时取任意有限组 $S(v)$，此时第一式极化。这里只对一枚 $\phi$ 断言高斯性，不由单枚 $\phi$ 直接推出所有配对统计的联合高斯性。

## 两根腿的倾斜

固定实数 $z$。在每条桥的系数上乘
$$
       D_{ij}=(1+v_i/m)(1+v_j/m)+(2z/m)\phi_i\phi_j .
$$
只要 $m$ 充分大，这些因子全正，包括 $z<0$。由[实色配对](../../continuity/real-wick.md#被标记的一条路)，
$$
 \mathbb E^a\prod_{ij}D_{ij}
       =\mathbb E^a e^{X^e_{g v}+\sqrt{2mz}\,Y_{g\phi}}.             \tag{2}
$$
沿每条场路，两枚源向量的内积给出 $D_{ij}$，所有闭圈不变。负 $z$ 用纯虚平方根，恒等式由绝对展开保持。在 (2) 中对 $v$ 的倍数和 $z$ 各取一次导数即得两份均值。

以下沿条件压强几乎处处收敛的实现列推导，联合律的结论随之成立。可先把所有用到的固定有限窗和导数放到同一实现列。写
$$
   A=A_R^{(c)},\quad
   F(\phi)=\langle g\phi^2,T_g(g\phi^2)\rangle_\pi,\qquad
   D_*(\phi)=2\phi q-q^2 .
$$
按[条件展开 (3)](response.md#物理压强和逐表压强)的同一泰勒计算，这次以 $(g,0)$ 为基点，有
$$
  \log\mathbb E^a\prod D_{ij}
       -\mathbb E^a[S(v)+zZ(\phi)]
        \longrightarrow
        -z\int v q^2\,d\pi_g - z^2 C_g(q)/6 .                       \tag{3}
$$
这里用了[精确纵窗微分](lock.md#从负导数取等到全部预解式)及 $A_*(g,0)$ 的线性，故有限剂量的纵向方差趋零。

另一方面逐桥取对数得
$$
 \begin{aligned}
    \sum_{ij}\log D_{ij}
       &=S(v)+z Z(\phi)-M(v,z)+O(n/m^3),\\
    M(v,z)&=\frac1{m^2}\sum_{ij}
       \left[\frac{v_i^2+v_j^2}2+2z\phi_i\phi_j(v_i+v_j)
                                    +2 z^2\phi_i^2\phi_j^2\right].
 \end{aligned}                                                       \tag{4}
$$
$n$ 是桥总数。沿该实现列，$n/m^2$ 有全部固定强度的一致指数矩。确实乘 $e^{b n/m^2}$ 只将纵窗乘 $e^{b/(2m^2)}$，用 $A$ 在 $g$ 的导数界即可。由 (3)、(4) 和 Cauchy，$\delta S(v)+z\delta Z(\phi)$ 有全部固定强度的一致指数矩。具体地，先在 (4) 中以 $C n/m^2$ 控制非线性项的绝对值，要取参数 $b$ 的矩时，将 (3) 用在 $2b v,2b z$ 即可。

对 $v^2,\phi^2$ 及极化得到的窗对 $v\phi,\phi$ 使用同一界及均值公式，得
$$
    M(v,z)\longrightarrow
       \tfrac12\int v^2 d\pi_g
             +2z\int v\phi q\,d\pi_g+z^2 F(\phi)
$$
于条件概率。各项的指数一致可积仍由 $n/m^2$ 的界给出。将 (4) 代入 (3)，得到
$$
  \log\mathbb E^a e^{\delta S(v)+z\delta Z(\phi)}
    \longrightarrow\tfrac12\int v^2d\pi_g
       +z\int v D_*(\phi)d\pi_g+z^2(F(\phi)-C_g(q)/6).
$$
因此有 (1)，所有固定阶矩也收敛。特别 $Z$ 在所有线性端点计数上的最佳投影对应 $S(D_*(\phi))$。

## 纵窗趋大时每对端点的平方差

取 $q=P h$ 固定，$h$ 实连续。在同一张表上依次用常数纵窗 $g=\lambda\ge1$，读
$$
      D_\lambda(q)=S(q^2)-Z(q)=\frac1m\sum_{ij}(q_i-q_j)^2 .
$$
记
$$
     B(q)=C_1(q)/3-\|P^{-1/2}q^2\|_2^2,\qquad
     0\le B(q)\le J(q)/3
$$
如[跳跃项 (1)](jump.md#跳跃项)。先按上文取极点的联合极限，再送 $\lambda\to\infty$。则 $\delta D_\lambda(q)$ 在条件律的极限中趋于中心高斯，方差
$$
       \boxed{\qquad J(q)-B(q)\in[2J(q)/3,J(q)] .\qquad}             \tag{5}
$$
这里可对 $\lambda$ 取任意预定的发散序列，共同的随机量只读同一极限压强。因而有正跳跃量时，即使平面表全给出，两端配对留下的平方差还有严格正的随机涨落。

证明时改取 $\phi_\lambda=q+Lq/\lambda$，$Lq=h-q$ 有界，故 $T_\lambda(\lambda\phi_\lambda)=q$。把 (1) 用于 $S(\phi_\lambda^2)-Z(\phi_\lambda)$，按 $P_\lambda=\lambda T_\lambda$、$L_\lambda=\lambda(I-P_\lambda)$ 写方差为
$$
 \lambda\int\phi_\lambda^4d\pi
    +2\lambda\int\phi_\lambda^2(\phi_\lambda-q)^2d\pi
    -2\langle\phi_\lambda^2,L_\lambda\phi_\lambda^2\rangle_\pi
    -C_\lambda(q)/3 .
$$
由[实角与纯虚角 (1)](hyperbolic.md#实角和纯虚角同时检验四次系数)，最后一项中的 $C_\lambda(q)/3=\lambda\int q^4d\pi+\mathcal E(q^2)+B(q)$。二次型中 $q^2$ 对应的能量趋于 $\mathcal E(q^2)$，误差 $\phi_\lambda^2-q^2$ 的能量为 $O(1/\lambda)$，因 $\|L_\lambda\|\le\lambda$。代入得 (5) 中的方差。

最后说明换回 $q$ 不改答案。对任一固定实窗 $v$，极限中 $\delta Z(v)$ 的方差至多 $2\lambda\|v\|_\infty^4$，用 $P_\lambda$ 收缩以及[四次响应下界 (7)](jump.md#改变纵窗)。后者适用，因为 $P_\lambda v=P(\lambda v-(\lambda-1)P_\lambda v)$，且由核的局部平方可积性 $P_\lambda v$ 连续。将 $\phi_\lambda=q+Lq/\lambda$ 代入二次读数并极化，仅需 $q,Lq,q\pm Lq$ 四份方差界。因此在先取格距极限后，换回 $q$ 的中心化 $Z$ 的二阶范数误差至多 $O(\lambda^{-1/2})$，$S$ 也有同一误差。这些估计只需逐个固定 $\lambda$ 取极限。最后送 $\lambda\to\infty$ 即得结论。

(5) 中的是固定表后再取的方差。只把二点核换成连续预解式，相当于只控制一次均值，还没有控制此处的端点配对涨落。
