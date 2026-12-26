# 对角对称可由任意小外余量内的相位实现

**研究推导，待复核。** 采用[全局紧交换群](../comparison/symmetry.md#从有限表取出酉)的三维自由 XY、$\beta_\chi$、任一方差单位磁聚点及其超滤。$\mathcal K=\mathcal K_{\rm loc}$ 为物理真空生成空间，$\mathcal R$ 为物理网，$\mathcal D$ 为[面角的极大交换代数](../armmotion/masa.md)，$\mathcal D(E)$ 由紧内小片上的磁角乘子生成。记 $X^\eta$ 为开正方形 $X$ 的最大范数 $\eta$ 增厚，$X^{-\eta}$ 为相应缩入。

## 取掉远框外的相位

若 $V\in\mathcal D$ 为酉且保持每只开坐标矩形的物理代数，则对任意 $\eta>0$ 存在一枚酉
$$
     \boxed{\quad
         v_\eta\in\mathcal D(X^\eta),\qquad
         V A V^*=v_\eta A v_\eta^*
                              \quad(A\in\mathcal R(X)).
             \quad}                                                 \tag{1}
$$
这里不要求 $V$ 保持真空。若 $V\Omega=\Omega$，还可写 $V=v_\eta v_{\rm out}$，$v_{\rm out}\in\mathcal D\cap\mathcal R(X)'$ 且 $v_{\rm out}\Omega=v_\eta^*\Omega$。

按[环带两侧的分解 (1)](../armmotion/annular.md#结论)，取外部远框 $B$，使 $\overline{X^\eta}\subset B$。有
$$
          V=U_0 U_1,\quad
       U_0\in\mathcal D(X^\eta)\vee\mathcal D(\Pi\setminus\overline B),
       \qquad U_1\in\mathcal D\cap\mathcal R(X)' .
$$
令 $M=\mathcal R(X^\eta)$，$N=\mathcal D(\Pi\setminus\overline B)$。在 $\mathcal K$ 上这两侧的乘法给出忠实正规表示 $M\bar\otimes N\to M\vee N$。

为说明所用的忠实性，在[全部有限能量上的乘积表示 (1)](../modular/transport.md#结论)中取内侧严格略大于 $X^\eta$、留有余量的外侧仍包含 $B$ 的外部。只保留各自有界局域压缩生成的子代数，故 $\mathcal K$ 是共同约化子空间。两侧分别限制到 $\mathcal K$ 后，正规表示只去掉各自中央投影的核，乘积表示限制到 $\mathcal K$ 因而仍正规。在该空间上，[乘积真空态的正规延拓 (2)](../modular/reset.md#两侧真空乘积态的正规延拓)的证明仍给出两侧真空乘积态在核上为零。具体地，对空间张量中任一核元，用内侧小实时间平移后的真空矩阵元。其值在零点附近为零，因为[局部时间酉](../modular/transport.md#共同复时间)在一个有界矩形内实现该平移，保持 $\mathcal K$。张量中的元素可在全部有限能量的原两侧代数中正规提升，再用该处的共同复时间延拓和真空极限，极限只取两侧真空的乘积。所需带权压强由[全尺度压强](../cofinal/bound.md)取得。两侧各有固定开漏片，故由[小开盒循环](../cofinal/open.md)真空态各自忠实，乘积亦忠实。限制到 $M,N$ 即得所称结论。

于是将 $U_0$ 读成 $\mathcal D(X^\eta)\bar\otimes N$ 中的酉。写 $\alpha(A)=V A V^*$，在 $M\bar\otimes N$ 中
$$
                U_0(A\otimes1)=(\alpha(A)\otimes1)U_0
                                \qquad(A\in\mathcal R(X)).
$$
对每个正规泛函 $\psi\in N_*$，取 $w_\psi=(\mathrm{id}\otimes\psi)U_0$，则 $w_\psi A=\alpha(A)w_\psi$。这些 $w_\psi$ 在交换代数 $\mathcal D(X^\eta)$ 内，故模及支撑都与 $\mathcal R(X)$ 对易，极分解的部分等距仍满足同一交织式。所有支撑的并为一，否则以补投影从左乘 $U_0$，所有切片均为零，与酉性矛盾。将这族支撑良序，逐个扣除在此前支撑并中的部分，按剩下的不交投影拼合相应极分解相位，即得 (1)。这也避免了同时对不可数多个 $A$ 选取共同的外部记录。

## 两份局部实现只在边带相差

若 $0<\eta'\le\eta$，$v_{\eta'},v_\eta$ 分别满足 (1)，则对每个充分小 $\epsilon>0$ 有
$$
       \boxed{\qquad
            v_{\eta'}v_\eta^*
             \in\mathcal D\!\left(X^{\eta+\epsilon}
                                       \setminus\overline{X^{-\epsilon}}\right).
              \qquad}                                               \tag{2}
$$
事实上比值 $d$ 属于 $\mathcal D(X^\eta)$，且与 $\mathcal R(X)$ 对易，后者用 $\alpha(\mathcal R(X))=\mathcal R(X)$。取同心方片
$$
     X^{-\epsilon}\Subset P\Subset X,\qquad
               X^\eta\Subset C\Subset X^{\eta+\epsilon},
$$
再取一只远方片 $W_0$。各半径可按[两孔坐标](../armmotion/product.md#坐标)和[第三片漏读 (9)](third.md#条件只给有界矩形环)选正则值。$d$ 有 $C$ 上的一致有界磁代表。确实在原有界框内取生成乘子有限和的有界强逼近，对真空取二阶极限及格距对角代表，再由[共同开漏片](../cofinal/open.md#一个共同的小开盒)认回物理作用。

在两孔 $P,W_0$ 的乘积表示中，$d$ 为只读 $P$ 及两孔余面 $J$ 的磁乘子。取 $P$ 的一圈控制角仍严格含在 $X$ 内。$d$ 与[只给本圈的秩一投影](../armmotion/product.md#两次局部重抽给出严格正的测试)对易。该投影在每份 $J$ 的磁坐标下投到一枚几乎处处严格正的向量，故 $d$ 对 $P$ 坐标为常数。因而有只用 $J$ 的一致有界磁代表。现在 $C$ 上的代表和 $J$ 上的代表在真律下二阶相同，两者均不读 $W_0$。用 (2) 的[交集结论](third.md#第三片也不列入条件)及该文 (9)，共同向量可由 $C\setminus P$ 单独读出。由[有限格形的磁乘子分解](../cofinal/shape.md#外部或有孔部分的局部磁乘子)在稍大的环内认回作用，即为 (2)。

这给出了局部实现之间的确切支撑关系。边带趋薄时的弱相关本身不保证这些相位有强极限，故这里没有推出全局群平凡。
