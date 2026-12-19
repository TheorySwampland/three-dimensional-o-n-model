# 四分量平面力矩与加权压强

在有限铁磁 $O(4)$ 图上，取前两轴 $X,Y$ 为端角平面，$Z,U$ 为另外两轴。设两组外端 $A,B$，$A$ 标签 $a$ 的角为 $\theta_a$，$B$ 角为零。端点可以是固定自旋，也可以是施加给若干点的场腿。记 $b$ 为 $B$ 在内点上的非负场强，$h^a$ 为标签 $a$ 的场强，$d_a$ 是 $a$ 与 $B$ 的直接耦合之和。令
$$
 K_\theta(i,j)=\langle Z_i Z_j\rangle_\theta,\qquad
 t_a=d_a+b^{\mathsf T} K_0 h^a,\qquad T=\sum_a t_a .
$$
$K_0$ 是全对齐场下的横向核。$t_a$ 为全对齐时 $a$ 和整体 $B$ 的标签角混合导数。记 $\mathcal J_B(\theta)$ 为 $B$ 的共同角在零处的对数配分导数。端点 $A$ 之间直接相连的边不影响这一导数。下文允许在 $A$ 中放恒取零角的额外非负背景场。

**主要结论。** 对四分量模型，任意 $0\le\theta_i<\pi$ 有
$$
 \boxed{\quad
 \sum_i t_i\sin\theta_i\le\mathcal J_B(\theta)
 \le 2\sum_i t_i\tan(\theta_i/2).\quad}
$$
对任意 $|\theta_i|\le\pi/2$，沿用[端角最大值原理](cone.md)的记号，有
$$
 \boxed{\quad
 0\le F_B(\theta)\le 4\sum_i t_i\log\sec(\theta_i/2)
             \le\frac{8\log2}{\pi^2}\sum_i t_i\theta_i^2 .\quad}
$$
力矩上界本身适用于任意 $N\ge4$。四分量时的全部结论与 [XY 端角力矩](../continuity/torque.md)的实角界有相同常数。证明使用[易面 Lorentzian 收缩与弦定位](lorentz.md)，不假设四分量的多元 Lee–Yang 性质。

## 未受场坐标的比较

对**任意实端角**有逐项比较
$$
 \boxed{\quad K_\theta(i,j)\ge K_0(i,j)\ge0.\quad}                       \tag{1}
$$
确实，按[源场 Rayleigh 比较](vector.md)分成 $2+2$ 两块，投影到 $XY$ 的长度平方为 $r_i$。给定 $r$ 后首块为外场带角的 XY，第二块为零场 XY，耦合分别为 $J_{ij}\sqrt{r_ir_j}$ 和 $J_{ij}\sqrt{(1-r_i)(1-r_j)}$。全对齐时的振幅律 $\nu_0$ 满足 FKG。转角时的振幅律 $\nu_\theta$ 对 $\nu_0$ 的密度正比于首块的角配分比。由 [XY 相位单调性](../lee/phase/rayleigh.md)，这个比随 $r$ 逐项不增，故 $\nu_\theta$ 受 $\nu_0$ 随机支配。而给定 $r$ 后的 $Z_i Z_j$ 均值为第二块的点积相关乘 $\sqrt{(1-r_i)(1-r_j)}/2$，由 Ginibre 随 $r$ 逐项不增，给出 (1)。第三轴为唯一剩余坐标的 $O(3)$ 情形只要将第二块换成 Ising，去掉分母二，也有 (1)。

令 $x=b+\sum_a h^a\cos\theta_a$、$y=\sum_a h^a\sin\theta_a$。在 $Y,Z$ 平面作整体旋转，对 $Z_i$ 分部积分得
$$
 \langle Y_i\rangle_\theta=\sum_j K_\theta(i,j)y_j .
$$
因此在 $0\le\theta_a\le\pi$ 时
$$
 \boxed{\quad
 \mathcal J_B(\theta)
   =\sum_a\sin\theta_a\,[d_a+b^{\mathsf T} K_\theta h^a]
   \ge\sum_a t_a\sin\theta_a .\quad}                                  \tag{2}
$$
这也给每个内点横向磁化的单独下界，直接使用 Ward 等式即可。若 $\theta_*:=\max_a\theta_a<\pi$，则右端至少为 $2\cos^2(\theta_*/2)\sum_a t_a\tan(\theta_a/2)$。这里不需要四分量的 Lee–Yang 定理。

## 共同角与一般上界

令所有 $A$ 端共用 $\varphi\in[0,\pi)$。把 $T(r)$ 记作给定振幅时首块 XY 及直接边的共同角曲率。由[两端角零点比较](../lee/phase/angle.md)的对数导数界，给定振幅的力矩至多为 $2T(r)\tan(\varphi/2)$。由相位单调性 $T(r)$ 随 $r$ 递增，且 $\mathbb E_{\nu_0}T(r)=T$。所以
$$
 T\sin\varphi\le\mathcal J_B(\varphi\mathbf1)
     \le2T\tan(\varphi/2).                                              \tag{3}
