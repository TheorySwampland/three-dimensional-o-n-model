# 用同一个终窗检验所有弱端的一访

**研究推导，待复核。** $N=2,3,4$，任意有限零场铁磁球面图，可有不同的确定半径。略去零半径点。下文只假设原磁窗接近高斯，允许选择的终窗很不规则。关键是将[变分](../slow/minimum.md#保留一个有正体积的窗)中的障碍窗换成一访映射的像，再用[回归给出的一访消失准则](regress.md#结论)迭代二分。

## 结论

写 $z_i=s_i^1+\mathrm i s_i^2,\ X_i=\sqrt2 s_i^1$，实际半径计在 $s$ 中。令
$$
 \begin{gathered}
   V(w,f)=\langle X_w X_f\rangle,\quad \|f\|^2=V(f,f),\quad P_i(f)=V(i,f),\\
   B_i(w,f)=\tfrac12\langle z_i^2\bar z_w\bar z_f\rangle,\quad
   B_v(w,f)=\sum_i v_i B_i(w,f),\qquad
   K(v)=\Big\langle\Big|\sum_i v_i z_i^2\Big|^2\Big\rangle .
 \end{gathered}
$$
窗 $F\ge0$ 满足 $\|F\|=1$，$v\ge0$ 为速率表，$K(v)\le K<\infty$。一次更新给出
$$
        g=T_v F,\qquad (T_v f)_i=\frac{v_i B_i(f,f)}{P_i(f)}
$$
零分母处取零。对每个 $\eta>0$ 都存在只依赖 $N,K,\eta$ 的常数 $c,\epsilon>0$。若 $1-\langle X_F^4\rangle/3\le\epsilon$，则存在格点集 $S$ 使
$$
    \boxed{\qquad p=g\mathbf1_S,\qquad
                \|g-p\|\le\eta,\qquad T_v p\ge c p .\qquad}          \tag{1}
$$
因此对同一张图上**所有**非负端 $w$，
$$
     \int T^\gamma(v\mathbf1_S)\,d\mu_{w,p}(\gamma)
            =B_{v\mathbf1_S}(w,p)\ge \tfrac c2 V(w,p).              \tag{2}
$$
这里 $T^\gamma$ 是[普通桥的实际时间](../traceaxis/active.md#普通链的绝对时间)，$\|\mu_{w,p}\|_{\rm mass}=V(w,p)$。若 $B_v(F,F)\ge b>0$，则 $V(F,p)\ge b-\eta$，可取 $\eta=b/2$。式 (2) 允许 $V(w,p)$ 任意小，因子 $c$ 不随其下降。它给的是一阶矩，仍要排除极少数桥花极长时间的情形。

## 映射和一个小重叠估计

由[一访的矩阵](../traceaxis/active.md#一访的矩阵)和[齐次凹性](../slow/circuit.md#非线性映射)，该映射序保持，且对任意 $J$ 与非负 $f,h$，
$$
     V((T_v f)\mathbf1_J,h)\le 2 B_{v\mathbf1_J}(f,h),\qquad
     V((T_v f)\mathbf1_J,f)= B_{v\mathbf1_J}(f,f).                  \tag{3}
$$
不连通时逐个连通分量使用。故 (1) 推出 (2)。由磁矩上界和 Cauchy，$B_v(f,h)\le C\sqrt{K(v)}\|f\|\|h\|$，取 $h=T_v f$ 就有 $\|T_v f\|\le 2C\sqrt K\|f\|$。

还可对 $\|h\|=1$ 的非负窗加强为
$$
    0\le B_{v\mathbf1_J}(F,h)
           \le C\sqrt{K(v\mathbf1_J)}\,V(F,h)^{1/3}.                \tag{4}
$$
设 $\mathcal A$ 给出所有实坐标的绝对值。按平面旋转，
$$
    B_{v\mathbf1_J}(F,h)=
         \Big\langle \Re\Big(\sum_{i\in J}v_i z_i^2\Big)\,
                          \mathbb E[X_F X_h\mid\mathcal A]\Big\rangle .
$$
括号外实部只用到 $\mathcal A$。给定绝对值，各实轴的符号各自服从零场铁磁 Ising 律，故条件期望非负，其一阶范数恰为 $V(F,h)$。由条件 Jensen 和两窗八阶矩，它的四阶范数有界。插值得二阶范数至多 $C V(F,h)^{1/3}$，遂有 (4)。以上均适用于任意 $N\ge2$。

## 一旦失败就能平分磁能量

反设可取图列使亏损趋零，而 (1) 在 $c=c_n\downarrow0$ 时失败。在每张图取满足 $T_v(g\mathbf1_S)\ge c_n g\mathbf1_S$ 的最大集合 $S$。它存在，因为空集满足，且由序保持性可取并。余集 $J_0$ 有 $\|g\mathbf1_{J_0}\|>\eta$。取子列使其平方趋于 $e_0>0$。

任取逐图的 $J\subset J_0$，设 $u=g\mathbf1_J$，$\|u\|^2\to e>0$。则 $J$ 可分成两部分 $J_1,J_2$ 使
$$
  \|g\mathbf1_{J_i}\|^2\to e/2,\qquad
       V(g\mathbf1_{J_1},g\mathbf1_{J_2})\to0.                     \tag{5}
$$
先固定 $1/\sqrt2<r<1$，取任意正数 $\xi$。对充分靠后的图，必有 $0\le h\le u$ 满足
$$
     \|h\|^2=\|u\|^2/2,\qquad
     B_{v\mathbf1_{\{i\in J:h_i\le r u_i\}}}(h,h)<\xi .         \tag{6}
$$
否则在不满足 (6) 的子列上，对 $0\le f\le u,\ \|f\|^2\ge\|u\|^2/2$ 最小化
$$
       \sum_{i\in J}v_i(1+f_i/u_i)^{-a} B_i(f,f)+\delta\|f\|^2 .
$$
$J_0$ 上 $g_i>0$，否则零点可并入 $S$。代入 $u$ 的值至多 $C_K(2^{-a}+\delta)$，这里用了 (3) 下方的估计。先取 $a$ 充分大、再取 $\delta>0$ 充分小，使它严格小于 $\xi(1+r)^{-a}$。故最小点 $f$ 处能量下界不取等号。对每个 $f_i>0$ 的位置作单独向下变动，由单侧导数和各 $B_j(i,f)\ge0$ 得
$$
        a v_i B_i(f,f)/u_i\ge 2\delta P_i(f).
$$
于是以 $A=\{f>0\}$，由序保持性有
$$
         T_v(g\mathbf1_A)\ge T_v f\ge (2\delta/a)g\mathbf1_A .
$$
当 $c_n<2\delta/a$ 时 $A$ 可并入 $S$，与 $A$ 非空且在 $J_0$ 中矛盾。

在 (6) 对角取 $r\uparrow1,\ \xi\downarrow0$，令 $J_2=\{i\in J:h_i\le r u_i\},\ J_1=J\setminus J_2$。$K(v\mathbf1_{J_2})\le K$ 由二荷非负。此时用高斯窗 $F$ 和能量有界的 $h$，由[混合一访 (1)](regress.md#结论)
$$
           V(h,g\mathbf1_{J_2})\le2 B_{v\mathbf1_{J_2}}(h,F)\to0 .
$$
左边大于等于 $\|h\mathbf1_{J_2}\|^2$，且 $\|(u-h)\mathbf1_{J_1}\|\le(1-r)\|u\|$。故 $\|h-g\mathbf1_{J_1}\|\to0$，得到 (5)。这是证明中用到分量限制之处。

## 不能无限平分

对任一固定 $m=2^d$，迭代 (5) 共 $d$ 次，分出 $m$ 份 $I$，每份 $g_I=g\mathbf1_I$ 的能量趋于 $e_0/m$。二荷与磁二点非负，故
$$
       \sum_I K(v\mathbf1_I)\le K,\qquad
       \sum_I V(F,g_I)\le V(F,g)\le C_K .
$$
逐图选一份使两项都不超过 $C'_K/m$。用 (3) 和 (4) 得
$$
  \|g_I\|\le 2 B_{v\mathbf1_I}(F,g_I/\|g_I\|)
          \le C''_K m^{-1/2}
                 \left(\frac{1}{m\|g_I\|}\right)^{1/3}.
$$
固定 $m$ 先令图列取限，乘 $\sqrt m$ 后左边为 $\sqrt{e_0}$，右边至多 $C''_K e_0^{-1/6}m^{-1/6}$。取足够大的固定 $m$ 即矛盾。这证明 (1)。
