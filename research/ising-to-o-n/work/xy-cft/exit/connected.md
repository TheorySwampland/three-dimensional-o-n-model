# 条件方差的分支链给同阶热同伦

**条件定理，待复核。** 取[单时刻局部熵](entropy.md)的自然盒和磁场假设。只要求在每个固定精度、该份真实报告下满足[条件方差分支](../isolation/projection.md)的局部检验。允许不同精度各自有可测的局部失效标记。以下不再需要[开路比较](access.md)或多时刻的创新雅可比矩。局部检验还不是普通匹配屏蔽的推论。

## 空间条件

空间图和距离以当时的自然尺度计，图边长有固定上界，半径 $r$ 球至多有 $C(1+r)^3$ 点。令 $\Gamma$ 为固定的 $l$ 次幂图，最大度 $d$。在给定低精度报告 $y$ 之后，有图上的后验 Markov 状态，信号块 $X_i$ 在第 $i$ 点可读。每点的标记 $b_i\in\{0,1\}$ 只看固定邻域的报告，未条件化的失效概率至多 $\eta$。

* 固定几乎每个 $y$ 后，所有未失效点满足[单点条件 (1)](../isolation/projection.md#单点和壳)，参数 $\theta$。也可只对一个格上 $X_i$ 的实线性组合及该文[同一个目标产生的分支投影](../isolation/projection.md#整个失效分支只收一次)检验。
* 可选任一版本保证下文 (2) 的条件相关界，未必先有 Markov 性。

则 $\theta>0$ 按 $d$ 取得足够小后，给定任意 $\sigma>0$，再取 $\eta$ 充分小，有
$$
           \boxed{\quad
         \int\langle u,\mathcal C u\rangle\,d\mu
           \le\sigma\int|\nabla u|^2d\mu + A\int |u|^2d\mu .
                \quad}                                             \tag{1}
$$
$\mathcal C=\operatorname{Cov}(X\mid Y)$，$X$ 已含信号振幅，$\mu$ 为报告律。$A$ 与总块数和精度无关。

## 从任意连通集向外估计

固定 $y$，记 $\rho_{ij}$ 为 $X_i,X_j$ 各取一实线性组合的最大绝对相关。零方差的取零。对任一含 $i$ 的 $\Gamma$ 连通集 $S$ 及 $j\notin S$，有
$$
     \rho_{ij}\le
          C_\theta\!
          \sum_{\substack{U\ni j,\ U\cap S=\varnothing\\
                                 U\text{ 连通且邻接 }S}}
                     C_d^{|U|}\theta^{g(U)/2}e^{d\theta b(U)} .
                                                                    \tag{2}
$$
$g(U),b(U)$ 是未失效和失效点数。尤其 $S$ 可以只截住某个失效分支的一部分。

为证 (2)，先把 $S$ 所碰到的全部失效分支补齐为 $\bar S$。若 $j\in\bar S$，可由一条全失效的路从 $j$ 走到 $S$ 旁边，取它为 $U$ 即可。若 $j\notin\bar S$，从 $j$ 出发，把位于 $i$ 的实线性组合给定为目标。在[任意前沿的传递 (4)](../isolation/projection.md#停在任一分隔前沿)中用 $\bar S$ 作停止集，对平方上界开根后按项求和。所得每个 $U_0$ 在 $\bar S$ 外与之相邻。必要时从相邻点沿 $\bar S\setminus S$ 中的一条全失效路补到 $S$ 旁边。并成的 $U$ 不增加未失效点数。一个确定的 $U$ 至多有 $2^{|U|}$ 种原子集 $U_0$，吸收进 $C_d$ 即证。

## 引入连通集的概率

有常数 $D_d>1$ 使含固定根的 $n$ 点连通集数至多 $D_d^n$，只须沿生成树遍历其顶点。取 $\kappa>2\log(2D_d)$，再令 $\theta$ 充分小，$\lambda$ 充分大，使
$$
          C_d\sqrt\theta\,e^\kappa\le(2D_d)^{-1},
            \qquad C_d e^{d\theta+\kappa-\lambda}\le(2D_d)^{-1}.
$$
在所有包含 $i$ 的连通集上取
$$
          \pi_i^y(S)=Z_i(y)^{-1}\exp\{\lambda b(S)-\kappa |S|\},
                 \qquad a_{ij}(y)=\pi_i^y\{S:j\in S\}.
$$
则
$$
                     \boxed{\quad \rho_{ij}\le C_\theta' a_{ij} .\quad}       \tag{3}
$$
确实对 $S\ni j$ 用一上盖，其余在 (2) 右边每一项上有
$$
       \pi_i^y(S)\, C_d^{|U|}\theta^{g(U)/2} e^{d\theta b(U)}
                      \le (2D_d)^{-|U|}\pi_i^y(S\cup U).
$$
给定 $U$，因交集为空，$S\mapsto S\cup U$ 为单射，像都含 $i,j$。先对 $S$ 求和，再按含 $j$ 的 $U$ 求和，得 (3)。这样无需把一整个失效分支重复计入每条简单路，也不需要在真实样本里抽取 $\pi_i^y$。

变动半径 $r$ 的报告至多改变 $C(1+r)^3$ 个标记，分子与分母各改变至多 $e^{C\lambda(1+r)^3}$ 倍。故 $v\mapsto a_{iv}$ 是[非局部选点权](choice.md#权重递推)允许的情形。

## 支付连通集的平均大小

固定任一根及 $\int w^2d\mu=1$，置
$$
             M=\int\sum_v a_{iv} w^2d\mu,\qquad
                         \mathcal E=\int|\nabla w|^2d\mu .
$$
以 $\mathcal H(\pi_i^y)$ 表离散熵。概率权 $(2D_d)^{-|S|}$ 的总和至多一，故
$$
 \begin{split}
    -\kappa&\le\log Z_i
             =\mathcal H(\pi_i^y)+\lambda\sum_v a_{iv}b_v
                                        -\kappa\sum_v a_{iv},\\
    \mathcal H(\pi_i^y)&\le\log(2D_d)\sum_v a_{iv}.
 \end{split}
$$
第一项下界只取根的单点。于是用[失效计数 (3)](choice.md#权重递推)得
$$
                  \frac\kappa2 M\le \kappa+\lambda\rho(\mathcal E+M).
$$
$\rho>0$ 任意，只须 $\eta$ 相应小。再用同文的对角块估计，
$$
          \int\sum_v a_{iv} V_v w^2d\mu\le \delta\mathcal E+C_\delta M .
$$
可先取 $\delta$ 小，再按 $C_\delta$ 选 $\rho$，使总梯度系数任意小。最后由 (3) 及其交换根的版本，
$$
              \|\mathcal C_{ij}\|\le
                C_\theta'\sqrt{V_i V_j}\min(a_{ij},a_{ji}) .
$$
用[固定根加权](search.md#固定根的加权)在每个块的 $u_i$ 上应用所得估计，完成 (1)。

## 传给原函数

固定表上把所有振幅同时乘 $e^{-s/2}$，依照各时刻的自然宽度重分组。在每个需要的 $s$ 上各自有上述假设，且常数统一，则[双向热同伦 (6)](hodge.md#一次能量估计)中 $2 C_s^{[k]}$ 的积分逐槽至多为
$$
               2k\sigma\|\nabla u\|_s^2+2k A\|u\|_s^2 .
$$
对 $1\le k\le5$ 可固定 $\sigma=1/20$。于是 $a(s)=A$ 即可。若表的物理直径为 $H\ge2$，初始最大精度为 $t$，取
$$
       T=\max(0,\log(tH^\beta)).
$$
终点只付[有界个自然盒](../isolation/energy.md#条件及结论)，得第 $j$ 次同伦与其误差在同一二阶空间的范数至多为
$$
                           C_j(1+tH^\beta)^{(j+1)A},
                          \qquad 1\le j\le4 .
$$
在[极点降精度](../isolation/reduced.md)中，若只在 $\log\log(1/D)$ 固定幂大小的最后一段使用，所损失是该大小的多项式。若能在全部所需局部表和整个精度段上使用，便可直接接[四级局部原函数](form.md#交叠区域)。

这里必须在**实际使用的后验**上验证空间条件。截掉大表外侧的报告会留下未观测通路。普通盒的真实后验不因内部有完整观测就自动满足有界度数图的上述比较。共同常数的假设也不是仅在一个时刻取一次极值。
