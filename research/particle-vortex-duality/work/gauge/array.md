# 互离荷盒中的有号乘积

**研究推导，待复核。** 在[任意多盒上界](../lattice/array.md)中，每只盒允许两张中性表相减。每份差都给一个位移小因子。和[胞壁条件法](../bound/fusion.md#胞壁上的条件积分)一样先把相消放在盒内条件期望中。这里无需各盒是同一胞的镜像，另用一盒的带外源递推直接估计指定盒同时失效的代价。应用是[正时间板的算子范数合并](fusion.md)。

## 结论

给任意有限只物理长方盒 $\mathcal B_i$。尺寸有共同上界，中心间距、连同扩大后的间隙以及可用的各层内外余量有固定正下界，按[单盒几何](../lattice/array.md#参数和结论)设置。每盒有两份总荷零的点表 $q_i^1,q_i^2$，同一组整数标签的最大物理位移至多 $\lambda$。每盒标签数和荷量有统一上界。位置任意，可以重合。两份弦、短连接及截断均在盒内留足余量。置
$$
     L_i^\sigma=\exp\{ E(q_i^\sigma)/(2c)+\mathcal D(q_i^\sigma)\},
$$
两项均取无限格。记 $Z(q;v,P)$ 为原格 $dm=q$ 积分中的 $P\exp(v,\mathfrak f)$，除以无荷无源配分。$v$ 为避开全部选中盒的任意实面源，$\mathfrak f=(db+2\pi m)/g_N$。$P$ 是同样在这些盒外的可测函数，$|P|\le1$。给 $m$ 只盒，$S\subset\{1,\ldots,m\}$。对 $i\notin S$ 只取 $\sigma_i=1$。对 $i\in S$ 让 $\sigma_i\in\{1,2\}$ 变化。各盒另给数 $c_i^\sigma$ 满足
$$
       |c_i^\sigma|\le C_0,\qquad
        |c_i^1-c_i^2|\le C_0\lambda^\theta \ (i\in S),\qquad
                                 \theta=1/1024.
$$
则对所有充分大的 $N$，
$$
 \boxed{\quad
   \left|\sum_{\boldsymbol\sigma}
     (-1)^{\#\{i:\sigma_i=2\}}
       \left(\prod_i c_i^{\sigma_i} L_i^{\sigma_i}\right)
             Z\big(\sum_i q_i^{\sigma_i};v,P\big)\right|
          \le C^m\lambda^{\theta |S|}\exp(\|v\|_2^2/2).
   \quad}                                                           \tag{1}
$$
$C$ 和所需的细度下限只依赖上述单盒界与固定参数。固定原 GG 配平点，各 $N,m$ 取充分大的共同容许环面，边长下限可以依赖 $N,m$ 和盒的位置。若 $P$ 或 $v$ 读盒壁，则先把供内部积分的盒略缩小，仍维持固定余量。只要 $0<\lambda\ll1$ 时证明即可，其余情形直接用[无符号上界 (1)](../lattice/array.md#参数和结论)逐项估计。可取 $\lambda\ge\epsilon$；若 $\lambda<\epsilon$，各点相同，只有系数差需要估计。

## 各盒的失败事件

选 $a_h\asymp\lambda^{1/32}$，不用另选更高的测量层。各盒同用一张最细格原点和同向的五进网格。最外盒壁可略作取整，因[正标记](../convex/surface.md#终点测度)只需从盒外补集向内留 $O(a_h\ell_h)$ 的余量，故不需各盒对齐最粗网格。在每份表中分别选[成对紧支背景](motion.md#两张位置表)。减去该盒的确定键与确定面，重抽真实粗化噪声。所有事件只读所在盒内的原变量及本盒的噪声，可在盒内预留逐层外扩的余地。不同盒各用独立噪声，局部事件在积分中也可先对噪声取条件概率。

在同一表的拉回后真面上作[真实线性平均与理想粗化](../guard/half.md#实面提升与角字符)。在[逐层扩大立方](../convex/upper.md#拉回律的局部守卫)上定义

* $\Sigma_i$ 为某一 $k\ge h$ 的理想标量超出 $C_1\ell_k^2$；
* $A_i$ 为 $\Sigma_i$ 不发生，但某一 $k\ge h$ 的拉回归一真面超出 $\delta\ell_k^2$；
* $D_i=\Sigma_i\cup A_i$。

$C_1$ 固定充分大，$\delta$ 固定正数。扩大到包含后面标记所需的全部检查。$D_i^c$ 上真实与理想读数相合，本盒从 $h$ 停止的正标记为一且属于固定好终点集合。发生 $A_i$ 时，在最高面失败层 $k<N$，该层面值仍在扩大常数的阈值内，因为它是下一层的线性平均，故从 $k$ 停止可用同一正标记比较。

先固定各表的选择，省略 $\sigma$。记 $q_I=\sum_{i\in I}q_i$，对 $J\subset I$ 和局部事件 $B_i$ 写
$$
       X_B(I,J;v)= e^{-\|v\|^2/2}\prod_{i\in I}L_i\,
           Z\Big(q_I;v,\prod_{i\in J}\mathbf1_{B_i}\Big).
$$
$v$ 只需避开 $I$ 中的盒。下面证明
$$
             X_D(I,J;v)
                      \le C^{|I|}\exp(-c_1\ell_h^3 |J|).           \tag{2}
$$

**标量。** 先在 $q_I,v$ 自己的配分下估计。对 $\{\Sigma_i:i\in J\}$ 逐盒指定一个见证层和站点。在确定背景下理想相位只多常数，故[带振幅角字符 (1)](../guard/charge.md#带振幅的角字符)将理想标量模长偶次幂的乘积期望压到无荷真空。不同盒的噪声可视为同一增广网格的互离部分。按[理想联合矩 (10)](../guard/sparse.md#用理想读数返回正半轴)及随后的着色，每盒取 $p_i=\lfloor c\ell_{k_i}^3\rfloor$ 作 Markov，得到 $e^{-c'\sum\ell_{k_i}^3}$。有界直径盒可先选见证所在的固定小盒，中心分组到足够大的间距只用有界种颜色。不同色用 Hölder，不需不同色共享条件律。每盒层号及 $O(a_{k_i}^{-3})$ 个见证位置的选择均可求和。再乘无符号上界，得
$$
       X_\Sigma(I,J;v)\le C^{|I|}e^{-c\ell_h^3 |J|}.
$$

## 带其余失效指标的真面递推

对 $i\in J$ 写 $J'=J\setminus\{i\},\ I'=I\setminus\{i\}$。有
$$
 \begin{aligned}
     X_A(I,J;v)
       &\le C e^{-c\ell_h^4}(U+V),\\
     U&=X_A(I,J';v),\qquad
     V=\sup_{\operatorname{supp}w\subset\mathcal B_i}
                         X_A(I',J';v+w).
 \end{aligned}                                                       \tag{3}
$$
$w$ 是实面源。这一式只移去一只盒。与[单盒上确界法](../lattice/array.md#给盒外源留出位置)相比，需要同时保留两个量，避免给定许多外盒失效后再除一个未知的小配分。

在下面的全部积分中留着
$P'=\prod_{j\in J'}\mathbf1_{A_j}$
和 $v$。这些指示可先积分本身用的噪声。令
$$
      \mathcal L(Y)=e^{-\|v\|^2/2}
         \Big(\prod_{j\in I'}L_j\Big) Z(q_{I'};v,P' Y).
$$
则 $\mathcal L(1)\le V$，每个本盒内的实面表 $w$ 满足
$$
           \mathcal L(e^{(w,\mathfrak f)})\le V e^{\|w\|^2/2}.
                                                                   \tag{4}
$$
确实 $v$ 与 $w$ 支撑不交。令 $\mathcal L_i$ 为其中 $q_{I'}$ 改成 $q_I$、再乘 $L_i$ 的积分，$\mathcal L_i(1)=U$。在本盒内旧构形满足 $dm=0$。因此[最细层的局部 Dirichlet 投影](../lattice/array.md#最细层的真面)可逐字用到 $\mathcal L$。更具体地，对 $s_0$ 及投影 $\Pi$ 采用该页 $s_0,P$ 的记号。整数面移位只改本盒。$q_{I'}$ 在投影内部为零，故读真面时 $w-s_0$ 可换成 $(1-\Pi)(w-s_0)$。由 (4)，
$$
 \mathcal L_i(e^{(w,\mathfrak f-F_i/g_N)})
 \le V L_i\exp\left\{-\tfrac12\|\Pi s_0\|^2+
     (w,\Pi s_0-F_i/g_N)+\tfrac12\|(1-\Pi)w\|^2\right\},
$$
$F_i$ 为第 $i$ 盒确定面。投影的能量误差及线性系数范数有一致界，$\mathcal D(q_i)\le C(1+N)$。故最高失败层为 $N$ 的部分至多 $Ce^{-c\ell_N^4}V$。

在 $h\le k<N$，用[带外部权的停止积分 (5)](../lattice/array.md#一个盒内的停止比较)；$P'$ 与 $v$ 始终只在深处保留变量上，不随内区变化。按 $\mathcal L$ 取无违反正终点边缘 $\mathsf m_k'$，置
$$
   d\Psi_k=L_i e^{-\|F_i\|^2/(2g_N^2)-d_{>k}}
                                 e^{-\widehat D_k^A}d\mathsf m_k' .
$$
其在允许扩大阈值内的质量至多 $C U$。若最高失败层为 $k$，相应积分上界为 $C\Psi_k$ 在至少一枚终点面 $|X_p|>\delta\ell_k^2$ 上的质量。这两个结论分别用[保留历史与舍去限制](../convex/surface.md#正活动层的两面估计)，未除以 $U$ 或 $V$。对每枚这样的面用[单面分解 (2)](../convex/split.md#有限支撑的-maxwell-变分)，
$$
      X_p=J_b+(r,X),\qquad
          \|r\|\le C R_*^{-3/2},\qquad R_*=\lceil g_k^{-17/18}\rceil.
$$
第一项用[终点的局部角平移](../convex/split.md#局部平移)，像集积分至多 $C U$，故超出半阈值只付 $C e^{-c\ell_k^4}U$。对第二项按[细管实源比较 (6)](../lattice/array.md#最高失败层的两项)，得到
$$
       \int_{G_k(C)}e^{(u,X)} d\Psi_k
             \le C V\exp\{ C(1+k)+C\ell_k^C g_k^{-8/3}+C\|u\|^2\}.
$$
确实 $\mathcal D(q_i)-d_{>k}\le C(1+k)$，由固定的充分大高度开始使用[每步确定代价 (5)](../convex/surface.md#每步的确定代价)。其余线性源全部在本盒，终点平移后撤去正标记时用 (4)。取 $u=\pm c_2\ell_k^2 R_*^3r$，小 $c_2$ 时指数 Markov 的负项 $-c_3\ell_k^4R_*^3$ 支付整个正指数。因此这一项至多 $C e^{-c\ell_k^4}V$。各层 $O(a_k^{-3})$ 枚面及全部 $k\ge h$ 求和给 (3)。

由 (3) 对 $|J|$ 归纳，底层取无符号上界，得到 $X_A(I,J;v)\le C^{|I|} e^{-c\ell_h^4 |J|}$。最后若指定的 $|J|$ 只盒都失效，至少一半盒为标量失效或至少一半为 $A_i$。对是哪一半求并，用各自估计并放大 $C$，得 (2)。

## 先在各盒内相减

回到原无荷、无源真空。用 $\varphi_i^\sigma$ 表将确定背景加到第 $i$ 盒的局部密度比，再乘 $L_i^\sigma$。具体为[最细作用差](../convex/pole.md#紧支的确定场)的指数乘
$L_i^\sigma\exp(-\|F_i^\sigma\|^2/(2g_N^2))$。
设 $b_i^\sigma$ 为同一密度再乘该盒 $D_i$ 指示，先积分噪声。两者均为原变量的局部非负函数。所有 $\varphi_i^\sigma$ 及 $b_i^\sigma$ 的支撑都严格位于盒壁以内。对无荷真空给定全部盒外及壁变量，把条件积分记作横线。壁沿原站点面选，保留壁上的模长、切向键与切向整数面。各内区的条件积分独立，由[原格局部权 (1)](../lattice/maxwell.md#有限环面和方向)，每个立方的闭性约束只读本胞及其壁，亦无额外的全局周期约束。

声称几乎处处
$$
      |\overline{\varphi_i^1}-\overline{\varphi_i^2}|
        \le C\lambda^\theta
                   (\overline{\varphi_i^1}+\overline{\varphi_i^2})
                        +\overline{b_i^1}+\overline{b_i^2}.          \tag{5}
$$
在本盒壁上取任意非负有界测试 $Y$。用[同一正标记的两面比较 (6)](holder.md#使用同一正标记)时保留 $Y$。设 $\Psi^\sigma(Y)$ 为该页终点积分，使用上节 $\Psi_h$ 的精确常数，基线为无荷真空。由 $D_i^c$ 上全部检查通过和反向的带权保留历史，
$$
 \begin{aligned}
     \mathbb E_0[Y\varphi_i^\sigma]
         &\le e^{C\eta_h}\Psi^\sigma(Y)+\mathbb E_0[Y b_i^\sigma],\\
     e^{-C\eta_h}\Psi^\sigma(Y)&\le\mathbb E_0[Y\varphi_i^\sigma].
 \end{aligned}
$$
外壁变量是固定保留数据，$Y$ 不进入任何一步的比较。可只对规范不变壁函数作此推导。条件积分都能取规范不变的壁函数版本，因原积分和每个被积量都规范不变。用径向规范时也可直接按[胞壁条件积分](../bound/fusion.md#胞壁上的条件积分)读原始实变量。$D_i$ 的模长条件在积分噪声后亦规范不变。

两份 $\Psi^\sigma$ 相对于同一正测度的密度比的对数，按[停层行列式差及终点逐点比较](holder.md#密度的逐点比较)，绝对值至多 $C a_h^{-3}\ell_h^C(\lambda/a_h)^{1/10}$。在足够大固定层周期上保留该界只需再增大常数，因确定的无限格比较有极限，有限盒内的格点表在本层只有有限种。全相同的表用同一规范。与 $\eta_h$ 合计至多 $C\lambda^\theta$。故用第一份上界和第二份下界，再对调读一次。由于 $Y$ 任意，得 (5)。此处用的是乘性比较，容许个别壁上的条件密度很大。

最后，(1) 的和在壁条件下为外部因子 $P e^{(v,\mathfrak f)}$ 乘各个未作差盒的 $c_i^1\overline{\varphi_i^1}$ 以及作差盒的
$c_i^1\overline{\varphi_i^1}-c_i^2\overline{\varphi_i^2}$
之积，再按无荷真空求期望。取模后用 (5) 及系数假设。展开，每个作差盒要么已付 $C\lambda^\theta$，要么指定本盒失效。把非负乘积按条件独立还原成内区真实积分，再逐盒加回确定场，正是 (2) 中的量乘 $\exp(\|v\|^2/2)$。每个失效盒付 $e^{-c_1\ell_h^3}\le C\lambda^\theta$。展开项数至多 $C^m$，故得 (1)。这一步先在内区积分，不能在原变量上直接对两个最细密度的差逐项取模。

整个证明也可在任意固定实紧段的齐次质量上使用。无符号[乘积界](../lattice/array.md)的输入中，理想标量的绝对矩、真实活动窗及停止层比较均按[有界实质量的推导](holder.md#使用同一正标记)成立，局部 Dirichlet 投影和全实面源界与质量无关。其余只是在各盒中作同一组正积分比较，未用该质量处的有隙性。