$$
两式积分后，实相对角代价在 $T(1-\cos\varphi)$ 与 $4T\log\sec(\varphi/2)$ 之间。对任意 $0\le\theta_a\le\theta_*\le\pi/2$，按[异轴场比较](cone.md)，把 $\theta_a$ 全部提高到 $\theta_*$ 只会增大 $Y$ 磁化，故也有 $\mathcal J_B(\theta)\le2T\tan(\theta_*/2)$。

对不等角，设 $a_i=\tan(\theta_i/2)$ 于 $A$，在 $B$ 为零，$V(a)$ 是全对齐处这些角速度给出的相位曲率。记 $V_r$ 为条件首块的同一量。由[XY 按点力矩上界](../continuity/torque.md)和电势二次型的 Cauchy 不等式，
$$
 \mathcal J_B(\theta)\le
 2\mathbb E_{\nu_\theta}\sum_{i\in A}a_i t_i(r)
 \le 2\mathbb E_{\nu_\theta}\sqrt{T(r)V_r(a)}
 \le 2\sqrt{T V(a)} .                                                  \tag{4}
$$
末步两个因子各自随 $r$ 递增。只须 $0\le\theta_i<\pi$。这里不能直接对 $t_i(r)$ 单独作相同的比较，因为它是两个不同电势的混合项。$V(a)$ 保留了 $A$ 内部的差角代价，因此 (4) 没有给出所需的逐点加权上界。

## 局部协方差支配与全角上界

