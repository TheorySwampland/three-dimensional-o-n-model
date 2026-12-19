# 带荷偏导的 Pick 性与横向核的不等场比较

以下在任意有限零场铁磁 XY 图的配分函数中另加 $\sum_i(q_i z_i+p_i\bar z_i)$，写 $L(q,p)=\log Z(q,p)$，$z_i=X_i+\mathrm iY_i=e^{\mathrm i\theta_i}$。$q,p$ 实非负但可不相等，所有公式中的偏导均在此处取值。$D_{q,w}$ 表示沿实向量 $w$ 只改变 $q$ 的方向导数。同向物理场 $h$ 对应 $q=p=h/2$。这里给出对[单点钉扎](pin.md)二次型的矩阵单调性和对不必排序的两组实际场的比较。

与已有论证的关系如下。[平行场矩阵比较](../embedding/magnetic.md)通过二分匹配根递归给出 (2)–(3) 和更强的单侧 Riccati 界，[单侧谱表示](../embedding/pencil.md)还给出 (4) 的反向估计。[双场开迹](../walsh/finite/route/gram.md)给出了 (5)–(6) 的 Gram 形式，并把比较扩展至 $h+k\ge0$。下面的短证明把这些符号放在同一个复变量里，同时保留允许变号方向的任意高偶阶和矩条件。应用中的 (7)–(10) 允许被测两点都不在扰动场的支撑上。

## 三阶符号

对任意 $f\ge0$ 及任意**允许变号**的实向量 $w$，

$$
\boxed{\qquad D_{q,w}^2D_{q,f}L\ge0,\qquad
D_{q,w}^2D_{p,f}L\le0.\qquad}\tag{1}
$$

换 $q,p$ 后相同。更一般地，$D_{q,w}^{2k}D_{q,f}L\ge0$、$D_{q,w}^{2k}D_{p,f}L\le0$ 对 $k\ge1$ 成立。

**证明。** 用[单点谱表示证明](../lee/response.md)中非负系数、正负总次数相等的有限 Lee–Yang 多项式 $Z_n$，写 $L_n=\log Z_n$，取对数时只需使用有理对数导数。先设 $q,p$ 处处严格正。在所有源实部正的区域，$D_{q,f}L_n$ 和 $D_{p,f}L_n$ 的实部均非负。确实，单坐标对数导数是该坐标与闭左半平面中各零点之差的倒数和，再用 $f\ge0$。对 $\Im s>0$ 令 $\zeta=\mathrm i e^{-\mathrm i\arg s}$。此时 $\Re\zeta>0$、$\zeta s=\mathrm i|s|$，故

$$
q'=\zeta(q+sw),\qquad p'=\bar\zeta p
$$

的各分量都有严格正的实部。总荷平衡给 $Z_n(q',p')=Z_n(q+sw,p)$，而两个对数导数变换分别带因子 $\bar\zeta,\zeta$。由实部非负可知以下两个实有理函数在上半平面全纯且虚部非负，

$$
H_+(s)=sD_{q,f}L_n(q+sw,p),\qquad
H_-(s)=-s^{-1}D_{p,f}L_n(q+sw,p).
$$

任一这样的有理 Pick 函数可写为

$$
a+bs+\sum_{j}\frac{c_j}{\lambda_j-s},\qquad
a,\lambda_j\in\mathbb R,\qquad b,c_j\ge0 .
$$

这是因为实系数和全纯性只允许实极点，在每个极点从上方各角度趋近可知只能有一阶极点且留数非正。在无穷远取各角度同理，剩余多项式至多一次且斜率非负。因此在 $s=0$ 的 Laurent 展开中每个正奇次系数均非负，包括可能有原点极点的 $H_-$。分别读取 $s^{2k+1}$ 和 $s^{2k-1}$ 即证有限多项式结论。再用紧集上一致收敛和正实点配分函数严格正，传递到原模型及包含零分量的 $q,p$。

进一步，以下两列的任一有限 Hankel 矩阵 $[a_{i+j}]_{0\le i,j\le n}$ 和向前移一位的矩阵 $[a_{i+j+1}]_{0\le i,j\le n}$ 均半正定，

$$
a_k^+=\frac{D_{q,w}^{2k}D_{q,f}L}{(2k)!},\qquad
a_k^-=-\frac{D_{q,w}^{2k+2}D_{p,f}L}{(2k+2)!},
\qquad k=0,1,\ldots.
$$

