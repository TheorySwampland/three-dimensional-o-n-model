# 正窗平均与路径命中

[任意整数背景开迹](background.md)给出以下比较。它只使用一访、二访，不要求核对称，允许窗外有空洞，也不预设端点到窗口的长腿满足 Harnack 不等式。

## 窗口引理

设有非负核 $K$ 和有限正测度 $M_{ij}$，总质量 $K_{ij}$。以 $x$ 表示被访问的事件，假设

$$
M_{ij}(x)=K_{ix}K_{xj},\qquad
M_{ij}(x,y)\le A(K_{ix}K_{xy}K_{yj}+K_{iy}K_{yx}K_{xj}).
$$

取有限支撑概率权 $f$，$F=\operatorname{supp} f$。对某些 $q>0,C\ge1$，只在窗口内要求

$$
K_{xy}\ge q\quad(x,y\in F),\qquad
\sup_{x\in F}\sum_y f_y K_{xy}\le Cq,\qquad
\sup_{y\in F}\sum_x f_x K_{xy}\le Cq.\tag{1}
$$

则对任意端点 $i,j$ 有

$$
\left(\sum_x f_xK_{ix}\right)\left(\sum_y f_y K_{yj}\right)
\le 64(2A)^3 C^5 q\, M_{ij}(\text{访问 } F).\tag{2}
$$

还可在 (2) 的右侧用总质量 $K_{ij}$。例如 $P=0$ 的 XY 模型上，$f$ 仍可取总和不为 1 的非负权，只需在 (1) 中用其概率归一化，并在 (2) 中以 $G_{ff}$ 替换 $q$，因为 $G_{ff}\ge q(\sum f)^2$。

**证明。** 写 $u_x=K_{ix},v_x=K_{xj}$，以 $\mathbb E_f$ 表示按 $f$ 平均，$U=\mathbb E_f u,V=\mathbb E_f v$。若 $UV=0$ 则无须证明。对任意非负权 $w$ 支撑于 $F$，访点计数的 Cauchy–Schwarz 给出

$$
\left(\sum_x w_x K_{ix} K_{xj}\right)^2
\le 2A M_{ij}(\text{访问 }F)\sum_{x,y} w_xw_y K_{ix}K_{xy}K_{yj}.\tag{3}
$$

在 (3) 先把终点换成 $z\in F$，取 $w=f$，得到

$$
q^2U^2\le 2A u_z \sum_{x,y} f_x f_y u_x K_{xy}K_{yz}.
$$

左端正，故 $u_z>0$。除以 $u_z$ 后对 $z$ 取平均，再用两次 (1) 中的行和上界，得到 $\mathbb E_f(U/u)\le 2 A C^2$。反向用列和界得 $\mathbb E_f(V/v)\le 2A C^2$。令 $D=2A C^2$，由 Markov 不等式，集合

$$
T=\{x\in F:\ u_x\ge U/(4D),\ v_x\ge V/(4D)\}
$$

的 $f$ 质量至少 $1/2$。在 (3) 取 $w_x=f_x\mathbf1_T(x)/(u_xv_x)$，则

$$
\frac14\le 2A M_{ij}(\text{访问 }F)
  \sum_{x,y\in T}\frac{f_xf_y K_{xy}}{v_xu_y}
\le 2A M_{ij}(\text{访问 }F)\frac{16D^2 C q}{UV}.
$$

代入 $D=2AC^2$ 即得 (2)。

这个论证对 Ising 的双流访问测度取 $A=1$，对 XY 的带电背景测度取 $A=2$。关键是先控制长腿倒数的均值，再以两条长腿的倒数给访点赋权。取第一步时的两个端点 $i,z$，还可直接控制 $\mathbb E_f(U/u)$，不需要删去任何低值点。

## 荷二应用

仍令 $U_0=a-b$，$g=G_{ab}>0$，$k=C(2U_0)$，用 $P=U_0$ 的核 $K^P$。由四点上界及对余弦的 Ginibre 不等式，

$$
G_{xy}-\frac{G_{ax}G_{by}}{g}
\le K^P_{xy}\le
G_{xy}+\frac{G_{ay}G_{bx}}{g}.\tag{4}
$$

下界是把 $C(U_0+x-y)+C(U_0-x+y)\ge 2gG_{xy}$ 与第二项的 Wick 上界相减。因而若 $F$ 内 $G_{xy}\ge 2q$，$G$ 的行均值至多 $Cq$，并有 $\max_F G_{ax}\max_F G_{bx}\le gq$，则得到

$$
\left(\sum_x f_x H_{bx}(a)\right)
\left(\sum_x f_x H_{ax}(b)\right)
\le C' q g k.\tag{5}
$$

若 $f$ 与图在互换 $a,b$ 的对称下不变，则左右两个均值相等。此时有单个均值上界 $\sqrt{C'qgk}$。这是[三角反例](triangle.md)中失效的下比较所对应的反向平均估计。

例如在[自由态两尺度估计](../infrared/scale.md)的纪录半径 $R$，取 $a=0,b=R e_1$，$q$ 取 $X_R/R^3$ 的充分小固定倍数。取窗口为以 $L R e_2$ 为中心和以 $R e_1+L R e_2$ 为中心的两个半径 $R$ 立方体之并，取均匀权。记录尺度的下界给出窗内 $G_{xy}\ge 2q$，行均值由 $X_{3R}\lesssim X_R$ 控制。对充分大的固定整数 $L$，滑动红外上界给出 $\max_F G_{ax}\max_F G_{bx}\lesssim L^{-2} (X_R/R^3)^2\le gq$。先取定 $R$，把有限集上的一访和二访矩估计传至自由态，即可使用上述论证。因此

$$
|F|^{-1}\sum_{x\in F} H_{bx}(a)\ \lesssim\ G_{ab}\sqrt{C(2a-2b)} .
$$

这里仅是上界。若要用此式推出非高斯间隙，仍需额外的下界和带标记交互估计。
