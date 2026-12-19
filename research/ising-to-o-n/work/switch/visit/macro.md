# 混合反射比较与宏观双访

在 $\mathbb Z^3$ 零场最近邻铁磁 XY 模型取自由边界极限。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$f$ 为 $Q_R$ 上的常数 $1$、其外为零，$M_f=\sum f_a z_a$，$S_f=\langle |M_f|^2\rangle$，$K(x)=\langle z_x^2\bar z_0^2\rangle$。令

$$
B_f(x,y)=\langle |M_f|^2 z_x^2\bar z_y^2\rangle,\qquad
\overline K_r=|Q_r|^{-1}\sum_{z\in Q_r}K(z).
$$

**命题。** 取任意固定 $L\ge1$。若 $R\ge1$ 为整数，$x,y\in Q_{LR}$，$r=|x-y|_\infty$，则存在仅依赖 $L$ 的常数 $C_L$ 满足

$$
B_f(x,y)\le C_L S_f\,\overline K_r.\tag{1}
$$

把有限图普通单副本开迹沿自由极限取任意共同收敛子列，式 (1) 乘常数 $2$ 后也上控实际的二访 $V_{ff}(x,y)$。只涉及给定 $R$ 的有限多个访问事件时，可把访问集合投影到相应的有限盒再取子列，无须假定无限体积路径的存在性。

## 同侧比较

以下是[自由态反射比较](../../infrared/scale.md)的荷二混合版本。对任意非负有限支撑实权 $g$，$B_g$ 各项按单位荷指数有非负 Fourier 展开。故增大 $g$ 只会增加 $B_g$。设 $\vartheta$ 为沿坐标的整数或半整数面反射，或关于 $x_i\pm x_j=m$ 的对角反射，$m\in\mathbb Z$。若 $u,v$ 在同一闭半空间且 $g=\vartheta g$，则

$$
B_g(u,\vartheta v)\le B_g(u,v).\tag{2}
$$

先取反射对称有限自由图，再穷竭即可。若 $u,v$ 有一点在面上则由对称性等号。对每个开半空间内的代表 $i$，把两个角写成 $a_i+b_i,a_i-b_i$。这是满射群同态，推前积 Haar 为积 Haar。固定面上的点只有 $a_i$，取 $b_i=0$。两个关联的差经同时反射对称化后，待证非负的因子为

$$
2\cos(2a_u-2a_v)\sin(2b_u)\sin(2b_v)\,|M_g|^2.
$$

反射成对的边给 $2J\cos(a_i-a_j)\cos(b_i-b_j)$ 的指数，横穿坐标半整数面的自镜像边给 $e^{J\cos 2b_i}$。固定面内的边仅依赖 $a$。又有

$$
M_g=\sum_{i\text{ 在面上}}g_i e^{ia_i}
   +\sum_{i\text{ 在开半空间}} 2g_i e^{ia_i}\cos b_i .
$$

展开模平方，$a$ 部分是带非负系数的 $\cos(a_i-a_j)$ 和常数，$b$ 部分只增加 $\cos b_i$ 的非负整数次幂。边对指数按幂展开，$a$ 积分每项非负。将 $\sin(2b_i)$ 写成 $2\sin b_i\cos b_i$，并把 $\cos(b_i-b_j)$ 分解成两个同类三角函数乘积。每点 $b_i$ 的基准权 $1$ 或 $e^{J\cos 2b_i}$ 均关于 $\sin b_i$ 和 $\cos b_i$ 各自对称，所以奇幂消失，偶幂非负。有限图上的绝对收敛允许逐项积分。这就证明了 (2)。

## 移动插入

