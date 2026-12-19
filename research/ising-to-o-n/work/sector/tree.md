# 树上任意分量数的单泡不等式

本节给出自由边界、零场、非负边耦合的有限树上 $O(N)$ 模型的直接证明。它包括 Ising 和 XY。没有假定标度极限或任何临界性质。一般三维格点图的环路在树证明中没有对应项。

## 定理

各点 $s_x$ 取单位球 $S^{N-1}$ 上均匀概率测度，整数 $N\ge1$。每条边的指数为 $\beta_e s_x\cdot s_y$，$0\le\beta_e<\infty$。取实权 $f\ge0$，记

$$
G_{xy}=\mathbb E[s_x\cdot s_y],\quad B_{xy}=G_{xy}^2,\quad
u=Gf,\quad M=\sum_x f_x s_x,\quad V=\mathbb E|M|^2,\quad
J_N(f)=\tfrac12[(N+2)V^2-N\mathbb E|M|^4].
$$

平方向量 $u^2$ 按坐标平方。则

$$
\boxed{ (u^2)^{\mathsf T}B^{-1}u^2 \ \le\ \frac95 J_N(f). }
\tag{1}
$$

等价地，对任意实权 $h$，允许异号，

$$
\left(\sum_x h_x u_x^2\right)^2
\le\frac95 J_N(f)\sum_{x,y}h_x h_y G_{xy}^2.
\tag{2}
$$

固定任意单位向量 $e$，由旋转不变性，

$$
-\kappa_4(M\cdot e)=\frac{6}{N^2(N+2)}J_N(f).
\tag{3}
$$

特别地，$J_1=-\kappa_4/2$ 与 Ising I 约定一致。$J_2=2V^2-\mathbb E|M|^4$ 是[匹配表示](matching.md)中 $J(ff;ff)$ 的两倍。[Ising I 的有限图定理](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/FourPoint/Finite.lean)经同窗混合给出一般图非负 $h$ 下的常数 $18$，这里在树上得到较小常数，且可用任意实 $h$。

## 沿边传递

任取树根 $o$。自根朝叶生成自旋，给定父点 $p$ 后，子点 $v$ 独立按密度正比于 $\exp(\beta_{pv} s_p\cdot s_v)$ 取值。归一化常数不依赖父自旋，故恰给自由边界 Gibbs 律。写 $t_v=\mathbb E(s_v\cdot s_p)\in[0,1)$，则

$$
\mathbb E[s_v\mid s_p]=t_v s_p,\qquad
G_{xy}=\prod_{v:\,(p,v)\in[x,y]} t_v .
$$

当 $N\ge2$ 时，还可写

$$
\mathbb E[s_vs_v^{\mathsf T}\mid s_p]
=(1-q_v)I/N+q_v s_p s_p^{\mathsf T},\qquad
0\le q_v\le t_v^2.
\tag{4}
$$

给出 (4) 的直接证明。略去下标，令 $r=s_v\cdot s_p$，其分布在 $(-1,1)$ 上正比于 $(1-r^2)^{(N-3)/2}e^{\beta r}\,dr$。故 $q=(N\mathbb E r^2-1)/(N-1)$。$\mathbb E r^2$ 对 $\beta$ 的导数为 $\operatorname{Cov}(r^2,r)$，也就是 $|r|^2$ 与 $|r|\tanh(\beta|r|)$ 的协方差，非负。故 $q\ge0$。对 $(1-r^2)^{(N-1)/2}e^{\beta r}$ 分部积分得

$$
t/\beta=\frac{1-\mathbb E r^2}{N-1}\quad(\beta>0).
$$

此量递减，所以 $t'=\mathbb E r^2-t^2\le t/\beta$，即 $q\le t^2$。$\beta=0$ 时由连续性成立。

## 逐叶消去

令 $T_v$ 为 $v$ 的后代子树，含 $v$，定义

$$
y_v=\sum_{x\in T_v}f_xG_{vx},\qquad
b_v=\sum_{x\notin T_v}f_xG_{px}\quad(v\ne o).
$$

对每个 $v\ne o$，有

$$
u_v=y_v+t_v b_v,\qquad u_p=b_v+t_v y_v,\qquad
y_p=f_p+\sum_{v:\,v\text{ 的父点为 }p} t_v y_v.
\tag{5}
$$

