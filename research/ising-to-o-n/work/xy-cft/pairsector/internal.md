# 物理网的内部群、单色交换子与不动元提升

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的一份共形不动磁聚点。记 $\mathcal I$ 为完整物理空间 $\mathcal K$ 上固定真空、按共轭逐一保每只水平开盘代数的酉群。$G$ 为[物理紧交换群](../comparison/symmetry.md#从有限表取出酉)，$\mathcal H=\mathcal K^G$ 为磁空间。记 $\rho$ 为原格内部正交作用，$\kappa$ 为固定第一色而反射第二色的内部变换。

## 内部群

有强拓扑下的紧群分解
$$
          \boxed{\qquad
             \mathcal I=G\rtimes \rho(O(2)),\qquad
                    [G,\rho(SO(2))]=1 .
                 \qquad}                                          \tag{1}
$$
这里没有认定 $\rho(\kappa)$ 也逐元同 $G$ 交换。

确实原格内部变换保持各真实局域压缩、真空和磁空间，也保持面乘子代数，因而正规化 $G$。在[两孔图 (1)](../armmotion/product.md#坐标)上这份表示强连续，见[保正及内部转角](../fixed/cone.md#径向热步与单重底层)。具体地，换图乘的平方根及条件积律都在共同内部变换下不变。在两侧有界磁函数乘积上，二阶差受两个单侧磁范数差乘另一因子的有界范数控制，因单侧边缘未变。故单侧强连续给出全空间强连续。各 $G$ 特征空间在小转角下仍落在同一特征空间，因任一非零向量在小转角下同原向量不正交。由连通性得 (1) 末式。

保水平盘和真空的任一酉 $U$ 同所有盘模群及模共轭交换，因而同[盘模群给出的完整物理共形表示](../fixed/group.md#全部物理荷上的盘模量)交换。确实取不同半径和中心，生成元给出时间平移及各个平移共轭下的特殊共形时间方向，其李括号张满十个方向，见[盘模群之商](../hitting/separate.md#两槽的独立共形运动)。故 $U$ 保持[物理首层](../screening/low.md#结论)，亦即两枚球心磁态的张成。单位盘模共轭逐个固定这两枚向量，由[欧氏反演](../fixed/inversion.md#磁层与完整模共轭)固定欧氏点 $(1,0)$ 看出。故 $U$ 在该层按一枚实正交矩阵作用，乘 $\rho$ 的逆后可设 $U$ 逐点固定此层。它遂固定每色的整个单场空间，由球心态的共形轨道即可。

还须从一腿向量认回局部磁酉。取任意实紧支 Gevrey 磁窗的自伴闭包 $A$，以谱投影的[局部忠实提升](../fixed/lift.md#连通开区的单次压缩)认作物理盘的从属算子。令 $A'=UAU^*$，则 $A'\Omega=A\Omega$。两者都以真空为整向量，由[实时间磁词的整性](../fixed/entire.md#估计与结论)即得。对该盘对易子中任一 $B$，
$$
        \langle B\Omega,A^{n+1}\Omega\rangle
                      =\langle B A\Omega,A^n\Omega\rangle ,
$$
对 $A'$ 也成立。由对易子真空循环，逐次得所有幂的真空像相同。因此两份指数酉的真空像相同，在盘内由真空分离相等。$U$ 遂固定所有磁酉词真空向量，即在 $\mathcal H$ 恒等。

最后，任一有界局部面磁乘子与其经 $U$ 共轭后的算子都在同一物理大盘内且真空像相同，故相等。由[磁乘子的极大交换性](../armmotion/masa.md#结论)及[逐聚点版本](../armmotion/subsequence.md)，$U$ 自身是乘子。它保持每个开坐标矩形，因可用紧内小盘生成，故在 $G$ 中。反向 $G$ 由定义及平面开覆盖可加性保持每只盘。$G$ 同 $\rho(O(2))$ 的交平凡，由首层即得。两因子紧性给出拓扑断言。

## 第一色与应力

令 $K_X=G\rtimes\langle\rho(\kappa)\rangle$，$\mathcal A_X$ 为第一色局部网，$\mathcal A_T$ 为[应力子网](neutral.md#一只盘中的有界代数)。则对每只开双锥 $B$，
$$
 \boxed{\begin{aligned}
     \mathcal A_X(B)&=\mathcal F(B)^{K_X},&
        \left(\bigvee_B\mathcal A_X(B)\right)'&=\operatorname{vN}(K_X),\\
     \mathcal A_T(B)&=\mathcal F(B)^{\mathcal I},&
        \left(\bigvee_B\mathcal A_T(B)\right)'&=\operatorname{vN}(\mathcal I).
 \end{aligned}}                                                      \tag{2}
$$
所有对易子均在 $\mathcal K$ 上，取并仅需一张实时间图中的双锥。第一列用[第一色生成横色反射偶部](../hitting/even.md#一只移远的第三盘)及[应力生成全部内部单态 (1)](double.md#结论)，分别给出真空像的闭包就是对应群的不动空间。逐盘对任一元取相应群平均，或取小代数的真空期望，两者的真空向量相同，故由物理盘的真空分离取得相等。对第二列，由[物理网的不可约性](../pulserow/annular.md#从平面紧集对偶取得中间因子)，全局代数为 $\mathcal B(\mathcal K)$。逐盘不动元生成全局不动代数，因为任一有界局部元都可放进一只盘内再平均，群平均正规。再取对易子即得。特别是整个物理共形群的所有酉均属于全局应力代数。该句并未在任意指定局部区作出群表示。

## 连通外部及不连通的内部

对任一闭子群 $K\subset\mathcal I$，记 $p$ 为到 $\mathcal H_0=\mathcal K^K$ 的投影，记 $N(B)=\mathcal F(B)^K|_{\mathcal H_0}$。对有界、闭包正离的一组水平开盘 $D_1,\ldots,D_m$，置 $R=\bigvee_i\mathcal R(D_i)$。有
$$
        \boxed{\qquad R^K|_{\mathcal H_0}
              =\Big(\bigvee_{B}N(B)\Big)' ,
                \qquad}                                           \tag{3}
$$
右侧取遍在同一水平面、与这些闭盘有正距的所有小开盘的发展，对易子在 $\mathcal H_0$ 上。包括 $m=1$。左侧忠实，因这些盘同在一只大盘内。

事实上 $R'$ 由这些外盘的物理代数生成，见[不连通平面片对偶](../cofinal/exact.md#所有边界位置的对偶)。外部连通，故
$$
        p R'|_{\mathcal H_0}=(R')^K|_{\mathcal H_0}=\bigvee_B N(B).
$$
第一步取紧群平均。第二步在每两个开交的小盘用共同开盒代数 $L$，有 $1\in\overline{\operatorname{span}LpL}^{\,s}$，因为 $p L p$ 由 $L$ 内取群平均得到，且 $L\Omega$ 稠密。故两盘交替词可在每次交替时插入这样的有限和，压缩后即为各盘单次压缩的乘积。沿连通外部的有限开盘链使用，见[连通区的单次压缩](../fixed/lift.md#连通开区的单次压缩)。最后用[对易代数的压缩 (2)](../fixed/lift.md#共同小盒)于 $R'$，便得 (3)。这些证明只用紧群平均及循环性，并不要求群交换。

## 局域闭算子的图界在所有荷上不增大

令 $A_0$ 为从属于 (3) 左侧的闭稠定算子，$A$ 为按忠实正规同构提升的 $K$ 不变闭算子。可由有界变换 $A_0(1+A_0^*A_0)^{-1/2}$ 提升。设
$$
             \|A_0 \xi\|\le C\|(1+H)^k\xi\|
                      \qquad(\xi\in\mathcal D_H\cap\mathcal H_0),
$$
$\mathcal D_H$ 为物理时间能量 $H$ 的光滑域，$k$ 为非负整数。则
$$
       \boxed{\qquad
          \mathcal D_H\subset\operatorname{Dom} A,\qquad
          \|A\xi\|\le C\|(1+H)^k\xi\|
                              \quad (\xi\in\mathcal D_H) .
              \qquad}                                              \tag{4}
$$
特别地，若两侧取该阶最优常数，则完全相同。这里不必先在原格上取得 $A$ 的四分之一模幂估计。

固定 $K$ 的一个出现的不可约型 $\lambda$，将该等型空间写成 $\mathcal M_\lambda\otimes V_\lambda$。令 $e_j$ 为 $V_\lambda$ 的一组标准正交基。在一只小盘中有一组非零有界物理算子 $Y_j$ 按共轭型 $\overline\lambda$ 变换，且平移范数光滑。确实盘的真空像稠密，取紧群矩阵系数可在盘内给出该型的非零算子组，取伴随可交换两个共轭型，再作短时空平滑。对 $\ell$ 充分大，将它们按物理伸缩放大 $\ell$ 倍，再水平远移 $L$，记为 $Y_{j,\ell,L}$。令
$$
        W_{\ell,L}x=\sum_j Y_{j,\ell,L}(x\otimes e_j).
$$
此向量为 $K$ 不动。对固定 $\ell$ 和任一 $x$，有
$$
            \lim_{L\to\infty}\|W_{\ell,L}x\|^2=c\|x\|^2,\qquad
                           c=\sum_j\|Y_j\Omega\|^2>0.
$$
确实任一固定局部有界乘积的水平远移弱趋其真空值乘一，因为弱聚点同每个局部物理代数交换，故为标量。伸缩固定真空。对 $x$ 在相应能量光滑域时，还满足
$$
       \|(1+H)^k W_{\ell,L}x-W_{\ell,L}(1+H)^k x\|
                        \le C_Y\ell^{-1}\|(1+H)^k x\|,
$$
其中 $H$ 在重数空间同记。每次时间交换子在伸缩后付 $\ell^{-1}$，只用 Leibniz 公式。

对 $A$ 以绝对值作有界截断 $A_M$，在该型上写 $A_M^\lambda\otimes1$。$L$ 充分大时，$A_M$ 与所有 $Y_{j,\ell,L}$ 交换，故
$$
         \|W_{\ell,L} A_M^\lambda x\|
            =\|A_M W_{\ell,L}x\|\le C\|(1+H)^k W_{\ell,L}x\|.
$$
先送 $L\to\infty$，再送 $\ell\to\infty$ 并约去 $\sqrt c$，得到同一界。因末式常数独立于各不可约型，可按正交和合并，最后撤 $M$ 即得 (4)。
