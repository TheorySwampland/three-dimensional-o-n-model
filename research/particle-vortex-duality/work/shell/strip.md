# 只在一份真空中准备边带即可低频交换

**条件定理，研究推导待复核。** 取[薄盒精确交换](switch.md)的磁网与[化学势基态](../match/ground.md)的局部正规态 $\sigma$，要求内部旋转不变。设 $\eta\downarrow0$，每个 $\eta$ 先固定，沿一列 $W\to\infty$ 工作。给出一项单副本输入。它允许固定正的态距离，允许任意可数个制备标签，也不在该输入中假定任何时间导数。

## 边带输入

用 $S=(-1/2,1/2)^2$。为明确余量，可用下面的开盒
$$
      O_j=(-j\eta W/100,j\eta W/100)\times (1+j\eta)WS
                                   \qquad (j=1,\ldots,7).
$$
写 $M_j=\mathcal M(O_j)$，边带代数取相对交换子
$$
                 C=M_5\cap M_3',\qquad C^+=\left(\bigcup_{|t|\le 2}\alpha_t M_5\right)^{\prime\prime}\cap \left(\bigcap_{|t|\le 2}\alpha_t M_3\right)^{\prime}.
$$
这允许使用边带中的真实局部算子。较大代数上比较的是全部联合读数。这里只把真实时间向前、向后各扩大两个物理单位，具体有 $C\subset C^+\subset M_6\cap M_2^{\prime}$。

假设有单份真空中的收缩列 $A_j\in C$，$\sum_j A_j^*A_j=1$，令
$$
 \rho(X)=\sum_j(A_j\Omega,X A_j\Omega),\qquad
             \sum_j\|H^{1/2}A_j\Omega\|^2\le z W^2,\qquad
             \|\rho-\sigma\|_{(C^+)_*}\le2(1-p).
                                                                    \tag{1}
$$
其中 $z=z(\eta)>0$ 随 $\eta\downarrow0$ 趋零，$p>0$ 固定。也可取 $p=1-o(1)$。只要求在这两项输入上选列。这里能量用原平面真空生成元，在同一份理论中比较边带的两种态。对列作内部角平均，按 Fourier 系数另编标签即可设各 $A_j$ 有确定整数荷，保持 (1)。

**结论。** 在先取大 $W$、再令 $\eta\downarrow0$ 的对角列上，有保持总荷的局部交换收缩列 $B$，在 $O_1$ 内交换全部磁读数，支在空间宽 $(1+o(1))W$、时间宽 $o(W)$ 的开盒内。且
$$
     \boxed{\qquad
       \liminf\|B(\Omega\otimes\xi)\|^2\ge\liminf p,\qquad
                 \|\partial B\|=o(W^2) .
          \qquad}                                                  \tag{2}
$$
$\xi$ 是 $\sigma$ 的循环向量，$\partial$ 是共同物理时间作用的一阶导数，列指标不带能量。故由[置换的时间谱](../match/flip.md)可用来判定化学势基态密度，成功率未趋一时保留所引均方遍历条件。这里尚未从局部正规和基态条件得到 (1)。

## 只保留次面积对数的标签数

现证明可将制备列取到一批标签，使丢掉的概率为 $o(1)$，且留下的标签数 $N$ 及各自荷 $j\mapsto q_j$ 满足
$$
             \log N\le C z^{1/3}W^2,\qquad
             |q_j|\le C z^{1/3} W^2 .                              \tag{3}
