# 最高荷前一步的余图二点跨环带为秩一

**研究推导，待复核。** 保持[抽路余图](residual.md)的单位及极限次序，$n=d-1$。原两端为 $f,g$，$f$ 是半径 $r$ 内的概率窗，$g$ 支在半径 $R$ 外，$G(f,g)=1$。取**任意** $r\le s<S\le R$，只要求 $s/S\to0$。内窗 $a,a'$ 为支在半径 $s$ 内的概率，外窗 $h,h'$ 支在半径 $S$ 外，以 $G(f,h)=G(f,h')=1$ 归一。所有窗均非负。$\mathbf E_n$ 表示抽去 $n$ 条 $f\to g$ 同向物理开迹后余图的平均，不要求余图有平移对称。

## 二行列式和有偏取样

有下列一致估计，
$$
 \begin{split}
   &\mathbf E_n
       \langle Z(a) Z(a')\bar Z(h)\bar Z(h')\rangle_p=o(1),\\
   &\mathbf E_n\left|
        G_p(a,h)G_p(a',h')-G_p(a,h')G_p(a',h)
                    \right|^2=o(1).
 \end{split}                                                       \tag{1}
$$
记 $V_p=G_p(f,g)$。令 $\mathbf E_*$ 为抽取 $d$ 条时只读前 $n$ 条及其连续标记的边缘，故其相对 $\mathbf E_n$ 的密度是 $V_p/\mathbf E_n V_p$。于是
$$
     \mathbf E_*\left| G_p(a,h)-
              \frac{G_p(a,g)G_p(f,h)}{V_p}\right|=o(1).              \tag{2}
$$
比值分母在此测度下几乎处处为正。该式是单份随机余图的可分估计，乘积的两个因子仍可相关。

证明首式。先将分子乘回 $M_n$。由指定配偶的[实际路径分解](residual.md#余图的精确矩)，结果正是
$$
   \left\langle Z(f)^n Z(a)Z(a')\bar Z(g)^n\bar Z(h)\bar Z(h')\right\rangle
$$
中 $f$ 的所有开迹都接到 $g$ 的那一部分，至多为该全矩。两组各有 $d+1$ 枚。把 $f,a,a'$ 的概率算术平均当作新的集中窗，$g,h,h'$ 的各二点单位仅改变 $1+O(s/S)$，直接由纯幂二点核。将[单端的 $d+1$ 阶消失](channel.md#两个后果)在正端也按非负展开取一项，便得上界为 $o(1)$。原分母 $M_n$ 一致离零。

在任意固定削弱图上，用[四标签三角不等式 (1)](../../large-charge/labelexchange.md#三角不等式)于两正两负标签，背景为空。按独立位置取二范数的反三角式，得到
$$
  \left|
    \sqrt{G_p(a,h)G_p(a',h')}-\sqrt{G_p(a,h')G_p(a',h)}
  \right|^2
       \le \langle Z(a) Z(a')\bar Z(h)\bar Z(h')\rangle_p .
$$
振幅因子也可直接放进四份测试。每个二点由原图二点上界，故得 (1) 次式。取 $a'=f,h'=g$，在 $\mathbf E_*$ 中约去比值分母，并用[余图二点下界 (2)](residual.md#首参数吸收余图二点)即得 (2)。

## 同一背景的多层读数

对任意有限个中间位置 $x_i$，$|x_i|=r_i$ 依次增大，相邻比均趋于无穷，$r\ll r_1$，$r_m\ll R$。取 $a_i$ 为 $x_i$ 附近半径 $o(r_i)$ 的概率窗。令
$$
       L_i=G_p(a_i,g),\qquad
       R_i=G_p(f,a_i)/G(f,a_i).
$$
则对所有 $i<j$ 同时有
$$
    \frac{G_p(a_i,a_j)}{G(a_i,a_j)}
                         = L_i R_j/V_p+o_{L^1(\mathbf E_*)}(1).         \tag{3}
$$
因为 $G(a_i,a_j)/G(f,a_j)\to1$，只须在 (2) 取 $a=a_i,h=a_j/G(f,a_j)$，按有限对求和。对增多的层也可用 (2) 的一致性控制**各对的任意确定概率平均**，不要求逐对同时的小误差。这里与[中间小窗内的亏损](residual.md#中间小窗内的真实磁矩亏损)相容。后者也可移至 $\mathbf E_*$，因密度有统一上界。

对落在同一中间尺度的两窗，(3) 不适用。特别未将格点上的单点二荷插入当作两个可分离的中间窗。
