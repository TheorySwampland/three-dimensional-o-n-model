# 从荷二二点和的任意正增长指数推出非高斯重构子列

本页把[分离双荷估计](dipole.md)与[相遇二阶矩](encounter.md)接上振幅 FKG。这里证明一个**只剩荷二二点函数**的充分条件。设三维最近邻零场铁磁 XY 处在 $\beta=\beta_\chi$，先取普通自由盒热力学极限，写
$$
 z_x=e^{i\theta_x},\quad Q_R=[-R,R]^3\cap\mathbb Z^3,\quad
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 X_R=\sum_{Q_R}G,\quad Y_R=\sum_{Q_R}K .
$$
若
$$
 \boxed{\qquad \limsup_{R\to\infty}\frac{\log Y_R}{\log R}>0,\qquad}   \tag{1}
$$
则临界磁场有非高斯标度子列，且对应的 Wightman 四点不满足 Wick 分解。这里以仓库中[欧氏场与重构](../os/field.md)及[四阶判据](../os/gaussian.md)为研究稿输入。本文没有证明 (1)。不需要给定普通二点指数、荷二指数、共形性或标度极限唯一性。

## 有限尺度形式

令 $V=|Q_R|,\ a=X_R/V,\ b^2=Y_R/V$，并取
$$
 f_i=\mathbf1_{Q_R}(i)\left(\sum_{j,k\in Q_R}G(j-k)\right)^{-1/2},
 \quad M=\sum_i f_i z_i,\quad
 d=1-\tfrac12\langle |M|^4\rangle,\quad
 H(x)=\langle M^2\bar z_x^2\rangle,\quad P=\sum_{x\in Q_R}H(x)^2 .
$$
固定 $\epsilon>0,\ C_0\ge1$，只考虑满足
$$
 Y_l\le C_0(l/R)^\epsilon Y_R\qquad (1\le l\le R)                    \tag{2}
$$
的整数 $R$。下文所有常数只依赖这两个参数和固定模型。对所有充分大的这种 $R$，证明
$$
 \boxed{\qquad d\ge c>0 .\qquad}                                      \tag{3}
$$
[相遇二阶矩 (3)](encounter.md)已经给出 $P/Y_R\le C\sqrt d$。下文证明，在 $d$ 小时反过来必须有 $P/Y_R\ge c$。涉及格点流的恒等式先在有限自由盒成立，固定所有窗和位置后过自由极限。使用 (2) 时只对无限体积读数作比较。

## 两个小盒

非负 Fourier 矩和[位置比较](../infrared/scale.md)给出 $f_i\asymp (V\sqrt a)^{-1}$ 于窗内，且
$$
 u_x=\langle z_x\bar M\rangle\asymp\sqrt a\quad(x\in Q_R).
$$
下界因 $Q_R-x$ 含 $Q_R$ 的一个八分体，上界用 $X_{2R}\lesssim X_R$。

可选 $Q_R$ 内两个格点立方体 $D_1,D_2$，各含至少 $cV$ 点，在第一坐标上分居零面两侧，离面至少 $cR$，直径小于各自到面的距离，且对所有 $x\in D_1,y\in D_2$，
$$
 c b^2\le K(x-y)\le C b^2,\qquad G(x-y)\le C a .                      \tag{4}
$$
事实上取小的固定 $\delta>0$ 使 $C_0\delta^\epsilon\le1/2$，则 $Q_{\lfloor\delta R\rfloor}$ 之外的 $Q_R$ 内至少有一半 $Y_R$。由[荷二的位置比较](../switch/visit/macro.md)，$k(j)=K(je_1)$ 递减，$k(|v|_1)\le K(v)\le k(|v|_\infty)$，所以 $k(\lfloor\delta R\rfloor)\ge b^2/2$。例如在 $\pm\lfloor\delta R/4\rfloor e_1$ 处取半径 $\lfloor\delta R/40\rfloor$ 即可。上界均由内球平均控制。以下横线表示在 $D_1\times D_2$ 上的均匀平均。

## 六点交换给出的下界

记 $G_{xy}=G(x-y), K_{xy}=K(x-y)$ 及
$$
 F_{xy}=\langle |M|^2 z_x\bar z_y\rangle,\qquad
 J_{xy}=\langle |M|^2 z_x^2\bar z_y^2\rangle,\qquad
 T_x(y)=\langle z_x^2\bar z_y\bar M\rangle .
$$
由 Ginibre 余弦不等式，$J_{xy}-K_{xy}\ge0$，因为 $|M|^2$ 是非负系数的余弦和。对每一对点，
$$
 K_{xy} F_{xy}\le G_{xy} J_{xy}+T_x(y)T_y(x).                         \tag{5}
