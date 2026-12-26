# 每点至多一枚真号，去掉纵列的对数采样费

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$。用[一位纵列](column.md)的 $D,I,g_f,a_R,\Phi_R$，$I$ 是空间反演，$\delta$ 取固定紧区间 $J\subset(0,3/2)$。将规则列换成稀疏点表，每侧只需 $O(R^3/X_R)$ 个被测点，每点读一个**真投影的符号**。在计划随机时先给出带固定幂的原格逼近，随后对整张计划集中。沿所有二进半径，几乎每份计划从某一行以后同时适用于所有测试、所有 $\delta\in J$。用同一份计划取参数一步及其起点，不在这一步重抽位置或轴。

## 选择和读取

取一个关于第二坐标反号对称的固定紧盒 $B\Subset\{y_1>0\}$，内部包含 $I(\overline D+[-1/8,1/8]e_2)$。另一侧用关于第一坐标反号 $\vartheta$ 的镜像盒。对 $i/R\in B$，以概率 $p=X_R^{-1}$ 保留 $i$。若保留，公开一根均匀独立的有向单位轴 $U_i\in\mathbb R^2$。所有格点的计划独立，另一侧也独立，合记计划为 $\mathcal M$，保留集为 $S$。每侧另有一个私有均匀转角 $\theta$，可直接理解为将该侧所有询问轴反转 $\theta$ 后只问
$$
              \eta_i=\operatorname{sgn}(U_i\cdot\mathcal R_\theta s_i).
$$
每个已选点回答一次。零投影事件概率为零。

固定 $f\in C_c^\infty(D;\mathbb R^2)$，$\|f\|_{C^2}\le1$，令
$$
         g_h(y)=|y|^{2\delta-6} f(Iy-he_2),\qquad |h|\le1/8 .
$$
在第一侧取
$$
     Z_{\mathcal M}(f,h)=
          \prod_{\substack{i\in S\\i/R\in B}}
             \left(1+\mathrm i\,\frac{\pi a_R}{2}
                                   (U_i\cdot g_h(i/R))\eta_i\right).
                                                                    \tag{1}
