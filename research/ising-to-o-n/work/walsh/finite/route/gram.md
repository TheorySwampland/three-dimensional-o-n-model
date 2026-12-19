# 双场开迹恒等式与横向核的逐行反单调性

设 $J$ 为有限图上的非负铁磁 XY 耦合，单点为单位圆 Haar 概率。允许任意实纵场 $h,k\in\mathbb R^V$，作用量为 $\sum J_{xy}\cos(\theta_x-\theta_y)+\sum h_x\cos\theta_x$。写
$$
X_x=\cos\theta_x,\qquad Y_x=\sin\theta_x,\qquad
m_x(h)=\langle X_x\rangle_h,\quad
K_h(x,y)=\langle Y_xY_y\rangle_h,\quad
L_h(x,y)=\operatorname{Cov}_h(X_x,X_y).
$$
共同转角分部积分给 $K_h h=m(h)$，包括有符号场。

## 定理

对每对点 $x,y$ 存在公共实 Hilbert 空间和关于实场光滑的向量 $W_{xy}(h)$。令 $Q(h,k)_{xy}=\langle W_{xy}(h),W_{xy}(k)\rangle$，则
$$
\begin{aligned}
Q(h,k)_{xy}&=Q(h,k)_{yx},\qquad Q(h,k)=Q(k,h),\\
Q(h,h)&=2K_h,\qquad Q(h,-h)=2L_h,\\
Q(h,k)(h+k)&=2(m(h)+m(k)).
\end{aligned}                                                 \tag{1}
$$
这里的内积核是**固定 $x,y$，在外场变量中半正定**。没有断言不同 $x,y$ 共享同一 Gram 矩阵。

直接推得逐元 $|L_h(x,y)|\le K_h(x,y)$。更重要的是，逐点 $x$ 有
$$
\boxed{\displaystyle
[(K_k-K_h)(h-k)]_x
=\frac12\sum_y(h_y+k_y)\|W_{xy}(h)-W_{xy}(k)\|^2 .}        \tag{2}
$$
因此只要 $h+k\ge0$ 逐元成立，右端非负，不要求 $h,k$ 可比或分别非负。特别地，对任意 $s\ge0$ 及任意实扰动 $b$，
$$
K_{s+b} b\le K_{s-b} b.                                      \tag{3}
$$
若 $h+k$ 有负项，(2) 仍成立，不能从右端直接读出符号。

## 轨道构造

沿用[首段轨道空间](prefix.md)的 $\rho_{xy},p,s$。为避免记号混淆，这一节 $s$ 专指披露的内部 $D$ 层有向边之散度。对每个实际点也用点名表示单位电荷。定义
$$
q_+=\frac{y-x-s}{2},\qquad q_-=\frac{-x-y-s}{2},\qquad
U_h^\pm=\frac{Z_{J^p}(ph;q_\pm)}{Z_J(h;0)},
\quad W_{xy}(h)=(U_h^+,U_h^-)\in L^2(\rho_{xy})\oplus L^2(\rho_{xy}).
$$
这里 $q_+$ 总荷为零，$q_-$ 总荷为 $-1$，故同时反号全部纵场有 $U_{-h}^+=U_h^+$、$U_{-h}^-=-U_h^-$。写
$$
A_{xy}(h,k)=\int U_h^+U_k^+\,d\rho_{xy},\qquad
B_{xy}(h,k)=\int U_h^-U_k^-\,d\rho_{xy}.
$$
反向第一条轨道且反转所有 $D$ 内部步使 $q_+$ 反号；反向第一条轨道且保留 $D$ 各边的实际方向使 $q_-$ 不变。因此 $A,B$ 均在 $x,y$ 中对称。显然在 $h,k$ 中也对称。

