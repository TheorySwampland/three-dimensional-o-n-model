# 有符号边的绕数二阶比较和中点的 Fourier 符号

研究推导，待复核。对有限零场 XY，用 $d_e$ 表示一条定向格边的起点减终点。普通边权 $J_e\ge0$，允许另有逐边实数 $|K_e|\le J_e$，不要求负边可经点反号除去。写

$$
 Z_K(t)=\int e^{\sum_e K_e\cos(d_e\cdot\theta+t_e)}d\theta,\qquad
             B_K=-\nabla^2\log Z_K(t)\big|_{t=0}.
$$

当所有边非负时，$B_K$ 正是无源整数净流的二阶矩矩阵。下面保留 $K$ 可能有负分量时的定义。

## 有符号比较

有

$$
                       \boxed{\quad B_K\preceq B_J .\quad}            \tag{1}
$$

事实上，在两份积分 $Z_J(a) Z_K(b)$ 中，将对应角表分别换成 $\alpha-\gamma,\alpha+\gamma$。取 $a=u-v,b=u+v$，逐键的联合指数为

$$
 (J_e+K_e)\cos(d_e\cdot\alpha+u_e)\cos(d_e\cdot\gamma+v_e)
   +(J_e-K_e)\sin(d_e\cdot\alpha+u_e)\sin(d_e\cdot\gamma+v_e).
$$

故 $Z_J(u-v)Z_K(u+v)$ 在 $u,v$ 上是实正定核。沿两侧同一个方向各微分一次，在 $u=v=0$ 取值，结果非负。这也可以用两点差商直接得到。单侧一阶导在零处为零，除以配分后就是 (1)。

该核还给任意 $w$ 上的有限位移

$$
       \frac{Z_K(w)}{Z_K(0)}\ge \frac{Z_J(w)}{Z_J(0)} .
$$

取 $u=w/2,v=-w/2$ 用两点 Cauchy 即可。

## 中点的两个符号

下文假定图连通且 $J_e>0$。用[中点流](../interface/transport.md#中点流的协方差恒等式)的记号，

$$
 \begin{aligned}
 A_b&=\sum_{\operatorname{div}n=b}\prod_e I_{|n_e|}(J_e/2),&
 G(q)&=\frac{\sum_b A_b A_{b-q}}{Z_J(0)},\\
 P(b)&=\frac{A_b^2}{Z_J(0)},&
 Q_q(b)&=\frac{A_b A_{b-q}}{G(q)Z_J(0)} .
 \end{aligned}
$$

令 $C(b)$ 是单份半强度赋值给定散度为 $b$ 后的净流协方差矩阵。对任意实点表 $t$，有

$$
 \boxed{\begin{aligned}
  \mathbb E_P[(C-\mathbb E_PC)\cos(t\cdot b)]&\preceq0,\
  \mathbb E_P[(C-\mathbb E_PC)\cosh(t\cdot b)]&\succeq0,\
       \mathbb E_{Q_q}\cos(t\cdot b)&\le \mathbb E_P\cos(t\cdot b).
 \end{aligned}}                                                     \tag{2}
$$

给定 $b$ 后取独立同分布的两份半强度赋值 $n,n'$。令 $X=n-n'$，则 $\mathbb E[XX^{\mathsf T}\mid b]=2C(b)$，且 $X$ 在 $P$ 的混合中为原无源净流。把 $e^{\mathrm i t\cdot b}$ 分到两边，各给一半。再给 $X$ 一个实边相位 $w$，相减的 Bessel 卷积给

$$
       \mathbb E_P e^{\mathrm i t\cdot b+\mathrm i w\cdot X}
        =\frac{Z_K(w)}{Z_J(0)},\qquad
                  K_e=J_e\cos(d_e\cdot t/2).
$$

在 $w=0$ 取负二阶导，再去掉均值，得到 (2) 第一行的左边等于 $Z_K(0)(B_K-B_J)/(2 Z_J(0))$。改 $t$ 为纯虚数，边强变成 $J_e\cosh(d_e\cdot t/2)\ge J_e$，同理用 (1) 得第二行。有限图中各阶指数矩都有限。

对 $Q_q$ 作同一卷积，得到

$$
       \mathbb E_{Q_q} e^{\mathrm i t\cdot (b-q/2)}
            =\frac{Z_K(0)}{Z_J(0)}
                       \frac{\langle e^{\mathrm i q\cdot\theta}\rangle_K}{G(q)} .
$$

取模后最后一项至多一，可直接用本页第一节的双角核在零时的正性，对两侧插入同一 $\sin(q\cdot\theta)$ 或同一余弦。故第三式成立。

## 有限噪声下的推论

令 $F$ 是零和整数表格上的偶正定函数，$F(0)<\infty$。则

$$
       \mathbb E_P[(C-\mathbb E_PC)F(b)]\preceq0,\qquad
       \mathbb E_{Q_q}F(b)\le\mathbb E_P F(b).
$$

可由离散 Fourier 表示或在有限整盒中把 $F(x-y)$ 对双边指数向量取二次型、除体积，再放大盒子得到。特别取
$F(b)=\Pr(b+\tilde b=0)$，其中 $\tilde b$ 为额外独立无源中点表的有限份和，或再加任意一张特征函数非负的对称噪声表。则在该和等于零的条件下，原来的 $C(b)$ 均值不增。

这些符号在 $P$ 上按各个频率成立。仍未推出 $\mathbb E_{Q_q} C-\mathbb E_P C\succeq0$。第一式不能直接取 $F=-A_{b-q}/A_b$，这个函数一般无界。

反过来想用第三式，需要 $C_{ee}(b)$ 至少有相应的条件负定性，四边形已经不满足。按 $0,1,2,3$ 排一圈，四边等强，取 $e=01$。令边强趋于零，$b=0$ 或者 $b$ 为相邻两点的单位荷差时，$C_{ee}(b)\to0$，因为最低次数的赋值唯一。$b=\delta_0-\delta_2$ 时两条最短路各占一半，$C_{ee}(b)\to1/4$。这些极限可由 Bessel 级数直接取得，二阶矩的尾项也从更高次数开始。若条件负定，在三点 $0,\delta_0-\delta_1,\delta_0-\delta_2$ 上取系数 $1,-2,1$，则所得二次型应非正，实际极限为 $1/2$。
