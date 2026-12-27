# 单位圆反演在完整物理平面上的作用

**研究推导，待复核。** 对三维最近邻自由 XY 的任一[伸缩不动聚点](../surplus/rigid.md#结论)，使用[磁内外网相等](equal.md)、[整网伸缩](scale.md)、[物理圆盘对偶](../cofinal/exact.md#所有边界位置的对偶)及[局部去圆缝](../armmotion/seam.md)。以下的作用在整个物理真空生成空间 $\mathcal K$ 上，不要求磁投影 $p=1$。

## 结论

记 $\mathcal R$ 为真实时间零的物理网，$\Omega$ 为真空，$D=\{y\in\mathbb R^2:|y|<1\}$，$D^*=\{|y|>1\}$。取单位圆反演 $\iota(y)=y/|y|^2$，对任何平面开集 $O$ 记 $\iota O=\{\iota(y):y\in O,\ y\ne0\}$。有一个保真空酉对合 $I_{\rm p}$ 使
$$
          \boxed{\quad I_{\rm p}\mathcal R(O)I_{\rm p}^*
                                      =\mathcal R(\iota O) .\quad}  \tag{1}
$$
特别交换整个 $D,D^*$。故任意固定有限组开区的联合真空读数、各枚模酉以及由这些代数定义的[条件信息](../cofinal/conditional.md#有隙条件信息)都可同时沿反演搬动。没有对微观角构造逐配置的反演。

## 磁层与完整模共轭

以 $\Theta$ 表真实平面复共轭，实现物理时间反演。它保持 $\Omega,\mathcal R(D)$，故同其模共轭 $J_D$ 交换。取
$$
                        I_{\rm p}=J_D\Theta .
$$
由[精确对偶](../cofinal/exact.md#所有边界位置的对偶)和 Tomita 定理，$I_{\rm p}$ 交换 $\mathcal R(D)$ 与 $\mathcal R(D^*)$。两因子均保持磁空间。对 $J_D$，用[同区压缩 (4)](lift.md#连通开区的单次压缩)及紧群平均，物理真空图在磁空间上约化，限制即 $M(\operatorname{dev}D)$ 的图，因为[不动场上 $M=\mathcal N$](equal.md)。其中
$$
       \operatorname{dev}O=\{(t,y):\overline B(y,|t|)\subset O\},
                 \qquad \mathcal R(O)=\mathcal F(\operatorname{dev}O)
$$
采用[物理平面发展](../armmotion/boost.md#水平投影与物理网)。

在磁空间上 $I_{\rm p}$ 就是欧氏球反演的酉 $\mathcal I$。确实取[盘到楔的图](../coboundary/radial.md#单位双锥到楔) $T$，其将磁盘代数送到磁楔代数，与 $\Theta$ 的限制交换。楔模共轭是时间反演乘空间法向镜像 $J$，由[物理楔的群律](../armmotion/boost.md#正确的群律)。因此限制为 $T^*JT=\mathcal I$，最后一式见[盘与反演的恒等式](../copy/prepare.md#将对易代数搬到有限处)。

若 $O$ 避开原点，则
$$
       \mathcal I M(\operatorname{dev}O)\mathcal I
                         =M(\operatorname{dev}(\iota O)).           \tag{2}
$$
实时间图为 $(t,y)\mapsto(t,y)/(|y|^2-t^2)$，在 $|y|>|t|$ 上正则。时间零因果影的闭盘被反演精确送到像点的闭盘，故两份开发展双向相应。对紧内磁测试及其指数群用[实时间换图](../coboundary/radial.md#所用实时间换图)的同一证明，亦见[图内的两个正时间](../copy/effect.md#图内的两个正时间)。将实时间向零收缩时始终在此正则图，按算子次序逐个加正虚时间即有共同延拓。最后取并生成得 (2)。

## 一次边界配对消去荷

设 $U,V$ 依次为 $D,D^*$，或依次为 $D^*,D$。取圆盘 $B\Subset U$ 且 $0\notin\overline B$，记 $B'=\iota B$，则 $B'\Subset V$ 仍是有界圆盘。令
$$
          E=V\setminus\overline{B'},\qquad
          X\in\mathcal R(B),\qquad Z=I_{\rm p} X I_{\rm p}^* .
$$
$Z\in\mathcal R(V)=\mathcal R(U)'$。先有
$$
                        [Z,\mathcal R(E)^G]=0,                      \tag{3}
$$
$G$ 是[物理紧交换群](../armmotion/boost.md#群与楔)。事实上 $E$ 及 $\iota E$ 均连通，对 $A\in\mathcal R(E)^G$，
$I_{\rm p}^*AI_{\rm p}\in\mathcal R(U)$ 在磁空间上的限制按 (2) 属于 $M(\operatorname{dev}(\iota E))$。由[连通区的单次压缩](lift.md#连通开区的单次压缩)及紧群平均，这个限制有一枚 $\mathcal R(\iota E)^G$ 内的提升。两算子均在 $\mathcal R(U)$，且同一真空向量，故由分离相等。因此同 $X$ 对易，证明 (3)。

现在取 $A\in\mathcal R(E)$，其荷为紧群特征标 $\chi$。取圆周一点 $b$，在该点切线两边各取一只小盘，其闭包同切线正离。分别放置荷为 $\bar\chi,\chi$ 的算子 $Y,W$，将 $Y$ 放在 $V$ 的一侧。可使
$$
                         \omega(YW)\ne0 .
$$
因为 $\langle Y^*\Omega,W\Omega\rangle$ 是同一荷的向量配对，任一小盘中相应的真空向量在该荷空间稠密，见[小开盒补入各荷](../armmotion/boost.md#用一只重叠开盒补入各荷)。若 $\chi$ 未出现，则 $A\Omega=0$，由分离性只有零算子。

以 $b$ 为中心将两盘同时按 $\epsilon\downarrow0$ 缩小，酉实现用平移及[整网伸缩](scale.md)，保持所有荷，因为平移及整锥模群都与 $G$ 交换。得 $Y_\epsilon\in\mathcal R(E)$、$W_\epsilon\in\mathcal R(U)$，充分小 $\epsilon$ 时成立。此时
$$
                 Y_\epsilon W_\epsilon
                              \rightharpoonup \omega(YW)1 .         \tag{4}
$$
确实先在真空上取弱极限。伸缩 $V(\log\epsilon)$ 把任一同真空正交的固定向量搬到趋于无穷的物理能量上，因为
$V(\log\epsilon) H V(-\log\epsilon)=\epsilon H$
且零能空间只有真空。每个固定有限能带上的投影范数趋于零，固定平移不改变它。因此乘积作用于真空弱趋上述常数乘真空。乘积在缩向 $b$ 的小盘内，与远离 $b$ 的任一固定小开盒最终对易。由该盒的真空循环性及共同范数界得到 (4)。

最后 $Z$ 同 $AY_\epsilon$ 对易，由 (3) 得出。它也同 $W_\epsilon$ 对易，由 $Z\in\mathcal R(U)'$。故同 $AY_\epsilon W_\epsilon$ 对易。用 (4) 及非零配对知 $[Z,A]=0$。各荷算子生成 $\mathcal R(E)$，所以 $Z$ 同整个 $\mathcal R(E)$ 对易。这一步只对 $AY_\epsilon$ 的**联合**不动部分使用 (3)，没有将带荷算子的乘积改成各自压缩的乘积。

## 局部到整面

从 $\mathbb R^2\setminus\overline{B'}$ 去掉单位圆周后恰为 $U\cup E$。由[圆缝删除 (1)](../armmotion/seam.md)和开覆盖生成，
$$
                  Z\in(\mathcal R(U)\vee\mathcal R(E))'
                                      =\mathcal R(B') .
$$
后一式为[圆盘对偶](../cofinal/exact.md#所有边界位置的对偶)。两侧互换并用 $I_{\rm p}^2=1$ 即为等号。一般 $O$ 先去掉圆周及原点，后者可由[直线删除](../cofinal/exact.md#切开任意有限条直线)夹逼。两侧分别用刚才的小圆盘覆盖，得 (1)。

平移和正伸缩共轭给任意圆反演。故也可复合任意有限次平面相似和反演；中途遇到的有限个极点用同一单点删除处理。特别不必在同组条件信息的不同槽中选取不同的酉。
