# 高荷点对上的完整磁流矩阵元

**条件推导，待复核。** 取[横向放大的两套点向量](coherent.md#向量及共同极限)。本页将真实磁通或真实 XY 净流放回两槽之间。先给旋转不变的主项与固定窗的范数控制，随后[沿同一角向放大](angular.md)读更高次项。两个模型都只使用连续的分离磁点，流窗可以覆盖磁点。

## 坐标和正核

写宏观坐标 $(t,z)\in\mathbb R\times\mathbb R^2$，$\delta=s^{-1/2}$。实际位置乘 $D$。正侧点在 $a_y=(d/2,\delta y)$，负侧的共轭点在 $c_x=(-d/2,\delta x)$，各取荷 $n,-n$。令 $Y$ 为
$$
            Y(F)=\frac1{D k}\mathcal X(F(\cdot/D)),
           \qquad \mathcal X=
                     \begin{cases}
                       J&\text{GG},\\
                       X&\text{XY}.
                     \end{cases}
$$
源按精确线积分和原点乘子取连续极限。记 $\mathbb E_{s;x,y}$ 为该点对带荷自归一的正测度，$s$ 下标省略其它已约定参数。对任意有限窗的多项式或实、复指数 $\mathscr B$，定义
$$
    \mathcal M_s(x,y;\mathscr B)=
       \frac{S_n(D\sqrt{d^2+\delta^2|x-y|^2})}{S_n(Dd)}
                            \,\mathbb E_{s;x,y}\mathscr B(Y).
                                                                    \tag{1}
$$
$\mathscr B=1$ 就是[镜像 Gram (1)](coherent.md#向量及共同极限)。若各窗支在严格正时区，(1) 正是左槽 $\psi_s(x)$ 与在右槽 $\psi_s(y)$ 中同时加入这些读数的词向量的反射内积。若实窗跨越反射面，则仍按 (1) 作完整欧氏配对，不另外假定一个有界 Hilbert 空间算子。

令 $a=(d/2,0)$、$c=(-d/2,0)$，置
$$
         p(u)=\log\frac{|u-a|}{|u-c|},\qquad
         v_d(u)=\frac b{4\pi}|\nabla p(u)|\nabla p(u).
                                                                    \tag{2}
$$
$b=\lim n/k$。这是[两端圆柱](../match/summit.md#参考点对与外极限)的纯轴向场，按本页符号散度为 $b(\delta_a-\delta_c)$。由[相对费用的有限端识别](covariant.md#有限个点)，它也是零窗唯一极小场。

## 主项与换图

对任一有限组实或复 Schwartz 一形式，有
$$
       \mathcal M_s(x,y;\mathscr B)
         \longrightarrow e^{-\sigma^2|x-y|^2/2}\,\mathscr B(v_d).
                                                                    \tag{3}
$$
在 $x,y$ 的紧集上结论一致，并允许固定窗在 Schwartz 拓扑中收敛，复剂量在紧集上一致。具体地，$d_s=\sqrt{d^2+\delta^2|x-y|^2}$。取刚体移动 $g_s$ 将对准时间轴、间距 $d_s$ 的两点移至 $c_x,a_y$，旋转选为把 $e_0$ 转到 $(d,\delta(y-x))/d_s$ 的最小角旋转，再平移 $(0,\delta(x+y)/2)$。由[正向旋转协变](../radial/rotation.md#结论)和[净流共形变换](../current/sphere.md#结论)，
$$
           \mathbb E_{s;x,y}\mathscr B\big(Y(F_j)\big)
               =\mathbb E_{s;d_s}\mathscr B\big(Y(g_s^*F_j)\big),
                                                                    \tag{4}
$$
右边下标只写轴上间隔。对 GG 用[任意移动点的归一大偏差](critical.md#共同结论)，对 XY 可在每个 $k$ 按精确缩放换回固定间隔，用[多点流律](../current/many.md#结论)。于是右端趋于 (2) 的相应值。对收敛的窗列，GG 的实剂量上界及连续模来自[远窗的统一对数界 (4)–(5)](../failure/tail.md#拉普拉斯公式)，XY 来自[球面单位球上界 (3)](../current/many.md#一端的小窗)。这些估计适用于带荷自归一律，因为零窗在相应归一下有共同下界。由 Hölder 以 $1/s$ 的权重即得固定复指数所需的一致可积性。特别对任意有界 Schwartz 窗族和固定阶数，普通矩是有共同界的多重线性型。结合 Gram 极限即得 (3)。

需在大的有限 $s$ 读放大后的复指数时，还用到如下事实。对**每个**实 Schwartz 窗，轴上律的实指数矩在任意有限剂量存在，且对于任一 Schwartz 紧族在复剂量紧集上有界，常数可依赖当次 $s$ 和紧族。XY 按[球面整函数](../current/sphere.md#结论)使用。GG 先在所取极限的充分后段留一份[远窗的统一小球](../failure/tail.md#拉普拉斯公式)，其半范数 $p$ 在 Schwartz 拓扑连续。固定 $s$ 后，将所需实窗连同全部放大系数先乘一大球切口，有限族或紧族的尾在 $p$ 中一致小，取到双倍后仍在所留小球中。紧支部分用[固定点表的全部指数矩](../current/puncture.md#结论)，允许任意剂量，再用 Cauchy。对于紧族的一致性，固定紧支上可用该页的规模界，也可对连续实线性读数的指数矩使用下半连续凸性和 Baire 定理。具体地，在可分 Fréchet 测试空间上，有限的下半连续凸函数的闭次水平集覆盖全空间，有一只含开集，由凸性及任意点处的有限性得局部有界和连续。此论证只为固定 $s$ 的整函数换元，不给放大剂量本身的一致实尾。

## 反射范数的结论

在正时区支撑的窗上令 $\Theta F=-R^*\overline F$，$R(t,z)=(-t,z)$。真磁通和 XY 净流均用这一符号，因为反射同时共轭端荷。对实窗的多项式或整指数词，反射时也共轭系数。记 $[\mathscr B\psi_s(y)]$ 为在右槽实际加词的向量。则
$$
    \boxed{\quad
      \left\|[\mathscr B\psi_s(y)]-\mathscr B(v_d)\psi_s(y)\right\|
                                     \longrightarrow0 .
       \quad}                                                       \tag{5}
$$
因为其平方按 (1) 是反射词相乘的读数，(2) 满足 $v_d(\Theta F)=\overline{v_d(F)}$，故由 (3) 即得。正性和范数的读法在 GG 见[带全部波窗的点词](../current/puncture.md#结论)，在 XY 见[实偏置反射](../current/cylinder.md#径向反射与迭代)，平面也可直接在原格反射。这里不把时间上重合的多个窗改作彼此分离的局部算子。所有接触都留在各模型原来的正测度内。

(5) 也可对紧支的横向波包系数同时积分，因 $y$ 在紧集上一致。对 $\mathscr B$ 有固定次数时，可以在 $y$ 的快降积分上作同一推理，只要逐次有共同的多项式位置上盖。例如在 GG 端，对同一侧平移的两点把各窗移回共同的轴上表，可直接用[实窗任意位置的界 (2)](../failure/tail.md#单胞输入)。需要的远窗上界在最后送 $T$ 时取[有限端的对数积分](../match/mountain.md#远窗与开集)。本页后续的矩阵元只须固定的紧集版本。