$$
小量均按上述先后极限。用伸缩将盒子读到单位尺度，所有 $A_j$ 的支撑在某一固定半径双锥内。此时总真空能量至多 $zW^3$。令 $J$ 表[四分之一转动](../radial/quarter.md#结论)的酉换图，$D$ 为相应球能量，$P_L=\mathbf1_{D\le L}$。有
$$
      \left(\sum_j\|(1-P_L)J e^{-uH} A_j\Omega\|^2\right)^{1/2}
                           \le C e^{-c u L},\qquad 0<u<1 .          \tag{4}
$$
这里可选 $J$ 为固定伸缩后接所引球图，伸缩选得足够小。具体地，将 $u$ 换成复数 $v$，右半平面中左侧的向量列全纯，范数不超过一。取固定大 $a$，在 $v=a+\mathrm i t,\ |t|\le1$ 上，将 $e^{-\mathrm i tH}$ 吸收到实时间移位的局部算子中。共同按 $1/a$ 伸缩后，支撑都在半径小于 $1/2$ 的双锥，固定 $J$ 即用这一次伸缩。对任意二范数一的标量线性组合，原列等距使该组合是收缩。拆成实虚部，按四分之一转动估计，其在径向带 $[k,k+1)$ 的向量范数至多 $2e^{-c k}$。故同一带的整列 Hilbert–Schmidt 范数只需再乘带维数的平方根。由[径向热迹 (1)](../../../ising-to-o-n/work/xy-cft/screen/trace.md)此因子至多 $e^{C(k+1)^{2/3}}$。平方求和后，这条竖段上的整列仍有 $C e^{-c'L}$ 的上盖。对矩形 $0<\Re v<a,\ |\Im v|<1$ 作两常数估计，右边在 $v=u$ 的调和测度至少 $c_a u$，例如以 $\sinh(\pi\Re v/2)\cos(\pi\Im v/2)/\sinh(\pi a/2)$ 作下障碍。得到 (4)。

取 $L=\sqrt z\,W^3$，$u=z^{-3/4}W^{-3}$。移走热因子的列平方误差至多 $u z W^3=z^{1/4}$，(4) 的右端也趋零。故 $P_L$ 以上总概率趋零。按标签空间内的酉换基，使 $P_L J(A_j\Omega)_j$ 只使用不超过 $\operatorname{rank}P_L$ 个标签。确实可逐荷在标签空间中保留该向量的 Schmidt 支撑；$J$ 不改荷，故其余标签的总概率正受上述尾界控制。由[荷底增长](../current/stereo.md)和热迹得 (3)。放回原尺度，以下只用这 $N$ 项，其余概率最后补回。

## 撤去制备列

在 $\mathcal M(O_5)^{\bar\otimes2}$ 取[局部交换酉](switch.md) $U$，在两份 $M_3$ 内交换。对每个固定 $\eta$，$U$ 可为同一枚酉的 $W$ 倍伸缩。另在第一份真空旁边留出一只与 $\overline O_6$ 严格类空的小盒，边长 $rW$，$r\to0$，可取 $r=z^{1/4}+\sqrt\eta$。这里及以下将整份外支撑的空间边长另增加 $O((r+\eta)W)$。在该盒中取[确定荷等距元](isometry.md) $F_j$，荷为 $q_j$，能量至多
$$
              C |q_j|^{3/2}/(rW)\le C z^{1/4}W^2 .
$$
荷零用恒等。所有 $F_j$ 可以使用同一只小盒。在两份真空空间上定义
$$
  V_j=(F_j\otimes1)\, U\, (1\otimes A_j^*),\qquad
          x_j=\Omega\otimes A_j\Omega,\qquad
          y_j=(F_j\otimes1) U(\Omega\otimes\Omega) .
$$
$V_j$ 是总荷零收缩，$V_j^* y_j=x_j$。对 $|t|\le2$，记 $V_j(t)=\alpha_t(V_j)$，并写 $\Omega_2=\Omega\otimes\Omega$，则
$$
 \left(\sum_{j\le N}\|V_j(t)^* y_j-x_j\|^2\right)^{1/2}
        \le \|(\alpha_t(U)-U)\Omega_2\|
               +C(|t|z^{1/4}W^2)^{1/2}.                            \tag{5}
$$
事实上将 $F_j(t)^*F_j$ 与 $U$ 及短时移动的 $U$ 换序。在 $\alpha_t(U)^* U$ 换成一时，$F_j(t)^*F_j$ 是收缩，$\sum \alpha_t(A_j)^*\alpha_t(A_j)\le1$，故只付第一项。此后两份空间分离，$F_j(t)^*F_j$ 在真空上距一至多 $\|(F_j-F_j(t))\Omega\|$，按能量付第二项。将 $A_j(t)\Omega$ 换回 $A_j\Omega$ 同样由 (1) 支付。这个估计只用制备列的真空能量，不要求那些算子有有界导数。

## 检验列平方的谱质量

在[低频波包 (1)](polar.md#可检验的列平方)中，用初始列 $N^{-1/2}(V_j)_{j\le N}$，取 $w=1$，$n=\lfloor z^{1/6}W^2\rfloor$。用 $M$ 记该页的列平方，$P=\mathbf1_{[0,e^{-n})}(M)$。$P$ 与 $M$ 在第二侧只用 $C^+$。这是因为 $|t|\le2$ 时解读列的每个因子只在扩大外盒中，且整列仍在两份 $M_2$ 上严格实现交换。第一侧另有补荷小盒。以下证明
$$
                          \sum_{j\le N}\|P x_j\|^2=o(1) .           \tag{6}
$$

具体地，可从该页的频率窗合成一枚非负概率核 $h_n(t)$，其质量集中于 $|t|=O(1/n)$：
$$
                 h_n(t)=d_n\,g_n(t)
                     \left(\frac{\sin(nt/2)}{nt/2}\right)^2 .
$$
按该页归一，$g_n(0)\asymp n^{1/4}$，故 $d_n\asymp n^{3/4}$，并有 $\int |t|^{1/2} h_n(t)dt\le Cn^{-1/2}$。取 $g_n$ 的切口非负。平方 sinc 的 Fourier 变换支在 $[-n,n]$，其二范数为 $O(n^{-1/2})$。再对 $|v|\le1/n$ 按 $\pi_n$ 的条件律平均，所用密度的二范数至多 $C n^{1/4}$。因此
$$
    Z_j=\int_{|v|\le1/n}
             \int h_n(t) V_j(v+t)\,dt\,
                         \frac{d\pi_n(v)}{\pi_n([-1/n,1/n])}
$$
是该页未正规化列左乘一行得到，这一行的范数至多 $C\sqrt N n^{1/2}$，其中 $\sqrt N$ 用于撤去初始列的公因子。于是
$$
              \sum_{j\le N}\|P Z_j^* y_j\|^2\le C N^2 n e^{-n}=o(1)
$$
用了 (3)。同时 (5) 给 $\sum\|Z_j^*y_j-x_j\|^2=o(1)$。第一项按固定 $\eta$ 的同一真空酉伸缩后，全部 $|t|\le2$ 的平移量均趋零。第二项用 $z^{1/4}W^2/n=O(z^{1/12})$。由此得 (6)。

补回删去的制备标签，$(\omega\otimes\rho)(P)=o(1)$。由于 $0\le(\omega\otimes{\rm id})(P)\le1$ 在 $C^+$，由 (1) 得
$$
                  (\omega\otimes\sigma)(1-P)\ge p-o(1).
$$
局部正规性确保谱投影能逐一传递。按[连续列正规化](polar.md#用连续列代替单个逆平方根)，得到 (2)，导数上界为 $C z^{1/6} W^2$。在 $W$ 上对角选取时可使 $\eta W\to\infty$，内部和外部时间要求均能满足。
