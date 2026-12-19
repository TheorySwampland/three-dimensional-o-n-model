# 两窗的联合密度与磁化判据

任取零场、铁磁、单位球面自旋的有限图，固定有限 $N\ge2$。记
$$
 C_{ij}=s_i\cdot s_j,\qquad g_{ij}=\langle C_{ij}\rangle,\qquad
 \delta=\max_{i\in A,\ j\in B}g_{ij}
$$
其中 $A,B$ 是两个不交的非空点集。对各点均匀球面概率的乘积，记两窗的边缘密度为 $p_A,p_B$，联合密度为 $p_{AB}$。若两窗共至多 $m$ 个点，接触它们的各边总耦合至多 $D$，则任意 $0<\epsilon<1$ 有
$$
 \boxed{\qquad
 \left\|\frac{p_{AB}}{p_A p_B}-1\right\|_\infty
 \le C(N,m,D,\epsilon)\,\delta^{1-\epsilon}.
 \qquad}                                                               \tag{1}
$$
常数与窗外的图、两窗间的几何都无关。反向 $\delta$ 本身不超过左侧，由单点均匀及 $|C_{ij}|\le1$ 直接积分得到。这里不要求 $N\le4$，也不要求每条边的点积均值对其余耦合单调。

一个后果是，平移不变的零场铁磁图局部极限在空间平均磁化二阶矩为零时必平移遍历。若极限是最近邻格的 Gibbs 态，则还是混合的纯态。论证不必先分类所有遍历分量。对这个定性结论只用下面前两节和紧致性即可。

## 两条边的协方差

有
$$
 \begin{aligned}
 |\operatorname{Cov}(C_{ai},C_{bj})|
 &\le 2\sqrt{g_{ai}g_{bj}g_{aj}g_{bi}}+C_N\delta^2
        &&(a,i\in A,\ b,j\in B),\\
 |\operatorname{Cov}(C_{ab},C_{ij})|
 &\le C_N\delta
        &&(a\in A,\ b\in B,\ \{i,j\}\subset A\text{ 或 }B).
 \end{aligned}                                                        \tag{2}
$$
用[四腿比较](cut.md#两个交叉配对)的 $G=g/N$ 和 $W$，
$$
 \langle C_{ai} C_{bj}\rangle
 =N^2 W_{ai|bj}+N(W_{ab|ij}+W_{aj|bi}).
$$
两只跨窗配对之和不超过
$(\sqrt{G_{ab}G_{ij}}+\sqrt{G_{aj}G_{ib}})^2$。另一方面
$$
 |W_{ai|bj}+W_{aj|bi}-G_{ai}G_{bj}-G_{aj}G_{bi}|
 \le 2\sqrt{G_{ai}G_{bj}G_{aj}G_{bi}} .
$$
各配对非负，给出第一行。第二行的四点中有一窗恰好只含一腿，三个配对各自都由根号和的平方控制，每个平方里的两项均带跨窗因子。这个论证包含点重合的情形。

取 $V=\sum_{a<i\in A}v_{ai} C_{ai}$ 和 $W'=\sum_{b<j\in B}w_{bj}C_{bj}$，系数非负，记系数和分别为 $v,w$。用下标 $s,t$ 表示加权 $e^{sV+tW'}$，$0\le s,t\le1$。由第二行沿直线积分再用 Grönwall，
$$
 \delta_{s,t}\le e^{C_N(sv+tw)}\delta .
