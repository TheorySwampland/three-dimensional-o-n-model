# 一阶平移排除荷一第二能级取等

**条件定理，研究推导待复核。** 取[无流的中性偶谱隙](anisotropy.md)的三维自由 XY 及记号。假设非零全格距磁场极限 W、磁场共形律和磁词径向有界能带有限维。若 $M_1$ 是荷一的第二能级，计重数，则
$$
                 \boxed{\qquad M_1>y-h,\qquad y=D_2,\quad h=\Delta .\qquad}
                                                                    \tag{1}
$$
即[用双流取奇层](excited.md)中的 $B_J>0$ 可以删去。以下直接比较虚色端和实色端在同一个检测中的最低平移项，允许任意重数的第二层。

## 整个奇层上相同的读数

反设 $M_1=y-h=d$，这是[差荷行列式](../surface/determinant.md#谱底与第二个能量)的下界。照[两层均奇的扇区](excited.md#保留两层均奇的扇区)取共同反号偶、交换奇、共同内部反射偶的空间。用
$$
      a\wedge b=(a\otimes b-b\otimes a)/\sqrt2 .
$$
在此空间能量至少 $y$，最低投影 $\Pi$ 的像为
$$
        \mathbb C L\oplus\mathcal B,\qquad L=A\wedge\Omega ,
$$
其中 $A=(Y+\bar Y)/\sqrt 2$。第一块是各层均偶的全部底层，由[中性偶严格谱隙](anisotropy.md)即得。$\mathcal B$ 是各层均奇的底层，恰由一枚能量 $h$ 的磁腿和一枚能量 $d$ 的次态组成，再限到规定的对称性。这里 $d<1$，故第二态也是标量初级。

对全部实色正单项式端 $P_j$，按[同一实投影](excited.md#保留两层均奇的扇区)有
$$
              \Pi P_j=a_j L+B_j,\qquad B_j\in\mathcal B.
$$
这里只取本身就在规定对称空间内的单项式。第二层反号给 $a_j L-B_j$，仍由正单项式实现。$B_j$ 的线性张成是整个 $\mathcal B$。事实上在两层磁词稠密集上先取规定的对称投影，再换成折叠的四种实色，每个条件在此基下都只看各色次数的奇偶性；保留的每一项自身都合格，最后用有限维。

令 $\Phi$ 是两枚 $X\otimes X$ 在不同带的实窗插入的乘积，$X=(Z+\bar Z)/\sqrt2$。因 $X\otimes X=Q_++Q_-$，可用[非负小剂量](gap.md#任意符号的小剂量)的
$$
          W(t)=\tfrac12[(1+t\Phi)^2+(1+t\Theta\Phi)^2] .
$$
不要求 $Q_+,Q_-$ 的次数各为偶，只要求总次为偶。这样仍与各层分别反号交换，$\Pi W(t)\Pi=m(t)\oplus M(t)$ 仍分块自伴；不再对 $\mathcal B$ 作转角分块。传递和积分性理由同所引小剂量证明。在相反的端之间取 $2n$ 个相隔长柱的插入，得到
$$
                 \langle B_j,M(t)^{2n} B_j\rangle
                          \le |a_j|^2 m(t)^{2n}\qquad\text{对每个 }j .
$$
于是 $\|M(t)\|\le |m(t)|$。否则绝对值较大的本征值必在一个 $B_j$ 上有投影，与全部正偶幂的界矛盾。
在 $t=0$ 两块都是恒等。取两侧导数，得到对任意单位实向量 $B\in\mathcal B$ 的对角读数等式。取分离点极限，特别对 $0<r<1$，
$$
 \begin{aligned}
     \langle B;\mathcal X(r e_1)\mathcal X(e_1);B\rangle
          &=\langle L;\mathcal X(r e_1)\mathcal X(e_1);L\rangle ,
          \qquad \mathcal X=X\otimes X .
 \end{aligned}                                                       \tag{2}
$$
反演共轭项在实对角元上给同一个值。

## 不同的最低平移项

在荷 $\pm1$ 的能量 $d$ 处取内部反射奇的实单位态 $T$，它一定存在，因为两荷共轭、内部反射互换这两荷，且径向实结构与内部反射交换。令 $V=(Z-\bar Z)/(\mathrm i\sqrt2)$，则 $B=V\wedge T$ 合格。$\mathcal X$ 作用后每层均为偶荷、内部反射奇。每层都不能有真空，能量至少 $y$，由[全部中性的底界](../endpoint/parity.md#中性底界)和[荷凸性](../convex.md)。故 (2) 左侧是
$$
                       O(r^{2y-y-q})=O(r^\alpha).
$$
两边的谱展开均为 $r^{-y-q}$ 乘以非负的谱系数和，每个能级 $\lambda$ 另乘 $r^\lambda$。这是同一条半径上两次反演配对；可先在固定小半径准备向量，再用正长缓冲和伸缩。有限多个分离态的准备采用[有限能量加速](gap.md#有限次能量展开的使用)。

在右侧只保留能量 $q+1$ 中的向量 $(P_1 X)\wedge X$。这里 $P_1$ 是第一方向的平移生成元，$\|P_1 X\|^2=q$。在单层，$X(r e_1)$ 作用在真空上，对 $X,P_1 X$ 的两个投影分别为 $X$ 和 $r P_1 X$。作用在 $A$ 上，对同两层的投影分别为
$$
                  c r^{-y} X,\qquad
               c r^{1-y}\frac{q-y}{q}\,P_1 X,\qquad c>0 .
$$
只需对三点式
$$
   \langle A(0) X(r e_1) X(w)\rangle
       =c r^{-y}|w|^{-y}|w-r e_1|^{y-q}
$$
和普通二点式在 $w=\infty$ 比较常数及一次项。故在反交换的乘积中，第一阶差给
$$
   \operatorname{proj}_{(P_1 X)\wedge X}\mathcal X(r e_1)L
       = -c\,\frac{y}{q}\,r^{1-y}(P_1 X)\wedge X .
$$
(2) 右侧因此至少是 $c^2y^2 r^{1-y}/q$。由 $y>1$ 这趋于无穷，与左侧矛盾，证明 (1)。
