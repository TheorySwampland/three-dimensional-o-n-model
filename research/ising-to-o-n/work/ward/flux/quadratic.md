# 平移密度比在二磁通道的面积界

[闭面置换](../charge.md) 表明朴素平移密度比本身的二阶矩可随面积指数增长。本节只测它对自旋点积的响应。对临界 XY 自由态和 [方形环流](seam.md) 这类**位移有界**的有限置换，投影到全部二磁点积张成的闭子空间后，所得范数的平方至多为面积量级。证明不需要四磁腿下界。代价是新代表不再只读边界。

## 任意二磁改变的对偶

令 $G_{xy}=E[s_x\cdot s_y]$。取对称零对角的有限支撑实矩阵 $J$，定义
$$
Q_J=\sum_{x<y}J_{xy}(s_x\cdot s_y-G_{xy}).
$$
在最近邻有限非负耦合有共同上界的任意球面模型的 Gibbs 态中，

$$
\operatorname{Var}(Q_J)\ge c\sum_x\sum_{y,z}J_{xy}G_{yz}J_{xz}.
\tag{1}
$$

证明是分别给定偶或奇子格。给定一侧后，另一侧的有限多点条件独立。$Q_J$ 在这些独立变量中是至多二次的多线性函数，其正交分解只含单点与二点。因此该侧所有单点条件方差的期望之和至多为两倍整体方差。两侧相加得到
$$
\sum_x E[\operatorname{Var}_x(Q_J)]\le4\operatorname{Var}(Q_J).
$$
令 $v_x=\sum_y J_{xy}s_y$。单点条件密度相对均匀概率 $\nu$ 至少为某个固定 $c_0>0$，故
$$
\operatorname{Var}_x(Q_J)=\inf_a E_x[(v_x\cdot s_x-a)^2]
\ge c_0\inf_a\int(v_x\cdot s-a)^2 d\nu(s)=c_0 |v_x|^2/N.
$$
取期望即得 (1)。

对称零对角的目标配对 $D_{xy}$ 若使下式右端有限，则在 $Q_J$ 的闭包内存在唯一 $S_D$，满足
$$
E[S_D Q_J]=\sum_{x<y}J_{xy}D_{xy},\qquad
\|S_D\|_2^2\le C\sum_x\|D_{x,\cdot}\|_{G^{-1}}^2,
\tag{2}
$$
其中
$$
\|d\|_{G^{-1}}=
\sup_{f\text{ 有限支撑}}\frac{|\sum_y f_y d_y|}{(\sum_{y,z}f_yG_{yz}f_z)^{1/2}} .
$$
这是 (1)、Cauchy–Schwarz 和 Riesz 表示定理的直接结论。若 $D$ 来自某个已知平方可积变量，则 $S_D$ 是其二磁正交投影。

另有一个支撑明确的粗版本。令 $p_{xy}$ 是给定其余自旋时两点的联合条件密度。对不同的 $x,y$ 置
$$
X_{xy}=N p_{xy}^{-1}(s_x,s_y)\,s_x\cdot s_y .
$$
则 $E X_{xy}=0$ 且 $E[X_{xy}(s_u\cdot s_v)]=\mathbf1_{\{x,y\}=\{u,v\}}$。还对每个单独端点均有条件均值为零。故 $E[X_{xy}X_{uv}]$ 非零要求 $x,y$ 都在 $u,v$ 的最近邻星并集中，反向也一样。每行可能非零的项数一致有界，且 $X$ 本身有界。于是
$$
\left\|\sum_{x<y}D_{xy}X_{xy}\right\|_2^2
\le C\sum_{x<y}|D_{xy}|^2.
\tag{3}
$$
这个代表只涉及各点对及两端最近邻，允许两点相距很远。

## 临界 XY 的一侧半阶导数收益

