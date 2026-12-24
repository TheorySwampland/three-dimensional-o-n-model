# 一次远处二荷换色在固定内区的作用

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先送热力学极限。取[单远臂](../summable/outer.md)的 W、内尺度 $S$ 的可积二荷牛顿纪录、外尺度 $R\gg S$ 的宽二荷纪录。内尺度核 $G(x)=1/|x|_2$，$\alpha=1/\sqrt2$，记 $g=g_S,b=b_S$，另假设 $b/g\to0$。取 $R$ 和 $S$ 级光滑非负厚壳窗 $W,U$，均按 $V(0,W)=V(0,U)=1$ 规范。取非负非零光滑紧环带窗 $\phi$，置
$$
       Q=\frac1{S^3 b}\sum_y \phi(y/S)\bar z_y^2,\qquad
                 B=2\alpha\int\phi G .
$$
对任意固定格点 $p,i,j$，允许重合，分别有
$$
 \boxed{\begin{aligned}
        \langle z_p z_W Q\rangle&\to B,\\
    \langle z_p z_i\bar z_j z_W Q\rangle
             &=B\langle z_p z_i\bar z_j\bar z_U\rangle+o(1).
 \end{aligned}}                                                     \tag{1}
$$
有限支撑的带号窗可线性代入。

## 一枚真点

先按 $S^{-3} f(p/S)$ 平均，$f$ 是光滑概率密度。由普通桥的一次切口及[单远臂 (2)](../summable/outer.md#结论)，极限为 $2\alpha\int f(G*\phi)$，因为 $W$ 的势规范为一，取消了磁窗根号。取 $f$ 支在零点的 $\epsilon$ 邻域，同时把 $\phi,W$ 平移至内终点移到原点。各差窗都由稍大光滑非负窗乘 $C\epsilon$ 覆盖。按[一访界 (1)](relay.md#两个尺度)，给定 $\phi$ 支撑中的 $y$，$\langle z_p z_W\bar z_y^2\rangle\lesssim b$ 于 $|p|\le c S$，$c$ 充分小。这里外窗按该页的单位另放大 $1/\sqrt g$，大窗也适用。因而上述平均和任一固定 $p$ 处只差 $O(\epsilon)+o(1)$。送 $\epsilon\downarrow0$ 得首式。

## 三枚真点

用 $C(L)$ 表示带号位置表的物理矩，窗也可作为单枚标签。$y$ 在 $\phi$ 的格点支撑。比较
$$
 \begin{aligned}
  X&=C(p-U)\ C(p+i-j+W-2y),\\
  Y&=C(p+W-2y)\ C(p+i-j-U),\\
  E&=C(p-j)\ C(p+i+W-2y-U),\\
  F&=C(p-j+W-U)\ C(p+i-2y).
 \end{aligned}
$$
在两表中冻结共同的 $p$。对 $X$ 的第二表指定 $-j$，用[根式交换](../reconnect/exchange.md#结论)，得 $\sqrt X\le\sqrt Y+\sqrt E+\sqrt F$。对 $Y$ 的第二表指定 $+i$，同样有反向式。故
$$
                     |\sqrt X-\sqrt Y|\le\sqrt E+\sqrt F .
$$
将 $p+i$ 中的 $i$ 移到 $p$。这些表最多三对腿，同号之间的配对权为零。对每个异号双射赋每一对不同的实色，用[移动实标签 (2)](../twoplane/current.md#移动单个实标签)沿固定路径即可。于是 $C(p+i-2y)\lesssim b^2$。普通配对给 $C(p-j+W-U)\lesssim 1/g$，因为 $U$ 总质量为 $O(1/g)$ 且 $V(W,\cdot)\lesssim 1$ 于内盒。

还有 $C(2p+W-2y-U)\lesssim b^2/g$。用[同号远腿 (1)](../radiallaw/remote.md#结论)的零场式。双荷 $p,y$ 相距 $S$ 级。普通窗 $U$ 及远腿 $W$ 各较该页规范放大 $O(1/\sqrt g)$。展开 $U$ 为点 $u$ 时，到 $p,y$ 中较近者的距离 $d$ 上截 $S$，相近两端至多多付 $C(S/(1\vee d))^{2\rho}$，因 $2\rho<3$ 可积。因此 $E+F\lesssim b^2/g=o(b)$。首式的点态界及普通配对给 $Y=O(b)$，故 $|X-Y|=o(b)$ 一致。按 $\phi(y/S)/(S^3 b)$ 求和，$V(p,U)\to1$，得到 (1)。

## 留下的有限图检验

在[换色式 (2)](twist.md#一次差窗)中 $U_3=W$，$U_1,U_2$ 是固定有限内窗。由 (1) 得
$$
 \begin{aligned}
     d_{i3}&= B\langle Z_i\bar z_U\rangle+o(1),\\
     l_{i3}&= B\langle Z_i |z_x|^2\bar z_U\rangle+o(1),\\
        j_*&= B\langle Z_1 Z_2\bar z_x\bar z_U\rangle+o(1).
 \end{aligned}
$$
用同页 (4) 的消失项，所得不等式恰好是对
$$
       (1-\mathrm i B\bar z_U)
                   (1-\mathrm i c_1 Z_1)(1-\mathrm i c_2 Z_2)
$$
再加 $z_x,\bar z_x$ 两个可选源所作的 Rayleigh 检验的极限。展开时总荷配平给相同四个系数。因而仅靠一次换色及这一个检验不会多出普通远源本来没有的限制。