$g$ 不对称时，每次反射比较先把它换成 $g+\vartheta g$。这样不减少原关联，同时满足 (2) 的假设。对给定 $x,y$，将 $x$ 平移到原点，并通过格点等距变换令 $y-x$ 最大绝对值坐标为正的首坐标 $r$。此后每一步都保持原点。先用至多两次坐标反射将 $y$ 的另两坐标缩到零。若欲得到的位移为 $(s_1,s_2,s_3)$，其中各 $s_i\ge0$ 且 $s=s_1+s_2+s_3\le r$，则再用一次坐标反射把 $(r,0,0)$ 改为 $(s,0,0)$，随后用两个对角反射把它先改为 $(s_1+s_2,0,s_3)$ 再改为 $(s_1,s_2,s_3)$。相应的对角面依次为 $x_1-x_3=s_1+s_2$ 与 $x_1-x_2=s_1$。每一步原点与变换后的新点在同一闭半空间，可直接用 (2)。若某个步骤不改变位移就跳过。

于是对任意 $u,v\in Q_{\lfloor r/6\rfloor}$，把目标位移各坐标取绝对值，做上述操作，再用格点对称与平移使端点变成 $u,v$，得到

$$
B_f(x,y)\le B_{g_*}(u,v).
$$

此处 $g_*$ 可统一取常数 $32$ 乘 $Q_{\lceil(2+25L)R\rceil}$ 的指示函数。事实上至多五次反射，每步把权的上界加倍，反射面到原点的最大坐标距离不超过 $r$，故支撑半径每步增加至多 $2r$，再计入初始和最终平移即可。最后使用了 $g$ 的单调性。这个放大盒可由仅依赖 $L$ 的有限个 $Q_R$ 平移覆盖。平移不变性、关联非负及 $L^2$ 三角不等式给 $S_{g_*}\le C_L S_f$。

## 平均

写 $m=\lfloor r/6\rfloor$。在 $u,v\in Q_m$ 上平均，再应用[混合矩界](mixed.md)，

$$
\begin{aligned}
B_f(x,y)
&\le |Q_m|^{-2}\Big\langle |M_{g_*}|^2
     \Big|\sum_{u\in Q_m}z_u^2\Big|^2\Big\rangle\\
&\le (2+\sqrt6) S_{g_*}\,|Q_m|^{-2}
    \sum_{u,v\in Q_m}K(u-v)
\le C_L S_f\,\overline K_r.
\end{aligned}
$$

最后用了 $2m\le r$、$K\ge0$ 和 $|Q_r|/|Q_m|$ 有界，包括 $m=0$。故 (1) 成立。对任意固定 $0<\epsilon<L$，在 $\epsilon R\le r\le LR$ 上可统一换成 $C_{L,\epsilon}S_f\overline K_{\lceil LR\rceil}$。

普通开迹的一个额外逐点约束来自一次访问 $H_{ff}(x)=\langle M_f^2\bar z_x^2\rangle$，即 $V_{ff}(x,y)\le\min(H_{ff}(x),H_{ff}(y))$。只把这一项与 (1) 取小，通常仍会在短距离平方求和中损失幂次。这里没有假设或证明荷二关联的临界指数。

## 同一方法的一次访问上界

记 $H_{ff}(x)=\langle M_f^2 \bar z_x^2\rangle$。对 $x\in Q_{LR}$，有

$$
H_{ff}(x)\le C_L S_f\sqrt{\overline K_{2R}}.
$$

事实上把 $x$ 分别平移到 $u\in Q_R$，相应平移后的 $f$ 统一由取值为 $1$ 的放大盒 $Q_{\lceil(L+2)R\rceil}$ 的指示函数 $g$ 控制。因此按正 Fourier 矩展开再平均，

$$
H_{ff}(x)\le |Q_R|^{-1}\left\langle M_g^2\overline{\sum_{u\in Q_R}z_u^2}\right\rangle
\le \sqrt{2} S_g \bigg(\frac{\sum_{u,v\in Q_R}K(u-v)}{|Q_R|^2}\bigg)^{1/2}.
$$

最后使用同样的覆盖与计数即可。上述证明也适用于任何在同一尺度盒中、逐点不超过常数倍指标的非负 $f$，但结论右侧的 $S_f$ 要相应换成覆盖该权的常数倍指标的二阶矩。
