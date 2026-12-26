# 用截断二阶矩比较整段实场

**研究推导，待复核。** 三维最近邻铁磁单位向量，固定有限 $N\ge2$，$0<h\le1$，全格实场。选两根正交轴 $X,Y$，场为 $hX$，$T_h(y)=\langle Y_0Y_y\rangle_h$。沿用[自然半径](../neutrality/plateau.md)与[窗口相位](window.md)，记
$$
 \chi(h)=M(h)/h=\sum_yT_h(y),\quad
 r(h)=(hM(h))^{-1/3},\quad C(r)=\chi(h(r)),
$$
$$
 B_h(R)=h^2\sum_y\min(R^2,|y|_\infty^2)T_h(y),
       \qquad \overline B_h(R)=\sup_{0<s\le h}B_s(R).
$$
$\rho(h)=\tfrac12h^2\sum_y y_1^2 T_h(y)$，故 $B_h(R)\le6\rho(h)$。$X_R$ 取零场偶周期极限点积在 $Q_{\lfloor R\rfloor}$ 的和。

## 结论

对 $R\ge r(h)$，
$$
 \boxed{\quad
     0\le\log\frac{C(R)}{\chi(h)}
           \ \lesssim\
      \int_{r(h)}^R [u B_{h(u)}(u)]^{3/5}\frac{du}{u}
         \lesssim[R\overline B_h(R)]^{3/5}.
     \quad}                                                         \tag{1}
$$
当 $2\le N\le4$，右端可以直接换成 $C'[R B_h(R)]^{3/5}$，还可换成 $C'[R\rho(h)]^{3/5}$。对于这些分量数及所有 $R\ge1$，
$$
      X_R\lesssim\chi(h)\exp(C'[R B_h(R)]^{3/5}).
                                                                    \tag{2}
$$
特别是 $R B_h(R)\le C_0$ 的任一 $R$ 均有 $X_R\lesssim_{C_0}\chi(h)$。对于 $2\le N\le4$ 的发散点，另有
$$
 \boxed{\qquad
                 \chi(h)\gtrsim \rho(h)^{-9/8}.
         \qquad}                                                   \tag{3}
$$
全程只用同一温度的实场比较。没有假设正场核的相关长度同阶或化学势增压的三次上界。

## 低频的实场微分

记 $H_h(y)$ 为纵向协方差，$\delta(h)=1-h M'(h)/M(h)$。按[同号两腿限制](../rootwave/window.md#同号两腿限制小体积)，
$$
       0\le T_h-H_h\le\min(M^2,2T_h),
            \qquad \sum_y(T_h-H_h)(y)=\chi\delta.
$$
对 $r=r(h)$ 和 $0<d\le r$，在 $|y|_\infty\le d$ 上使用 $M^2$，外部使用 $2T_h$，有
$$
           \delta(h)\le C(1+d)^3/r^3+2r^3 B_h(r)/d^2 .
$$
记 $b=r B_h(r)$。$b\ge1$ 时用 $\delta\le1$。否则取 $d=r b^{1/5}$，第二项和第一项中含 $d^3$ 的部分同为 $O(b^{3/5})$。又 $r\ge1$，最近邻正下界给 $B_h(r)\gtrsim h^2$，且 $h\ge r^{-3}$，故 $b\gtrsim r^{-5}$，也吸收了第一项的常量部分。于是
$$
       \delta(h)\lesssim[r B_h(r)]^{3/5},\qquad
          \frac{d\log C(r)}{d\log r}=\frac{3\delta(h)}{2-\delta(h)}.
$$
积分得 (1)。此处即使小部分横向核远在 $r$ 以外，也只计截断到 $r$ 的二阶矩。

## 加强纵场时保持相位速度

在有限周期图上给每点实场强 $u_i\ge0$，允许逐点独立的相位速度 $f_i$，即场边的作用为
$u_i(X_i\cos(t f_i)+Y_i\sin(t f_i))$。写 $\mathcal E_u(f)$ 为负对数配分对 $t$ 在零处的二阶导。则 $2\le N\le4$ 时
$$
             \mathcal E_u(f)\le \mathcal E_v(f)
                         \quad(0\le u\le v).
                                                                    \tag{4}
$$
给定 $X,Y$ 投影的长度表 $a$。条件角图的耦合是 $\beta a_i a_j$，实场强 $u_i a_i$，因零相位时一阶导数逐记录为零，$\mathcal E_u(f)$ 恰为条件曲率的平均。由[圆周相位单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，条件曲率对 $u$ 及 $a$ 分别逐点不减。$N=2$ 时 $a$ 恒为一。$N=3,4$ 时[两块 FKG](../disorder/charge.md#两个平面比较)给 $a$ 的边缘随 $u$ 的增大而随机增大。该证明也允许非均匀的 $u$，因为配分关于第 $i$ 个场强的对数导数正是 $a_i$ 乘条件角磁化，对各 $a_j$ 都不减。这就得到 (4)。$N\ge5$ 时余块分量至少三，未据此断言 (4)。

对均匀场，Ward 恒等式给 $\mathcal E_{h\mathbf1}(f)=\tfrac12 h^2\sum_{i,j}T_h(i-j)(f_i-f_j)^2$。用单个轴向频率的正余弦速度相加除以体积再送体极限，故 $V_h(t)=h^2\sum_y(1-\cos(t y_1))T_h(y)$ 随 $h$ 不减。每次先固定两种正场强，用[正场指数尾](../disorder/overlap.md#正场尺度)；XY 也可用[自由盒上的同一比较](window.md#从盒和得到单频率下界)。按立方对称和轴向反射谱，
$$
                B_h(R)\asymp R^2 V_h(1/R) .
$$
证明同[单频率截断](window.md#从盒和得到单频率下界)，亦可在 $[0,1/R]$ 均匀平均直接得到与 $B_h(R)$ 同阶的单调量。因此 $\overline B_h(R)\lesssim B_h(R)$，并且 $\rho(h)$ 不减。这里未用曲率在改动各点场后逐位移不减。

## 回到零场

[局部增压比较](../../../ising-to-o-n/work/periodic-threshold/field.md#盒子比较)给 $X_R\lesssim C(R)$。具体地，在场 $h(R)$ 时体增压至多 $R^{-3}$，所以 $h(R)^2 R^3X_R\lesssim1$，而 $1/(R^3h(R)^2)=C(R)$。此比较还可直接在任意 $N$ 的周期图上将盒子沿不交的平移铺满，见该文的条件符号证明。小 $R$ 用 $\chi(h)$ 的正下界吸收。$R\ge r(h)$ 用 (1)，$R< r(h)$ 时由 $C$ 不减即可。这给 (2)。

当 $\beta\in\mathcal D_N$ 时，[弱场幂次](../disorder/average.md)或 [XY 弱场估计](../../../ising-to-o-n/work/lee/transverse.md#结果)给 $C(R)\gtrsim R^{9/8}$。取 $R=1/\rho(h)$，若 $R$ 足够大，上一段的 $C(R)\lesssim\chi(h)$ 直接给 (3)，其余只需 $\chi(h)\gtrsim1$。
