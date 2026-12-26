# 嵌套矩形环的合并与中间中心

**条件推导，待复核。** 取自由 $\beta_\chi$ 的三维零场 XY。加[带权压强条件](../modular/transport.md) $\mathcal P_R=O(1)$，在该文的全部有限物理能量闭包 $\mathcal K$ 上工作。以下不给各压缩代数预设因子性。

## 环与相对对易代数

取有限个严格嵌套的坐标开矩形
$$
           Q_0\Subset Q_1\Subset\cdots\Subset Q_m .
$$
$Q_i^\epsilon$ 表四边各向外移 $\epsilon$ 的矩形，负值为缩小。记 $\mathcal A(E)$ 为[格点单次压缩](../modular/duality.md#全部有限能量)生成的 von Neumann 代数。记
$$
    M_i=\bigcap_{\epsilon>0}\mathcal A(Q_i^\epsilon),\qquad
    R_{ij}=\bigcap_{\epsilon>0}
                 \mathcal A(Q_j^\epsilon\setminus Q_i^{-\epsilon})
                           \quad(i<j).
$$
交集只取充分小的正数。在外缘和内缘都用严格余量，故开闭端约定无影响。则
$$
                      R_{ij}=M_i'\cap M_j .                          \tag{1}
$$

包含于右边由[矩形对偶](../modular/duality.md#收缩和放大)和同层乘法得出。反向取 $U\in M_i'\cap M_j$ 为酉。给定小的 $\epsilon>0$，对 $Q_i^{-\epsilon}\cup(Q_j^\epsilon)^c$ 上任一联合收缩列 $Y$，有
$$
                       b(Y)\in M_i\vee M_j' .
$$
这是[联合读数的还原](../modular/transport.md#任意联合读数)，内外严格分离。故 $U$ 与全部这样的 $b(Y)$ 对易。用[同时纯化](../action/recovery.md#同时搬动一组向量)，在任何固定有限向量表上可用实际矩形环上的酉强逼近 $U$。于是 $U$ 属于 (1) 左边，酉生成性给出等式。

同样有正规满同态
$$
        M_i\ \bar\otimes\ M_j'\longrightarrow M_i\vee M_j',
                       \qquad X\otimes Y\mapsto XY\quad(i<j).         \tag{2}
$$
在两矩形之间插入另两张严格嵌套的矩形，由[正规乘积](../modular/transport.md#结论)取子代数即可。对外侧用到 $M_j'$ 为略缩入的矩形之外的代数的子代数，这由矩形对偶直接得到。这里只要求正规性，乘积表示不必忠实。

## 中间切线的准确代价

记 $Z(M)=M\cap M'$ 为中心。则
$$
       \boxed{\qquad
          \bigvee_{i=0}^{m-1} R_{i,i+1}
             = R_{0m}\cap\bigcap_{i=1}^{m-1}Z(M_i)' .
              \qquad}                                               \tag{3}
$$
特别地，在每个中间矩形代数都是因子时，沿这些矩形切开没有损失。即使尚无因子性，只要所问的算子与各中间中心对易，也能得到相同结论。该论证来自 [Müger 对一维相接区间的分裂论证，Lemma 2.6–2.7](https://arxiv.org/abs/hep-th/9705019)，这里把两个实半轴换成内矩形与整个外部，并保留中心和表示的核。

先记一条切片等式。设 $A,B$ 的乘积为正规同态，$C\subset B$。则
$$
                   (A\vee B)\cap C'=A\vee(B\cap C').                  \tag{4}
$$
在 $A\bar\otimes B$ 中，对易于 $1\otimes C$ 的元素恰为 $A\bar\otimes(B\cap C')$。这是[空间张量积的对易定理](https://tobedeprez.be/artikels/phd-thesis.pdf)的直接应用，将与 $1\otimes C$ 的对易加到与 $A'\otimes1,1\otimes B'$ 的对易中即可。一般正规同态的核是中心投影生成的理想。从像取原像后乘核的补投影，若像与 $C$ 对易，则所得原像严格与 $1\otimes C$ 对易。因此等式过到像。

由 (2)、(4) 有
$$
       M_i'\cap R_{i,i+1}'
            =M_i'\cap(M_i\vee M_{i+1}')
            = Z(M_i)\vee M_{i+1}' .                                  \tag{5}
$$
对 (3) 的左侧取对易。已合并到第 $i$ 张矩形时，结果按归纳为
$$
          A_i\vee M_i',\qquad
          A_i=M_0\vee\bigvee_{j=1}^{i-1}Z(M_j)
                             \subset M_{i-1}.
$$
加入 $R_{i,i+1}$ 后，再由 (2)、(4)、(5)，其对易为
$$
    (A_i\vee M_i')\cap R_{i,i+1}'
     =A_i\vee(M_i'\cap R_{i,i+1}')
     =A_i\vee Z(M_i)\vee M_{i+1}' .
$$
这完成归纳，再取对易即 (3)。

## 真空生成空间上的正宽交叠

取[真空生成的闭空间](../modular/reset.md#真空生成的部分) $\mathcal K_{\rm loc}$，记其投影为 $p$。它约化各 $M_i$，也约化所有有界环上的代数。用横线表示这些代数限制到 $\mathcal K_{\rm loc}$ 后的像。对四张严格嵌套的矩形，**不加因子性**有
$$
             \boxed{\qquad
             \bar R_{02}\vee\bar R_{13}=\bar R_{03}.
              \qquad}                                               \tag{6}
$$
同样 $\bar M_2\vee\bar R_{13}=\bar M_3$。迭代即可沿有正宽交叠的同心或偏心矩形环分解。以下说明真空条件用在哪里。

先有两条代数事实。其一，
$$
                \bar R_{ij}=\bar M_i'\cap\bar M_j .
$$
事实上限制 $M_j\to\bar M_j$ 的核由中心投影生成，提升交集元素后再乘核的补投影，则与 $M_i$ 的对易在全空间严格成立。

其二，$\bar M_i\bar\otimes\bar M_j'\to\bar M_i\vee\bar M_j'$ 的乘积是**忠实**正规表示。因为 $p\in M_j'$，按约化后的对易定理，$\bar M_j'=pM_j'p$ 在 $p\mathcal K$ 上。将 (2) 在 $1\otimes p$ 下取角，第一侧再去掉限制的核，得正规表示。若某正元素在新表示下为零，提升到原张量积的该角，并在第一侧只取限制的中心支撑。原表示的像也为零，因为取角后的像支在 $p$ 上。按[两侧乘积态 (3)](../modular/reset.md#两侧真空乘积态的正规延拓)，任两份 $\mathcal K_{\rm loc}$ 向量在两侧的向量态之积皆湮没此元素。这里可先在两矩形之间插入两张中间矩形，再限制该处的正规泛函。于是新张量积中所有乘积向量对原正元素的期望为零，故它为零。

接着，对任意 $i<j$ 有
$$
                    \bar M_i\cap\bar M_j'=\mathbb C1 .                \tag{7}
$$
取交集中的自伴元 $D$。[矩形传播](../modular/duality.md#收缩和放大)给出某个 $c>0$，使 $\alpha_t(D)\in\bar M_j$ 对 $|t|<c$ 成立。于是 $[D,\alpha_t(D)]=0$。记 $\rho$ 为 $D\Omega$ 的能量谱测度，则
$$
             \Im\int e^{itE}\,d\rho(E)=0\qquad(0<t<c).
$$
在 $0$ 到 $u<c$ 上积分，得到 $\int_{E>0}(1-\cos uE)E^{-1}\,d\rho(E)=0$。被积项非负，取遍 $u$ 即知谱集中于零。[真空生成部分的零能唯一性](../modular/reset.md#真空生成的部分)故给 $D\Omega\in\mathbb C\Omega$。又 $\Omega$ 在 $\bar M_i$ 上分离，因为任一严格大矩形之外的代数作用真空，其闭包包含 $\mathcal K_{\rm loc}$，并与 $M_i$ 对易。故 (7) 成立。这一步不需要 $D\Omega$ 在能量的算子域内。

最终在 $\bar M_2\bar\otimes\bar M_3'$ 的忠实乘积表示中，
$$
        \bar M_2'\cap(\bar M_1\vee\bar M_3')=\bar M_3' .
$$
确实，左侧对应 $\bar M_1\bar\otimes\bar M_3'$ 中与 $\bar M_2\otimes1$ 对易的元素，取第二侧任一正规切片，由 (7) 只剩标量。因此由 (4)，
$$
 \begin{aligned}
  (\bar R_{02}\vee\bar R_{13})'
     &= (\bar M_0\vee\bar M_2')\cap\bar R_{13}'\\
     &=\bar M_0\vee(\bar M_2'\cap\bar R_{13}')\\
     &=\bar M_0\vee\bar M_3'.
 \end{aligned}
$$
再取对易即得 (6)。将 $\bar M_0$ 换成标量得含内矩形的版本。

(6) 中切线始终是完整闭合的矩形。它没有给一张环沿周向开成几段后的加法。特别是两张矩形的边相交时，证明中所用的忠实张量积要求真正的内外正隙，不能把交点直接放进该间隙。