先取 $h,k\ge0$。收缩后模型的两份流分别为带 $h$ 的红流和带 $k$ 的蓝流。内部边在 $A$ 层保持原方向，在 $D$ 层反转红色、保留蓝色。外场边同样分红蓝，蓝色外场在两层同向，不能将它作为通常的定向桥理解。只在 $A$ 内部均匀配对，$D$ 求和时只检验守恒。

取红源 $x$，从其 $A$ 层端头沿出入双射走，直到第一条场腿。若为 $y$ 的红腿，删去披露部分后 $A$ 余散度零，$D$ 余散度 $-x+y-s$，红蓝分别余 $-q_+,q_+$。该腿给权 $h_y/2$。若为 $y$ 的蓝腿，$D$ 余散度为 $-x-y-s$，改为 $-q_-,q_-$，腿权 $k_y/2$。每个端点外场的次数可由选择标号消去相应下降阶乘，剩余配对的分母按[首段轨道的阶乘积分](prefix.md)精确处理。于是
$$
2m(h)=A(h,k)h+B(h,k)k,\qquad 2m(k)=A(h,k)k+B(h,k)h.             \tag{4}
$$
第二式由两色交换，$D$ 的逐边取向同时反号得到。相加就是 (1) 的末式，因 $Q=A+B$。

## 对角项

$A(h,h)=G^h-mm^{\mathsf T}=K_h+L_h$ 已在[首段证明](prefix.md)中得到。要计算 $B(h,h)$，把两份外场都换成到同一幽灵点 $g$ 的实边。第一份带 $x-g$、第二份带 $g-y$。在 $A$ 层是 $x-y$，在 $D$ 层为 $2g-x-y$。限制 $A$ 的开迹避开 $g$。披露路径后剩余 $D$ 的内部散度 $-x-y-s$，故这一事件恰有质量 $B(h,h)_{xy}$。不加限制的总质量为 $m_xm_y$。在 $g$ 处拆去 $A$ 配对，若开迹经过 $g$，反转 $y$ 与 $g$ 间的一段，即改成 $A$ 源 $x+y-2g$。反过来两端同号，必须通往 $g$，所以保权。$D$ 不动，新源还原为一份 $x+y-2g$ 和一份真空。因此
$$
B(h,h)_{xy}=m_xm_y-\langle\cos(\theta_x+\theta_y)\rangle_h
=K_h(x,y)-L_h(x,y).                                          \tag{5}
$$
$x=y$ 时两端保持标签，长度零的开迹照样计入避开事件。由 (5) 与 $U_{-h}^\pm$ 的奇偶性得到 (1) 的两个对角式。

对有符号实场，所有等式可以按绝对收敛逐项展开。确实，未归一化的每条场腿可用相应模长代替。取 $h=k=0$ 且不要求 $q_\pm$ 扇区非空，也可直接见到 $\rho_{xy}$ 有限。对长 $n$ 的路径，每点出发 $r_v$ 次则其辅助变量积分至多 $1/r_v!$，故总和被 $C(J,V)^n/n!$ 控制。紧集上分子及其任意有限阶导数一致有界，实场分母严格正，故这些向量在实场中光滑。各式推广并不需要把带负场边的展开当成概率。

## 响应算子和导数

由 (1) 对 (2) 的右端展开，
$$
(K_h+K_k)(h+k)-Q(h,k)(h+k)=(K_k-K_h)(h-k).
$$
对任意实 $f$ 和 $h\ge0$ 令 $k=h+\epsilon f$ 再除以 $\epsilon^2$ 取极限，得
$$
\boxed{\displaystyle
-[(\partial_f K_h) f]_x=\sum_y h_y\|\partial_f W_{xy}(h)\|^2
\ge\frac12\sum_{y:K_h(x,y)>0}h_y
\frac{(\partial_f K_h(x,y))^2}{K_h(x,y)} .}                     \tag{6}
$$
右端用 $\partial_f K_h(x,y)=\langle W_{xy},\partial_f W_{xy}\rangle$。允许 $h_y=0$，因先用等式后取极限。故映射 $h\mapsto-K_h(x,\cdot)$ 在正正交象限上是单调算子，其雅可比的对称部分半正定。相应的对称双线性型为
$$
-\tfrac12[(\partial_f K_h)g+(\partial_g K_h)f]_x
=\sum_y h_y\langle\partial_f W_{xy}(h),\partial_g W_{xy}(h)\rangle .
$$
这与[正场横向核逐项随场下降](../../../lee/response.md)有不同用途，特别是 $f,g$ 可以带符号。它也不直接给出任意有符号背景场下相对于零场的协方差支配。