以下取 [自由态的临界两尺度界](../../infrared/scale.md) 中的 $\beta_\chi$。由该文的 Fourier 比较与 $X_R\ge cR$，点积协方差在对偶环面上有密度
$\widehat G(k)\ge c/|k|$，几乎处处成立，远离零的常数并入 $c$。因此对有限支撑 $d$，

$$
\|d\|_{G^{-1}}^2
\le\int\frac{|\widehat d(k)|^2}{\widehat G(k)}\,dk
\le C\|d\|_{\ell^2}\|\nabla d\|_{\ell^2}.
\tag{4}
$$

积分取归一 Haar 测度，最后一步用 Fourier Cauchy–Schwarz 以及离散梯度乘子与 $|k|$ 可比。坐标正性排除了分母消失。

## 位移有界的有限置换

设 $\pi x=x+v(x)$，$|v(x)|\le C_0$，$v$ 在半径 $C_0 R$ 的盒外为零。设变动边
$\mathcal S=\{\{x,x+e_j\}:v(x)\ne v(x+e_j)\}$
有 $O(R^2)$ 条，并且其半径 $r$ 邻域的格点数在 $1\le r\le R$ 时为 $O(R^2r)$。这些假设对 [方形环流](seam.md) 成立，允许有限个这样的平面分段。定义
$$
D_{xy}=G(\pi x-\pi y)-G(x-y).
$$
$D$ 是实际密度比 $R_\pi-1$ 的二磁读数。取二幂尺度 $r\ge1$ 的光滑距离单位分解 $\chi_r(x-y)$，$r>1$ 时支于 $r/2\le|x-y|\le2r$，离散梯度 $O(1/r)$，定义 $D^r=\chi_r D$。每个尺度的矩阵有限支撑。由 [空间差分界](gap.md) 和 $g_r\le C/r$，

$$
|D^r_{xy}|\le C r^{-2},\qquad
|\nabla_y D^r_{xy}|\le
C r^{-3}+C r^{-2}\mathbf1_{y\text{ 接触 }\mathcal S}.
\tag{5}
$$

这里第二项只在位移发生跳变时出现，其余位置用二阶差分及截断导数。小尺度直接调整常数。

当 $r\le R$ 时，非零对数至多 $C R^2r^4$，因为位移不同的两端间必有一个变动边，故第一端在 $O(r)$ 厚的边界层内，第二端有 $O(r^3)$ 种选择。接触 $\mathcal S$ 的例外对至多 $C R^2r^3$。故
$$
\sum_{x,y}|D^r_{xy}|^2\le C R^2,\qquad
\sum_{x,y}|\nabla_y D^r_{xy}|^2\le C R^2/r.
$$
当 $r>R$ 时，非零对数至多 $C R^3r^3$，例外对仍至多 $C R^2r^3$，因此这两式仍成立。由 (2)、(4) 再对行作 Cauchy–Schwarz，得到
$$
\|S_{D^r}\|_2^2\le C R^2 r^{-1/2},\qquad
\left\|\sum_{r\ge l} S_{D^r}\right\|_2\le C R l^{-1/4}.
\tag{6}
$$

这里 $r$ 只取二幂。求和在 $L^2$ 收敛，有限点对测试直接确定极限为 $S_D$。所以
$$
\boxed{\qquad \|\operatorname{Proj}_{\rm pair}(R_\pi-1)\|_2^2\le C R^2 .\qquad}
$$

若只用 (3)，在 $r\le R$ 的每个距离层都付出 $O(R^2)$ 的平方成本；更精细的 (4) 给出可和尾部。该结论针对位移有界的置换，并不直接适用于把一整条长行循环卷回的置换。它也不把投影转化成开面局部密度。尤其若只保留距离不超过 $l$ 的各个 $S_{D^r}$，在间距远大于 $l$ 的磁对上读取的变化恰好为零。虽然 (6) 是好的全局范数界，承担远距 Ward 响应的仍是相应的大尺度分量。
