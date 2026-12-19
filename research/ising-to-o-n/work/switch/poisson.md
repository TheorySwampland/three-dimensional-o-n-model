# 用非负稀疏源替换有符号方向的自碰项

在[有符号导数](velocity.md)的条件下，若能将随机负侧源取成非负，实对称表示中的异号项便消失。下面精确计算一种保持方差和二点投影的替换所引入的额外代价。这里「负侧」指耦合 $\bar z$ 的一侧，非负指系数实数非负。

## 谱比较

取固定 $b\ge0$、$f\ge0$ 及任意实 $v$，记
$$
T_v(b)=\tfrac13\partial_{a,v}p_3(f,b).
$$
由[单侧谱表示](../embedding/pencil.md)交换左右方向，取三元确定行列式表示，其中 $f,v$ 方向分别对应实对称矩阵 $A,B$。于是
$$
T_v(b)=\operatorname{tr}(A^2 B),\qquad
|T_v(b)|^2\le p_4(f,b) p_2(v,b).
\tag{1}
$$
先在有限匹配截断、全部正源下证明，再按系数传极限。因 $v$ 可依赖 $b$，任意随机选择都给出
$$
|\mathbb E T_v(b)|^2\le\mathbb E p_4(f,b)\;\mathbb E p_2(v,b).
$$

## 保持方差的 Poisson 方案

假设 $f_i,u_i>0$ 于取样窗口，$w_i=f_i/u_i$，窗外 $f,w$ 均为零，$f^\mathsf T G f=1$。取 $\lambda>0$，独立抽 $N_i\sim\operatorname{Poisson}(\lambda^2 f_i u_i)$，并设
$$
b_i=N_i/(\lambda u_i),\qquad v_i=b_i-\lambda f_i.
$$
期望抽取总数恰为 $\lambda^2$。$v_i$ 的方差、三阶累积量、四阶累积量分别为
$$
w_i,\qquad c_i=w_i/(\lambda u_i),\qquad d_i=w_i/(\lambda^2u_i^2).
$$
以下求和均在取样窗，$r=\sum_iw_i R_f(ii)$，$L=1$，$B=\operatorname{tr}(WGWG)$，$Q=\sum_i w_i z_i^2$。有
$$
\begin{aligned}
\mathbb E p_2(v,b)
 &=\lambda^2 r+2B-\tfrac12\mathbb E_{\rm spin}|Q|^2
   +\lambda\sum_i c_i u_i+\tfrac12\sum_i d_i ,\tag{2}\\
\mathbb E T_v(b)
 &=\operatorname{tr}(W G W R_f)+r+
 2\lambda^2\sum_iw_i u_i(R_f f)_i\\
 &\quad+\frac\lambda2\sum_i c_i
 \Big((R_f f)_i+u_i R_f(ii)+u_i^3\Big)
 +\frac13\sum_i d_i\Big(R_f(ii)+u_i^2/2\Big).
\tag{3}
\end{aligned}
$$
其中写 $R_f(ii)$ 表示 $R_f(i,i)$。证明 (2) 只需在 $J(vv;bb)$ 展开 $b=\lambda f+v$，高斯配对按[四次有符号量](velocity.md#四次有符号量有界)，再用 $J(ii;if)=u_i/2$、$J(ii;ii)=1/2$。

对任意三次多项式 $P$，直接比较矩有
$$
\mathbb E[v_i P(b)]
=w_i\mathbb E\partial_i P(b)+\tfrac12c_i\mathbb E\partial_i^2 P(b)
 +\tfrac16d_i\mathbb E\partial_i^3P(b).
$$
取 $P=\partial_{a_i}p_3(f,b)/3$，由同址微分有
$$
\partial_i P(b)=(Gb)_i(R_f b)_i+u_i(R_b f)_i .
$$
再次微分用 $2J(if;if)=u_i^2$，求和得 (3)。

## 不能忽略的项

非负性还给
$$
\mathbb E p_4(f,b)\ge\sum_i d_i p_4(f,e_i)
\ge\sum_i d_i\frac{R_f(ii)^3}{u_i^2}
\ge\frac1{8\lambda^2}.
\tag{4}
$$
第一步把 $b=\lambda f+v$ 展开。纯四次 $v$ 项的高斯配对非负，额外的四同项正是所列的和。两次及三次 $v$ 项经期望只含一个重复位置，剩余方向为 $f$。这两个方向有共同正半定行列式表示，所以相应迹为非负。第二步对单位置非负逆根列 $x$ 用 $(\sum x^2)^3\le(\sum x)^2\sum x^4$。最后用 $R_f(ii)\ge u_i^2/2$。

例如行和恒定的窗口，记 $u_i=\sqrt g$，则 $\sum_i w_i=1/g$。在 (2) 中三同及四同贡献分别为 $1/g$ 与 $1/(2\lambda^2g^2)$。在 (3) 中四同项介于 $1/(3\lambda^2g)$ 和 $1/(2\lambda^2g)$。故即使原来的加权平方泡图有界，若先固定 $\lambda$ 再使 $g\to0$，也不能在 (1) 中保留左侧的有符号高斯贡献而把右侧仍按 $O(B)$ 的四次有符号量估计。这是具体替换中的同址自碰代价，不排除更精细的相消或不同的随机源。
