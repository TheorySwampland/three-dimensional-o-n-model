# 一条实际割线上的超一次中心估计

**研究推导，待复核。** 接[完整熵势的比较 (2)](balance.md#结论)。这里取三维临界自由 XY 的一份共形聚点，固定相应字母不动律 $q$ 和[逐档补读通道](../interior/ladder.md)。$\mathcal P=\mathcal P_q$，$U_\lambda,J_\lambda$ 为[整格势谱](../modulus/packet.md)的右提升和球面系数，取有限空间与内部对称群 $B$ 的不变部分。本页不限制这些层的秩。

在一段 $[-k,k+1]$ 上，$p_j$ 是同一个通道的实际运行，$K_*p_j=p_{j+1}$。给出有共同 $u$ 阶指数尾的 $F_j$，$\partial F_j=h(p_j)$，并按[熵势 (1)](balance.md)传递，允许每步中心化和有限群平均。$q$ 只需有一份有同样尾的 $F_*$ 且 $\partial F_*=h(q)$，不要求它按此公式得到自身。在[可见低带的条件 (1)](../analytic/bounded.md)于全聚点成立时，[同一实际原格链 (2)](../analytic/bounded.md#结论)给出此输入，需选连续使用同一规则的一段。使用共同的更小 $u>1$，留出[一步熵势](../analytic/entropy.md#结论)中略降矩的余量。

## 结论

设 $a>0$ 固定，$1<\gamma<\min\{2,\rho(1-1/u)\}$。令
$$
        d_j=\sup_{l\ge0}(1+l)^{-a}
                    d_{\rho,B_l}(p_j,q).
$$
存在 $C_1$ 充分大、$\lambda>0$ 充分小，使 $0<d<1/4$、$k\ge C_1\log(e/d)$ 及
$$
                    d_j\le d\,e^{\lambda |j|}\qquad(-k\le j\le k+1)
                                                                    \tag{1}
$$
成立时，有 $z\in E_3^B$，$\|z\|\le C d$，满足
$$
 \boxed{\qquad
     \big\|h(p_j)^\sharp-h(q)-\partial U_3 z\big\|_{L^1(q)}
                    \le C d^\gamma,\qquad j=0,1.
       \qquad}                                                     \tag{2}
$$
$h(p_j)^\sharp$ 始终用[有限盒好事件 (4)](overlap.md#将一份实际变量读在另一份律上)读在 $q$。可取 $h(p_j)$ 的层为根对数比 $b_l(p_j)-b_{l-1}(p_j)$，粗细层都以同一个 $q$ 为参照。只有一段有限的 $k$，并不要求两份无限体积律有相同零集。这里不要求 $p_j$ 本身是某条平稳曲线的切向。

## 先传低带

可把 $k$ 截为 $\lceil C_1\log(e/d)\rceil$。先留严格余量，取
$$
       \gamma<\gamma_1<\min\{2,\rho(1/s-1/u)\},\qquad 1<s<u .
$$
$C_1$ 最后只由谱及 $\gamma$ 固定，$\lambda$ 再取小，使 $d_j^{\gamma_1}\le C d^\gamma$ 在所用长度内成立，可以继续留一份严格余量。各次[熵势比较](balance.md#结论)使用相邻两份 $d_j$ 的较大上盖，或统一用 $d e^{\lambda(k+1)}$ 即可。写
$$
                  V_j= F_j^\sharp-F_*,\qquad
                          z_{j,\eta}=J_\eta V_j .
$$
$V_j$ 在 $q$ 上有共同 $u$ 阶指数尾。由 (2) 型比较，
$$
         V_{j+1}=\mathcal P V_j+N_j+D_j,\qquad
             \partial N_j=0,\qquad
                  \|D_j\|_{s,M;q}\le C_M d^\gamma .               \tag{3}
$$
$N_j$ 包括 $F_*' -F_*$，前者按一次真实熵势公式取，故梯度确实相同。所有各项仍有某个严格大于一阶的任意多项式层权，必要时再降 $s$，上盖对 $N_j$ 只要求有限。这里 $M$ 可按[单个弱矩 (1)](../modulus/moment.md#单个有限矩和三次方以上的势尾)取足够大。

在这样的零梯度势上，$\partial\mathcal P^n N_j=0$，$J_\eta N_j=0$ 于 $0<\eta\le3$。第一式由[相同外部的后验耦合 (8)](../weakform/closure.md#传回尾在上述耦合中消失)，每一步任意多项式层权由[后验局部性 (8)](overlap.md#换律和局部后验)保留到任一稍低阶。任意固定次数可提前分配有限多个矩间距。第二式把[弱矩势谱 (2)](../modulus/moment.md#单个有限矩和三次方以上的势尾)按增长幂依次比较，用[低层单射](../pruning/relevant.md#结论)。同样对弱矩输入有 $J_\eta\mathcal P=b^{3-\eta}J_\eta$，先在柱输入用[球面读法 (2)](../modulus/packet.md#低能读数在一步下封闭)，再由低带的有限权界和局部后验传递。于是
$$
        z_{j+1,\eta}=b^{3-\eta}z_{j,\eta}+O(d^\gamma).
$$
每个 $z_{j,\eta}$ 都有共同上盖。对 $\eta<3$ 从未来逆传到 $j=0,1$，取 $C_1$ 使 $b^{-(3-\eta)(k-1)}\le d^\gamma$，得到 $O(d^\gamma)$。$\eta=3$ 则令 $z=z_{0,3}$ 即可。无需在非磁物理能量上作第二次切分。

## 后传高带

对任一 $Z$ 及 $n\ge0$ 定义
$$
       R_n Z=\partial\mathcal P^n Z-
           \sum_{0<\eta\le3} b^{(3-\eta)n}\partial U_\eta J_\eta Z .
$$
[单个弱矩 (2)](../modulus/moment.md#单个有限矩和三次方以上的势尾)给
$\|R_n Z\|_1\le C e^{-c n}\|Z\|_{s,M;q}$。用同一 $s,M$ 对初项和全部 $D_j$ 估计，$N_j$ 的贡献准确为零。将 (3) 从 $-k$ 展开，得
$$
        R_0 V_j = R_{k+j} V_{-k}+
                      \sum_{i=-k}^{j-1}R_{j-1-i} D_i .
$$
取 $C_1$ 还使 $e^{-c k}\le d^\gamma$，则在 $j=0,1$ 右侧为 $O(d^\gamma)$。这里在实际递推中没有将逐层 L¹ 误差再向前传，而是逐次使用带外衰减的小势。由[换律与改字 (6)](overlap.md#将一份实际变量读在另一份律上)得到 (2)。

## 中心系数不超过一次距离

直接在 $B_l$ 上用[单字的概率比较 (7)](overlap.md#两个概率的局部比较)，根比对数也有 $L^\rho$ 差至多 $C(1+l)^a d$，因为实际根概率有正底。只读 $B_{C\log(e/d)}$ 即可将 (2) 左边的 $h(p_0)^\sharp-h(q)$ 在一阶中估到 $O(d\log^a(e/d))$。为说明没有必要损失这一个对数，固定一批有界柱测试 $f$，配 $\partial U_3$ 的矩阵单射，存在性来自[维三检测](../modulus/detect.md)及有限维。

对 $E_q[f(h(p_0)^\sharp-h(q))]$ 亦可先得上述带对数上盖。要改为 $C d$，需将根对数比的一次项移到整盒概率差的**局部递减测试**上。这里只给出这个改进所需的条件，免得把两种邻域的层尾混同。固定 $f$ 时，若除以 $d$ 后各层对数比差有可和的配对尾，即可直接去掉对数。下文[反向读数](reverse.md)将从固定盒的概率响应得到 $\|z\|\le C d$，不要求额外的层尾条件。在单独使用本页 (3) 和 (2) 时，$z$ 的大小只需 $O(d\log^a(e/d))$。