$$
把第一行用于 $\partial_s\partial_t\log\langle e^{sV+tW'}\rangle$ 并积分。由两端的指数矩都至多 $e^{v+w}$，得
$$
 \boxed{\quad
  |\langle e^{V+W'}\rangle-\langle e^V\rangle\langle e^{W'}\rangle|
       \le C_N vw e^{C_N(v+w)}\delta .
 \quad}                                                               \tag{3}
$$
(2) 和 (3) 没有 $m,D$ 的限制。

## 独立旋转

记 $\lambda$ 为联合律减去边缘律乘积。令 $\bar\lambda$ 是在两窗分别施以独立 Haar 正交变换后的平均。则以总变差范数计，
$$
 \|\lambda-\bar\lambda\|_{\rm TV}\le C_{N,m,D}\delta .                    \tag{4}
$$
固定单位轴 $e$，给定各点在 $e^\perp$ 的投影，记 $a_x=|s_x\cdot e|$。符号服从耦合 $J_{xy}a_xa_y$ 的零场 Ising。用其 FK 边取样，各簇独立公平给号。对 $x\in A,y\in B$，给定投影时连通概率 $T_{xy}$ 是符号二点，随每个 $a_i$ 递增。给定除 $x$ 之外的投影，$a_x$ 均值至少为 $e^{-2D}$ 乘单点均匀先验均值，这是先给定其余全部自旋再平均的结果。用一维同向函数不等式分别处理 $x,y$ 得
$$
 \mathbb E T_{xy}\le C_{N,D}\mathbb E(a_xa_yT_{xy})
                   =C_{N,D}g_{xy}/N .
$$
当没有簇横跨两窗时，翻转所有接触 $A$ 的簇在两窗上恰为仅对 $A$ 作一次反射。故任一单反射的总变差代价由跨窗连接概率的两倍控制。每个正交变换至多是 $N$ 次反射的复合，可由逐个固定正交基向量得出。三角不等式及边缘乘积的独立旋转不变性给出 (4)。

若固定 $m,D$，沿某列 $\delta\to0$，则 (3) 使两个 Gram 矩阵的极限联合律是独立的，因为这些指数函数的线性张成是分点代数。Gram 矩阵确定正交群轨道，(4) 又消去两窗相对方向的影响。这已证明连续局部试验的定性解耦。

具体地，在平移不变的格点局部极限中，若空间平均自旋二阶矩趋零，逐点非负性给出两固定窗在相对平移大盒平均下的 $\delta$ 趋零。故每个连续局部函数与其远平移的协方差绝对值在同样平均下趋零，得到平移遍历。在最近邻模型上由[遍历与尾平凡](glue.md)知尾平凡且混合。反过来平移遍历与内部对称即给平均磁化为零。这里的混合结论使用了最近邻 Gibbs 条件。

## 从指数矩读出多项式

下面给出 (1) 的定量证明。全程固定 $N,m,D$，设 $0<\delta\ll1$，$L=\log(1/\delta)$，取
$$
 k=\left\lceil\frac{10L}{\log L}\right\rceil,\qquad
 n=\left\lceil\frac{10L}{\log\log L}\right\rceil,\qquad
 R=\frac n{\log L}.
$$
零值用任意趋零的上界代替。记 $c$ 为两窗各自内部的点积所列向量，维数 $d\le m^2$。对任意多重指标 $|\alpha|\le k$，
$$
 \left|\int c^\alpha\,d\bar\lambda\right|\le e^{-L+o(L)} .                \tag{5}
$$
若 $d=0$ 则是总质量结论。否则令 $F(z)=\int \exp(R z\cdot c)\,d\bar\lambda$。在 $[0,1]^d$ 上，由 (3) 其绝对值至多 $e^{-L+o(L)}$，因为 $R=o(L)$。对指数截断至 $n$ 次，余项绝对值至多
$$
 2e^{dR}\frac{(dR)^{n+1}}{(n+1)!}
   \le e^{-10L+o(L)} .
$$
该多项式在单位立方上的上界控制各系数，损失至多 $e^{C_d n}$。例如逐轴在 $0,1/n,\ldots,1$ 作 Lagrange 插值，第 $j$ 个基多项式的系数绝对值和不超过 $2^n n^n/(j!(n-j)!)$，逐轴求和即得。读出 $z^\alpha$ 时再乘 $\alpha!R^{-|\alpha|}\le\max(1,k/R)^k=e^{o(L)}$，得 (5)。

## 配对张量的下界

要把 (5) 转成自旋分量矩，需要在次数增大时控制正交群平均的代价。对 $2r$ 个有序槽，各配对 $\pi$ 对应张量
$$
 (P_\pi)_{i_1\cdots i_{2r}}=\prod_{\{a,b\}\in\pi}{\bf1}_{i_a=i_b}.
$$
在正交群不变张量子空间上有
$$
 \sum_\pi P_\pi P_\pi^{\mathsf T}\succeq (c_N r)^r I,\qquad r\ge1.        \tag{6}
$$
将左端写成 $\mathbb E Z^{\otimes 2r}$，$Z$ 是各元独立标准正态的 $N\times N$ 矩阵，由 Wick 式可见。逐个 $Z$ 作极分解 $Z=UH$，$H\ge0$。与不变张量取二次型时可去掉 $U^{\otimes 2r}$，余下非负。在 $Z$ 离 $2\sqrt r I$ 的算子距离至多 $\sqrt r$ 的事件上，$H^{\otimes 2r}\succeq r^r I$。该事件概率至少 $e^{-C_N r}$，在矩阵中心附近固定小球积分即可。

现对任一长度至多 $k$ 的点表，考虑相应自旋张量对 $\bar\lambda$ 的积分 $T$。任一窗腿数为奇时 $T=0$。设两窗腿数为 $2r,2s$，空窗取标量一。用 (6) 在两窗分别作用，$T$ 对两组配对的收缩均由 (5) 控制，点重合的因子可取一。配对数至多为 $(2r)^r(2s)^s$。从而
$$
 \|T\|_2\le C_N^{r+s} e^{-L+o(L)}=e^{-L+o(L)}.
$$
由 (4) 回到 $\lambda$，每个自旋分量单项式的积分仍满足这个界。

## 回到密度

以乘积球面概率为参考测度。给定窗外全部自旋，窗内条件密度为 $e^P/Z$，$P$ 次数至多二且 $|P|\le D$。同样的结论适用于边缘律乘积，放宽到 $2D$。所以 $\lambda$ 的密度 $f$ 可由总次数至多 $k$ 的多项式在一致范数下逼近至 $e^{-5L+o(L)}$，只须截断指数到 $\lfloor k/2\rfloor$ 并按外部数据平均。

将 $f$ 正交投影到次数至多 $k$ 的多项式空间。该空间的维数至多 $(k+1)^{Nm}$，其再生核的对角值由逐点旋转不变性恒等于维数，故投影从 $L^2$ 到一致范数的代价至多是维数的平方根。该投影的余项仍是一致的 $e^{-5L+o(L)}$。为估计投影本身，用各球面齐次调和多项式正交基的乘积。次数 $j$、二阶范数一的实球谐可写成无迹对称张量 $B$ 与 $s^{\otimes j}$ 的收缩，满足
$$
 1=\frac{j!\,\|B\|_2^2}{N(N+2)\cdots(N+2j-2)} ,
$$
由球面偶矩的配对公式及无迹即得。故每个基函数的单项式系数绝对值和至多 $C_N^k$。与 $\lambda$ 积分得每个系数都至多 $e^{-L+o(L)}$，维数界和投影范数界给 $\|f\|_\infty\le e^{-L+o(L)}$。最后 $p_A,p_B\ge e^{-2D}$，即得 (1)。��同不等式对局部弱极限可先在矩形事件上取极限，再由连续密度得到逐点形式。

这里的 $\epsilon$ 损失只用于从实指数矩恢复联合密度。对 (2) 的能量读数和 (3) 的铁磁局部权，没有该损失。估计不控制 $m,D$ 随分离距离一起增大时的常数。
