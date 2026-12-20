# 任意有限分量的同窗单泡估计在单点拼接下的传递

考虑有限图上的零场自由铁磁球面自旋，先验是单位球面概率测度，边权为 $\exp(J_{ij}s_i\cdot s_j)$，$0\le J_{ij}<\infty$，$2\le N<\infty$。记
$$
 G_{ij}=\mathbb E\,s_i\cdot s_j,\quad B_{ij}=G_{ij}^2,\qquad
 M_F=\sum_i F_i s_i,\quad
 J(F)=\frac{(N+2)(F^{\mathsf T}GF)^2-N\mathbb E|M_F|^4}{2}.
$$
由旋转不变性，$-\kappa_4(M_F^1)=6J(F)/(N^2(N+2))$。下文向量平方如 $u^2$ 均为逐坐标平方。

## 结论

从单顶点根块出发，每次沿已有顶点 $p_A$ 接入一个块 $A$，该块的其余顶点 $V_A$ 全部为新点。所有边分属各块。根块的新点集合为其单点。设各块自由态的点积矩阵 $G^A$ 满足
$$
 \|G^A\|_{\ell^4\to\ell^4}\le K,\quad \|(G^A_{p_A v})_{v\in V_A}\|_p\le K,\quad
 G^A_{ij}\le r<1\quad(i\ne j).
 \tag{1}
$$
其中 $1\le p<4/3$ 固定，根块不要求第二个条件。块内行和至多 $K$ 时可直接取 $p=1$。允许块大小、块的数目、拼接深度及各点所接的块数无界。则存在只依赖 $K,r,p$ 的 $C<\infty$，使任意 $f\ge0$、任意实 $h$ 均满足
$$
 \boxed{\quad
  \left(\sum_i h_i(Gf)_i^2\right)^2
       \le C J(f)\sum_{i,j} h_i h_j G_{ij}^2 .
 \quad} \tag{2}
$$
特别地，对 $D=\operatorname{supp} f$ 取 $h=1_D$，由 Cauchy–Schwarz 得
$$
 (f^{\mathsf T} G f)^4\le C J(f)\left(\sum_i f_i^2\right)^2
 \sum_{i,j\in D} G_{ij}^2.
$$

这把[树上的单泡估计](../sector/tree.md)推广到一类含任意大环块的图，但常数依赖块参数。与 [XY 的块估计](../sector/block.md)相比，不要求块内异点相关有正下界。即使全图的二点矩阵范数发散，只要每块满足 (1)，常数仍然一致。三维临界立方格不能直接这样分块。

## 交叉亏损的一次计费

整图上任一块的边缘就是其自由律，给定接点方向，两边条件独立。原因是固定唯一接点方向的配分函数由旋转不变性与方向无关。穿过接点 $p$ 的两点有 $G_{ij}=G_{ip}G_{pj}$。任意三点还有 $G_{ij}\ge G_{ip}G_{pj}$，见[单点钉扎](../dimer-hit/pin.md)。故以下块内矩阵直接写 $G$。

对非负权 $F,H$ 定义
$$
 W(F,H)=\mathbb E[M_F^1 M_H^1 M_F^2 M_H^2],\qquad
 d_*(F,H)=\frac{N^2(N+2)}2
 \left[\frac{(F^{\mathsf T}GH)^2}{N^2}-W(F,H)\right].
