# 任意有限张平面紧片的联合法向得分

**条件定理，研究推导待复核。** 三维零场自由 XY 在 $\beta_\chi$ 取 W、U。把[两面法向变分](../membrane/form.md)从两端乘积配对加强到两面乃至多面的**联合**磁场芽上的 $L^p$ 变量。平面反射仅在完整真面上使用。各片本身无须填满，也无须盒维数严格小于二。

## 结论

令 $e$ 为第三轴，$P_i=\{z=a_i\}$，$K_i\subset P_i\cap Q_1$ 为紧集，$1\le i\le n$。设 $0<s\le1$ 且 $|a_i-a_j|\ge s$ 对 $i\ne j$ 成立。记 $K=\bigcup_i K_i$，$\mathcal J_K$ 是其[真磁场芽](../membrane/germ.md#嵌套分离与线性磁迹)。存在均值为零的 $\mathcal J_K$ 可测变量 $T_{K,e}$，对每个 $\epsilon>0,\ 1\le p<\infty$ 有
$$
          \boxed{\qquad
                 \|T_{K,e}\|_p\le C_{p,\epsilon}\sqrt n\,s^{-\epsilon}.
                 \qquad}                                           \tag{1}
$$
常数与片的几何及层数无关。该变量有如下性质。

* 若 $K'\subset K$ 为另一组这样的紧片，允许只保留其中若干层，则 $E[T_{K,e}\mid\mathcal J_{K'}]=T_{K',e}$。$n=1$ 时 $T_{K,e}=0$。若 $K$ 的上盒维数小于二，则 $T_{K,e}$ 等于[薄集的原得分](../membrane/germ.md#单档的强极限)。
* $n=2$ 时，对应任意两端芽读数的乘积，$T_{K,e}$ 给出[反对称双线性型](../membrane/form.md#双线性型)，用平移把下层移到零。对一般 $n$，各面光滑切向窗的有限磁迹多项式与 $T_{K,e}$ 的配对等于其期望在法向特殊共形流下的一阶导数。
* 这里在原场上由白表的得分投影定义 $T_{K,e}$。对任意厚度趋零后才可测的芽代表，没有假定它在一族不同律下可任意替换。结论 (1) 允许在原律下将同一得分与任意联合测试配对。

## 整面给定后的窄带

先把一张面移到 $P=\{z=0\}$，以 $\mathcal G_u$ 表完整平面 $z=u$ 的[薄带记录之交](cantor.md#取交)，以 $\mathcal C_r$ 表 $|z|<r$ 的全部真磁记录。令 $\mathcal D_\pm$ 分别为 $Q_4$ 内 $\pm z>3s/4$ 处的全部真记录。对 $0<r<s/16$，
$$
           I(\mathcal C_r:\mathcal D_+,\mathcal D_-\mid\mathcal G_0)
                                                \le C s^{-C_0}r .    \tag{2}
$$
证明同[固定截面的辅助半径](collar.md#固定截面与辅助半径)，这里上盖远端的盒须有界。令
$$
       \mathcal U_v=\mathcal M\big(\{|x_1|,|x_2|<5,\ v<z<v+6\}\big),
                    \qquad H(v)=I(\mathcal G_0:\mathcal U_v).
$$
$v>0$ 时平移给 $H(v)=I(\mathcal G_{-v}:\mathcal U_0)$，故由中间面分隔而单调递减。在 $s/8\le v\le1$，$H(v)\le C s^{-C'}$，按[正隙信息界](../transmission/cost.md#结论)对有界盒作小端，再放开另一端。对每个 $v\in[s/3,s/2]$，
$$
 \begin{aligned}
 I(\mathcal C_r:\mathcal D_+\mid\mathcal G_0)
     &\le I(\mathcal G_{2r}:\mathcal U_v\mid\mathcal G_0)\\
     &= H(v-2r)-H(v).
 \end{aligned}
$$
这里 $\mathcal G_{2r}$ 分隔窄带及 $\mathcal G_0$ 与整个上盒。对 $v$ 平均即给上端的界。下端用反射。给定 $\mathcal C_r$ 后两端条件独立，且 $\mathcal G_0\subset\mathcal C_r$，故两项相加上盖 (2) 左边。

若 $V$ 只用 $\mathcal C_r$ 和独立随机数，并且对随机数积分后关于 $P$ 镜奇，则 $E[V\mid\mathcal G_0]=0$。这是因为该反射在 $\mathcal G_0$ 上是恒等。对 $p\ge2$，由[条件投影差 (3)](../paths/increment.md#真角之间只比较局部量)，
$$
   \boxed{\quad
       \|E[V\mid\mathcal G_0,\mathcal D_+,\mathcal D_-]\|_p
               \le C_p (s^{-C_0}r)^{1/(2p)}\|V\|_{2p}.
          \quad}                                                     \tag{3}
$$
左边的事件域可再缩小到本层和其余层全部紧片的联合芽。这里先给完整中面，故完全没有对 $K_i$ 边界处的条件分布作光滑性假设。

## 逐档投影

在每层任选较大的平面紧片 $L_i$，$K_i\subset L_i\subset P_i\cap Q_2$。用 $0<r<s/256$，$\lambda=r^{1+\omega}$，在 $\bigcup_i L_i^{+2r}$ 读[平稳白表](../membrane/form.md#两份分辨率的比较)
$$
            Y=\lambda^{\Delta-3/2}\sqrt{b(\cdot/\lambda)}\Phi+W .
$$
各层可各取一份独立计划，也可沿用一份。$S(Y)$ 表其法向 $K_e$ 得分，$\Pi_K$ 表向 $\mathcal J_K$ 的投影，包含对所有额外随机数的积分。在另一份独立白表 $Y'$ 中，改用 $L'_i\supset K_i$，$r/8\le r'\le r$，幂次为 $\omega'>0$。取
$$
                  \max(\omega,\omega')/2<\beta<1/(2p).
$$
则
$$
 \boxed{\quad
      \|\Pi_K(S(Y')-S(Y))\|_p
       \le C n\, r^{-\beta}(s^{-C_0}r)^{1/(2p)} + C_N r^N
                  \quad(N>0).
       \quad}                                                        \tag{4}
$$
所有常数可依赖固定指数。

先在 $Y$ 上加 $Y'$。把 $Y'$ 在各 $K_i^{+r/32}$ 上的部分记为 $X_i$，合为 $X$，其余记为 $Z$。由[薄壁估计 (2)](../membrane/area.md#薄壁上的特殊共形-fisher-信息)，在较细自然单位使用，两张表及其任意联合子表的得分在每个固定阶至多 $C\sqrt n\, r^{-\beta}$。若只用一层则去掉 $\sqrt n$。因 $n\le 1+2/s$，所有几何和矩费用都是 $1/r$ 的固定幂。

按[加读外部部分 (6)](../membrane/form.md#两份分辨率的比较)，有
$$
            \|\Pi_K(S(Y,X,Z)-S(Y,X))\|_p=O_N(r^N).
$$
为说明联合测试的扩张，给定 $Y,X$ 和计划后，$K^{+r/256}$ 中全部真记录与 $Z$ 的条件互信息任意快降。其证明逐盒补真角，四倍环完全落在两表共同读满处。盒数至多 $C r^{-3}$，每盒只遇到有界多个先前的网格盒，正精度计划的常数不依层数。取原格极限时也可只保留条件独立化的变差任意快降。对 $S(Y,X,Z)-S(Y,X)$ 用条件投影差 (3) 所引用的不等式，或对变差用同一证明。因该差在 $Y,X$ 后中心化，投到 $Y,X$ 与全部真记录的并上已任意快降，故投到 $\mathcal J_K$ 亦然。

再按[分层增量 (7)](../membrane/form.md#两份分辨率的比较)，
$$
        S(Y,X)-S(Y)=\sum_{i=1}^n V_i+O_{L^p,N}(r^N),\qquad
        V_i=S(Y_i,X_i)-S(Y_i),
$$
$Y_i$ 是 $Y$ 在第 $i$ 层的部分。这里依次加读 $X_i$，每次删去所有其它层的历史。它们都离得到保护的内部小盒足够远，可一并作外端私有处理。所需微分与界同该文 (7)，按层求和仅多一个 $n$ 因子，仍有任意快降。

$V_i$ 在对第 $i$ 层计划和噪声积分后关于 $P_i$ 镜奇，因 $K_e$ 移心只差相似运动。$\|V_i\|_{2p}\le C r^{-\beta}$，支在本面宽 $3r$ 带内。平移后用 (3) 并投向 $\mathcal J_K$，即得到 (4) 右边。从 $Y'$ 出发加到同一份联合表再作一次此比较即可。内外分割可在两次比较中都用 $K_i^{+r/32}$，因其在两个 $2r'$ 及 $2r$ 邻域内均留有固定比例的余量。

## 一致性与磁迹

定义
$$
                 T_{K,e}=\lim_{r\downarrow0}\Pi_K S(Y).
$$
固定 $p$ 时，取 $\omega$ 充分小，(4) 对逐次八分可和，并且任意两种足够小的指数及支撑上盖给同一极限。不同 $p$ 可用共同较小的指数比较，故为同一变量。若 $K'\subset K$，对保留的层先用相同上盖。删掉不用的层时，可在上述外部部分 $Z$ 中一并加入这些层的全部白报告。给定保留层报告后，$\mathcal J_{K'}$ 与这些删除层的报告仍由完整四倍环分隔到任意快降。因此投到 $\mathcal J_{K'}$ 后极限不变。由塔式公式即得投影相容。单层得分为零直接用反射。对薄集，取 $L_i=K_i$，用[单档强极限](../membrane/germ.md#单档的强极限)即可识别。

取 $D>C_0+4p$，$r_0=s^D/512$，把 $\beta$ 取得充分小使 $D\beta<\min(\epsilon,1/2)$。首档至多 $C\sqrt n\,s^{-D\beta}$，余项由 (4) 合计至多
$$
                C n\,s^{(D-C_0)/(2p)-D\beta}+C_N r_0^N,
$$
这给 (1)。一般 $p<2$ 用二阶界。对两面乘积测试直接用[两端配对的定义](../membrane/form.md#取极限与同一性)，二者是同一极限。最后对固定的多层磁迹多项式，按[法向平均的无偏读数 (8)](../membrane/form.md#一个直接的检验)逐腿做法向平均并按独立噪声作 Wick 缩并。固定阶二阶误差 $O(r^{1-\Delta})$，得分界取 $\beta<1-\Delta$ 即可。微分传递同该文，固定层数不影响这一步。证毕。
