# 创新同伦只付空间体积，不付白噪声坐标数

**研究推导，待复核。** 在[全报告预测](iterate.md)的三维共形磁场上，$1<2\Delta<3/2$。也可在[标准柱曲率版本](before.md)的标度协变场上使用。以下取任意有界域 $\Omega$、有界可测强度 $0\le a(x)\le C$，令 $\mathcal H=L^2(\Omega;\mathbb R^2)$。对信号泛函 $X(g)=\Phi(a g)$ 作白噪声报告，
$$
             Y_t(g)=t X(g)+B_t(g),\qquad g\in\mathcal H ,
$$
其中 $B$ 为独立的柱布朗运动，时间到二。令 $V=1+|\Omega|$。本页将[创新旋转](innovation.md)的计数因子 $n^C$ 换成 $V^C$，所以能在一张完整的白噪声表上求任意有限枚坐标的原函数。只须在全表上检验一枚随机算子。该算子的尾尚未给出。

## 后验的二次变差

先读任意有限维正交投影 $P$，记 $m_t,C_t,T_{i,t}$ 为此表自身的后验均值、协方差、第三中心矩矩阵，$i$ 取该投影的一组正交基。对每个固定 $p<\infty$，
$$
 \boxed{\quad
    \left\|\sup_{t\le1}\|C_t\|_{\rm HS}\right\|_p+
     \left\|\int_0^1\sum_i\|T_{i,t}\|_{\rm HS}^2dt\right\|_p
                             \le C_p V^{C_p}.
       \quad}                                                      \tag{1}
