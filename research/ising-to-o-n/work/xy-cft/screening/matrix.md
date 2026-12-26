# 任意时空开集中的内矩阵因子

**研究推导，待复核。** 取三维最近邻自由 XY、$\beta_\chi$、任一方差单位磁聚点、同一格距列及自由超滤。用[物理网](../armmotion/boost.md#水平投影与物理网) $\mathcal F$、物理真空生成空间 $\mathcal K=\mathcal K_{\rm loc}$、真空 $\Omega$ 与正能时间平移 $e^{itH}$。本页直接给出 [Ising 的内矩阵条件](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordTest.lean#L64)。不要求被测时空开集有特定形状，不使用平面去缝。

## 结论

对任一非空时空开集 $O$，令 $Y=\mathcal F(O)$。有

* $Y$ 含保单位的无穷 I 型因子，特别是真无穷的。
* 有一列保单位有限矩阵因子 $S_j\subset Y$，对每个 $A\in Y$ 可取 $A_j\in S_j$，范数至多 $\|A\|$，且
  $$
                   A_j\longrightarrow A
                          \quad\text{强星}.                          \tag{1}
  $$
  这列因子无需递增。
* 对任意 $P\subset Q\subset Y'$，有
  $$
   \boxed{\quad
   c(P,Q;Y):=\sup_{\Phi:M_d\to Y}\big[I(\Phi:Q)-I(\Phi:P)\big]
           =\sup_{A\subset Y\ {\rm 矩阵因子}}
                     \big[I(A:Q)-I(A:P)\big].
        \quad}                                                      \tag{2}
  $$
  左端映射均为保单位完全正，右端取保单位有限矩阵因子。故可把[同一读数的增量](../pulserow/opening.md#一条收敛引理)与 [Ising 的 chargeAt](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordTest.lean#L31)相互转换。两个互信息都以同一张有限输出作一端，定义见[有限读数](../modular/matrix.md#有限读数)，从未相减两个无穷量。

由[两孔表示 (1)](../armmotion/product.md#坐标)，$\mathcal K$ 可分。这里磁函数的事件域有可数生成元，故相应的条件积二阶空间可分。$\mathcal K$ 是无穷维的，因非零磁场给出真空以外的向量，而有界局域制备及其空间平移有[远处聚类](../modular/reset.md#真空生成的部分)，有限维酉群的轨道回返与此不相容。

## 在一只小盒中先放入无穷 I 型因子

由平移取一只发展严格含在 $O$ 内的小水平开方片 $B$。在其中依次嵌入开方片 $C\Subset D\Subset B$。记
$$
          M_0=\mathcal R(C),\qquad
          N_0=\mathcal R(\Pi\setminus\overline D)
$$
为物理水平代数。由[正规且忠实的乘积表示](local.md#取掉远框外的相位)的同一证明，
$$
             M_0\bar\otimes N_0 \ \simeq\ M_0\vee N_0
$$
由乘法给出。此处外侧可用全部有界局域压缩生成，证明中的小时间酉留在 $D$ 内，保持 $\mathcal K$。$M_0,N_0$ 及两者的并对真空均循环分离，并的分离用中间一只开盒。故此同构由酉实现。这是冯诺依曼代数标准形式的唯一性，也可在并代数的自然正锥中取忠实真空乘积态的向量 $\xi$，将 $A B'\xi$ 映到 $A\Omega\otimes B'\Omega$，其中 $A\in M_0,B'\in N_0$。该向量分离且循环，两侧稠密，内积由乘积律保持。

在后一表示中 $\mathcal B(\mathcal K)\otimes1$ 在 $N_0'$ 内。由[虚外部的物理包含 (2)](../armmotion/boost.md#水平投影与物理网)及[整个余部](../pulserow/far.md)，$N_0'\subset\mathcal R(B)\subset Y$，即得所需因子。这里不要求正好在 $D$ 的边沿有对偶。

## 将一张有限读数变为内因子

给定 $\Phi:M_d\to Y$，令 $C=[\Phi(e_{ij})]$，写 $C^{1/2}=[v_{ki}]$。则列 $V=(v_{ki})_{k,i}$ 满足
$$
      V^*V=1,\qquad V^*(1_d\otimes e_{ij})V=\Phi(e_{ij}).
$$
把 $V$ 放入 $M_{d^2+d,1}(Y)$ 的末 $d^2$ 行，成为某个酉的首列。具体在首行和末 $d^2$ 行间用酉
$$
            \begin{pmatrix}0&V^*\\ V&1-VV^*\end{pmatrix},
$$
中间 $d-1$ 行用恒等。用该酉共轭 $x\mapsto x\oplus(1_d\otimes x)$，取得保单位星同态 $\pi:M_d\to M_{d^2+d}(Y)$，其 $(1,1)$ 块为 $\Phi$。

由上节无穷 I 型因子，取 $m=d^2+d$ 份等距 $w_i\in Y$，满足 $w_i^*w_j=\delta_{ij}1,\ \sum_i w_iw_i^*=1$。可让 $w_1$ 在任何指定的有限向量表上任意接近一。确实在该因子的可分无穷维空间上让它固定前 $k$ 个基向量，将余下基向量映满无限尾部的一份，其余各份也留无穷维；让 $k$ 增大即可。定义
$$
             \pi_w(x)=\sum_{i,j} w_i\pi(x)_{ij}w_j^*.
$$
这是 $Y$ 内保单位的矩阵因子表示，且 $w_1^*\pi_w(x)w_1=\Phi(x)$。对 $\|x\|\le1,\ T\in Y'$ 有
$$
   \big|\langle u,(\pi_w(x)-\Phi(x))T v\rangle\big|
      \le\|T\|\big(\|(1-w_1)u\|\|v\|+\|u\|\|(1-w_1)v\|\big).           \tag{3}
$$
这是两份向量泛函作差，测试 $T$ 同 $w_1$ 对易。取 $u=v=\Omega$，因 $d$ 固定，矩阵输出同 $Q$ 及 $P$ 的联合态都依范数收敛。由[固定矩阵端的连续性](../modular/contact.md#给定一份矩阵读数)，两份互信息分别收敛。反向每只矩阵因子本身就是可用的完全正读数，故有 (2)。没有说 $\pi_w(e_{ij})$ 强收敛到一般的 $\Phi(e_{ij})$。

## 任意形状的紧内区域

给定非空有界开集 $O_0\Subset O$，置 $M=\mathcal F(O_0)$，$N=Y'$。所需的是
$$
    (A,B)\longmapsto\langle\Omega,AB\Omega\rangle,\qquad A\in M,\ B\in N
                                                                    \tag{4}
$$
在 $M\bar\otimes N$ 上有正规态延拓。这里可以不假定整个乘积表示忠实。为核查一般形状，先将 $O_0$ 装在一张充分大的水平矩形的发展内，用[水平片的发展 (1)](../armmotion/boost.md#水平投影与物理网)。对每个物理能带 $\Pi_l=\mathbf1_{[0,l]}(H)$，由[单侧核展开 (3)](../modular/transport.md#从单次压缩到单位球)及[全尺度压强](../cofinal/bound.md)，
$$
 \Pi_l A\Pi_l=\sum_i f_i(A)D_i,\qquad
       \sum_i\|f_i\|\|D_i\|\le C\exp(C(1+l)^\nu),\qquad \nu<1 ,
$$
$f_i$ 是正规泛函。先在大水平片上限制到物理真空生成空间时，可将限制的核对应的中央投影去掉，在余下中央角上取正规提升，再限制到 $M$。物理空间约化能带投影，不改变估计。

存在 $\delta>0$，当 $|t|\le2\delta$ 时 $\alpha_t(M)\subset Y$，所以与 $N$ 对易。对代数张量 $Z=\sum A_i\otimes B_i$ 考虑
$$
       F_Z(t)=\sum_i\langle\Omega,\alpha_t(A_i) B_i\Omega\rangle .
$$
由正能，先向下半平面延拓，交换次序后向上半平面延拓，两式在所给实区间重合。对 $0<|\Im t|=u\le1$，两侧均有
$$
            |F_Z(t)|\le C\exp(Cu^{-\nu/(1-\nu)})\|Z\|_{\min}.
$$
而且每个非实点的泛函在空间张量积上正规。事实上在两算子之间按单位能量格插入投影，每一格用上面的核展开对 $A$ 侧取正规切片，再以 $N$ 侧的向量泛函读出。第 $j$ 格多付 $e^{-ju}$，故总和在离开实轴后按正规泛函范数收敛。另一侧次序相反也一样。

由[共同复时间的菱形估计](../modular/transport.md#共同复时间)，在零点的某个复邻域内 $|F_Z|\le C'\|Z\|_{\min}$。这一步对每个代数张量先在实区间粘合，再在两个实端点加衰减因子，同实时间对易即够。现在取此邻域内以零为心的一只小圆。沿上下两个开半圆的正规泛函对弧长可积，去掉实轴附近小弧后为范数连续的正规泛函，去掉部分的范数积分由刚才的一致界控制。圆均值给出 (4) 的正规延拓。代数张量平方上的正性来自原来的对易，按有界强星稠密性传给全部空间张量，延拓是态。

## 用同一列矩阵恢复全部读数

将 (4) 的正规态在 $\mathcal K\otimes\mathcal K$ 的空间表示中写成可数个向量态之和，再添可分的标号因子 $\mathcal L$ 写成一个单位向量 $\xi$。由 (4)，
$$
      J:AB\Omega\longmapsto (A\otimes B\otimes1)\xi
$$
在其线性包上保内积，因 $M\Omega$ 稠密，延成从 $\mathcal K$ 出发的等距。故
$$
     j(T)=J^*(T\otimes1\otimes1)J\in N'=Y,\qquad
                            j(A)=A\quad(A\in M) .
$$
取 $\mathcal K$ 上有限秩投影 $P_k\uparrow1$，把 $M_{d_k}=\mathcal B(P_k\mathcal K)$ 嵌入 $\mathcal B(\mathcal K)$ 时在补空间添任一标量态乘单位。复合 $j$ 得 $\Phi_k:M_{d_k}\to Y$。对 $A\in M$，
$$
                   \Phi_k(P_k A P_k)\longrightarrow A
                                      \quad\text{强星}.
$$
确实补空间标量项在任一固定向量上趋零，输入一致有界，等距公式给出收敛。

按 (3) 换成 $Y$ 内矩阵表示 $\pi_k$，令对应的第一份等距强趋于一。维数虽变，(3) 在收缩球内没有维数因子，故 $\pi_k(P_k A P_k)\to A$ 弱成立。对酉 $A\in M$，由收缩弱收敛到酉即强星收敛。一般 $A$ 是有限个酉的线性组合，故同样成立。此处矩阵表示可以对全部 $A$ 取成同一份。

最后用有界开集递增紧内穷竭 $O$。由可加性及 Kaplansky 稠密性，紧内各代数的单位球之并在 $Y$ 的单位球中强星稠密。选可数张稠密表，逐次对更多表项及更多向量取上述精度，再对目标按表逼近，得 (1)。这就给出了[有限读数的共同恢复](../fixed/matrix.md#一次读数可以同时恢复任意有限份试验)与条件信息链所需的内矩阵。若有若干对易的非空开区域，分别选取的矩阵因子之积仍是一只矩阵因子，因为有限矩阵张量积是单代数。