$$
第二侧使用 $g_h(\vartheta i/R)$，读数加撇。取充分大的固定 $C_0$，若 $|S|\le C_0 a_R^{-2}$，两读数的模都至多 $e^{C C_0}$，由每个因子的模平方直接得到。选固定 $c_0>0$ 充分小，令 $\lambda=\pm1$，
$$
       H_\lambda=(1+\lambda c_0\Re Z_{\mathcal M})/2,\qquad
       P_{\mathcal M}(f,\lambda;h)=E[H_\lambda H'_\lambda] .
$$
期望只对真场和两个私有角。两端以各自的 $H$ 为成功概率，使用独立的私有抛币。若计划超出这个总点数则都取 $H=1/2$。定义
$$
   d_R^{\mathcal M}(\delta)=\sup_{f,\lambda}
      R\,[P_{\mathcal M}(f,\lambda;1/R)-P_{\mathcal M}(f,\lambda;0)] .
$$
这里是固定点表上的参数平移，步长恰为 $1/R$。

## 同时逼近的结论

以 $P_R^*(f,\lambda;h)$ 记把 $\Re Z_{\mathcal M}$ 换成 $\cos \Phi_R^{(\theta)}(g_h)$ 后的两端概率，另一端同样用反射窗及自己的私有角。则有 $c>0$，以至少 $1-\exp(-R^c)$ 的计划概率，$|S|\le C_0 R^3/X_R$，并且
$$
 \boxed{\quad
     \sup_{f,\lambda,\delta\in J}
      \left|R[P_{\mathcal M}(f,\lambda;1/R)-P_{\mathcal M}(f,\lambda;0)]
                        -\partial_h P_R^*(f,\lambda;0)\right|
                                  \le C R^{-c}.
 \quad}                                                             \tag{2}
$$
上确界的 $f,\lambda$ 取前述测试族。特别可先抽取并固定计划，随后才选测试、符号和维数。不同侧的实际点表可以不同。共同角平均仍然保留。

## 计划平均

暂时不用总数切断。若 $s$ 是固定单位向量，$U$ 为圆周均匀方向，则
$$
             E_U[U\,\operatorname{sgn}(U\cdot s)]=(2/\pi)s .
$$
所以给定真场及角度后，(1) 的计划平均精确为
$$
          \prod_{i/R\in B}(1+\mathrm i b_i(h)),\qquad
          b_i(h)=\frac{g_h(i/R)\cdot\mathcal R_\theta s_i}{R^3 a_R}.
$$
这里用 $p a_R=1/(R^3 a_R)$。由
$$
       \sum_i\big(|b_i|^2+|b_i'|^2\big)\le C/X_R
$$
知其与 $\exp(\mathrm i\Phi_R^{(\theta)}(g_h))$ 的差至多 $C/X_R$，一阶导数差至多 $C(1+|\Phi_R^{(\theta)}(\partial_h g_h)|)/X_R$。这是把对数中一次项完整留下，再估计余项及其导数。两侧的计划独立相乘，由原格磁窗的一致二阶矩，同样的结论传给同时成功概率的期望。

由于 $|S|$ 的均值为 $O(a_R^{-2})$，过大计划的概率至多 $\exp(-c/a_R^2)$。未截断的乘积及一阶导数至多 $C(1+a_R|S|)\exp(C a_R^2 |S|)$，故恢复切断所付仍为指数小量。于是用 $X_R\ge cR$ 得
$$
       \sup_{f,\lambda,\delta,h}
       \left|\partial_h E_{\mathcal M}P_{\mathcal M}
                      -\partial_h P_R^*\right|\le C/R.               \tag{3}
$$
二者的零阶差也至多 $C/R$。$P_R^*$ 的二阶导数一致有界，由同一个磁矩估计即可。

## 翻一簇控制改一位

用 $G(i-j)=E[s_i\cdot s_j]$。对任意指定方向的真号 $\eta_i$ 及只用其它格点的任意方向真号的函数 $F$，有
$$
        |E[\eta_i F]|
                 \le C\sum_{j\ne i}G(i-j)\operatorname{osc}_j F .      \tag{4}
$$
$\operatorname{osc}_j$ 是只改第 $j$ 位的最大差。先固定两侧私有角。在有限零场自由图中，以 $i$ 的轴作第一色，给定全部振幅及两张 FK 图，翻转含 $i$ 的第一色簇。$\eta_i$ 反号，只有该簇上的其它点读数可能改变，得以簇连接概率为系数的上界。由[零场振幅及两色开边的正关联](../concentration/hessian.md#给定振幅及簇)，
$$
      E[X_i X_j]=E[|X_i||X_j|\mathbf1_{\{i\leftrightarrow j\}}]
         \ge (2/\pi)^2\Pr(i\leftrightarrow j).
$$
此处 $X$ 是该轴投影。取自由耗尽，真号不连续处由单点均匀律可略，得 (4)。特别 $|E[\eta_i\eta_j]|\le C G(i-j)$，允许两个轴不同。

除总数界外，要求计划有
$$
          \max_{i\in RB\cup R\vartheta B}
                   \sum_{j\in S}G(i-j)\le R^{1/32} .               \tag{5}
$$
每行的均值由 $pX_{C R}\le C$ 控制，非负权至多一，独立性使每行在参数一的指数矩有共同常数上界。对全部行用并界，失效概率至多 $C\exp(-cR^{1/32})$。以下称满足总数界及 (5) 的计划为好计划。

在两张好计划之间逐点改动。允许中间表用二者的并集，不用总数切断，模上界只变固定常数。添一枚点 $i$ 时，(1) 中新增项是常数倍的 $a_R\eta_i$ 乘不含该点的乘积。其余每一位对乘积和另一端的边际作用至多 $C a_R$。所以 (4) 给单点改动对 $P_{\mathcal M}$ 的代价至多
$$
                            L=C a_R^2 R^{1/32}.                      \tag{6}
$$
改轴可先删再添。在整个好计划集上得到相对于 Hamming 距离的 Lipschitz 界，常数与 $f,\lambda,h,\delta$ 无关。

## 固定计划

先对每一组固定参数，将好计划上的概率按 (6) 等常数延拓到所有计划，并截到 $[0,1]$。可直接取所有好计划的值加 $L$ 乘距离的下确界。可测性来自有限位置表和各轴的紧圆周，期望对轴连续，逐个指定必须保留的轴后在其余紧集上取最小。原概率和延拓只在同一个坏计划集上可能不同，它们的均值差至多为坏集概率。

按点依次公开独立计划变量。每次的 Doob 鞅差模至多 $L$，条件二阶矩至多 $p L^2$，因为和不保留该点的值相比至多在概率 $p$ 上变化。所有条件方差之和至多 $C a_R^{-2} L^2\le C R^{-15/16}$，用了 $a_R^2\le C/R$。因此偏离均值超过 $R^{-1/8}$ 的概率至多 $\exp(-c R^{1/2})$。可以直接对每项在 $|s|L\le1$ 下用条件指数矩 $\le\exp(C s^2pL^2)$ 再优化。

在好计划上，$P_{\mathcal M}$ 对 $\|f\|_\infty$、$h,\delta$ 的 Lipschitz 常数至多 $C R^{1/64}$，二阶 $h$ 导数至多 $C R^{1/32}$。确实，每个乘积可用
$$
 \prod_{i\in S}(1+\mathrm i d_i\eta_i)
        =\prod_{i\in S}\sqrt{1+d_i^2}\,
              \exp\left(\mathrm i\sum_{i\in S}\eta_i\arctan d_i\right)
$$
表示，其中 $d_i$ 及一、二阶导数按相应测试范数均至多 $C a_R$。模的对数只付 $C a_R^2|S|$。相位的每次导数是系数至多 $C a_R$ 的真号和，二阶范数由 (4) 和 (5) 至多为 $C R^{1/64}$。同一估计适用于测试差和参数差的线段。$P_R^*$ 有相同的估计且无需 $R$ 幂。

将测试在一致范数中取 $R^{-1/8}$ 网，连同 $h,\delta,\lambda$ 的网总大小至多 $\exp(C R^{3/8}\log R)$。按同阶步长对三维自变量分格，记录函数值的相应精度并在每格编码类中选一代表即可。只对延拓变量用上述并界，再一次排除非好计划。由 (3) 的零阶版及连续模，在余下所有计划上有
$$
                \sup |P_{\mathcal M}-P_R^*|\le C R^{-7/64}.
$$
用步长 $R^{-1/16}$ 及二阶导数上界取一阶差，得到在 $h=0$ 的一阶导数误差至多 $C(R^{-3/64}+R^{-1/32})$。将实际表的导数换成 $1/R$ 的差商再付 $O(R^{-1+1/32})$。这证明 (2)，可取任一充分小的 $c>0$。

## 回到全格距

两侧真体积试验 $P_R^*$ 的边缘相同。对参数第二坐标取反时，原格反射使零点导数反号。因此对 (2) 先反射测试，再相减两个 $\lambda$，得
$$
       \left|\partial_h E\cos \Phi_R(g_h)\big|_{h=0}\right|
                  \le C(d_R^{\mathcal M}(\delta)+R^{-c}).
$$
固定计划自身不必反射对称。由 (2) 及 Borel–Cantelli，对几乎每份二进计划整列可直接采用[逐级加总](summation.md)的结论，$e_j$ 换成 $d_{2^j}^{\mathcal M}(\delta_j)+2^{-cj}$。也可在每行先取计划期望，用 (3) 和同一反射。此时没有固定计划的例外集。以上去掉了每行观测点数中的对数因子，没有给出临界点处该一侧概率差自身的消失或可和性。
