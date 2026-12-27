# 中性偶层的正锥与一荷外积检验

**研究推导，待复核。** 在[逐不动场](fixed.md)的三维最近邻临界自由 XY 中，用 $Z=(\Phi^1+\mathrm i\Phi^2)/\sqrt2$，$Z^-=\bar Z,\ Z^+=Z$，实分量二点为 $|x-y|^{-2\Delta}$。单份磁词径向空间记作 $\mathcal H$，$D$ 为能量。令
$$
    d=\min\sigma(D|_{\mathcal H^{O(2)}\ominus\mathbb R\Omega}),
       \qquad E=\Pi_d\mathcal H^{O(2)}
$$
并取 $E$ 的实形式。此处 $O(2)$ 是全部内部正交变换，空间不作限制。[偶层下界](../stress/fusion.md#只假定共形子列时)、[有限谱带](../stress/volume.md)与[真应力](fixed.md#真应力)给
$$
                   1<2\Delta\le d\le3 .
$$
$E$ 中全是初级，因为共形降算子保持内部单态且与真空的配对为零。以下在 $E$ 构造一个尖的、张满 $E$ 的空间正交群不变闭凸锥 $C$。它的每个支撑对都满足一个作用于**任意中性词**的退化条件，下一页用此[排除简并](simple.md)。

## 以角度半和差作正核

取两份独立 XY，格点角度记作 $\theta,\theta'$。写
$$
            \theta=\alpha+\eta,\qquad \theta'=\alpha-\eta .
$$
在有限自由图里可对 $\alpha,\eta$ 各取独立积 Haar，因上述满同态推前为正确先验。两层总相互作用的指数是
$$
           \exp\bigg(2\sum_e\beta_e
                  \cos(\nabla_e\alpha)\cos(\nabla_e\eta)\bigg).
$$
对每个实函数 $f$，$f(\alpha)f(\eta)$ 的期望非负。逐边展开给出带非负系数的积分平方。多个这样的读数的乘积仍有同一性质。这与[重叠的实投影](../pole/gap.md#正锥的两个端)的符号方法相容。这里允许 $f$ 变号，只要求两侧取相同函数。

取两层各内部不变、交换两层为奇的子空间
$$
      \mathcal K=\bigwedge\nolimits^2(\mathcal H^{O(2)}) .
$$
能量是两层能量之和。$a\wedge b=(a\otimes b-b\otimes a)/\sqrt2$。因此该子空间的最低能量恰为 $d$，空间按 $y\mapsto\Omega\wedge y$ 等距认作 $E$。

令 $q$ 为一张有标号的位置表，每点标号 $\sigma_i=\pm1$，总和零，$q\theta$ 表 $\sum_i\sigma_i\theta_{z_i}$。基本正读数为
$$
         \sin(q\alpha)\sin(q\eta)
                =\tfrac12\{\cos(q\theta')-\cos(q\theta)\}.          \tag{1}
$$
允许按任意非负权在互离小窗中平均。每枚单腿以真实磁单位定标，送格距后令
$$
                  W_q=\Re\prod_i Z^{\sigma_i}(z_i) .
$$
(1) 变成正倍数的 $\mathbf1\otimes W_q-W_q\otimes\mathbf1$，窗平均仍保留。只用互离窗积分，不把点当作普通随机变量。

另取一张带号中性表 $p$，用任意实光滑权 $k$ 在互离小窗上平均，记
$$
          g(\alpha)=\int k(\mathbf z)\cos(2p\alpha)\,d\mathbf z .
$$
原格上用格胞和及**每个标号两枚磁腿**的正定标。这是因为
$$
 \begin{aligned}
   \cos(2p\alpha)&=\cos(p\theta+p\theta'),\\
   \cos(2p\eta)&=\cos(p\theta-p\theta') .
 \end{aligned}
$$
允许在 (1) 上乘任意有限个
$$
                 (1+t g(\alpha))(1+t g(\eta)),\qquad t\in\mathbb R . \tag{2}
$$
各组小窗可取两两互离。每组的两个 $g$ 用同一权，两个积分的位置分别积分，乘积中没有强迫它们共享位置。(2) 可以变号，乘回 (1) 后仍是上述正核读数的非负混合。各组在两层独立转动下不变，单独反射 $\theta'$ 交换 $\alpha,\eta$，反射 $\theta$ 则还一起变负。因此 (2) 分别内部不变，交换两层也不变，乘积始终在 $\mathcal K$。半角记法没有多值歧义，因为 (1)、(2) 已各自是原角的函数。

## 磁场极限的正锥

两独立副本的同步乘积 $Z^{\sigma}(z)Z'^{\tau}(z)$ 对固定光滑窗有全部固定阶矩，且与磁窗的联合矩有相应原格极限。按[重叠的平方逼近](../../ising-iii/vector.md#重叠读数的极限)，先对每条腿平滑再撤平滑。两层独立使二阶准则为二点核局部平方可积，任意固定高矩用两层 Wick 界。所取原格列有[统一局部幂](../aperture/kernel.md#两阶接线)，指数严格小于 $3/2$，故同样的证明逐聚点成立。对非乘积权可先在互离小窗内以有限乘积和一致逼近。误差只用权的上确界乘同一 Wick 积分，按每个积分点最多两条腿所得的路与圈求和，单边核有一致平方积分上界。故上述 $g(\alpha),g(\eta)$ 与基本读数及其有限乘积均有相应磁律下的真变量。球面反演保持同步关系，所有单腿的共形权均为正，换元保持基本读数的非负权以及 (2) 的相同权。

将全部这类带任意有限组权重的基本读数放在单位球内，取其最低投影 $\Omega\wedge y$，以所得 $y$ 生成闭凸锥 $C\subset E$。有
$$
       \operatorname{span} C=E,\qquad C\subset C^*,\qquad
                          R C=C\quad(R\in O(3)).                    \tag{3}
$$
第一式只需 (1)，因为中性余弦词线性张成内部不变磁多项式，互离小窗限制可按 Wick 近对角估计去掉。第二式在两端分别取正读数，其中一端作球反演，再将另一端缩小 $s$ 并乘 $s^{-d}$。原格正核给每个固定 $s$ 的极限配对非负，令 $s\downarrow0$ 即为两份投影的内积，故非负。末式因窗口可同时转动或反射。由前两式 $C$ 尖，$C^*$ 也尖。

## 所有中性词的同一行列式

取任意支撑对
$$
               y\in C,\qquad x\in C^*,\qquad \langle x,y\rangle=0.
$$
识别 $E^*$ 与 $E$。对任何互异、避开原点的中性表 $p$ 有
$$
 \boxed{\quad
     \langle x;W_p;y\rangle\, E[W_p]
        =\langle x;W_p;\Omega\rangle\,\langle\Omega;W_p;y\rangle .
 \quad}                                                             \tag{4}
$$
这里两端是无穷远和原点。每个矩阵元中 $W_p$ 均可改为复点词，因为两端在内部反射下都不变。

确实取一枚 (2)，支在单位球中离开原点的环带。以先放在更内小球中的正读数准备 $y$，以小球半径的 $-d$ 次幂归一。把 (2) 一同取最低投影，仍映入 $C$。送内半径趋零得到 (2) 在 $\Omega\wedge E$ 上的压缩保持 $C$。这里可与任意固定向量检验，例如对 $x$ 在外部另取其[球面真代表](fixed.md#有限带在真球上的矩)，与 (2) 相乘有普通二阶矩，在内小球的补集可作径向测试。用正组合及有限维连续性延至全部 $y\in C$。对支撑对，压缩配对是关于 $t$ 的非负二次式，常数项为零，一次项遂为零。由恒等式
$$
               \cos(2p\alpha)+\cos(2p\eta)
                            =2\cos(p\theta)\cos(p\theta')
$$
该项恰是 $\langle\Omega\wedge x;2 W_p\otimes W_p;\Omega\wedge y\rangle$ 按 $k$ 的积分。将同步积分先平滑，在两份独立场内各自用互离球的准备，分离核连续，撤平滑后得到 (4)。环带任意，尺度协变放宽到全部互离点。这里没有从逐点非负推断有号插入的非负，取两侧导数使用的是**整个** (2) 的压缩。

## 只用一荷层的外积

令 $P(\mathbf u)$ 为净荷 $+1$ 的任选复磁点词，含 $k$ 枚腿，点互离且 $0<|u_i|<1/2$。$Q(\mathbf v)$ 为另一枚净荷 $+1$ 词，同样取点。以 $\Theta Q$ 表其球面反演并共轭。写
$$
       v_y(P)=[P\,y(0)]\wedge[P\,\Omega],\qquad
                       v_x(Q)=[Q\,x(0)]\wedge[Q\,\Omega].
$$
括号为单份径向态，两个因子都是正一荷。这是**单份一荷空间的外积**，和前面的两份内部单态空间有区别。由 (4) 取实际词 $P(r\mathbf u)\,\Theta Q(\mathbf v)$，
$$
    \boxed{\quad
       \langle v_x(Q),\, r^{D\otimes1+1\otimes D} v_y(P)\rangle=0,
                      \qquad 0<r<1 .
    \quad}                                                          \tag{5}
$$
事实上外积配对就是两行两列行列式，首列有磁定标 $r^{k\Delta+d}$，次列为 $r^{k\Delta}$，共同因子不影响零值。这里 $x,y$ 可有自旋，均为实态，原点与无穷远采用相应反演基。

因有界带有限维，(5) 在外积的每个能量逐项为零。只取 $2\Delta+1$。该带中可能有若干自旋零态的外积，但所有含自旋的项恰为
$$
                       Z\wedge P_i Z\qquad(i=1,2,3),               \tag{6}
$$
$P_i$ 为平移生成元。确实两因子各至少为 $\Delta$，最低层恰是 $Z$ 一维，$\Delta+1<2$ 不可能有正自旋初级。标量升至非零自旋至少付一个单位能量，等号只来自 $Z$。这是后续使用的全部谱筛选，无需知道一荷次标量发生在何处。