事实上在有限截断中它们分别是相应 $H_+$、$H_-$ 的正奇次系数。各自都是非负原子 $b\delta_0+\sum_{\lambda_j\ne0}(c_j/\lambda_j^2)\delta_{1/\lambda_j^2}$ 的矩序列。每个矩阵不等式只用有限阶偏导，故可直接取极限。于是例如 $(a_k^\pm)^2\le a_{k-1}^\pm a_{k+1}^\pm$。此处 $a_k^-$ 的索引从二阶变化开始，不把 $H_-$ 的原点极点算进矩列。

## 二次型的 Loewner 单调性

记 $A(q,p)=-\nabla_q^2 L(q,p)$。按[单点钉扎](pin.md)的正半定性证明，沿任意实 $w$ 做非实参数的同一旋转，得到 $A(q,p)\succeq0$。由 (1)，在固定另一组变量时，

$$
q\uparrow\ \Longrightarrow\ A(q,p)\downarrow,\qquad
p\uparrow\ \Longrightarrow\ A(q,p)\uparrow .\tag{2}
$$

源按逐项排序，矩阵按二次型排序。物理场记 $M_i=\langle X_i\rangle_h$、$K_h(i,j)=\langle Y_iY_j\rangle_h$、$C_h(i,j)=\operatorname{Cov}_h(X_i,X_j)$，则 $A_h=A(h/2,h/2)=K_h-C_h$。总荷平衡给 $A(cq,c^{-1}p)=c^{-2} A(q,p)$。因此对 $0<s\le t$，

$$
\frac{s^2}{t^2}A_{sh}\preceq A_{th}\preceq \frac{t^2}{s^2} A_{sh}.
\tag{3}
$$

例如把 $A_{th}$ 写成 $(t/s)^2 A(t^2h/(2s),sh/2)$ 给上界，固定第一变量给下界。取 $s\downarrow0$，得

$$
0\preceq A_{th}\preceq
\frac{t^2}{4}\Big(G_{\cdot h}G_{\cdot h}^{\mathsf T}-
\tfrac12\langle z_i z_j\bar z_h^2\rangle_{0,ij}\Big).
\tag{4}
$$

这里 $G_{ij}=\langle z_i\bar z_j\rangle_0$，角括号表示以 $i,j$ 为矩阵下标，$z_h=\sum h_i z_i$。在 $q=0,p=h/2$ 处按总荷展开，配分函数归一为一，第一和第二次正荷导数分别为 $G_{ih}/2$ 和 $\langle z_i z_j\bar z_h^2\rangle_0/8$，故系数如上。这给[开迹 Gram 核](../embedding/gram.md)对带场二次型的控制。

## 不排序的两组实际场

在 $q=p=h/2$，令 $X_w=\sum w_i X_i$，$Y_f$ 同理。用 $Y\to -Y$ 的对称性，

$$
D_{q,w}^2(D_{p,f}-D_{q,f})L
=4\kappa_h(X_w,Y_w,Y_f)
=4 w^{\mathsf T}(\partial_w K_h) f.
$$

因而对 $h,f\ge0$，任意实 $w$ 都满足

$$
\boxed{\quad w^{\mathsf T}(\partial_w K_h) f\le0.\quad}\tag{5}
$$

沿 $k+t(h-k)$ 积分取 $w=h-k$，得对任意 $h,k\ge0$，

$$
(K_h-K_k)(h-k)\le0,\qquad
M(h)+M(k)\le K_h k+K_k h.\tag{6}
$$

两个向量不等式均为逐坐标比较，用了 $K_h h=M(h)$。这不要求 $h,k$ 逐项有序。它也不等于任意实向量上的 $K_h\preceq K_0$，后者没有在这里证明。

## 单点响应控制横向二点的相对变化

任取 $i,j$，$h\ge0$，记 $c_i=(K_0 h)_i$。有

$$
\boxed{\quad
\left(\sqrt{K_0(i,j)}-\sqrt{K_h(i,j)}\right)^2
\le c_i(c_j-M_j(h)).\quad} \tag{7}
$$

也可以交换 $i,j$。证明对给定 $f=e_j$，把 (5) 的负号作为 $w$ 的非负二次型，分别取两个方向 $e_i,h$。其极化 Cauchy–Schwarz 给

