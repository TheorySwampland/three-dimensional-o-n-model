# 正系数任意多，负系数至多留两根空轴的限度

**研究推导，待复核。** 有限零场铁磁球面图，整数 $d\ge3$。直接依赖[多锚点的积分与空轴](anchorvolume.md)、[条件均值的同向补偿](sentinel.md)、[有号小支集](shadow.md)和[两端角核递增](../../../ising-to-o-n/work/longitudinal-zero/terminal.md)。最后接[单列判据](column.md)及[平方窗](ridge.md)。

## 结论

给实列 $w$，假定正系数与负系数中数量较少的一侧至多 $m\le d-2$ 个。记 $D=\sum_i w_i s_i$。则
$$
               \boxed{\qquad E|D|^4\le C_d(E|D|^2)^2.\qquad}        \tag{1}
$$
常数允许随固定维数变化，度数、耦合强度、总体积以及另一侧支集均不进入常数。特别在 $d\ge5$ 时超过[两处负系数](twonegative.md)。确定的非单位半径可乘入耦合和窗系数。

可令 $w=v-\sum_j r_j \delta_{o_j}$，$v\ge0$，$o_j$ 是 $m$ 枚不同锚点，$v$ 在这些点为零。$r_j$ 甚至可任意取实数。$m=0$ 是正窗 Lee–Yang 界，以下 $1\le m\le d-2$，$v$ 非零。按[条件均值](sentinel.md)写 $A=\sum v_i s_i$，各锚点方向 $e_i$，Gram 表 $C$，$b_i=M_i(\mathbf1)$，$B=B_{\mathbf1}$。我们证明更明确的
$$
            E\left|A-\sum_i b_i e_i\right|^4\le C_{m,d} B^2 .         \tag{2}
