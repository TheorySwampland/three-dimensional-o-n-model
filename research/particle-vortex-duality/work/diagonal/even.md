# 磁通偶扇区的精确隙判据

**研究推导，待复核。** 使用[双副本正核](../gauge/pair.md)及[径向随机序](../gauge/limit.md#热场的全律)。先在有限格及任一共同连续聚点上工作，允许两个测试支撑相交。最后在具有坐标反射正性的平移不变联合律上读谱。$Y$ 是动能归一磁通，$T$ 是同一热场，$Y\mapsto-Y$ 保持 $T$。下文的偶、奇只指这一个反号。

## 两个磁通读数

令 $X=Y(h),\,Z=Y(k)$，写
$$
          d=\operatorname{Cov}(X^2,Z^2)\ge0,\qquad
          \phi(u,v)=\mathbb E e^{\mathrm i(uX+vZ)}.
$$
$\phi$ 在固定实紧集严格正，有仅依赖测试范数的下界。对任意 $0<\alpha<1$，
$$
 \begin{aligned}
  |\phi(1,1)-\phi(1,0)\phi(0,1)|
                                      &\le C\sqrt d,\\
  0\le\operatorname{Cov}(\cos X,\cos Z)&\le C_\alpha d^\alpha .
 \end{aligned}                                                       \tag{1}
$$
常数只用 $\|h\|_2,\|k\|_2$ 的上界和 $\alpha$。特别若两组磁通线性读数在任意两侧线性组合的平方之间均无协方差，则两组独立。

**证明。** 取两份独立相同副本，$S_X=X_1+X_0,D_X=X_1-X_0$，$Z$ 同理。令 $K$ 为[第一核](../gauge/pair.md#两个核)。记 $A(u,v)=\log\phi(u,v)$。直接展开得
$$
 \begin{aligned}
 K(S_XS_Z,S_XS_Z)&=2d,\\
 K(S_XS_Z,e^{\mathrm i(uD_X+vD_Z)})
      &=-2\phi(u,v)^2\,\partial_{uv}A(u,v).
 \end{aligned}
$$
这里槽中记 $S$ 或 $D$ 指该槽实际自变量，同一多项式在第二槽取差变量。第二行来自两副本中各自的一阶乘积和共同二阶导数。指数函数的核范数平方为 $\phi(2u,2v)\le1$。故在 $|u|,|v|\le R$ 有 $|A_{uv}|\le C_R\sqrt d$，积分即得第一式，且 $|A(u,v)-A(u,-v)|\le C_R\sqrt d$。

令 $B(u,v)=A(u,-v)$，
$\Gamma_R=\sup_{|u|,|v|\le R}\operatorname{Cov}(\cos(uX),\cos(vZ))$。取第二槽为 $\sin(uD_X)\sin(vD_Z)$，其范数平方为 $\operatorname{Cov}(\cos(2uX),\cos(2vZ))/2$，特别这些协方差非负。余弦差公式给出
$$
       \left|e^{2A}A_{uv}+e^{2B}B_{uv}\right|
                                  \le\sqrt{d\,\Gamma_{2R}}.
$$
由于 $|e^{2A}-e^{2B}|\le C_R\sqrt d$，得
$|(A+B)_{uv}|\le C_R(d+\sqrt{d\,\Gamma_{2R}})$。沿矩形积分，并使用
$$
    \mathbb E[\cos(uX)\cos(vZ)]
           = e^{(A+B)/2}\cosh((A-B)/2),
$$
即有
$$
                  \Gamma_R\le C_R(d+\sqrt{d\,\Gamma_{2R}}).          \tag{2}
$$
从 $\Gamma_{2^n}\le2$ 向下迭代给 $d\le1$ 时的幂次 $1-2^{-n}$。对固定 $\alpha<1$ 只需有限步，故得 (1)。没有使用随 $n$ 一致的常数。

## 热场与余弦

取 $U=T(f)$，$f\ge0$。令 $a=-\operatorname{Cov}(U,X^2)$，$p(u)=\mathbb E e^{\mathrm i uX}$，$q(u)=\mathbb E U e^{\mathrm i uX}$。则 $a\ge0$ 且对任意 $0<\alpha<1$ 有
$$
             0\le\operatorname{Cov}(U,\cos X)\le C_\alpha a^\alpha. \tag{3}
$$
常数只用 $\mathbb E|U-\mathbb E U|$、$\|h\|_2$ 的上界和 $\alpha$。在[第二核](../gauge/pair.md#两个核)中插入 $U_0-U_1$，记 $K_f$。直接计算得
$$
 \begin{aligned}
   K_f(S_X,S_X)&=2a,\\
   K_f(\sin(uS_X),\sin(uS_X))&=\operatorname{Cov}(U,\cos(2uX)),\\
   K_f(S_X,\sin(uD_X))
                  &=2(q'(u)p(u)-q(u)p'(u)).
 \end{aligned}
$$
核的 Cauchy–Schwarz 估计 $|(q/p)'|$，积分得到对 $|u|\le R$ 的余弦协方差上界
$C_R\sqrt{a\sup_{|v|\le2R}\operatorname{Cov}(U,\cos(vX))}$。
从统一的一阶矩界倒推有限步即得 (3)。

## 有界联合读数

令 $A,B$ 是取值在 $[0,1]$ 内、分别依赖有限个 $U_i=T(f_i)$、$V_j=T(g_j)$ 的逐坐标不减 Lipschitz 函数。所有热场窗非负。记各坐标 Lipschitz 常数为 $L_i,L'_j$。则
$$
 \begin{aligned}
 0\le\operatorname{Cov}(A\cos X,B\cos Z)
    \le{}&\operatorname{Cov}(\cos X,\cos Z)
       +\sum_i L_i\operatorname{Cov}(U_i,\cos Z)
       +\sum_j L'_j\operatorname{Cov}(V_j,\cos X)\\
       &+\sum_{i,j}L_i L'_j\operatorname{Cov}(U_i,V_j),\\
 |\mathbb E[A\sin X\,B\sin Z]|&\le C\sqrt d .
 \end{aligned}                                                       \tag{4}
$$

先在有限格固定全部模长 $\rho$。由[条件正性](../gauge/return.md#径向序给联合比较)，$c_X=\mathbb E_\rho\cos X$ 与 $c_Z$ 是取值于 $[0,1]$ 的径向不减函数，条件余弦协方差非负。全协方差公式的第一项由该条件协方差的平均控制。第二项为 $\operatorname{Cov}(A c_X,B c_Z)$。因 $A+c_X-A c_X$、$B+c_Z-B c_Z$ 径向不减，FKG 将此项控制在 $\operatorname{Cov}(A+c_X,B+c_Z)$ 内。$\operatorname{Cov}(c_X,c_Z)$ 与第一项的上界合成原余弦协方差。再以 $\sum_i L_i U_i-A$ 及另一侧的类似函数用 FKG 即得第一行。

固定 $\rho$ 的双副本核仍为正，因为两份相同半径时各键只出现正余弦对。条件特征函数的下界由[矩阵形式 (2)](quadratic.md#正定-maxwell-项)给出，故 (1) 第一式在条件律中有同样的常数。取正负 $Z$ 的差，用条件反号对称性，
$$
      |\mathbb E_\rho\sin X\sin Z|
                     \le C\sqrt{\operatorname{Cov}_\rho(X^2,Z^2)} .
$$
条件方差 $\mathbb E_\rho X^2,\mathbb E_\rho Z^2$ 均随模长不增，因对应余弦特征函数随模长不减，可在实频率零点取二阶差商。故由径向 FKG，条件平方协方差的平均至多 $d$。这给 (4) 的第二式。只将 (4) 的无条件式传至连续律，所需矩界见[联合场的全轴构造](../gauge/thermal.md#结论)，未在连续律中预设逐点模长。

## 反射谱

设联合律平移不变、坐标反射正，且以上不等式成立。取一轴为时间，在反射 Hilbert 空间中去掉常向量。对有界紧支标量窗 $f\ge0$ 和实光滑紧支矢量窗 $h$，用支撑严格在正时间的场定义
$$
 \begin{aligned}
   m_T&=\inf_f\inf\operatorname{supp}\mu_{T(f)^\circ},\\
   m_2&=\inf_h\inf\operatorname{supp}\mu_{(Y(h)^2)^\circ}.
 \end{aligned}
$$
$\mu$ 为欧氏时间平移生成元的正谱测度，零测度取下确界 $+\infty$。这里允许测度在零有原子。以 $M_+,M_-$ 记磁通反号的偶、奇子空间的谱底，偶空间已去掉常向量。则
$$
       \boxed{\qquad
           M_+=\min(m_T,m_2),\qquad M_-\ge m_2/2 .
       \qquad}                                                      \tag{5}
$$
所以全联合谱有正隙等价于两类单独的自相关都有共同正指数率。无需假设它们的交叉项另有速度，亦不需把任一单流质量当成整个理论的最小质量。

事实上在 (4) 取左边为右读数的反射，右读数再作正时间平移 $r$。$d$ 是平方场的中心自相关，至多 $C e^{-m_2 r}$。热场两槽至多 $C e^{-m_T r}$，混合项 $\operatorname{Cov}(U_i,\cos Z)$ 在应用 (3) 后，所需的热场与平方场的反射内积由两边各平移 $r/2$ 的 Cauchy–Schwarz 控制，至多 $C e^{-(m_T+m_2)r/2}$。若某类为空则相应反射内积为零。由 (1)、(3)、(4)，每个中心偶读数的自相关至多 $C_\alpha e^{-\alpha\min(m_T,m_2)r}$，奇读数至多 $C e^{-m_2 r/2}$。正谱令各自支撑下端满足相同下界，偶读数取 $\alpha\uparrow1$ 即可，毋须极限常数。

这些联合读数的线性张成在对应扇区稠密。热场槽的非负窗给出全部实窗的线性张成，各坐标的有界单调 Lipschitz 函数可逼近半线指标，有限乘积逼近柱集。磁通用有限维 Fourier 唯一性及反号投影给余弦、正弦稠密。再由普通 $L^2$ 控制反射范数，传到反射空间。谱投影的连续性使下界对整个扇区成立。偶扇区的反向界由两个定义中的向量本身即得。