对非负场还有平方根形式，
$$
\sum_y\|\sqrt{h_y}W_{xy}(h)-\sqrt{k_y}W_{xy}(k)\|^2
=\sum_y(\sqrt{h_y}-\sqrt{k_y})^2 Q(h,k)_{xy}.                  \tag{7}
$$
它由 (1) 直接展开得出。令 $p_y(h)=h_y K_h(x,y)$，这是未归一化的读数，$\sum_y p_y(h)=m_x(h)$。取每个分量的范数，由 (7) 和 Cauchy 得
$$
\sum_y\left(\sqrt{p_y(h)}-\sqrt{p_y(k)}\right)^2
\le\sum_y(\sqrt{h_y}-\sqrt{k_y})^2\sqrt{K_h(x,y)K_k(x,y)}.
$$
在严格正场微分时给出
$$
\sum_{y:p_y(h)>0}\frac{(\partial_f p_y(h))^2}{p_y(h)}
\le\sum_y\frac{f_y^2}{h_y}K_h(x,y).
$$

## 单射线核

固定 $f\ge0$，令 $M(t)=f^{\mathsf T}m(tf)$。由 (4) 分别收缩并解二元方程，在 $s^2\ne t^2$ 时，
$$
\begin{aligned}
f^{\mathsf T}A(tf,sf) f&=2\frac{tM(t)-sM(s)}{t^2-s^2},\\
f^{\mathsf T}B(tf,sf) f&=2\frac{sM(t)-tM(s)}{s^2-t^2}.
\end{aligned}
$$
对角值由连续性给出。这同[双匹配的割线分解](../../../dimer-hit/secant.md)相容。本文的向量表示直接使用有限 XY 图，并同时保留两个任意实场与每个自由端点。

## 有符号补偿的逐点界

给定两个非负场 $u,b$，写 $p=u+b$、$q=u-b$，$\Delta=\log(Z(p)/Z(q))$。由 (1) 及每一项的 Cauchy 不等式，
$$
|m_x(p)+m_x(q)|\le2\sqrt{(K_pu)_x(K_qu)_x}.
$$
将 $q$ 改为 $-q$ 得到差的版本，右边用 $b$ 代替 $u$。$K_q$ 的未归一化分子按边和场展开后，单项式系数非负，因为每个格点上的 $X,Y$ 都必须各自出现偶数次。因此逐项 $0\le K_q\le e^\Delta K_p$，非负性也由 (1) 直接得到。于是
$$
\begin{aligned}
|m_x(p)+m_x(q)|&\le 2e^{\Delta/2}(K_p u)_x\le2e^{\Delta/2}m_x(u),\\
|m_x(p)-m_x(q)|&\le 2e^{\Delta/2}(K_p b)_x\le2e^{\Delta/2}m_x(b).
\end{aligned}
$$
特别地，在满足 $m_x(u-b)=0$ 的任意活跃点，正场单调性给出
$$
m_x(b)\le 2e^{\Delta/2}m_x(u).
$$
结合[对向扭转界](../opposite.md)，因子至多为 $2\exp(\pi^2 T(u,b)/4)$。因此对补偿代价有界的场，这是一条逐点界。它本身不能推出该代价一致有界。这里也没有证明任意补偿场都能达到指定的分离压强。
