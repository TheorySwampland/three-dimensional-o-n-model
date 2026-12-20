# XY 单泡常数的拼接与有限分量的接点收缩

继续使用[单点拼接](blockbubble.md)的点积二点矩阵 $G$、径向四阶亏损 $J(f)$、子树符号以及式 (3)–(6)。本页的主要改进是不再限制块内矩阵的算子范数。只使用各块本身的单泡常数。拼接时代价只付一次，允许无限增大的块数、深度和分支数。

## 定理

取零场自由铁磁 XY 图，按上述方式从根点沿单点接入有限块。对每个非根块 $A$，设接点 $p_A$ 到各新点的点积相关 $t_v=G_{p_Av}\le r<1$。假设对各块及所有 $a,h\ge0$ 有
$$
 \left(\sum_i h_i(G^Aa)_i^2\right)^2
 \le C_0 J_A(a)\sum_{i,j}h_i h_j(G^A_{ij})^2 .
 \tag{1}
$$
$J_A$ 使用块自由态。则整图对所有 $f,h\ge0$ 满足
$$
 \boxed{\quad
 \left(\sum_i h_i (Gf)_i^2\right)^2
 \le C(r) C_0 J(f) \sum_{i,j}h_i h_jG_{ij}^2 .
 \quad} \tag{2}
$$
这里 $C_0\ge1$，取单点两种权即可看出。证明有两部分。第一部分是 XY 图上对二点矩阵乘积的插值，第二部分对任意固定有限整数 $N\ge2$ 证明接点收缩。因此若相应的二点势极大值估计在某一 $N$ 的各块上一致成立，(2) 也适用于该 $N$，常数可依赖 $N$ 和极大值估计常数。

## 二点势的插值

这一步适用于任意有限自由 XY 图，无需分块。用 $H=\operatorname{diag}h\ge0$，
$$
 b=\big(\sum h_i h_jG_{ij}^2\big)^{1/2},\qquad l=Ga,\quad a\ge0 .
$$
对任意顶点 $p$ 及任意整数 $k\ge2$，
$$
 \boxed{\quad
 (GHl)_p\le C_k b^{1-1/(2k)}
 l_p^{1-1/k}\left(\sum_i h_i l_i^2\right)^{1/(2k)} .
 \quad} \tag{3}
$$
这里 $C_k$ 只依赖 $k$ 与二点势极大值估计的常数，特别可取 $k=3$。