$$
确实对 $0\le t\le2$，这张表均可由 $\Omega$ 的固定强度白噪声降级。由[点预测固定矩](iterate.md#全报告下的点预测和后验算子有任意固定阶矩)和 Bessel，$\|\,|m_2|\,\|_p\le C_p\sqrt V$。因此 $A=\int_0^2\|C_s\|_{\rm HS}^2ds$ 的 $p$ 阶范数至多 $C_p V$，证明同[整行平方和](iterate.md#全表协方差的高矩)。由后验鞅的
$$
                      d C_s=-C_s^2 ds+\sum_i T_{i,s}\,dW_{i,s},
$$
对 $t\le1\le s\le2$ 先在 $\mathcal F_t$ 条件平均，再积 $s\in[1,2]$，得
$$
       \|C_t\|_{\rm HS}\le
           \mathbb E[\sqrt A+A\mid\mathcal F_t].
$$
一次 Doob 即给首项。对矩阵鞅
$C_t-C_0+\int_0^t C_s^2ds$
再用同一二次变差估计，因终值的各阶范数至多付 $V$ 的固定幂，得次项。两步均不用信号的整个欧氏长度。

## 全表中的单个算子

$\mathcal F_t$ 以下指全部坐标给定至 $t$。$m_t$ 是 $L^2$ 函数，与逐个坐标的条件均值一致。将 $C_t$ 先作为后验双线性型定义，
$$
  (g,C_t f)=\mathbb E[X(g)X(f)\mid\mathcal F_t]
                - (g,m_t)(f,m_t).
$$
则对每个 $t\le1$，它几乎处处有 Hilbert–Schmidt 实现。事实上取任意按包含递增至全空间的有限维投影 $P_n$，其自身后验 $C_t^{(n)}$ 在基中任意固定有限角块逐项收敛，由条件期望鞅收敛即得。用 (1) 先保留任意多的矩阵元，再取极限，得到全表 Hilbert–Schmidt 范数的固定阶矩界。$C_t$ 可按各坐标条件均值取共同可测版本。记相应的子表历史为 $\mathcal F_t^{(n)}$，则
$$
 \begin{aligned}
       C_t^{(n)}
          &=P_n\mathbb E[C_t\mid\mathcal F_t^{(n)}]P_n+
                     \operatorname{Cov}(P_n m_t\mid\mathcal F_t^{(n)}) .
 \end{aligned}
$$
在全空间中对补空间补零。首项按 Hilbert 空间条件期望收敛至 $C_t$，次项的 Hilbert–Schmidt 范数至多为其迹，后者的均值由 $m_t$ 的二阶收敛趋零。故
$$
               \int_0^1\|C_t^{(n)}-C_t\|_{\rm HS}\,dt
                                 \longrightarrow0\quad\text{于 }L^1 .
$$
这里用 (1) 的一致界对时间作支配收敛。

令 $J_{s,t}$ 为 $\partial_t J_{s,t}=C_t J_{s,t}$、$J_{s,s}=\operatorname{Id}$ 的解。全表系数几乎处处可积，故其解在算子范数中定义。将有限投影上的 $J^{(n)}$ 在补空间延为恒等，则由积分方程
$$
                   \|J_{0,1}^{(n)}-J_{0,1}\|_{\rm op}
                                    \longrightarrow0\quad\text{依概率} .
                                                                    \tag{2}
$$
只需在 $\int_0^1(\|C_t^{(n)}\|+\|C_t\|)dt$ 有界的事件上用 Gronwall；此量一致紧。特别在取大投影时，可预先要求包含任意指定的有限个方向。

## 不计坐标数的截断

设 $\omega$ 是定义在 $\mathcal H$ 的某个有限维投影上的光滑 $j$ 形式，$1\le j\le4$，允许再带任意多个独立标准高斯坐标。令
$$
     b(H)=\Pr\{\|J_{0,1}\|_{\rm op}>H\},\qquad
            1<q_0<p<\infty,\qquad\delta=1/q_0-1/p .
$$
对任意 $H\ge1,\tau>0$，可在包含输入投影的某个更大有限维投影上取 $\eta$，使
$$
 \boxed{\begin{aligned}
   \|\eta\|_{q_0}
       &\le C V^C H^j \|\omega\|_p+\tau,\\
   \|\omega-d\eta\|_{q_0}
       &\le C V^C H^{j+2}
                  \big(\|d\omega\|_p+b(H)^{\delta/2}\|\omega\|_p\big)+\tau .
 \end{aligned}}                                                     \tag{3}
$$
左侧 $\omega$ 按正交投影拉回，所有范数按相应实际报告的联合分布计算。$\eta$ 可取紧支光滑。独立标准高斯坐标可对应 $X=0$，使 $C_t,T_{i,t}$ 只增加零行零列。

对给定的有限维表重复[创新高斯旋转](innovation.md#路径的左右两个映射)，区别是截断用 $\|J_{0,1}\|_{\rm op}$，而非 Hilbert–Schmidt 范数。原证明中的某些 $n$ 因子来自将整个布朗速度当成普通向量求范数，现单独使用被收缩的槽。具体地，取
$$
             w=\cos\theta\,\mathcal R(y,\beta)+\sin\theta\,W',
                 \qquad v=\partial_\theta w .
$$
在真实输入下，对每一固定 $\theta$，$v$ 与 $w$ 是**相互独立**的标准布朗运动。下文以 $P_*$ 表任意固定阶矩只付 $V$ 的多项式的非负因子。由 (1)，$\|\partial_y w\|_{\mathbb R^n\to C([0,1];\mathbb R^n)}\le P_*$。在 $\|J_{0,1}\|_{\rm op}\le2H$ 的事件，用[子段收缩及变分公式](innovation.md#一枚终值控制全部导数)即有
$$
      \sup_t\|\partial_y Y_t^w\|_{\rm op}\le H P_*,\qquad
              \|\partial_y J_{0,1}\|_{\mathbb R^n\to{\rm HS}}
                                             \le H^3 P_* .
$$
第二式用 $J_{t,1}(\nabla C_t[\partial_y Y_t^w])J_{0,t}$ 的积分。中间三阶张量只付
$\int(\sum_i\|T_{i,t}\|_{\rm HS}^2)^{1/2}dt$，
由 (1) 控制。

给定 $w$，沿 $v$ 的终点微分 $U_t=\partial_\theta Y_t^w$ 为中心高斯。由同一变分公式，
$$
                       U_t=\int_0^t J_{s,t}\,dv_s .
$$
右边给定 $w$ 后是确定矩阵的布朗积分；对连续 $v$ 的原变分式只需分部积分即可得到。其条件协方差算子范数至多 $4H^2$。于是对任意只依赖 $w$ 的 $l$ 形式 $\zeta$，在该事件上，
$$
      \left(\mathbb E[|\iota_{U_t}\zeta|^a\mid w]\right)^{1/a}
                    \le C_{a,l} H|\zeta|,\qquad a\ge2.
$$
这是 Hilbert 值高斯的矩比较，二阶时先对协方差对角化，每个外积系数只出现 $l$ 次。对 $\nabla C_t[U_t]$ 的条件 Hilbert–Schmidt 矩范数同理至多
$C_a H(\sum_i\|T_{i,t}\|_{\rm HS}^2)^{1/2}$。
条件 Minkowski 再用 (1)，故 $|\partial_\theta \|J_{0,1}\|_{\rm op}|\le H^3 P_*$。对算子范数只需弱导数，局部 Lipschitz 函数的链式法则及上界即够。

因此[截断外微分](innovation.md#截断外微分)在收缩 $\partial_\theta$ 后仍有原来的界，$P_*$ 的矩只付 $V$ 的定幂。收缩若在 $f^*\omega$ 上，用刚证的条件高斯界；若在截断函数上，只用角导数的界。其余 $y$ 导数按算子范数估计，不要求它们与 $v$ 独立。由该同伦得到有限表上的 (3)，只须将 $b(H)$ 换成有限表例外概率。最后按 (2) 取足够大的有限维投影并把截断值从 $H$ 改到 $2H$。其例外概率至多 $b(H)$ 加任意小量，费用并入 $\tau$，即得 (3)。

这样可以先把整张表的概率估计放在真正的白噪声实验上，再为每一份有限输入取合适的有限输出。所取辅助方向的数目无需受先验幂界。反过来，若只对一列越来越大的正交投影有共同的算子尾界，也能直接用 (2) 取得相应全表条件。