$$
由[空轴比较 (7)](anchorvolume.md#同向钉住和只读一根空轴)，$B\le C_{m,d}E|D|^2$，且 $A-E_C A$ 已有 (2) 的四阶上界。因而只须处理条件均值。得到 (2) 后，$\sum_i(b_i-r_i)e_i$ 的二阶范数至多是 $C_{m,d}(E|D|^2)^{1/2}$，按[小支集 (1)](shadow.md#矩界)升到四阶范数，再用三角式即得 (1)。

## 在实际角度上平均

沿用上述两页的 $F,K,\mathcal T,\alpha,\rho,L(C),H,T_{ij}(s)$，特别 $H$ 为单侧荷 Hessian 的全一列读数。用 $\mu$ 表实际锚点角律，$\nu$ 为独立均匀角律，$\mu$ 正比于 $F(C)\nu$。由[树上的积分及点态式 (5)](anchorvolume.md#各割同时控制一次数表)，有
$$
 \begin{gathered}
        E_\mu e^{L(C)/2}\le C_{m,d},\qquad
        d\mu\le C_{m,d}\,d\gamma ,\\
       d\gamma=\prod_{ij\in\mathcal T}
            \left[(1+K_{ij})^\alpha
                 e^{-c K_{ij}(1-C_{ij}^2)}\right]\,d\nu              \tag{3}
 \end{gathered}
$$
对任何足够小的 $c=c_{m,d}>0$ 成立，$\gamma$ 总质量有上界。第一式把 $F(C)/F(\mathbf1)$ 换成其平方根后仍按同一棵树积分。另由[空轴比较 (7)](anchorvolume.md#同向钉住和只读一根空轴)及条件 Jensen，有
$$
                         E_\mu e^{c' B_C/B}\le C_{m,d}              \tag{4}
$$
对某个 $c'>0$ 成立。

令 $\theta_{ij}=\arccos C_{ij}$，置
$$
       R=1+\max\big(\{K_{ij}:ij\in\mathcal T,\
                              \theta_{ij}\ge\pi/(2m)\}\cup\{0\}\big).
$$
则
$$
                         \mu(R>u)\le C_{m,d} e^{-c''u}.              \tag{5}
$$
在单条树边上，$\theta\in[\pi/(2m),\pi/2]$ 已由 (3) 得指数界。对 $\theta>\pi/2$ 需用原来的真实律。这条边两个端点的角度边缘是先验乘实际两端角核，随余弦递增。故后半周概率至多为 $C_d$ 乘余弦在 $[0,1/2]$ 的概率，仍由 (3) 支付。$m=1$ 时直接令 $R=1$。

## 一次带标记的角密度

以下取 $s=\epsilon/B$，其中 $0<\epsilon\le1$ 稍后固定。对每个 $i<j$，
$$
          \boxed{\quad
             \mathbf1_{\{C_{ij}<0\}}\,T_{ij}(s)\,d\mu
                            \le C_{m,d} R\,d\gamma .
                \quad}                                              \tag{6}
$$
这里 $T_{ij}(s)$ 是 $2\sqrt{s}\,X_v$ 实场下另一根空轴的二点，窗为两锚点的入射场 $a_i,a_j$。用 $F',K'$ 表加这一实场的角配分及点对次数期望。由[多锚点 (6) 的证明](anchorvolume.md#同向钉住和只读一根空轴)，$F'\ge F$（给定锚点后沿实场反射），$F'(\mathbf1)\le e^2 F(\mathbf1)$，各割满足
$$
                2K_S/3-2\le K'_S\le2K_S+2.
$$
在正定 $C$ 处，$\partial_{C_{ij}} F'(C)=F'(C)(T_{ij}(s)+J_{ij})$。这里 $J_{ij}$ 是锚点之间的直接边。确实用另一根空轴分别转动两锚点，在零角取混合导数，Gram 只有 $ij$ 项的混合导数为一且全部一次导数为零。也可直接作开路标记。故 $F(C)T_{ij}(s)$ 至多为这个导数。

在[次数展开 (1)](anchorvolume.md#配分量只需一棵树)上逐项求导取绝对值，除以 $F'(\mathbf1)$ 得到上界
$$
          e^{1/2}\,E_{k'}\left[k'_{ij}
          \exp\left(-\tfrac12\sum_{a<b}k'_{ab}(1-C_{ab}^2)\right)\right].
$$
沿原树 $i$ 至 $j$ 的路径取强度最小的树边，将它切开形成割 $S$。跨割的全部 $K$ 边强都不超过该最小值。$C_{ij}<0$ 时路径上至少一处角度超过 $\pi/(2m)$，故此最小值至多为 $R$，$K'_S\le C_m R$。由独立 Bernoulli 及 Poisson 的割计数，$E(k'_{ij})^2\le E(k'_S)^2\le C_m R^2$，这里均指二次矩。上式用 Cauchy 得 $C_m R$ 乘
$\exp[-c_{m,d}\sum K'_{ab}(1-C_{ab}^2)]$ 的上界，按[各割同时控制](anchorvolume.md#各割同时控制一次数表)的同一计算即可。再由割比较及该页 (4) 的排序证明，
$$
           \sum K_{ab}(1-C_{ab}^2)\le
                   C_m\left(1+\sum K'_{ab}(1-C_{ab}^2)\right).
$$
这也可对 $e_i e_i^{\mathsf T}$ 的各个坐标逐一应用排序。用原树归一化，必要时缩小 (3) 的 $c$，得到 (6)。

## 到仿射张成空间的距离

在 $\gamma$ 下，对 $u\ge1,\ 0<q<d-m+1$，
$$
              \int_{\{R\le u\}}\rho^{-q}\,d\gamma
                               \le C_{d,m,q}(1+u)^{m\alpha}.          \tag{7}
$$
$m=1$ 时 $\rho=1$。否则将树点按每点晚于父点的次序编号，根为一。对每个 $i>1$ 令 $p(i)$ 为父点，$y_i=(e_i-e_{p(i)})/|e_i-e_{p(i)}|$。几乎处处
$$
             \rho\ge |e_1\wedge y_2\wedge\cdots\wedge y_m| ,
$$
因为差向量所张空间到 $e_1$ 的距离为 $\rho$，而它们自身的体积不超过一。作 Gram–Schmidt 时前 $i-1$ 项张成 $e_1,\ldots,e_{i-1}$ 的空间 $V$。第 $i$ 点与父点夹角为 $\theta$，在父点切面上的单位方向为 $\omega$，则第 $i$ 个正交长度是
$$
                   \cos(\theta/2)|P_{V^\perp}\omega| .
$$
树边上的角因子只读 $\theta$，$\omega$ 在 $d-1$ 维空间均匀。$P_{V^\perp}$ 的秩为 $d-i+1$，相应的负 $q$ 次矩有统一上界。对 $\theta<\pi/(2m)$，余弦半角离零，再用单边归一化上界。余下时由 $R\le u$，这一树边密度因子至多 $(1+u)^\alpha$，而均匀角下的 $\cos(\theta/2)^{-q}$ 可积，因为 $q<d-m+1\le d-1$。从后向前逐点积分即得 (7)。此估计不会把全部树边都短时的角度尺度误计进去。

## 插值

令 $W=1+B_C/B,\ P=1+\sum_{i<j:C_{ij}<0}T_{ij}(s)$。由[同向补偿 (2)](sentinel.md#结论)，
$$
                H/B\le C_{m,\epsilon}
                   \min\{W\rho^{-2},\ e^{4\epsilon W}WP\}.
$$
取 $p=2+1/16,\ a=7/8,\ b=1/16,\ q=2(p-a)/(a+b)=38/15$，故 $q<3\le d-m+1$。将第二个上界取 $a$ 次方，第一个取 $p-a$ 次方，得
$$
              (H/B)^p\le C_{m,\epsilon}
                     (\rho^{-q}P)^a(\rho^{-q})^b W^p e^{4a\epsilon W}.
$$
在每个 $n\le R<n+1$ 上用 Hölder，指数倒数为 $a,b,1/16$。前两项的积分由 (3)、(6)、(7) 至多为 $n$ 的固定多项式。末项先选 $\epsilon$ 足够小，由 (4) 使 $W^p e^{4a\epsilon W}$ 的 $32$ 次矩有界，再由 (5) 和 Cauchy 得所需 $16$ 次矩在该区间指数小。因此
$$
                         E_\mu (H/B)^p\le C_{m,d}.
$$
结合 (3)，$E_\mu L(C)^2 H^2\le C_{m,d} B^2$。由[同向补偿 (1)](sentinel.md#结论)得到条件均值所需的四阶估计，完成 (2)、(1)。

## 应用

在[单列判据](column.md)的任一真实隐藏块 $d\ge3$ 上，$A=ww^{\mathsf T}$ 的 $V$ 至多为 $(3-c_d)W$，这里 $W$ 恢复为单列文的二次式。确实 $3W-V=(w^{\mathsf T}Kw)^2$，而 $W=E|D|^4/[d(d+2)]$。允许 $w$ 按表自选，只要其中一种符号支在至多 $d-2$ 个点。故 $\psi(z)=H(w\cdot z)$ 的任意光滑一元函数有一致余量。一般有号 Hessian 仍未处理。

在[平方窗](ridge.md)里还可以取 $t=\sum a_i z_i^2$，若 $a_i$ 有一种符号支在至多 $d-2$ 个**位置**，须额外处理同一 Ising 簇内的符号。给定可见列绝对值和开边簇，簇内取窗 $a_i|z_i|$。每个簇都满足 (1)，因此四阶矩至多是其二阶矩平方的固定倍。按该页的簇号四次展开和 Cauchy 即得 $E[\widetilde b^2\mid |z|]\le C_d E[b^2\mid |z|]$。代回该页 (2)，
$$
                         \|\widetilde L H(t)\|_2^2
                                   \le C_d\|L H(t)\|_2^2 .
$$
更一般地，若两种符号分别集中在图的不同连通分量，只需逐分量检查符号数。这里不要求显露后的每个 $a_i z_i$ 仍只有少数异号。
