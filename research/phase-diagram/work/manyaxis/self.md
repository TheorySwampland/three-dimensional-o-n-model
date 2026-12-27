# 对数半径的非线性投影只需另算同点的一阶项

**研究推导，待复核。** 采用[梯度长度选权](adaptive.md#用梯度长度作权)、[非线性像稠密](nonlinear.md#结论)及[整批角行的少数大项](star.md#以一根星控制每一行的大项数)。以下 $N\ge3$，隐去读数所用的两根轴，图的最大度及最大边权有固定上界。$z_i$ 为可见投影，$r_i^2=1-|z_i|^2$，$\ell_i=\log r_i$，$\mu$ 表原零场律，$K_{ij}=E_z[T_i T_j]$ 是隐平面中一根实轴的二点。

## 异点核的有界对角补全

在任一张半径表上，取 $C$ 为只读局部上界的常数。矩阵
$$
                U_{ij}=\frac{K_{ij}}{r_i^2 r_j^2}\quad(i\ne j),
                     \qquad U_{ii}=C
$$
半正定。确实 $b_i=E_z[T_i\mid\text{其余各点隐角}]/r_i^2$ 一致有界，因本点只有入射场，零场均值为零，场导数至多 $r_i^2$。不相邻的不同点在给定其余角后独立，所以 $U_{ij}=E_z[b_i b_j]$。相邻点的 $U_{ij}$ 由[首尾一步](reflect.md#首尾一步)一致有界。对 Gram 阵只作有界度、有界值的修改，再补足对角即得结论。

## 非线性解的一个检验

给出只读 $\ell$ 的有界 Lipschitz 函数 $F=f(\ell)$，记 $d_i=|\partial_i f|$。对 $\epsilon\downarrow0$ 按[非线性像](nonlinear.md#结论)选光滑 $\psi$，使 $R_\epsilon(\psi)\to F-\mu F$ 于均方。写 $p_i=\nabla_i\psi$，$a_i=(\epsilon^2+|p_i|^2)^{1/2}$，$w_i=p_i/a_i$。则
$$
 \boxed{\begin{aligned}
   \operatorname{Var}F\le\liminf_{\epsilon\downarrow0}\bigg[
       &C\sqrt{\mu[a^{\mathsf T}K a]}\sqrt{\mu[d^{\mathsf T}U d]}\\
       &+\tfrac12\sqrt{\mu\sum |p_i|^2}\sqrt{\mu\sum d_i^2}
                                     \bigg].
 \end{aligned}}                                                       \tag{1}
$$
确实一次分部后 $i$ 点为
$-\sum_j K_{ij} a_j(w_i\cdot z_i)(\partial_i f)/r_i^2$。同点项正是 $-(p_i\cdot z_i)\partial_i f/2$。异点项合起来至多为 $d^{\mathsf T}U v$，$v_i=r_i^2 a_i$。由 $U$ 半正定及 $v^{\mathsf T}U v\le C a^{\mathsf T}K a$ 即得。分部先对截断光滑读数做，在固定图及固定光滑 $\psi$ 时，异点核和同点式已给可积支配，故可传到所述 $f$。用原始 $K$ 直接作 Cauchy 会使同点费用变为 $\sum d_i^2/r_i^2$，可能不可积。

## 对真实三维问题的充分条件

三维最近邻、$m_*(\beta)=0$，按[隔离事件的平滑层](star.md#同时限制导数的总量和单点大小)取 $F$。记原事件质量 $p\in[e^{-D},1/2]$，$n$ 为位置数，$D=n^{o(1)}$，容差固定，假设有向分离 $R=n^\kappa$，$0<\kappa\le1$ 固定。平滑层数 $b=\lceil (1+D)\log(en)\rceil$ 即可，由该页证明
$$
    \operatorname{Var} F\asymp p,\qquad
    \mu\sum d_i^2\le p\,n^{-\kappa+o(1)},\qquad
       \mu[d^{\mathsf T}U d]\le p\,n^{-c\kappa^2+o(1)} .
$$
最后一式用大项计数和梯度支撑的概率上界，异点 $2U_{ij}=G^r_{ij}/(r_i r_j)$。所以在这样的一列解上，只须有
$$
    \limsup_{\epsilon\downarrow0}\mu[a^{\mathsf T}K a]\le p\,n^{o(1)},
    \qquad
    \limsup_{\epsilon\downarrow0}\mu\sum_i |p_i|^2\le p\,n^{\kappa/2}
                                                                    \tag{2}
$$
即可排除隔离。第二项也可把 $\kappa/2$ 换成任意严格小于 $\kappa$ 的常数，或仅将和限在原读数位置。第一项可以用[四点差](rectangle.md#在实际投影中计入其余正项)检验。目前没有推出 (2)，尤其非线性像证明的固定图光滑常数不能用作这里的体积上界。