$$
为证，展开 $|M|^2$ 的一项 $z_i\bar z_j$。令两份物理源为 $2x-2y$ 和 $x-y+i-j$，差方向的外源是 $x+j-y-i$。用[开迹交换 (3)](dipole.md)，从 $x$ 到 $y$ 的路反向后给 $G_{xy}$ 与六点项，从 $x$ 到 $i$ 则给两个同号三点项。按 $f_i f_j$ 求和即得。

写 $F_{xy}=G_{xy}+u_xu_y-D_{xy}$。由复 Wick 上界，$D_{xy}\ge0$，且 $\sum_{xy} f_x f_y D_{xy}=2d$。所以 $\overline{D_{xy}}\le C a d$。另一方面，
$$
 T_x(y)\le C\sqrt a\, b,\qquad
 \overline{T_x(y)}\le C\sqrt a\,\frac{\sum_{x\in Q_R}H(x)}{V}
                      \le C\sqrt a\,b\,\sqrt{P/Y_R}.                 \tag{6}
$$
第一式由[分离双荷估计的单双荷基例](dipole.md)取 $l\asymp R$，两个普通负端之一为定点 $y$，另一个为平均端。具体地，$f$ 可逐点由有限个半径 $\lfloor\delta' l\rfloor$ 的均匀概率窗之和乘 $C/\sqrt a$ 支配，$\delta'$ 为该基例选取的常数。此时 $a_l\le Ca,\ b_l\le Cb$。第二式因 $\sum_y f_yT_x(y)=H(x)$，再用 Cauchy–Schwarz。

从 (5) 减去 $G_{xy} K_{xy}$，利用 $J_{xy}-K_{xy}\ge0$ 及 (4)、(6)，得到
$$
 C a\,\overline{J_{xy}-K_{xy}}
 \ge c a b^2-C a b^2 \big(d+\sqrt{P/Y_R}\big).                       \tag{7}
$$
这里没有除以可能很小的 $G_{xy}$。因此若磁四点接近 Wick 而同点融合又很小，磁窗模平方必与两个荷二场的乘积保持正的归一化协方差。

## 两个荷二平均的乘积没有失控的尾部

记 $q_x=\cos(2\theta_x)$，
$$
 U_i=\frac1{b|D_i|}\sum_{x\in D_i} q_x,\qquad
 W_i=\frac1{b|D_i|}\sum_{x\in D_i} z_x^2\qquad(i=1,2).
$$
有 $\langle U_i^2\rangle\le C$，因为盒内每行的 $K$ 和至多 $Y_R$。还需要
$$
 \langle U_1^2U_2^2\rangle\le \langle |W_1W_2|^2\rangle\le C .          \tag{8}
$$
仅用四个点中最小的距离会损失太多。这里把两盒各自的内部距离分开计算。取 $x,x'\in D_1$，$y,y'\in D_2$，写 $r=|x-x'|_\infty,\ s=|y-y'|_\infty$，$B_j=Y_j/|Q_j|$，$B_0=1$。关于第一坐标零面反射，以 $\vartheta$ 记镜像。反射 Cauchy–Schwarz 给
$$
 \langle z_x^2\bar z_{x'}^2 z_y^2\bar z_{y'}^2\rangle
 \le
 \langle z_x^2\bar z_{x'}^2\bar z_{\vartheta x}^2 z_{\vartheta x'}^2\rangle^{1/2}
 \langle z_y^2\bar z_{y'}^2\bar z_{\vartheta y}^2 z_{\vartheta y'}^2\rangle^{1/2}
 \le C B_r B_s .                                                     \tag{9}
$$
第一组的四点在 $r>0$ 时互距至少 $r$，所以[分离双荷估计 (1)](dipole.md)给开方前至多 $C B_r^2$。$r=0$ 时该项恰为一。第二组同理。对任一盒中的固定 $x$，由 (2) 分二进壳有
$$
 \sum_{x'\in D_i} B_{|x-x'|_\infty}
 \le 1+C\sum_{j\ge0:\,2^j\le R}Y_{2^j}
 \le C Y_R .
$$
第一步在 $2^{j-1}<r\le2^j$ 上用 $B_r\le C Y_{2^j}/2^{3j}$，若半径上限不是二次幂可另加 $C Y_R$。代回 (9) 即得 (8)。

## 振幅正关联给出相反方向

令 $F=(\Re M)^2$。整体旋转给出
$$
 \operatorname{Cov}(F,q_x)=H(x)/4,\qquad
 \operatorname{Cov}(F,q_xq_y)=(J_{xy}-K_{xy})/4 .                    \tag{10}
