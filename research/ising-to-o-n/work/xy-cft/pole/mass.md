# 用不交质量带排除新一荷场的 Wick 四点

**研究推导，待复核。** 取[独立因子的实时间构造](tensor.md)的全部条件。则 $\Psi$ 的分离四点不全满足 Wick 公式。特别有互异位置 $x_1,x_2,y_1,y_2$ 使
$$
 \boxed{\quad
  \frac{\langle T(x_1)T(x_2)\bar T(y_1)\bar T(y_2)\rangle}
       {\langle Y(x_1)Y(x_2)\bar Y(y_1)\bar Y(y_2)\rangle}
   <\sum_{\pi\in S_2}|x_1-y_{\pi(1)}|^{-2d}|x_2-y_{\pi(2)}|^{-2d}.
      \quad}                                                       \tag{1}
$$
这里 $T$ 表格点三荷的分离极限，$Y$ 为二荷，$d=D_2-\Delta>1/2$。严格性的证明只用新因子的二点、四点、相对局域性和单位电荷。上界另用[共同背景 Wick (4)](factor.md#正系数与-wick)。

## 二次向量

反设所有分离四点均为 Wick 值。由正欧氏时间的唯一延拓与实时间边界，所有相应 Wightman 四点也是 Wick 值。考虑 $\Psi$ 的两个实分量 $\phi_1,\phi_2$，取单位二点，按 $\Psi=(\phi_1+\mathrm i\phi_2)/\sqrt2$。令 $\mathcal L$ 为两分量单次涂抹作用于真空所得向量的复闭张成。该空间约化平移、Lorentz 群与内部群。两颜色的质量谱相同，且可在任意紧正质量段上细分成任意多个非零的彼此正交方向。

确实三维欧氏二点有
$$
      r^{-2d}=\frac1{\Gamma(2d-1)}
                    \int_0^\infty m^{2d-2}\frac{e^{-mr}}{r}\,dm .
$$
$e^{-mr}/r$ 是常数倍的质量 $m$ 的自由二点，由空间 Fourier 变换可见正时间因子为 $e^{-\tau\sqrt{|p|^2+m^2}}/\sqrt{|p|^2+m^2}$。故质量参数绝对连续，在每个正开区间有严格正密度。以 $E_I$ 表 $\mathcal L$ 中质量在 $I$ 内的投影。它与推进、时空平移和任意空间及时间反射对易。

对实测试 $f$，$a=\phi_i(f)\Omega$。在 $\mathcal L$ 的光滑能量向量 $\eta$ 上有
$$
 \begin{aligned}
       \langle\Omega,\phi_i(f)\eta\rangle&=\langle a,\eta\rangle,\\
       (1-P_\Omega)\phi_i(f)\eta&\simeq
                     (a\otimes\eta+\eta\otimes a)/\sqrt2 .
 \end{aligned}                                                     \tag{2}
$$
内积取右线性。第二式指所有这些去真空向量的共同 Gram 等于对称张量上的 Gram，直接展开四点即可。先在一枚场生成的向量上算，再用时间卷积使此稠密族在 $\mathcal L$ 的每个固定能量图范数中稠密，见[共同图域](bond.md#真实时间及格点强逼近)。因 $\phi_i(f)$ 在光滑能量域连续，(2) 在所述范围成立。特别有
$$
                        \|\phi_i(f)\eta\|\le\sqrt3\,\|a\|\|\eta\| .
$$

## 质量带过滤只须两粒子

在真空及 $\mathcal L$ 上定义 $\phi_{i,I}(f)$ 的作用，真空像是 $E_I a$，(2) 中的 $a$ 也换成 $E_I a$。对于实 $f$ 支在任一楔 $W$，存在只在该楔支撑的实测试 $f_n$，使
$$
                        \phi_i(f_n)\Omega\to E_I a .                 \tag{3}
$$
事实上，在单分量的一次空间用[有序楔词的实闭包](../../../../particle-vortex-duality/work/insertion/projection.md#磁楔)的单腿证明。取 $W$ 为正楔，$B$ 为对应推进生成元，$\Theta$ 为相应反酉时空反射。$f$ 实时一次向量满足 $e^{-\pi B}a=\Theta a$。这些实向量的复张成稠密，由正谱唯一性；又对实推进不变，由推进的高斯卷积及 Riemann 和逼近，它们的复张成是 $e^{-\pi B}$ 的图核心。因此该等式所有解均在实闭包内，具体在图逼近后再以 $v\mapsto(v+\Theta e^{-\pi B}v)/2$ 取实部即可。质量投影与两个算子对易，故有 (3)。一般楔按协变性处理。这个论证仅给楔内逼近，没有要求过滤后仍在原小双锥的实空间。

由 (2)，(3) 的逼近还给出 $\phi_i(f_n)\eta\to\phi_{i,I}(f)\eta$，只要 $\eta\in\mathcal L$ 且能量光滑。令 $\Psi_I=(\phi_{1,I}+\mathrm i\phi_{2,I})/\sqrt2$，共轭组合用 $\bar\Psi_I$。这些记号只需取在上述两种输入上。测试取复数时复线性延拓，形式伴随也共轭测试。

写 $k$ 为[压缩流](tensor.md#把流压缩到新因子)，$K=k^\mu(b)$，$b$ 实。若 $b,f$ 的紧支撑类空分离，$f$ 取实，则对每个 $\eta\in\mathcal L$ 的光滑能量向量，
$$
         \langle K\eta,\Psi_I(f)\Omega\rangle
                  =\langle\bar\Psi_I(f)\eta,K\Omega\rangle .         \tag{4}
$$
当两支撑在对楔中，按 (3) 逼近，未过滤时有实时间相对局域性，两处过滤量均可按 (2) 取极限。一般情形将两测试各自细分，使任意一对小片都可用一对反向楔分隔。这里不需要给 $K\Omega$ 施加过滤场。相同论证也允许 $b,f$ 的相对时间导数测试。

## 过滤后的荷

令 $Q=Q_{\chi,g}^{k}$ 为一个[内区局部荷](tensor.md#把流压缩到新因子)，$f$ 支在严格的内区。对实 $f$ 及 $a_I=\Psi_I(f)\Omega$，有
$$
       \langle Q\eta,a_I\rangle-
          \langle\bar\Psi_I(f)\eta,Q\Omega\rangle
                               =\langle\eta,a_I\rangle .           \tag{5}
$$
先说明左边与充分大的同型局部荷给出相同值。流守恒及 (4) 使其在 $\chi$ 等于一的时间范围内不依赖时间平均形状。更确切地，对时间变量求导后只剩 $\nabla\chi$ 处的空间流交换，因严格类空分离为零。时间区间取所有容许 $g$ 支撑的共同开区间。将 $\chi$ 扩大到更宽的截断时，用原 $g$ 比较两空间截断，差项仍与 $f$ 类空。然后即可放大时间平均。于是可用[式 (7)](tensor.md#把流压缩到新因子)的 $Q_L$ 代 $Q$。

取 $\eta=A\Omega$，$A$ 为一枚未过滤紧支场测试，荷号 $q=\pm1$。有
$$
           Q_L\eta=q\eta+A Q_L\Omega
$$
对充分大的 $L$ 成立，由实际荷交换。$a_I$ 仍是光滑能量向量，因为 $E_I$ 与能量对易。故 $\langle A Q_L\Omega,a_I\rangle\to0$，只须把 $A$ 移到另一槽并用 $Q_L\Omega\rightharpoonup0$。同理 (5) 左边的第二项趋零。$q=-1$ 时与 $a_I$ 正交。由此证得 (5)，对一般 $\eta$ 用图稠密性和 (2)。本步先对每个固定质量带计算，未用带宽一致的图范数。

## 正交性的矛盾

固定实非负非零测试 $f$ 在内区，另取实非负非零 $h$ 在与 $Q$ 及 $f$ 都严格类空分离的外区。取一列两两不交的正长度区间 $I$，全部在某个固定 $0<m_1<m_2<\infty$ 之间。以 $\eta_I=\Psi_I(h)\Omega$ 代入 (5)，在第一项用 (4) 交换外窗，得到
$$
 \langle\eta_I,a_I\rangle
   = \langle Q\Omega,\bar\Psi_I(h)a_I\rangle
      -\langle\bar\Psi_I(f)\eta_I,Q\Omega\rangle .                  \tag{6}
$$
特别注意两次交换使用同一个 $Q$，与质量区间无关。

设 $w_I=\int_I m^{2d-2}\,dm$。按开头的谱表示，$\|a_I\|+\|\eta_I\|\le C\sqrt{w_I}$，且
$$
                  \langle\eta_I,a_I\rangle\ge c\,w_I .
$$
后一项只用单质量在严格类空差上的正二点 $e^{-m r}/r$，其中 $r$ 为类空长度，$f,h$ 的两紧支撑上有共同正下界。前一项用两份光滑测试的迅速下降，质量只在正紧集内。

因 $Q\Omega\perp\Omega$，(6) 右侧两个二次向量均可扣去真空项。除以 $w_I$ 后各自范数一致有界，且不同区间的向量互相正交，因 (2) 中两粒子都在同一个 $I$。由 Bessel 不等式，固定向量 $Q\Omega$ 与它们的配对趋零，而左侧除以 $w_I$ 后有严格正下界。矛盾，证得 (1)。这个排除也适用于含无穷多个非零正交质量窗、并在各窗具有上述二点比较的其它标量场。