$$
\left(\partial_h K_h(i,j)+h^{\mathsf T}(\partial_i K_h)e_j\right)^2
\le 4(-\partial_i K_h(i,j))\,h^{\mathsf T}A_h e_j .
$$

这里 $h^{\mathsf T}(\partial_h K_h)e_j=-(A_h h)_j$ 来自微分 $K_h h=M(h)$。两项交叉导数同号，因[正交 Ginibre](../lee/response.md)给出 $\partial_i K_h(k,j)\le0$。又

$$
-\partial_i K_h(i,j)
=M_i K_h(i,j)-\langle X_iY_iY_j\rangle_h
\le M_i K_h(i,j).
$$

末项非负可直接把外场和边的指数按分量展开，每个单点偶矩非负。置 $m_i(t)=M_i(th)$，$k_{ij}(t)=K_{th}(i,j)$。将上述比较用于 $th$ 后除去 $t^2$，有

$$
\left|\frac{d}{dt}\sqrt{k_{ij}(t)}\right|^2
\le \frac{m_i(t)}{t}(A_{th}h)_j
\le c_i(A_{th}h)_j.
$$

正边连通时 $k_{ij}(t)>0$，由边展开的一条横向路径可见。不连通时两点函数恒零，结论平凡。最后 $ (A_{th}h)_j=-t\,(m_j(t)/t)'\ge0$。由 $t\le1$，

$$
\int_0^1(A_{th}h)_j\,dt\le c_j-m_j(1).
$$

用积分 Cauchy–Schwarz 即得 (7)。它对非负加权的第一腿 $u$ 也有直接版本，
$$
\left(\sqrt{u^{\mathsf T}K_0 e_j}-\sqrt{u^{\mathsf T}K_h e_j}\right)^2
\le (u^{\mathsf T}K_0 h)(c_j-M_j(h)).
$$
只需在二次型中把 $e_i$ 换成 $u$，并用 $\langle X_uY_uY_j\rangle_h\ge0$。第二腿同样允许任意非负权。

这些推导针对有限图，有限支撑的非负外场及各测试可沿自由盒的局部弱极限传递。式 (7) 单独还不能保证无穷多局部响应的和一致有界。

## 两个探针都可避开源

取 $k,d,u,v\ge0$，$h=k+d$。下面简写 $K_h(u,v)=u^{\mathsf T}K_hv$，$M_u(h)=u^{\mathsf T}M(h)$。把上面的极化论证用于 $d,u$ 两方向和 $v$ 测量，在 $b=k+td$ 处给出

$$
\left(\partial_d K_b(u,v)\right)^2
\le 4 M_u(b) K_b(u,v)\left(-\partial_d K_b(d,v)\right).
$$

理由仍为两个交叉项同号，且 $-\partial_u K_b(u,v)\le M_u(b)K_b(u,v)$。沿 $0\le t\le1$ 积分并用 Cauchy–Schwarz 即得

$$
\boxed{
\left(\sqrt{K_k(u,v)}-\sqrt{K_h(u,v)}\right)^2
\le \left(\int_0^1 M_u(k+td)\,dt\right)
\left(K_k(d,v)-K_h(d,v)\right).
}\tag{8}
$$

两项都只涉及本来非负的外场。积分因子不超过 $M_u(h)$，在 $k=0$ 时不超过 $K_0(u,d)/2$，后者把 (7) 的常数再改进一半。

特别地，设 $k=0,h=tf$，$D_f=-\kappa_4(X_f)$，$c_u=K_0(u,f)$、$c_v=K_0(v,f)$。由[单点谱](../lee/response.md)零点倒数平方上限 $\sqrt{D_f/12}$，

$$
K_0(tf,v)-K_{tf}(tf,v)
=t c_v-M_v(tf)
\le t^3 c_v\sqrt{D_f/12}.
$$

所以对任意 $t\ge0$ 同时有

$$
\boxed{\quad
\sqrt{K_0(u,v)}-\sqrt{K_{tf}(u,v)}
\le \frac{t^2}{\sqrt2}\sqrt{c_u c_v}(D_f/12)^{1/4}.\quad}\tag{9}
$$

