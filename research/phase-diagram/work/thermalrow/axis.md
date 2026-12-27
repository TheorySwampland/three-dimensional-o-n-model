# 用轴向二点函数控制整层自旋预测

研究推导，待复核。三维最近邻零场单位球面，任意固定有限整数 $N\ge2$，逆温在正紧集，取偶周期极限。记
$$
 G(x)=\langle s_0\cdot s_x\rangle,\qquad
 g(j)=G(je_1),\quad X_R=\sum_{Q_R}G,\qquad a_R=X_R/R^3 .
$$
固定 $3/2<\rho<2$，对整数 $R\ge1$ 置
$$
                f_R=\max_{1\le j\le R}(j/R)^\rho\sqrt{g(j-1)} .
$$
对坐标整层或面对角整层，用[整层转移](../targetclock/projection.md#格上估计)的正自伴算子 $P$，对角时每步跨两个相邻间隙。对单个层上自旋分量 $S$ 有
$$
 \boxed{\quad
 \|P^R S\|_p\le C_p f_R\quad(1\le p<\infty),\qquad
       \sum_{t\le L,\ t=2^j} t^3 f_t^2\lesssim X_L .
 \quad}                                                            \tag{1}
$$
特别在可和点，预测的尺度因子平方可以对全部三维位移求和。用 $\sqrt{a_R}$ 在远处会使每个二进壳的上界都达到整份磁化率。

## 轴值的加权最大值

由正转移 $g$ 不增且 $G(x)\le g(|x|_\infty)$。故 $R^{-\rho}\le f_R\le1$，$f$ 不增，且 $f_t\le(R/t)^\rho f_R$ 于 $t\le R$。由[轴值求和 (2)](../thresholdshell/whole.md#远部保留两份真实谱)，二进 $u$ 上有 $\sum_{u\le L}u^3g(u)\lesssim X_L$，该步不要求可和。将 $j-1\ge1$ 向下取到二幂，
$$
       t^3 f_t^2\lesssim t^{3-2\rho}
         +\sum_{u\le t,\ u=2^j}(u/t)^{2\rho-3}u^3g(u).
$$
求和即得 (1) 第二式，取末档也得 $f_R\lesssim\sqrt{a_R}$。两尺度相差固定倍数时 $f$ 也只差固定倍数。

## 从分层物理矩到同层预测

用[多层矩递推 (1)–(2)](../../../ising-to-o-n/work/large-charge/mergepair.md#命题)。做法沿用[二荷层预测](../../../ising-to-o-n/work/non-gaussianity/frame/layer.md)，这里只需普通磁腿的配对。取充分大偶数 $p$，使 $\gamma=\rho-1<1-1/p$。对横向直径至多 $R$ 的实权表 $w$，写 $q=\sum_z w_z\tau_z S$，则
$$
        \|P^t q\|_p\lesssim_p A(t),\qquad
           A(t)=R f_R(R/t)^\gamma\|w\|_2,\qquad 1\le t\le R .       \tag{2}
$$
确实，在相邻时间间隙皆至少为 $t$ 的 $p$ 个物理层上展开 $q$ 的乘积。由[多标签交换](../../../ising-to-o-n/work/large-charge/labelexchange.md#多标签交换)反复抽出一对，单色矩至多为 $C_p$ 乘普通 $G$ 的所有配对乘积之和。每对横向指标 $z,z'$ 的距离至多 $R$，实际空间距离至少 $c(t+|z-z'|_\infty)$。所以其核至多为
$$
         C f_R^2\left(\frac R{t+|z-z'|_\infty}\right)^{2\rho}.
$$
同一层的 $p$ 阶矩也可取 $t=1$ 用此式，重合点由 $f_R\ge R^{-\rho}$ 处理。此核在横向的行和至多 $C R^2 f_R^2(R/t)^{2\rho-2}$。对每个配对独立以权绝对值求和，得到 $C_p A(t)^p$。这给上述递推的全部输入，特别包括两半间隔反向排列、中间相隔 $2t$ 的物理矩，故得 (2)。对角时只用原来的整层在相同奇偶类上的边缘律。

最后取层内 $[0,h)^2$ 的平均 $B_h$，$D_h=I-(I-B_h)^m$。按二进取 $h\le h_0\asymp_m R$ 且 $m h_0\le R/4$，小 $R$ 用有界性。由 (2)，$\|P^R D_h S\|_p\lesssim_{p,m}(R/h) f_R$。另一方面由[层内谱锥](../targetclock/projection.md#格上估计)，能量 $E$ 上 $|I-B_h|\lesssim hE$，用一半间隙支付 $E^m$，另一半反射值至多 $C f_R^2$，故
$$
          \|P^R(D_h-D_{2h})S\|_2\lesssim_m(h/R)^m f_R.
$$
在 $2$ 与 $p$ 间插值至所需的固定阶，先取 $p$ 更大，再取 $m$ 充分大。所有差可按二进求和，$D_{h_0}$ 单独用 (2)，而 $D_1=I$。这证明 (1)。

## 复位移

[复横移与复转移 (3)–(5)](../targetclock/projection.md#第一轴的复横移)中所有单腿右端的 $\sqrt{a_R}$ 均可换为 $f_R$。确实实步四范数用 (1)，余下实间隙 $\asymp\eta R$ 的二范数由轴值至多 $C\eta^{-\rho}f_R$。复时间的有界主算子和余项只作用于保留了这段真实间隙的点向量，故 $\eta$ 的损失仍为固定负幂。奇偶层间多出的一次条件转移由收缩处理。这里没有要求 (1) 的常数随 $p$ 只作多项式增长。