$$
例如第二式中 $F=(M^2+2|M|^2+\bar M^2)/4$，而 $q_xq_y$ 仅含总荷 $0,\pm4$，所以只留下模平方部分。第一式给
$$
 0\le\operatorname{Cov}(F,U_1+U_2)\le C\sqrt{P/Y_R}.
$$

在有限自由盒，给定全部 $q_x$，实部和虚部的符号分别服从两个独立的零场铁磁 Ising 律，幅度分别是 $\sqrt{(1+q_x)/2}$、$\sqrt{(1-q_x)/2}$。由 Griffiths 不等式，$\mathbb E(F\mid q)$ 随每个 $q_x$ 递增。振幅律有 FKG 格条件，因为两份符号配分函数的对数对不同坐标有非负混合偏导，详见[振幅的偏序](../switch/observation.md)。故 $F$ 与 $q$ 的每个有界递增函数协方差非负。只对固定有限窗内的函数使用此结论，过自由极限即可。

写 $[u]_L=\max(-L,\min(u,L))$，$L\ge1$。两个函数
$$
 L(U_1+U_2)\ \pm\ [U_1]_L[U_2]_L
$$
均逐坐标递增。于是
$$
 |\operatorname{Cov}(F,[U_1]_L[U_2]_L)|\le C L\sqrt{P/Y_R}.
$$
截断误差只在 $\mathcal B=\{\max_i|U_i|>L\}$ 上出现，$\Pr(\mathcal B)\le C/L^2$，且乘积之差绝对值至多 $|U_1U_2|$。由 (8)、复 Wick 上界给出的 $\|F\|_4\le C$ 以及 Hölder，
$$
 \left\langle |F-\langle F\rangle|\, |U_1U_2|\,1_\mathcal B\right\rangle
 \le \|F-\langle F\rangle\|_4\,\|U_1U_2\|_2\,\Pr(\mathcal B)^{1/4}
 \le C L^{-1/2}.
$$
所以由 (10) 得
$$
 \frac{\overline{J_{xy}-K_{xy}}}{4b^2}
     =\operatorname{Cov}(F,U_1U_2)
     \le C L\sqrt{P/Y_R}+C L^{-1/2}.                                \tag{11}
$$

## 合并与极限

将 (7) 与 (11) 合并，先固定足够大的 $L$，得到
$$
 d+\sqrt{P/Y_R}\ge c .
$$
这一步只用了 (2) 和平衡态的关联估计。再由[相遇二阶矩](encounter.md)，$P/Y_R\le C\sqrt d$，故 $d+C d^{1/4}\ge c$，即 (3)。临界性在分离双荷证明中用于[滑动红外估计](../infrared/scale.md)。有序相的非衰减二点不满足该估计，不能仅从 (2) 把结论移到有序相。

若 (1) 成立，在零和左端上极限之间固定 $\epsilon$，沿 $Y_R/R^\epsilon$ 的无穷多个上纪录取 $R$，则 (2) 成立且 $C_0=1$。取非负光滑紧支撑函数 $\varphi$，在 $[-1,1]^3$ 上至少为一。按格距 $1/R$、分母 $\sqrt{R^3 X_R}$ 归一。由于
$$
 2\langle |M|^2\rangle^2-\langle|M|^4\rangle
$$
对非负外端权逐项系数非负（复 Wick 四点界），光滑窗的该亏损至少为常值窗的固定正倍。这里用到 $\sum_{i,j\in Q_R}G(i-j)\asymp R^3X_R$。旋转对称将它乘 $3/8$ 即为实部的负四阶累积量。[欧氏场与重构](../os/field.md)给共同收敛子列及各阶矩收敛，[四阶判据](../os/gaussian.md)再给非高斯的 Wightman 重构。特别地，二点纯接触的白噪声极限不可能在这列尺度上出现。

同样，任何满足 (2) 的无穷半径列上的收敛子列都非高斯。若 (2) 在全部大尺度一致成立，则对全部这些尺度排除高斯极限。(1) 单独只保证存在性。

由位置比较，(1) 也等价于
$$
 \liminf_{r\to\infty}\frac{-\log K(re_1)}{2\log r}<\frac32 .
$$
确实若左边严格小于 $3/2$，沿相应半径取一范数内球求和即得正增长指数。反向若左边至少为 $3/2$，则任意 $\eta>0$ 下 $K(x)\lesssim_\eta(1+|x|_\infty)^{-3+\eta}$，否定 (1)。这给出剩余的纯二点问题。本文没有排除 $Y_R=R^{o(1)}$，也没有得到固定端扭转刚度上界或大电荷超线性谱。
