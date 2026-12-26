# 正的链角展开与每个非空区的二阶小量

**研究推导，待复核。** 在[普通规则立方格](regular.md)上作展开。只把小链角的相互作用作为标记，未标记的对偶边仍是**原参数**的严格冻结 Villain。先给定半径并保留每个真空分母，最后再按原真空的半径律平均。本页和随后数页用这个表示证明[真实反号奇场的谱下界](gap.md)。

## 格点和读数

$c$ 在任意固定正紧段，$v\ge v_0,\lambda v^2\ge L_0$，立方偶周期充分大。标量势为 $\lambda(r^2-v^2)^2$，$b_l$ 是主值链角，$T=*d$，$n=*m_{\rm int}$，$X=n+Tb/(2\pi)$，真空 $\partial n=0$，保留全部周期。记 $T_l$ 为第 $l$ 列，其支撑 $F_l$ 是四根对偶边。给定半径，$\rho_l=r_i r_j$，$l=ij$。

设有两枚局部读数 $O_1,O_2$，分别在直径有共同上界的两根区域内，关于 $(n,b)\mapsto(-n,-b)$ 为奇，各以所读整数的固定次多项式上控，常数对半径一致。它们可以任意依赖所读的主值角和半径。各取非空连通链集 $R_i$，使其所读链角全在 $R_i$，所读整面全在 $F(R_i)=\bigcup_{l\in R_i}F_l$。这里的连通按 $F_l\cap F_{l'}\ne\varnothing$ 定义，任意固定小窗可作这样的有界加厚。对 $X_e$ 直接取穿过 $e$ 的小面周界四链。称 $R_1,R_2$ 为根，$R=R_1\cup R_2$。本页也允许没有根，此时无插入。

## 给链角加大对角项

对不同链 $l,g$ 设 $d_{lg}=T_l^\mathsf T T_g$，只考虑 $d_{lg}\ne0$ 的无序对。写
$$
 \begin{aligned}
   a_l&=\big(\|T_l\|^2+\sum_{g\ne l}|d_{lg}|\big)/(8\pi^2 c),\\
   Q_{lg}&=\frac{|d_{lg}|}{8\pi^2 c}
                     (b_l-\operatorname{sgn}(d_{lg}) b_g)^2,
       &L_l(n)&=(T_l,n)/(2\pi c),\\
    d\mu_l(b_l)&=\text{常数}\cdot e^{\rho_l\cos b_l-a_l b_l^2}\,db_l,
       & M_l(t)&=\int e^{t b_l}d\mu_l(b_l).
 \end{aligned}
$$
$\mu_l$ 是偶概率。给定半径并略去与 $n,b$ 无关的因子，原配分恰为
$$
   \mathcal Z_r(q)=
        \sum_{\partial n=q} e^{-\|n\|^2/(2c)}
          \int \prod_l d\mu_l(b_l)\,e^{-L_l(n)b_l}
                        \prod_{\{l,g\}} e^{Q_{lg}} .               \tag{1}
$$
确实 $-\sum a_l b_l^2+\sum Q_{lg}=-\|Tb\|^2/(8\pi^2 c)$。即使辅助的 $\mu_l$ 单独不使用圆周 Fourier 正性，全部恢复后仍有
$$
                    0\le\mathcal Z_r(q)\le\mathcal Z_r(0)         \tag{2}
$$
对任意整数表 $q$ 成立。后者由[给定半径的 Poisson 正角表示](../lattice/maxwell.md#定理一有涡线代价的-villain-权)，或直接先按原作用写成原来的 $I_j(\rho_l)$ 表示再取模。

展开 $e^{Q_{lg}}=1+(e^{Q_{lg}}-1)$，令 $D$ 为选中第二项的链对集，$V(D)$ 为端点集。在 $R\cup V(D)$ 外逐链积分线性因子，再展开 $M_l(L_l)=1+(M_l(L_l)-1)$，令 $I$ 为选中第二项的链集。两种标记权均非负。全部活跃链为
$$
                       H=R\cup V(D)\cup I .
$$
将 $H$ 按上述支撑重叠取连通分量 $A$，不同分量的 $F(A)$ 互不重叠。每一份分量的因子为
$$
 \begin{aligned}
  K_A(n|_{F(A)})={}&
        \prod_{l\in I\cap A}(M_l(L_l)-1)\\[-1mm]
       &\cdot\int
          \prod_{l\in A\setminus I} d\mu_l(b_l)\,e^{-L_l b_l}
          \prod_{\{l,g\}\in D,\ l,g\in A}(e^{Q_{lg}}-1)
          \prod_{i:R_i\subset A} O_i .
 \end{aligned}                                                     \tag{3}
$$
空积或空积分取一。根外的分量非负。将 $n|_{F(A)}$ 反号时，$K_A$ 恰乘 $(-1)^{\#\{i:R_i\subset A\}}$，在积分中同时将所用的 $b$ 反号即可。若两个根放在同一分量，也适用。

## 以原半径边缘估计一批分量

固定一批互不相接的分量 $\mathcal C$，各自已给链对及单链标记。定义
$$
       \ell_A=|I\cap A|+|D\cap\tbinom A2|,\quad
       L_A(n)=2\sum_{e\in F(A)}|n_e| .
$$
后一量是把每条固定整边拆成两端标签后的总标签数。取任意固定整数 $p\ge0$。按**原真空**的半径边缘 $P_0(dr)$ 平均，有
$$
  \boxed{\quad
  \int P_0(dr)\prod_{A\in\mathcal C}
       \left(\sum_{n\in\mathbb Z^{F(A)}}
         e^{-\|n\|^2/(2c)}(1+L_A(n))^p |K_A(n)|\right)
       \le C_p^{\,\sum|A|}\,v^{-2\sum\ell_A}.
       \quad}                                                      \tag{4}
$$
包括根的多项式上界，其常数及次数可进入 $C_p$。

**证明。** 主值区间上 $e^{Q_{lg}}-1\le C(b_l^2+b_g^2)$，而
$$
     M_l(t)-1\le C t^2 e^{\pi|t|}\int b_l^2\,d\mu_l .
$$
逐对选择平方落在哪个端点。一条链承受的幂次 $2p_l$ 有绝对上界，$\sum p_l=\sum\ell_A$。未积分的线性因子至多 $e^{\pi |L_l|}$。在固定次数内，$t_l=(1+\rho_l)^{-1}$ 有
$$
                      \int |b_l|^{2j}d\mu_l\le C_j t_l^j
$$
由 $1-\cos b\asymp b^2$ 得到。$\sum_l |L_l|\le C\sum_e |n_e|$，单链标记的 $L_l^2$ 可用各入射面 $(1+|n_e|)^2$ 的常数倍乘积上控，每面只重复有界次。$(1+L_A)^p\le\prod_{e\in F(A)}(1+2|n_e|)^p$。因此面整数高斯求和只付 $C_p^{\sum |A|}$，标记中的平方端点选择数也可吸收。剩余为 $\int\prod_l t_l^{p_l}\,dP_0$。

若 $l$ 的两端均有 $r_i\ge v/2$，则 $t_l\le4/v^2$；一般用 $t_l\le1$。对任一指定站集 $S$，由[径向块指数矩](radial.md#结论)，全部 $r_i<v/2$ 的概率至多 $\exp(-a v^2|S|)$，因 $\lambda v^2\ge L_0$。按所涉站中阈下站集求和，逐个站至多损失 $v^{C}$，因度数及 $p_l$ 有界。指数尾吸收这些损失，得 (4)。即使分量的半径端点相接，也没有使用其独立性。

每个不含根的分量有
$$
                \ell_A\ge\max\{1,|A|/2\},
$$
因为链对一次至多激活两根链。每个含根的分量有 $\ell_A\ge(|A|-|R\cap A|)/2$。所以小角的费用是**每一非根分量至少 $v^{-2}$**。若把 Maxwell 权内的线性项逐面取绝对值，就会只得到 $v^{-1}$。