由叶向根把权 $y=y_v$ 替换为加到父点的 $ty$。固定一步，写 $A$ 为当前权在未删其余点上的自旋和，不含 $v$ 的贡献。已删子树传上来的权都是非负的，且 $\mathbb E[A\cdot s_p]=b_v=b$，由树路径分解可知不受其他分支的消去次序影响。记 $t=t_v$、$q=q_v$。对 $N\ge2$，直接将 $|A+y s_v|^4$ 展开，用 (4) 与缩并后的 $|A+ty s_p|^4$ 比较得到

$$
\begin{aligned}
J_N(A+y s_v)-J_N(A+ty s_p)
&=(1-t^4)y^4+4t(1-t^2)y^3 b\\
&\quad+2N(t^2-q)y^2
\mathbb E\left[(A\cdot s_p)^2-|A|^2/N\right].
\end{aligned}
\tag{6}
$$

此处 $J_N$ 的自变量直接写成自旋和。为核对系数，二阶矩之差为 $(1-t^2)y^2$。四阶矩之差为

$$
(1-t^4)y^4+4t(1-t^2)y^3 b+
(2+4/N)(1-t^2)y^2\mathbb E|A|^2+
4(q-t^2)y^2\mathbb E[(A\cdot s_p)^2-|A|^2/N].
$$

(6) 最后一行非负。以 $p$ 为根看剩余树，对 $A$ 中任意两点 $i,j$ 及其最近公共祖先 $w$，条件于 $s_w$ 并用 (4) 迭代，得到

$$
\mathbb E[(s_i\cdot s_p)(s_j\cdot s_p)-s_i\cdot s_j/N]
=G_{iw}G_{jw}(1-1/N)\prod_{e\in[p,w]}q_e\ge0.
$$

包括 $i=j$ 和 $w=i$ 的情形在内，空积为一。$N=1$ 时直接展开得到 (6) 的第一行，最后一行消失。根的单点贡献为 $y_o^4$。总之

$$
J_N(f)\ \ge\ y_o^4+\sum_{v\ne o} L_v,\qquad
L_v=(1-t_v^4)y_v^4+4t_v(1-t_v^2)y_v^3 b_v .
\tag{7}
$$

对同一组边参数 $t_v$，(7) 右端也恰好是 Ising 模型的 $J_1$。这是一个逐边选取耦合使二点函数相同的比较。它没有把两个不同模型在同一个逆温度下的二点函数设成相同。

## 逆二次型

树上核 $B$ 是一组辅助高斯变量的协方差。根处取标准高斯，沿边令子点为父点的 $t_v^2$ 倍加独立方差 $1-t_v^4$ 的中心高斯。所有这些方差都为正。由联合密度的平方项，对任意实向量 $w$，

$$
w^{\mathsf T} B^{-1}w=w_o^2+\sum_{v\ne o}
\frac{(w_v-t_v^2 w_p)^2}{1-t_v^4}.
$$

令 $w=u^2$，每条边的和项记为 $E_v$。有单边不等式

$$
E_v\le\frac95 L_v+\frac8{15}\left(t_v y_v u_p^3-y_v u_v^3\right).
\tag{8}
$$

验证时先取 $y,t>0$，写 $r=t b/((1+t^2)y)$。依 (5)，

$$
\frac{E_v}{(1-t^4)y^4}=1+4r+4r^2,\qquad
\frac{L_v}{(1-t^4)y^4}=1+4r,\qquad
\frac{t y u_p^3-y u_v^3}{(1-t^4)y^4}
=-1-3r+\frac{(1+t^2)^2}{t^2}r^3.
$$

因 $(1+t^2)^2/t^2\ge4$，(8) 右端减左端除以上述公分母后，至少为

$$
\frac4{15}(1+8r)(1-r)^2\ge0.
$$

零权或零耦合由连续性处理。求和时 (5) 给出

$$
\sum_{v\ne o}(t_v y_v u_p^3-y_vu_v^3)
=y_o u_o^3-\sum_p f_p u_p^3\le y_o^4.
$$

根项为 $u_o^4=y_o^4$，且 $1+8/15\le9/5$。结合 (7) 即证 (1)。对正定 $B$ 用 Cauchy–Schwarz 得 (2)，反向取 $h=B^{-1}u^2$。

## 可用范围

证明在有限森林上按分支求和也成立。无限局部有限树的自由态可在任意有限支撑上取包含其连通包的有限子树，边缘分布不受更远分支影响，故 (2) 原样成立。

给树内两个不同点增加一条边形成环后，环上顶点给定其余自旋的条件期望通常不再是单个自旋的线性函数，(5) 的路径分解与 (6) 的收缩都需要替代。比较二点函数相同的连续自旋与 Ising 在一般图上也有独立困难。这里不由树上的常数推出三维格点非高斯性。
