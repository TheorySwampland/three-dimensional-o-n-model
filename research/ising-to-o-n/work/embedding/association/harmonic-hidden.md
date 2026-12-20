# 一个二荷三点消失时的另一条一荷通道

取三维零场最近邻铁磁 XY 自由态。考虑任意一列[荷二合格尺度](../../xy-threshold/dormant/residence.md#结论) $R\to\infty$。记
$$
 g_R=G(Re_1),\quad k_R=K(Re_1),\qquad
     Z_R(x)=z_{[Rx]}/\sqrt{g_R},\qquad
     U_R(x)=z_{[Rx]}^2/\sqrt{k_R}.
$$
这里 $z_j=e^{{\rm i}\theta_j}$，$U_R$ 是复二荷。由[磁化率窗口](linkage.md#结论)和[任意阶解析图](harmonic-array.md#解析图)，可同时取全部互异位置上的联合矩极限，记作 $\langle\cdot\rangle$，略去场的 $R$ 下标。写
$$
       G_{xy}=\langle Z(x)\overline{Z(y)}\rangle,\quad
       K_{xy}=\langle U(x)\overline{U(y)}\rangle,\quad
       H_{x;u,v}=\langle U(x)\overline{Z(u)Z(v)}\rangle .
$$
这些是**分离位置**的读数，以下不预设 $U_R$ 在含对角的分布意义下收敛。按[匹配荷的下界](harmonic-array.md#任意分离构形)，$G,K$ 在分离点间严格正。$G_{xy}$ 随 $y\to x$ 一致趋于无穷，由[轴向尺度下降](../../continuity/prediction.md#逐点的尺度比较)及位置比较成立。

## 结论

$H$ 要么在所有分离三点上严格正，要么恒零。在恒零情形，任给仅由普通磁端 $Z,\bar Z$ 组成的有限词 $F$，有
$$
 \boxed{\begin{aligned}
     \langle U(x)F\rangle &=0,\\
     \langle U(x)\overline{U(y)} F\rangle
         &=\frac{K_{xy}}{G_{xy}}
                            \langle Z(x)\overline{Z(y)}F\rangle .
 \end{aligned}}                                                     \tag{1}
$$
更有一条点裂产生的独立方向
$$
                  \Psi(x)=\lim_{u\to x}
                             \frac{U(x)\overline{Z(u)}}{G_{xu}}.     \tag{2}
$$
先取格距极限，再作点裂极限。精确含义如下。对固定坐标反射面，在其严格同侧的互异点上，(2) 以及乘任意分离普通词后的极限都在反射 Hilbert 空间范数下存在。有
$$
 \boxed{\begin{aligned}
           \langle\Psi(x) F\rangle&=0,\\
           \langle\Psi(x)\overline{\Psi(y)} F\rangle
                           &=\frac{K_{xy}}{G_{xy}}\langle F\rangle .
 \end{aligned}}                                                     \tag{3}
$$
所以 $K/G$ 本身是非零的反射正二点核，并且有
$$
               U(x)=\lim_{v\to x} Z(v)\Psi(x)                        \tag{4}
$$
的反射范数等式。这里 $Z(v)\Psi(x)$ 读作先在 $v$ 固定时取 (2) 的极限。这些结论不要求磁场满足 Wick 公式。(3) 只说明一对 $\Psi$ 与所有普通词的因子化，没有证明两套随机场独立，也没有在原来只用磁矩重构的空间内构造出非零的正交向量。

## 普通端移动与背景配对

由[普通端移动](harmonic-move.md#结论)及平移不变性，$H$ 在一个分离三角形严格正就对所有分离三角形严格正。以下取 $H$ 恒零。为写出切换比较，暂回格点记号，$x,y$ 等代表相应格点，$G(x-y),K(x-y)$ 代表未归一读数。所有标号之间距离为 $R$ 的固定正倍数。置 $D=x-y$，令 $B$ 为包含 $p$ 个正端和 $p$ 个负端的普通荷表。差方向开迹的反转给
$$
 \begin{aligned}
 c(2D+B)G(x-y)
  &\le K(x-y)c(D+B)\\
  &\quad+\sum_{b\in B_-} c(2x-y-b)\,c(x-2y+B+b),\\
 K(x-y)c(D+B)
  &\le c(2D+B)G(x-y)\\
  &\quad+\sum_{a\in B_+} c(x-2y+a)\,c(2x-y+B-a).
 \end{aligned}                                                       \tag{5}
$$
这里 $B_\pm$ 只列位置，保留正负端标号。第一行的两份表为 $2D+B,D$，差方向为 $D+B$。从 $x$ 出发的迹若到 $y$，反转后给第一主项，若到 $b$ 则给第一余项。第二行用 $2D,D+B$，差方向为 $D-B$，同样操作，见[定向配对](harmonic-chart.md#背景下的配对)。每项第一个因子均为 $o(\sqrt{k_R}g_R)$，因为 $H=0$。第二个因子由[分离上界 (5)](harmonic-array.md#任意分离构形)至多为 $C\sqrt{k_R}g_R^p$。故两主项之差为 $o(k_R g_R^{p+1})$，给出 (1) 第二式。

对仅一枚二荷的读数取 $B$ 为普通词，含 $p$ 枚正腿和 $p+2$ 枚负腿。取其中一个负端 $y$，将 $c(2x+B)$ 乘 $G(x-y)$。差方向为 $x+B+y$，从 $x$ 出发的迹必到另一枚负端 $b$。反转这条迹，
$$
         c(2x+B)G(x-y)
            \le\sum_{b\in B_-\setminus\{y\}}
                   c(2x-y-b)c(x+B+b).
$$
右侧是 $o(\sqrt{k_R}g_R^{p+2})$，给出 (1) 第一式。总荷非零的情形由共同转角对称性直接为零。

## 消去点裂的普通对

对任何普通词 $F$，在 $x$ 与其余各点分离时有
$$
      \lim_{u\to x}\frac{\langle Z(x)\overline{Z(u)} F\rangle}{G_{xu}}
                         =\langle F\rangle .                         \tag{6}
$$
事实上有限格上从 $x$ 反转到某负端，把目标读数乘真空，再用一次[普通抽腿](harmonic-chart.md#背景下的配对)。选中的端是 $u$ 时给主项，其余项分别由普通 Wick 上界控制，按磁端数归一后在 $u\to x$ 时一致有界，因为不足的一对已在不同配分函数中。反向下界把两份表取为 $x-u,F$，在差方向仍从 $x$ 出发，若未到 $u$ 就到 $F$ 的一个正端。反转后 $x,u$ 再次分属不同因子，所得余项同样有界。先取格距极限，再除以趋于无穷的 $G_{xu}$ 即得 (6)。有两对在彼此分离的中心同时靠近时，第一次抽腿的余项至多另乘常数倍的 $1+G_{yv}$，故除以两对的二点后仍趋零。第二次抽腿给相同结论，允许两对以任意相对速度合并。

对 (1) 第二式插入 $\overline{Z(u)} Z(v)$，除以 $G_{xu}G_{yv}$，令 $u\to x,v\to y$，由 (6) 即得 (3)。只合并第一对则给
$$
            \langle\Psi(x)\overline{U(y)} F\rangle
                       =\frac{K_{xy}}{G_{xy}}\langle\overline{Z(y)} F\rangle .
                                                                        \tag{7}
$$
另一方向同理。

## 反射空间中的极限

取固定坐标面，同侧的分离词与镜像共轭词的配对由格点极限保留正性。可先把面移到坐标零面，并在取整时镜像点使用精确的镜像格点，极限与取整方式无关。对这些词的复线性张成取反射零范数商并完备化。在这个空间中以 $U(x)\overline{Z(u)}F/G_{xu}$ 的两组不同点裂参数作内积，两个合并中心分处镜面的严格两侧。(3) 的两参数极限给出同一个值，故向量族为 Cauchy。$F$ 为空时极限的平方范数是 $K_{x,\theta x}/G_{x,\theta x}>0$，并由 (1) 第一式与所有纯磁词正交。于是 $\Psi$ 是磁场以外的一条一荷方向。

最后 $Z(v)\Psi(x)$ 的两参数反射内积由 (3) 为
$$
             \frac{K_{x,\theta x}}{G_{x,\theta x}}G_{v,\theta v'} .
$$
当 $v,v'\to x$ 时趋于 $K_{x,\theta x}$。由 (7) 它与 $U(x)$ 的反射内积也趋于同一数，这就证明 (4)。