证明先令 $b=1$，零权情形平凡。写 $T=GH$。对任一非负势 $v=Gc$、$c\ge0$，在 $Tv\le\lambda v$ 的点保留源 $Hv$，其他位置置零。保留部分形成的势在其源支撑上至多为 $\lambda v$，故由[二点势的极大值估计](../embedding/transfer.md#二点势的极大值估计)在全图至多为 $A\lambda v$，其中 XY 可取 $A=4$。其余源逐项至多为 $\lambda^{-1}HTv$。因此
$$
 Tv\le A\lambda v+\lambda^{-1}T^2v,\qquad \lambda>0 .
$$
在 $v=T^{j-1}l$ 上令 $x_j=(T^jl)_p$。优化 $\lambda$ 得 $x_j^2\le4A x_{j-1}x_{j+1}$。对 $j=1,\ldots,k-1$ 分别取 $k-j$ 次幂相乘即得
$$
 x_1^k\le(4A)^{k(k-1)/2}x_0^{k-1}x_k .
$$
若 $x_1>0$，各个待约因子由递推均为正。若 $x_1=0$ 则该式平凡。
另一方面，
$$
 x_k=e_p^{\mathsf T}G\sqrt H(\sqrt H G\sqrt H)^{k-1}\sqrt H l
 \le \|\sqrt H l\|_2 .
$$
此处 $\|\sqrt H G\sqrt H\|_{\mathrm{op}}\le b=1$，且 $\|\sqrt H G e_p\|^2\le b$，后者由 $G_{ij}\ge G_{ip}G_{pj}$ 平方求和。恢复 $b$ 即得 (3)。

## 任意有限分量的接点收缩

对块 $A$，记 $a=(a_v)_{v\in V_A}$，父接点权置零。下文所有常数允许依赖 $N,r$。先证明
$$
 J_A(a)\le L_A+\sum_{v\in V_A}a_v^4 .
 \tag{4}
$$
将树上每份来源 $F_v$ 换为 $a_v s_v$，比较 $J$ 的对称四线性展开，其中每项是同轴四阶累积量乘 $-N^2(N+2)/6$。若四腿的来源均不同，条件独立和条件一阶矩确保相等。若重复型为 $2+1+1$ 或 $2+2$，条件二阶矩
$$
 \mathbb E[(M_{F_v}^1)^2\mid s_v]
 =\text{常数}+q_{F_v}(s_v^1)^2,\qquad 0\le q_{F_v}\le a_v^2
$$
说明被替换的两腿与另两腿乘积的协方差只会增大。这是因为
$\operatorname{Cov}((s_v^1)^2,s_i^1s_j^1)=\frac{2(N-1)}N\mathbb E[s_v^1s_i^1s_v^2s_j^2]\ge0$，由旋转对称、$|s_v|=1$ 和球面正配对得到，允许 $i=j$。其余两个跨来源的二点乘积不变。若为 $3+1$，把单独一腿条件到三腿所在的接点，使用[三条同窗腿的增强](../dimer-hit/rigidity.md#三条同窗腿的增强)，其点积定标给 $J(F_v,F_v,F_v,{\bf e}_v)\ge a_v^3$。四腿全同来源的项分别为 $J(F_v)$ 与 $a_v^4$，移至两边即得 (4)。

下证某个 $\alpha<1$ 满足
$$
 y_A^4\le\alpha\sum_v a_v^4+C L_A .
 \tag{5}
$$
只在一块上记 $p=p_A$、$y=y_A$、$L=L_A$，置 $\mathscr D=N^2(N+2)D/4$，这里 $D$ 是[四点刚性](../dimer-hit/rigidity.md)中对两对外腿对称的四线性式。故 $\mathscr D(bb;cc)=d_*(b,c)$，$\mathscr D(bb;bb)=J_A(b)$，前三腿相同时 $\mathscr D(bb;bc)=J_A(b,b,b,c)$。固定任一对非负腿后对余下两腿半正定。

考虑把 $a$ 按位置分成两组 $b+c$。写
$$
 R=\mathscr D(bc;bb),\quad S=\mathscr D(bc;cc),\quad
 U=\mathscr D(bb;cc),\quad T=\mathscr D(bc;bc).
$$
则 $R,S,U\ge0$，$|T|\le\sqrt{RS}$。由 (4) 和超可加性，
$$
 L\ge J_A(a)-J_A(b)-J_A(c)
 =4R+4S+2U+4T\ge 2(R+S+U).
$$
又 $\mathscr D(aa;pp)\le (N+2)y^2/2$，因展开为 $bb,cc,bc$ 的三项均非负，也控制各项。用 Cauchy–Schwarz，
$$
 |\mathscr D(bb;cp)|\le\sqrt{U\mathscr D(bb;pp)},\qquad
 |\mathscr D(bc;bp)|\le\sqrt{R\mathscr D(bc;pp)} .
$$
交换 $b,c$ 亦然。因此从 $\mathscr D(aa;ap)$ 减去两组各自纯组的值，绝对值至多为 $C_N y\sqrt L$。分三组时先分为两组再分一次，因每步的 $J_A$ 增量至多 $L$，相同估计成立。

独立均匀地把每个位置染成 $q=2$ 或 $3$ 种颜色之一。按三条 $a$ 腿中互异位置数 $j=1,2,3$ 将 $\mathscr D(aa;ap)$ 的贡献记为 $T_j$。混色部分的期望为
$$
 \Delta_q=(1-q^{-1})T_2+(1-q^{-2})T_3 .
$$
两式系数矩阵可逆，故 $|T_2+T_3|\le C_N y\sqrt L$。再用三条同窗腿下界以及 $\mathscr D(vv;vp)=t_v$，得
$$
 y^3\le\sum a_v^3t_v+C_N y\sqrt L.
$$
记 $z=(\sum a_v^4)^{1/4}$。由[单点拼接](blockbubble.md)式 (4) 在块内各子来源间的比较，
$$
 \left(\sum t_v^2 a_v^2\right)^2\le r^4z^4+L.
$$
因此 $y^3\le r z^3+z^2 L^{1/4}+C_N y\sqrt L$。先用 Young 不等式吸收任意小倍数的 $y^3,z^3$，再取 $4/3$ 次幂，可在 (5) 中取任一 $\alpha\in(r^{4/3},1)$。

现在[单点拼接](blockbubble.md)的 (5)、(6) 与本页 (4)、(5) 给出
$$
 \sum_v a_v^4+\sum_A y_A^4+\sum_A J_A(a)\le C J(f).
$$
外部传入量仍记为 $b_A$，块内 $l=G^A a$。由三条同窗腿估计 $\sum_v a_v l_v^3\le J_A(a)$，故原文证明 (9) 中不再需要算子范数，直接得
$$
 \sum_A y_A b_A^3\le C J(f).
 \tag{6}
$$

## 汇总

对 $v\in V_A$，把 $v$ 自身及从 $v$ 接入的全部子树中的坐标 $x$ 合并，设
$$
 h_v^A=\sum_{x\text{ 在此组}}h_xG_{xv}^2,\qquad
 b'_A=\left(\sum_{v,w\in V_A}h_v^A h_w^A G_{vw}^2\right)^{1/2}.
$$
沿祖先逐步展开 $u_v^2=e_v+t_v^2 u_{p_A}^2$，并用各块穿点相关相乘，得到
$$
 \sum_x h_xu_x^2=\sum_A\sum_{v\in V_A}h_v^A e_v,\qquad
 \sum_A(b'_A)^2\le(1-r^4)^{-1}\sum_{x,y}h_xh_yG_{xy}^2.
$$
第二式中固定 $x,y$，最深公共块的贡献正好是 $G_{xy}^2$，再向上每级至多多乘 $r^4$。父接点权在 $h^A$ 中取零。

由 $e_v\le l_v^2+2t_v b_A l_v$，用 (1) 及 (3) 的 $k=3$，得
$$
 \sum_v h_v^A e_v
 \le b'_A\left[
 (C_0 J_A(a))^{1/2}
 +C b_A y_A^{2/3}(C_0 J_A(a))^{1/12}\right].
$$
方括号平方至多为 $C C_0(J_A(a)+ y_A b_A^3)$，因为 $y_A^4\le C_N J_A(a)$ 由[四点刚性第 (5) 式](../dimer-hit/rigidity.md#三条同窗腿的增强)得到，且
$b_A^2 y_A^{4/3}J_A(a)^{1/6}=(y_A b_A^3)^{2/3} y_A^{2/3} J_A(a)^{1/6}$。最后对块应用 Cauchy–Schwarz，结合 (6) 即得 (2)。

没有要求接点后的磁化率与全图相近。三维大立方格只有一个大的双连通块，(1) 本身仍待证明。