若一列图上 $D_f\to0$，则对固定 $t$ 及任意可随图变化的非负探针，只要 $K_0(u,v)\ge\epsilon c_u c_v>0$ 且 $\epsilon$ 一致为正，就有 $K_{tf}(u,v)/K_0(u,v)\to1$，还可容许 $t=o(D_f^{-1/8})$。这给出高斯候选的必要条件。单点谱直接读取的是 $K_{tf}(f,v)$，(9) 没有要求任何一腿等于 $f$，也没有按 $f$ 的最小正值付费。

还可在零场处比较 Taylor 系数。令 $D(v;fff)=-\kappa(X_v,X_f,X_f,X_f)$，$I(uv;ff)=-\operatorname{Cov}(Y_uY_v,X_f^2)$，均在零场读出。$K_{tf}(u,v)=K_0(u,v)-t^2 I(uv;ff)/2+O(t^4)$，同时 $t c_v-M_v(tf)=t^3 D(v;fff)/6+O(t^5)$。在 (8) 中按 $t^4$ 比较，得到

$$
 I(uv;ff)^2\le \tfrac43 K_0(u,v)c_u D(v;fff).
\tag{10}
$$

若 $K_0(u,v)=0$，正场下由非负及单调性仍恒零，故也成立。直接在 (5) 处取首阶还可以保留另一交叉项。

在 (5) 中令背景场为 $t f$，测量为 $v$，除以 $t$ 后令 $t\downarrow0$。令 $Q(w)=-\kappa(X_w,X_f,Y_w,Y_v)$，这是 $w$ 的非负二次型。取 $w=u,f$ 极化。两个交叉项 $-\kappa(X_u,X_f,Y_f,Y_v)$、$-\kappa(X_f,X_f,Y_u,Y_v)=I(uv;ff)$ 都非负。另一方面 $Q(f)=D(v;fff)/3$ 由内部旋转得出，而 $Q(u)\le c_u K_0(u,v)$ 可由上面的 $-\partial_u K_{tf}(u,v)$ 上界取极限直接读出。若保留另一个交叉项，便有更精确的式子

$$
\left(I(uv;ff)-\kappa(X_u,X_f,Y_f,Y_v)\right)^2
\le \tfrac43 Q(u)D(v;fff).
$$

它不声称能对所有不同探针把 (10) 的绝对常数严格减小。在 $u=f$ 情形两个交叉项相等。所需临界尺度上的非消失下界尚未由这些上界推出。

## 纪录尺度上的一致读数

用[自由态两尺度比较式 (7)](../infrared/scale.md)的半径 $R$，$\chi_R=\sum_{Q_R}G_{0x}$，$a_R^2=\chi_R/R^3$。取固定 $L$，非负源满足
$$
\operatorname{supp} f_R\subset Q_{LR},\qquad
\|f_R\|_\infty\le C/(R^3a_R).
$$

对 $i,j\in Q_{LR}$ 有 $c_i=(K_0 f_R)_i\le C_L a_R$，因为行和至多 $\chi_{\lceil2LR\rceil}/2\lesssim_L\chi_R$。同一比较给 $K_0(i,j)\gtrsim_L a_R^2$，并且令 $s_{ij}=\min(1,(1+|i-j|_\infty)/R)$，有 $K_0(i,j)\lesssim_L a_R^2 s_{ij}^{-2}$。写 $D_R=-\kappa_4(X_{f_R})$，这是本节的四阶量。由 (9)，

$$
\begin{aligned}
0\le 1-\frac{K_{t f_R}(i,j)}{K_0(i,j)}
&\le C_L t^2 D_R^{1/4},\\
0\le \frac{K_0(i,j)-K_{t f_R}(i,j)}{a_R^2}
&\le C_L t^2 D_R^{1/4}/s_{ij}.
\end{aligned}
$$

因而若 $D_R\to0$，固定强度甚至 $t_R=o(D_R^{-1/8})$ 时横向核的相对误差在整个盒中一致趋零。包括邻边、重合点和源以外的点。第二式还在 $s_{ij}\gg t_R^2D_R^{1/4}$ 的位置给自然自旋方差尺度上的绝对误差趋零。固定 $R$ 先除以 $t^2$ 再令 $t\downarrow0$，得到

$$
0\le-\operatorname{Cov}(Y_i Y_j,X_{f_R}^2)
\le C_L a_R^2D_R^{1/4}/s_{ij}.
$$

这些是高斯候选的逐点必要条件，不含对 $D_R$ 的一致正下界。尤其在尚无 $D_R$ 收敛速率时，不能把最后一个绝对误差估计一直推到固定格步距离。
