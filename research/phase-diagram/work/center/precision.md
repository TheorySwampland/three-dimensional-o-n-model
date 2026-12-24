# 稀疏记录的平方根界与自由盒

**研究推导，待复核。** 在[易平面](easy.md)的设定，$N\ge4$、$m_*(\beta)=0$，记 $P(s,h)$ 为加入 $hX+s(X^2+W^2)$ 后的体压强，$M(h)=\partial_h P(0,h)$。由[二值探针](probe.md)改进记录的信息量后，对每个 $q>24$ 有
$$
  \boxed{\qquad
     M(h)\le C_q h^{1/(q-1)},\qquad
     P(s,0)-P(0,0)-2s/N\le C_q s^{q/(q-4)}
                        \qquad(0<h,s\le1).
   \qquad}                                                          \tag{1}
$$
因此**每个 $N\ge14$ 在所有零磁化温度，普通自由立方体及有界长宽比的自由长方体沿全部尺寸在固定中心局部收敛到唯一平移不变态**。本页没有得到 $5\le N\le13$ 或任意边界的同一结论。

## 有限图方差

下文的 $M$ 是易平面场下有限偶周期图的磁化，$Y$ 为平面外一根轴。任取 $\epsilon>0$。我们将证明
$$
 \boxed{\qquad
       \frac{hM}V\operatorname{Var}\sum_i Y_i^2
                   \le C_\epsilon(hM)^{1/3}+o_V(1)
                     \qquad(h\le M^{11+\epsilon}).
       \qquad}                                                      \tag{2}
$$
$0\le s\le1$，$h$ 在正紧区间内时误差一致消失。取
$$
       p=(h/M^2)^{2/3},\qquad t=h/p,\qquad r=\sqrt p/M .
$$
小 $h$ 时 $p\le1/2$，且 $t\le M$、$\sqrt p\le r\le M^2$。

