# 一条链与同图两条链的访问差给出四阶亏损下界

有限无自环图，零场铁磁单位球面，$N\ge2$，自由积分，无耦合上界和度数限制。取非负磁窗 $f$，记 $X,Y$ 为两个正交坐标，$M_X=\sum f_i X_i$，$M_Y$ 同理。归一成 $\langle M_X^2\rangle=1$，记
$$
 d=1-\langle M_X^4\rangle/3,\qquad
 G_{ij}=\langle X_i X_j\rangle,\qquad
 H_i=\langle M_X M_Y X_iY_i\rangle,\qquad
 J_i=\tfrac13\langle M_X^3 M_Y X_iY_i\rangle.
$$
对非负有限权 $h$，写
$$
 B=\left(\sum_{ij}h_i h_j G_{ij}^2\right)^{1/2},\qquad
 D_h=\sum_i h_i(H_i-J_i).
$$
用独立副本 $W'$ 与第三个坐标 $W$ 定义
$$
 L=\inf\left\{b>0:\ \mathbb E\exp\left(\left|\sum_i h_i W_i W'_i\right|/b\right)\le2\right\}.
$$
只有 $N\ge4$ 时需要这个定义。

**定理。** 有
$$
 \boxed{\begin{array}{ll}
 0\le D_h\le \sqrt{2d}\sum_i h_i H_i,& N=2,3,\\[2mm]
 0\le D_h\le C B\sqrt d,& N=4,\\[2mm]
 -C_N B\sqrt d\le D_h\le C_N (B+L)\sqrt d,& N\ge5.
 \end{array}}                                                       \tag{1}
$$
普遍有 $L\le C(\sum_{ij}h_i h_jG_{ij})^{1/2}$。若在一族图和权上另有单分量重叠的指数矩尺度 $L\le C_* B$，则任意有限 $N$ 都得 $|D_h|\le C_{N,C_*}B\sqrt d$。三、四分量不需要附加假设。(1) 控制同图两链相对于单链的变化。它与[独立链的相遇二阶矩](wirebubble.md)给出不同的信息。

## 四枚外腿的拆点恒等式

按[球面配对展开](universalwire.md)取两枚或四枚带标签的第一色外端，位置各按 $f$ 求和，除以各自总质量。两枚外端只有一条开放链，记其访问点 $i$ 的概率为 $p_i$。四枚外端给两条开放链，记其中恰有一条、两条都访问 $i$ 的概率分别为 $a_i,b_i$。端点也计入访问。两条链来自同一个配对图，允许彼此交叠。则
$$
 \boxed{\quad
 H_i=\frac{p_i}{N+2},\qquad
 J_i=(1-d)\left(\frac{a_i}{2(N+2)}+\frac{b_i}{N+4}\right).
 \quad}                                                             \tag{2}
$$
第一式见[一访恒等式](universalwire.md)。对第二式，在 $i$ 外全部配对。每条回到 $i$ 的同点回线求色后为一。外端中有 $0,2,4$ 枚接到 $i$，分别对应 $0,1,2$ 条访问。零枚时把一枚外端改成第二色后，因其伙伴仍为第一色而得零。两枚时，按标签对称性，被改色的一枚以一半比例属于这两枚，球面积分由 $\int X^2$ 变成 $\int X^2Y^2$，比为 $1/(N+2)$。四枚时积分比为 $\int X^4Y^2/\int X^4=1/(N+4)$。乘回 $\langle M_X^4\rangle/3$ 即得 (2)。

## 低分量的直接比较

对 $N=2,3$，把 $z_i=X_i+\mathrm iY_i$，$\mathcal M=(M_X+\mathrm i M_Y)/\sqrt2$。平面旋转给
$$
 \langle|\mathcal M|^2\rangle=1,\quad
 1-\tfrac12\langle|\mathcal M|^4\rangle=d,\quad
 \langle\mathcal M^2\bar z_i^2\rangle=4H_i,\quad
 \langle\mathcal M^2|\mathcal M|^2\bar z_i^2\rangle=12J_i .
$$
最后两式可先对两个实向量的共同角积分，或用球面正配对展开，两个同号 $z_i$ 标签不能互配。于是[固定同号荷的交错界 (2)](uniformtilt.md)给 $0\le H_i-J_i\le\sqrt{2d}H_i$。说明三分量的适用性。该交错论证只在两枚同号标签上求偏导，原配分函数和导数的多项式逼近只需实非负系数、左右次数平衡及双右半平面无零。对 $N=3$ 这正是[Heisenberg 平面源逼近](../continuity/heisenberg.md#配分函数的稳定逼近)，取纵场零、$J^\pm=J/2,L_{ij}=J_{ij}$。没有将变模的 $z_i\bar z_i$ 消去。若图不连通，可先添正小边，再由连续性去掉。

对 $N=4$ 另取第三轴 $W$。由旋转或配对，
$$
 J_i=\langle M_W^2 M_X M_Y X_i Y_i\rangle .
$$
确实在三枚 $M_X$ 中选出与 $X_i$ 配对的标签有三种选择，其余两枚可同时换成第三色。按[两块振幅分解](../os/vector/cluster.md)，给定第一平面半径平方后两平面角独立，半径平方律满足 FKG。$M_W^2$ 的条件均值递减，$M_X M_Y X_i Y_i$ 的条件均值递增。后者可由上式中的平面荷二读数表示，在给定半径后仍可作共同角平均，XY 的非负 Fourier 矩随各耦合不减。故 $J_i\le H_i$。

还注意对所有 $N$，
$$
 0\le\sum_i h_i H_i\le
 \|\textstyle\sum h_i X_iY_i\|_2\|M_X M_Y\|_2\le B .
$$
这里用[横向四腿比较](../continuity/cut.md)给 $\langle X_i Y_i X_j Y_j\rangle\le G_{ij}^2$，且 $\langle M_X^2 M_Y^2\rangle=1-d\le1$。

## 两种倾斜给相反的导数

以下取 $N\ge4$。在 $X,Y,W$ 外留出第四轴 $Z$。令
$$
 A=\sum_i h_i(1/N-W_i^2),\quad O=\sum_i h_i W_i W_i',\quad
 F=M_X^2 {M_X'}^2-\tfrac16(M_X^4+{M_X'}^4).
$$
撇号表示整份独立副本。由单分量次高斯界 $\|F\|_2\le C$。有两个单侧正性
$$
 \mathbb E F e^{t(A+A')}\ge0,\qquad
 \mathbb E F e^{t(-A-A'+2O)}\ge0\qquad(t\ge0).                         \tag{3}
$$
第一式对同样加权的两份副本使用[二次权下的横向四腿矩阵 (2)](tensorpressure.md)。具体地，归一后的 $F$ 期望是 $\langle M_X^2\rangle_t^2-\langle M_X^4\rangle_t/3\ge0$。第二式中除一个正常数外，权等于
$$
 \mathbb E_\eta\exp\left(\sum_i \sqrt{2t h_i}\,\eta_i(W_i+W_i')\right),
$$
其中 $\eta_i$ 独立标准高斯。固定它们后两副本各受同一实纵场。仍用同一四腿证明，纵向空间含 $W,X$，横向保留 $Y,Z$，允许任意改变符号的 $W$ 场。归一前只多乘一个正配分比的平方。积分得第二式。这里保证非负性的是两个副本共用一组纵场，直接把单点权 $e^{t h_i W_i^2}$ 当对数凹函数会有错误。

两式在 $t=0$ 的值均为 $d$。由单副本沿 $W$ 轴反号，$\mathbb E F O=0$。对任意 $k=2,4$，由单位长度及 $X$ 以外各轴的对称性，再作 $X,Y$ 平面整体旋转，有
$$
 \langle M_X^k(1/N-W_i^2)\rangle
 =\frac1N\langle M_X^k(X_i^2-Y_i^2)\rangle
 =\frac kN\langle M_X^{k-1} M_Y X_iY_i\rangle .
$$
最后一步对 $M_X^k X_iY_i$ 作旋转导数。故
$$
 \mathbb E F(A+A')=\frac4N D_h,\qquad
 \mathbb E F(-A-A'+2O)=-\frac4N D_h .                               \tag{4}
$$

## 余项与普通泡图

由[无迹二次场指数矩 (1)](tensorpressure.md)，$A+A'$ 在尺度 $C_N B$ 有一致指数矩。$-A-A'+2O$ 在尺度 $C_N(B+L)$ 有同一性质，直接用 Hölder。若 $U$ 是其中之一，尺度为 $b>0$，则对 $0\le t\le c/b$，
$$
 \left|\mathbb E F(e^{tU}-1-tU)\right|
 \le Ct^2\big(\mathbb E U^4 e^{2t|U|}\big)^{1/2}\le C't^2 b^2.
$$
分别取 $t=c\sqrt d/b$，由 (3)–(4) 得 (1) 的下界与含 $L$ 的上界。若 $d=0$ 直接取单侧导数即可，$h=0$ 平凡。

对 $N=4$，还有 $L\le C B$。展开 $O$ 的偶矩，各点列的系数是两份相同的单轴矩之积，由[逐色 Wick 上界](../os/vector/cluster.md#常数-1-的范围)可将两份都换成协方差为 $G$ 的独立高斯。后者指数矩母函数为
$\prod_j(1-t^2\lambda_j^2)^{-1/2}$，其中 $\lambda_j$ 为 $\sqrt h\,G\sqrt h$ 的特征值，$\sum_j\lambda_j^2=B^2$。在 $|t|\le1/(2B)$ 一致有界，故 $L\le CB$。对一般 $N$，给定第一份后，$O$ 是第二份的线性读数，各系数绝对值至多 $h_i$。由[半圆插值的零场结论](../ising-ii/semicircle.md)，它在方差参数 $\sum h_i h_j G_{ij}$ 下次高斯，给出所述普遍界。

## 临界格点的未决检验

以 $h$ 是 $Q_R$ 的指示为例，$B^2\le |Q_R|\sum_{x\in Q_{2R}}G_{0x}^2$。对 $N=4$，若沿某列
$$
 \sum_{i\in Q_R}
 \left[p_i-(1-d)\left(\frac{a_i}2+\frac{N+2}{N+4}b_i\right)\right]
 \ge c B,
$$
则 (1)–(2) 给 $d\ge c'>0$。若 $d\to0$，则这两种访问和在 $B$ 的尺度相同。对 $N=2,3$，直接相对一访和比较即可。对更高分量，正向差要用 $B+L$，反向差只需 $B$。上述读数可先由 (2) 在有限图合成后再取极限，无需单独对开链取极限。

三维格点可取 XY 的 $\beta_\chi$ 全空间自由态，或[一般分量的周期磁化率端点](../continuity/endpoint.md)处的偶周期极限。先固定 $R$ 取热力学极限，再对按方差定标的非负光滑宏观磁窗令 $R$ 增大。若取得一致正亏损，[四点刚性](../dimer-hit/rigidity.md)给出非高斯重构。本页有限图估计本身不涉及临界性。尚未证明所需的严格访问差。特别是 (2) 的两链同访项有正系数，不能把它单独留下当成亏损的正下界。