在 $N\ge4$ 时选择余维二且包含场平面的子空间，令 $Z$ 垂直于它。由[协方差支配 (6)](lorentz.md#任意分量数的协方差支配)，对任意两内点 $i,j$（可重合）以及任意实平面场 $(x,y)$ 有
$$
 \operatorname{Cov}(Y_i,X_j)^2+\operatorname{Cov}(Y_i,Y_j)^2
        \le \langle Z_i Z_j\rangle^2,                                   \tag{5}
$$
由此得到 $\mathcal J_B(\theta)\le2\sum_a t_a\tan(\theta_a/2)$。在正角直角区只需要 (5) 对 $x,y\ge0$ 成立。事实上令 $\theta_a(s)=2\arctan(s\tan(\theta_a/2))$，$s\in[0,1]$。有 $s\theta'_a(s)=\sin\theta_a(s)$。记 $M_i(s)=\langle Y_i\rangle_{\theta(s)}$，则
$$
 \begin{aligned}
 s M'_i(s)
 &=\sum_{a,j}h_j^a\sin\theta_a(s)
   [\cos\theta_a(s)\operatorname{Cov}(Y_i,Y_j)
     -\sin\theta_a(s)\operatorname{Cov}(Y_i,X_j)]\\
 &\le\sum_{a,j}h_j^a\sin\theta_a(s) K_{\theta(s)}(i,j)=M_i(s).
 \end{aligned}
$$
故 $M_i(1)\le M'_i(0)$。用 $b$ 求和并计入直接边即可。此证明对直接边和物理固定端点同样适用，因为删去固定端点后内点只受到平面场。

对 $N=4$，再用[端角最大值原理](cone.md)，先将角取绝对值，再沿 $\alpha_i(s)=(|\theta_i|-s)_+$ 降低端角。对 $0\le s\le\pi/2$ 的几乎处处，
$$
 -\partial_s F_B(\alpha(s))
 \le \sum_i\partial_i F_B(\alpha(s))
 =\mathcal J_B(\alpha(s))
 \le 2\sum_i t_i\tan(\alpha_i(s)/2).
$$
不等式来自逐项单调性，等式来自同时旋转 $A$ 上全部标签时自由 $B$ 的配分函数不变。积分得到文首压强界，最后一步用 $\log\sec(t)/t^2$ 在 $[0,\pi/4]$ 上递增，这由正切的凸性可见。

## 不依赖协方差支配的另一条上界

不需要假设 (5)，可以在每个固定 $\theta_*<\pi/2$ 内得到一致的逐点上界。对 $0\le\theta_a\le\theta_*$，令
$$
 S=\sum_a t_a\sin\theta_a,\qquad
 L=\sum_a t_a(1-\cos\theta_a).
$$
有
$$
 \boxed{\quad
 S\le\mathcal J_B(\theta)\le S+\tan\theta_*\,L\le S/\cos\theta_* .
 \quad}                                                                \tag{6}
$$
特别地，任意非负小幅信号的相对线性误差为 $O(\theta_*^2)$，不依赖图、耦合、探针数量和幅度下界。此结论也逐内点适用于 $Y$ 磁化。

**证明。** 令 $R=b+\sum_a h^a$，$\Delta K=K_\theta-K_0$。对 $X,Z$ 也使用整体旋转，有 $m_X(\theta)=K_\theta x$。因为 $0\le x\le R,y\ge0$，由[正交单调性](cone.md)可先去掉 $Y$ 场再增大 $X$ 场，故
$$
 K_\theta x\le K_0 R,\qquad
 0\le\Delta K x\le K_0(R-x).
$$
而 $0\le y\le x\tan\theta_*$。由 (1) 中的逐项符号，得到
$$
 0\le m_Y(\theta)-K_0 y
   =\Delta K y\le\tan\theta_* K_0(R-x).
$$
以 $b$ 求和，加入直接边即得 (6) 中间的上界。最后用
$(1-\cos t)/\sin t=\tan(t/2)$ 及
$1+\tan\theta_*\tan(\theta_*/2)=1/\cos\theta_*$。

## 分别取角的压强

采用[最大值原理](cone.md)的 $F_B$，$B$ 从逐点自由改为角零全固定，或从撤去场腿改为加入角零场腿。将所有额外角零标签包括在 $A$ 内。则
$$
 \boxed{\quad
 0\le F_B(\theta)\le
 \sum_a t_a\int_0^{|\theta_a|}
           \frac{\sin(|\theta_a|-s)}{\cos(\theta_*-s)}\,ds
 \le\frac{\sum_a t_a(1-\cos\theta_a)}{\cos\theta_*} .
 \quad}                                                                \tag{7}
$$
此处 $|\theta_a|\le\theta_*<\pi/2$。确实，先由最大值原理取绝对值，再将角度换成 $\alpha_a(s)=(|\theta_a|-s)_+$。由 $F_B$ 在正角区的逐项单调性，
$$
 -\partial_s F_B(\alpha(s))
   \le\sum_a\partial_{\alpha_a}F_B(\alpha(s))
   =\mathcal J_B(\alpha(s))
$$
在几乎处处成立。等式使用共同转动全部 $A$ 端时自由 $B$ 的配分函数不变，固定 $B$ 的配分函数可改为反向转动 $B$。使用 (6) 即得 (7)。

若只知 $|\theta_a|\le\pi/2$，有一个允许对数损失的版本。置
$Q=\sum_a t_a(1-\cos\theta_a)$。当 $T>0$ 时，
$$
 F_B(\theta)\le C Q\,[1+\log(T/Q)],                                   \tag{8}
$$
右侧在 $Q=0$ 按零解释。确实，在 $0\le s\le\delta$ 用共同角上界 $2T$，在 $\delta\le s\le\pi/2$ 用 (6) 得
$\mathcal J_B(\alpha(s))\le S(s)+Q\cot s$，其中
$\int_0^{\pi/2} S(s)\,ds=Q$。取 $\delta=Q/T$ 即得，$Q=0$ 时送 $\delta\downarrow0$。若 $T=0$，由 (3) 和共同角比较，整个量为零。这个只用振幅比较的证明在端点有对数损失，文首结论已用 (5) 消去该损失。

## 力矩和纵向损失的共同圆盘

还有一项不需要四分量振幅单调性的加强。对所有 $N\ge2$，按本页记号，置
$$
 L_B(\theta)=\sum_a d_a(1-\cos\theta_a)
     +\sum_j b_j\big[m_j^X(0)-m_j^X(\theta)\big],\qquad
 P_B(\theta)=\sum_a t_a\tan(\theta_a/2).
$$
在 $0\le\theta_a<\pi$ 时
$$
 \boxed{\quad
 L_B(\theta)^2+(\mathcal J_B(\theta)-P_B(\theta))^2
                  \le P_B(\theta)^2 .\quad}                             \tag{9}
$$
当 $N=2$，$t_a$ 中的零角横向核按 $Y$ 坐标读取。式 (9) 同时控制力矩和在 $B$ 场腿方向上的纵向磁化损失。

确实，实际平面场 $z_j=b_j+\sum_a h_j^a e^{\mathrm i\theta_a}$ 与实背景 $r_j=b_j+\sum_a h_j^a$ 满足
$$
 \frac{|z_j-r_j|^2}{\Im z_j}
 \le\sum_a h_j^a\frac{|e^{\mathrm i\theta_a}-1|^2}{\sin\theta_a}
 =2\sum_a h_j^a\tan(\theta_a/2).
$$
这是 Cauchy 不等式，零角项按零取值。对 $\Im z_j=0$ 可加正小量再取极限。将其代入[半圆插值 (5)](semicircle.md#两个不同背景的点态比较)，得到每个点 $i$ 的
$$
 \big(m_i^X(0)-m_i^X(\theta)\big)^2+
 \big(m_i^Y(\theta)-p_i\big)^2\le p_i^2,
 \qquad p_i=\sum_{a,j} K_0(i,j)h_j^a\tan(\theta_a/2).
$$
乘 $b_i$ 后相加使用二维三角不等式。每条直接边的纵向、横向读数 $1-\cos\theta_a,\sin\theta_a$ 也恰好落在半径 $\tan(\theta_a/2)$ 的同型圆周上。合并即得 (9)。