在[逐点撤去记录](leave.md)中使用该页 (5)，其中 $U_i$ 改为 $Y_i+\sigma\xi_i$，[二值探针](probe.md#记录)中选定的 $\sigma$ 固定。为核对方差变动，记录中的惩罚换成 $-(U_i-Y_i)^2/(2\sigma^2)$，转动试验仍在还原惩罚后计算。质量项中的高斯 Poincaré 只多固定倍。给定其它记录的一维混合估计在 $U_i/\sigma$ 上原样成立，测试 $U_i^2$ 给定自旋后的均值也只多常数。故 (5)、(6) 继续适用。

记普通独立抽样后的 $\widehat q_i=\mu(X_iY_i\mid S,U_S)$。取边长介于 $1/r,3/r$ 之间的矩形分块，$Q$ 为块平均，$P_0=I-Q$。则 $P_0(-\Delta)^{-1}P_0\preceq Cr^{-2}I$ 由块 Poincaré，见[带权平方和](../anisotropy/posterior.md#带噪记录及带权平方和)。(3) 的探针估计和[交叉项的块平均](product.md#后验的交叉项)分别用于块内差和块平均，给出
$$
       \mathbb E|\widehat q_i|^2
           \le C(p/r+M^2 r+r^2)+o_V(1)
           \le C M\sqrt p+o_V(1).                                    \tag{3}
$$
块内差先按各点平均，还原左端逐点值用平移不变性。高频估计中的 $a=C/(hV)$ 在正场紧区间只进余项。同样把[后验均值尾界](../anisotropy/posterior.md#条件均值的短程和长程部分)中的块内差改用该探针，取边长 $R=\lceil C M^{-2}\log(2/p)\rceil$，对 $m_i=\mu(X_i\mid S,U_S)$ 有
$$
     \Pr(m_i<M/2)\le C p M^{-4}\log(2/p)+o_V(1).                    \tag{4}
$$
确实 $R\sqrt p$ 有界，由 (3) 的探针界，块内差只付 $CpR+o_V(1)$。在原律用位移高斯支配给块均值减去全图均值的次高斯尾，方差参数 $C/R$，对后验仍成立，取 $C$ 充分大可使超过 $M/4$ 的尾至多 $p$。全图均值另付 $O(1/(MhV))$。上述两式改为不抽 $i$ 时至多多固定倍。

于是按[撤去记录的末步](leave.md#只需另一个轴的交叉谐波)，在正常端点用 $M_{ii}^a\ge m_i^4$ 和 (3)，在其它端点用 (4)。有
$$
   \frac{hM}V\operatorname{Var}\sum_iY_i^2
       \le C\left[\frac tM+M\sqrt p+p M^{-2}\log(2/p)\right]+o_V(1).
$$
这里 $t/M=M\sqrt p=(hM)^{1/3}$，末项除以前两项之一是
$(h/M^{11})^{1/3}\log(2/p)\le C_\epsilon$，即得 (2)。在 $h$ 离零的区间可直接使用真实外场投影上界。

## 调整场

取 $24<q<25$ 即可，其它 $q$ 由放大常数得到。记 $\epsilon=(q-24)/2$。先在各向同性轴取 $A(h)=1-N\mu_{0,h} Y_i^2$，有 $M(h)^4\le A(h)\le M(h)^2$。在 $M(h)>h^{1/(11+\epsilon)}$ 的每个开分支上，由 (2) 及纵横比较可在有限偶环面的紧子区间使用
$$
                h|A_L'(h)|\le C(h M_L(h))^{1/6}+o_V(1).
$$
在开分支外有 $M(h)^2\le(hM(h))^{4/q}$。同[各向同性积分](easy.md#各向同性轴)，在每个开分支从左端积分，先送体积再送左端，有
$$
           M(h)^4\le A(h)\le C(hM(h))^{4/q}
$$
于全部 $h$，这就给 (1) 首式。

取小 $u>0$，$\delta=u^q$。在 $0\le s\le c u^{q-4}$ 上，按[同一条曲线](easy.md#使两个量的乘积不再增加)在有限环面选
$$
        h(s)=\min\{u^{q-2},\ \text{使 }hM(s,h)=\delta\text{ 的正解}\}.
$$
仍用 $M=\partial_h P_L$，$B=\partial_s P_L-2/N$，点表示沿曲线导数。在起点 $M\le C u+o_V(1)$ 且 $B\le C u^4+o_V(1)$。在 $M>u^2$ 上有 $h=\delta/M<M^{11+\epsilon}$，由 (2) 得
$$
 \begin{aligned}
   B_s&\le C\delta^{-2/3}+o_V(1),&
     |M_s|&\le C M\delta^{-5/6}+o_V(1),\\
   \dot B&\le B_s,&
     |\dot M|&\le |M_s| .
 \end{aligned}
$$
下标表示偏导。第一行用 $B=(N-2)(1/N-\mu Y_i^2)$，平面半径平方之和等于体积减去各平面外坐标的平方和，且 $M_h\le M/h$。第二行由 $hM=\delta$ 微分。这段的 $M|\dot h|=h|\dot M|$ 至多 $C\delta^{1/6}+o_V(1)\le C u^4+o_V(1)$。而从每一分支左端起 $B$ 至多增加 $C u^{q/3-4}+o_V(1)\le C u^4+o_V(1)$。

在 $M\le u^2$ 及 $s\ge V^{-1/2}$ 时，同[截断处](easy.md#到截断处的估计)得 $NB/(N-2)\le M^2+C\sqrt s+o_V(1)\le C u^4+o_V(1)$。在 $s<V^{-1/2}$ 上仍可用有限图 $B_s\le C/h$。故处处 $B\le C u^4+o_V(1)$。截断部分 $\dot h=0$ 几乎处处，所以从 $s=0$ 到 $c u^{q-4}$ 积分 $B+M\dot h$，前后分别用场代价至多 $\delta$ 和撤场不增配分，证得 (1)。

## 交换平面

按[两平面偏移的熵估计](easy.md#两份偏移间的输运与固定中心)，单平面偏移 $b$ 后的各向异性上极限改进至 $C b^{8/q}$，只须取实易平面 $s=b^{2-8/q}$。故[一次输运与迭代](exchange.md#结论)给
$$
          2g(b)/b^2\le C_\nu \log^{-\nu}(2/b)
                     \quad\left(\nu<\frac{\log\lfloor N/2\rfloor}
                                                {\log 6}\right).
$$
这里最后令 $q\downarrow24$。当 $N\ge14$ 时能取 $\nu>1$，由[端部代价](../../../ising-to-o-n/work/center-plane/tilt-cost.md#结论)及[半步采样](../../../ising-to-o-n/work/ising-ii/prism/sampling.md#临界常数)得到所述自由盒结论。