$$
由[四点刚性中的有限图估计](../dimer-hit/rigidity.md#有限图上的双重支配)，$d_*(F,F)=J(F)$，每个变量分别对非负分解超可加，且
$$
 0\le N(N+2) W(F,{\bf e}_v)\le (\mathbb E M_F\cdot s_v)^2 .
 \tag{3}
$$
这里用点积二点矩阵，该文的单分量矩阵是 $G/N$。超可加性来自其中的四腿半正定式，(3) 左侧来自球面正配对展开，右侧参见同页「三条同窗腿的增强」后关于单点测试的界。

设两份来源 $F,H$ 各自通过一处顶点 $v,w$ 接到同一核心图。给定核心时，两来源的自旋和条件独立，条件律分别只依赖 $s_v,s_w$。允许 $v=w$，也允许来源就是接点上的局部权。写 $a=\mathbb E M_F\cdot s_v$，$b=\mathbb E M_H\cdot s_w$。旋转不变性给
$$
 \mathbb E[M_F\mid s_v]=a s_v,\qquad
 \mathbb E[M_F^1M_F^2\mid s_v]=q_F s_v^1 s_v^2.
$$
后式因条件二阶矩阵为 $I$ 与 $s_vs_v^{\mathsf T}$ 的线性组合。乘 $s_v^1s_v^2$ 再平均，由 (3) 得 $0\le q_F=N(N+2)W(F,{\bf e}_v)\le a^2$。因此
$$
 F^{\mathsf T}GH=abG_{vw},\qquad
 W(F,H)=q_F q_H W({\bf e}_v,{\bf e}_w)
 \le \frac{a^2 b^2 G_{vw}^2}{N(N+2)}.
$$
代回可得
$$
 d_*(F,H)\ge (abG_{vw})^2,\qquad
 J(F+H)\ge J(F)+J(H)+2(abG_{vw})^2.
 \tag{4}
$$

## 子树递推

把每块的父块定义为引入其接点的块。对 $v\in V_A$，令 $F_v$ 为 $v$ 的本地权及所有从 $v$ 接入的子块子树中的权之和。$F_A$ 为 $\sum_{v\in V_A}F_v$，它不含父接点权。记
$$
 a_v=\mathbb E M_{F_v}\cdot s_v,\quad
 t_v=G_{v p_A},\quad y_A=\mathbb E M_{F_A}\cdot s_{p_A}.
$$
根块的 $t_v,y_A$ 均取零。于是
$$
 a_v=f_v+\sum_{D:\,p_D=v} y_D,\qquad
 y_A=\sum_{v\in V_A} t_v a_v.
$$
每次合并的实际增量为
$$
 L_v=J(F_v)-f_v^4-\sum_{D:\,p_D=v} J(F_D),\qquad
 L_A=J(F_A)-\sum_{v\in V_A}J(F_v).
$$
它们均非负，且
$$
 \sum_v f_v^4+\sum_v L_v+\sum_A L_A=J(f).
 \tag{5}
$$

先证对任意 $\epsilon>0$ 有
$$
 a_v^4\le (1+\epsilon)\Big(f_v^4+\sum_{D:\,p_D=v}y_D^4\Big)+C_\epsilon L_v .
 \tag{6}
$$
若最大加数至少为 $(1-\delta)a_v$，取充分小的 $\delta\in(0,1/3)$ 使 $(1-\delta)^{-4}\le1+\epsilon$ 即可。否则将加数分成两组，每组和至少为 $\delta a_v/2$。确实按任意次序累加至首次达到 $\delta a_v/2$，此时和至多为 $(1-\delta/2)a_v$。两组各自在 $v$ 处相接，(4) 以及组内超可加性给 $L_v\ge2(\delta a_v/2)^4$。

其次，可选 $\alpha<1$ 与 $C_0$，只依赖于 $r,K,p$，使
$$
 y_A^4\le\alpha\sum_{v\in V_A}a_v^4+C_0L_A .
 \tag{7}
$$
事实上，按 $d_*$ 的逐组超可加性及 (4)，
$$
 L_A\ge\sum_{v\ne w\in V_A}(a_v a_w G_{vw})^2
 \ge\sum_{v\ne w\in V_A}(t_v a_v t_w a_w)^2 .
$$
固定 $\alpha\in(r^4,1)$，选 $\eta>0$ 使 $(1+\eta)^2r^4<\alpha$。在 $t_v<\zeta$ 的点上，由 Hölder，
$$
 \left(\sum_{t_v<\zeta} t_v a_v\right)^4
 \le\left(\sum_{t_v<\zeta} t_v^{4/3}\right)^3\sum_{V_A}a_v^4
 \le \zeta^{4-3p}K^{3p}\sum_{V_A}a_v^4.
$$
其余点至多有 $(K/\zeta)^p$ 个。对这些点的 $t_v a_v$，把最大项 $c$ 与余项和 $d$ 分开。其余点数记为 $m$，若 $m=0$ 直接取 $c=d=0$。由 $d^4\le m^3\sum_{\rm 余}(t_v a_v)^4\le m^3L_A$，有
$$
 (c+d)^4\le(1+\eta)r^4\sum_{V_A}a_v^4+C_\eta m^3 L_A .
$$
再次用相同的四次幂不等式合并 $t_v<\zeta$ 的项，选 $\zeta>0$ 充分小即得 (7)。

求和 (6)、(7)，先固定 $\alpha$ 再取 $(1+\epsilon)\alpha<1$，用 (5) 吸收右边得到
$$
 \sum_v a_v^4+\sum_A y_A^4\le C J(f).
 \tag{8}
$$

## 外部传入量与逆矩阵

非根块设 $b_A=\mathbb E M_{f-F_A}\cdot s_{p_A}$，根块设 $b_A=0$。令 $u=Gf$，$v\in V_A$，记 $l_v=\sum_{w\in V_A}G_{vw}a_w$。则
$$
 u_v=l_v+t_v b_A,\qquad u_{p_A}=y_A+b_A\quad(A\text{ 非根}).
$$
若 $p_D=v$，则 $b_D=u_v-y_D\le l_v+t_v b_A$。选 $\eta>0$ 使 $(1+\eta)r^2<1$。对固定父块，
$$
 \sum_{D\text{ 子块}} y_D b_D^3
 \le C_\eta\sum_{V_A} a_v l_v^3+(1+\eta)b_A^3\sum_{V_A}t_v^3a_v
 \le C_\eta K^3\sum_{V_A}a_v^4+(1+\eta)r^2 b_A^3 y_A.
$$
对所有块求和并吸收，得
$$
 \sum_A y_A b_A^3\le C J(f).
 \tag{9}
$$
由 $G_{vw}\ge t_v t_w$ 及 $t_w\ge t_v G_{vw}$ 得 $l_v\ge t_v y_A$ 与 $t_v l_v\le y_A$。故
$$
 0\le e_v:=u_v^2-t_v^2 u_{p_A}^2\le l_v^2+2t_v b_A l_v ,
$$
根块直接取 $e_v=u_v^2$。按块求和并使用 $\|t\|_{4/3}\le K$，
$$
 \sum_{V_A} t_v^2 l_v^2\le y_A\sum_{V_A}t_v l_v
 \le K^2 y_A \left(\sum_{V_A}a_v^4\right)^{1/4}.
$$
将 $y_A b_A^2\|a\|_4$ 写成 $(y_A b_A^3)^{2/3}(y_A^4)^{1/12}(\|a\|_4^4)^{1/4}$，用加权算术平均以及 (8)、(9)，得
$$
 \sum_v e_v^2\le C J(f).
 \tag{10}
$$

最后验证每块上 $B^A=G^A\circ G^A\succeq cI$，常数只依赖 $K,r$。在本段只看一块。由[单边下界](../dimer-hit/pin.md)及[单边二阶公式](../sector/tree.md#沿边传递)知
$$
 \frac{J_{ij}}N\le\frac{G_{ij}}{1-r^2}.
$$
确实，单边模型的一阶相关 $m$、二阶传递系数 $q$ 满足 $1-q=Nm/J_{ij}$ 和 $q\le m^2$，且 $0\le m\le G_{ij}$。零边直接略去。

记 $P_i=I-s_i s_i^{\mathsf T}$，在球面上分部积分得向量
$$
 S_i=s_i-\frac{P_i\sum_j J_{ij}s_j}{N-1},\qquad
 \mathbb E\,S_i\cdot F=\frac1{N-1}\mathbb E\,\operatorname{tr}(P_i\partial_i F)
$$
对任意光滑向量函数 $F$ 成立。这里 $\partial_i$ 为在球面邻域延拓后的环境 Jacobian，迹只涉及切向导数。公式来自 $\Delta_{S^{N-1}}s_i=-(N-1)s_i$。于是 $\mathbb E S_i\cdot s_j=\delta_{ij}$。再取 $F=S_j$，得到 $H_{ij}=\mathbb E S_i\cdot S_j$ 满足
$$
 H_{ii}=1+\frac{\sum_j J_{ij}G_{ij}}{N-1},\qquad
 H_{ij}=-\frac{J_{ij}}{(N-1)^2}\mathbb E\operatorname{tr}(P_iP_j)\quad(i\ne j).
$$
因 $G$ 对称，$\|G\|_{2\to2}\le\|G\|_{4\to4}\le K$（每个本征向量均可在 $\ell^4$ 范数下测试）。所以 $\sum_j G_{ij}^2\le K^2$，非对角 $|H_{ij}|\le 2G_{ij}/(1-r^2)$。这给 $\|H\|_{2\to2}\le1+2(K^2+K)/(1-r^2)$。对任意实向量 $q$，用 $\mathbb E S_i\cdot s_j=\delta_{ij}$ 及 Cauchy–Schwarz 得 $\|q\|_2^4\le(q^{\mathsf T}Hq)(q^{\mathsf T}Gq)$。故 $G\succeq cI$，再由 Schur 乘积定理与 $G_{ii}=1$ 得 $B^A\succeq cI$。

由于 $G$ 穿过接点相乘，$B$ 也如此。可按树顺序生成协方差为 $B$ 的高斯向量，从标准根变量起，令每一新块在 $V_A$ 上的变量等于 $(t_v^2)_{V_A}$ 乘父接点变量，再加独立于过去的中心高斯向量，协方差为 $B^A$ 关于父接点的 Schur 补 $C_A$。此构造由递推直接复原 $B$，且 $C_A\succeq cI$，后者可用二次型对接点坐标取极小证明。根块取 $C_A=(1)$。这一可逆三角变换给出
$$
 (u^2)^{\mathsf T}B^{-1}u^2
   =\sum_A e_{V_A}^{\mathsf T} C_A^{-1} e_{V_A}
   \le c^{-1}\sum_v e_v^2\le C J(f).
$$
再用 Cauchy–Schwarz 即得 (2)。若有多个连通分支，$B$ 与 $G$ 按分支分块，$J(f)$ 按分支相加，所以结论不变。

## 所用假设的范围

此估计为任意温度的有限图结论。它将每次拼接的代价控制在相应的四阶增量和两次可吸收的几何级数内。对单个临界大立方格直接应用 (1)，矩阵范数至少为常量向量的 Rayleigh 商，即平均磁化率，不能保证有界。要在三维最近邻模型上使用这一方法，仍需处理多个接点的合并，或对大块有新的内部估计。
