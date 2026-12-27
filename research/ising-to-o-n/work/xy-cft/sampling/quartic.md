# 切向转动的平方给四阶 Casimir

**固定共形聚点上的推导，待复核。** 接[切向转动](../rayleigh/direction.md)、[两种缺陷](../rayleigh/defect.md)和[一次球谐给出的定量下界](../rayleigh/bound.md)。在保球临界项上，切向误差的普通零频平方是一枚全群四次中心元的矩阵元。结合纵向误差，得到有严格正下界的对称算子。最后给出在局部外微分上的一个值域条件。未预设无界中心元能与最小范数投影交换。

## 记号

在[保球约定](../rayleigh/cartan.md#保球子群的四个分量)中，令 $K=SO(3)$，取轴转动 $M_i$、推进 $B_i$、横向 $L_0=-D$、$L_i=C_i$。令
$$
       b^2=\sum_i B_i^2,\qquad l^2=\sum_i L_i^2,\qquad
       E=\sum_i B_i L_i,\qquad
       C=b^2+L_0^2-l^2-\sum_i M_i^2 .
$$
这里及以下空间指标从一到三。$C$ 是[全群二次 Casimir](../modulus/casimir.md#记号和结论)，因为原图平移和特殊共形分别为 $B_i+L_i$ 和 $L_i-B_i$。

记 $P=L_0+L_3$ 是[赤道平图](../rayleigh/endpoint.md#检测常数等于一枚赤道值)的法向平移，$\Theta$ 是该图的法向反射。用[普通零频](../screening/zero.md#正平方)写
$$
                   [a]=P^2 a,\qquad
                  ([a],[b])=Q(P^2a,P^2 b).
$$
方括号取在零范数商后的实 Hilbert 空间中。输入为原球图中严格内支的光滑居中偶读数，及其反射、有限和及所需运动导数，满足[两种缺陷的条件](../rayleigh/defect.md#结论)。例如可用光滑有限表并作紧旋转平均。每次只要求所列的二阶积分存在，未假设其上界随表长至多为多项式。

用 $g(\gamma)$ 表相对四形式的[三次标量输入](../rayleigh/direction.md#外微分的两个来源)。对 $K$ 标量 $v$ 定义相对三形式 $\pi_v$。按该处的 $u,\beta_{ij}$ 记号，
$$
                   u=L_0v,\qquad
         \beta_{ij}=\tfrac14(L_iL_j+L_jL_i)v .
$$
未列分量取零，先取两枚推进的槽用三维体积对偶。写
$$
                             Rv=g(d\pi_v).
$$
$Rv$ 本身是 $K$ 标量。若 $v$ 支在正侧，$\pi_v$ 与 $Rv$ 均支在正侧。$\Theta$ 与 $B_i,M_i$ 交换且反转全部 $L_a$，所以 $R$ 与 $\Theta$ 交换。

## 横向平方

若 $u,v$ 均为 $K$ 标量，且在原图的空间反射下也保持不变，则
$$
 \boxed{\qquad
         9([L_1u],[L_1v])=([u],[(R-C)v]).
          \qquad}                                                  \tag{1}
$$
先取 $i=1,2$。令 $N_i$ 是送 $e_3$ 至 $e_i$ 的转动；$T_i=B_i-N_i$ 是切向平移。由[方向微分 (1)](../rayleigh/direction.md#极点变化)，取测试 $P^2 L_i v$，得
$$
     3([L_i u],[L_i v])
                        =Q(PN_i P^2 L_i v,P^2u).
$$
等式用在反射后的球外紧支读数上也成立。可直接将 $\Theta$ 移给测试，$P$ 和 $L_i$ 都反号，$N_i$ 与 $\Theta$ 交换。用
$[N_i,P]=L_i,\ [L_i,P]=T_i,\ N_i L_i v=-L_3 v$，右侧为
$$
                        ([u],[(-P L_3+2 L_i^2)v]),
$$
因 $T_i$ 与 $P$ 交换，所留切向全导数被 $Q$ 消去。

两个 $i$ 所得左边相等。平均后乘三，右端第二槽为
$$
                      [(-3L_0L_3+3l^2-6L_3^2)v] .
$$
对 $K$ 标量 $v$，有 $[B_3 v]=-[v]$、$[b^2v]=3[v]$，依次用[伸缩归一和向量收缩 (3)](../rayleigh/direction.md#外微分的两个来源)，向量取 $(B_i v)_i$。又 $[L_0,L_3]=-B_3$。故上式加 $[Cv]$ 后成为
$$
              [((L_0-3L_3)L_0+2(l^2-3L_3^2))v].
$$
这正是[外微分的两项 (5)](../rayleigh/direction.md#外微分的两个来源)对 $\pi_v$ 给的 $[Rv]$，证得 (1)。整个计算没有先投影到外微分的正交补。

## 四阶中心元

取五维 Lorentz 空间，标架指标为 $0,1,2,3,4$，负向为 $0$。把 $\mathfrak{so}(4,1)$ 同二向量认同，以 $J_{ab}=-J_{ba}$ 表相应的基。可取 $J_{0i}=B_i$、$J_{04}=L_0$，$J_{i4}$ 取与 $L_i$ 相符的一致号，其余是空间转动。比如二向量 $e_a\wedge e_b$ 在 $z$ 上取
$\langle e_b,z\rangle e_a-\langle e_a,z\rangle e_b$，则正有上述两个推进式且 $J_{i4}=L_i$。定义
$$
        W_a=\tfrac18\sum_{b,c,d,e}\epsilon_{abcde}J^{bc}J^{de},
        \qquad \mathcal W=-W_0^2+\sum_{a=1}^4 W_a^2 .
$$
指标按 Lorentz 度量升降。有效的二因子指标互异，因而对易。外积、体积对偶和包络代数乘法都与群作用相容，故 $W$ 按向量变换，$\mathcal W$ 在中心。

在 $K$ 标量上，
$$
 \boxed{\begin{aligned}
        \mathcal W v&=\sum_{i=1}^3
                      \left(\sum_{j,k}\epsilon_{ijk}B_jL_k\right)^2 v,\\
         2Rv&=2Cv+\mathcal W v+(3-b^2)l^2v .
 \end{aligned}}                                                      \tag{2}
$$
事实上 $W_0,W_4$ 每项都含一枚可移至最右的空间转动，故杀掉 $v$。对 $1\le i\le 3$，$W_i$ 是 $B\times L$ 的相应分量及一项 $M_iL_0$，各自至多差一个正负号。后一项对 $v$ 为零，对 $(B\times L)_i v$ 也为零，因向量的第 $i$ 分量沿轴 $i$ 转动不变。这给 (2) 首式。

用 $[B_i,L_j]=\delta_{ij}L_0$ 和 $[L_0,L_i]=-B_i$ 展开得到
$$
  \begin{aligned}
    \mathcal W v
       &=\left(\sum_{ij}
                      (B_iL_jB_iL_j-B_iL_jB_jL_i)\right)v\\
       &=\left(b^2 l^2-\sum_{ij}B_iB_jL_jL_i
                                    +2 E L_0-2b^2\right)v .
  \end{aligned}
$$
另由[三形式外微分的完整公式](../operator/dual.md#两个方程)有
$$
         2Rv=\left(2L_0^2+2E L_0+l^2-\sum_{ij}B_iB_jL_jL_i\right)v .
$$
这里 $[L_i,L_j]v=0$，因括号为空间转动。两式比较得 (2) 次式。

由于 $l^2v$ 仍为 $K$ 标量，$[(3-b^2)l^2v]=0$。因此
$$
 \boxed{\quad 18([L_1u],[L_1v])=([u],[\mathcal W v]).\quad}       \tag{3}
$$
这是双线性公式。对 $K$ 标量的零范数类，横向转动在商上良定义，因为令 $u=v$ 即得零。$C$ 和 $\mathcal W$ 也在相应光滑类的商上良定义且对称。确实 $C$ 与全部群运动和 $P$ 交换，移槽不改号，故
$([Cu],[v])=([u],[Cv])$；同理可用 $\mathcal W$ 的定义，或用 (3)。若 $[v]=0$，在对称式中用 $Cv$ 或 $\mathcal W v$ 作另一槽，便得相应输出为零。

置
$$
               \mathcal A=C^2+\tfrac1{18}\mathcal W .
$$
用正侧标量 $v$ 形成 $V=v+\Theta v$。则由[零频定量下界 (1)](../rayleigh/bound.md#结论)有绝对的 $c>0$，使
$$
   \boxed{\quad
    c\|[V]\|^2\le\|[CV]\|^2+\|[L_1V]\|^2
                   =([V],[\mathcal A V]).
         \quad}                                                     \tag{4}
$$
因而 $\|[\mathcal A V]\|\ge c\|[V]\|$，这只在给定的光滑定义域使用。$\mathcal A$ 是全群作用上的同一中心元，保留严格内支。式 (4) 使用的范数在真正的概率空间上取，未代换成反射商的范数。

## 回到外微分

令 $T$ 作用于李代数余链，取 $\mathfrak g$ 的固定基 $X_a$ 和在 $C$ 所定不变双线性型下的对偶基 $X^a$，使 $C=\sum_a X_a X^a$。置
$$
                T=\sum_a X_a\iota_{X^a},
           \qquad dT+Td=C .
                                                                    \tag{5}
$$
这里 $X_a$ 只作用在真场系数上，$\iota$ 插在首槽。为证 (5)，$[d,\iota_Y]_+$ 给 $Y$ 在系数上的导数减去各输入换成 $[Y,X]$ 的和。将 $d$ 移过左边的 $X_a$ 时，在每个输入 $X$ 上另有 $[X,X_a]$ 及插入 $X^a$。因
$\sum_a[X,X_a]\otimes X^a=-\sum_a X_a\otimes[X,X^a]$，此项正好消去输入上的括号。$T$ 保持相对性，因它与共同紧转动交换，而且另一枚垂直内乘可反对易移过各项。

对相对四形式 $\gamma$，设 $v=g(\gamma)$。由 (2) 甚至在逐值层面有
$$
         \mathcal W v= g(d(2\pi_v-\pi'_v))-2Cv ,
$$
其中 $\pi'_v$ 只有空间矩阵 $\beta_{ij}=\delta_{ij}l^2v$，其外微分的标量输入为 $(3-b^2)l^2v$。故有
$$
 \boxed{\begin{aligned}
       \mathcal A v&=g(d\zeta)+e,\\
       \zeta&=\tfrac1{18}(2\pi_v-\pi'_v)
                            +(C-\tfrac19)T\gamma,\\
       e&=g((C-\tfrac19)T d\gamma).
 \end{aligned}}                                                      \tag{6}
$$
常数用 $C$ 作用在系数上与 $g,d,T$ 均交换。各项只取固定次微分，不改支撑。

令 $\mathcal S$ 为 $[g(d\pi)+\Theta g(d\pi)]$ 的实线性空间，$\pi$ 取严格正侧内支相对三形式，有所需的光滑性、内部及空间对称性。可在全体阶数均可取时使用这一空间。由 (6) 有 $\mathcal A\mathcal S\subset\mathcal S$。对正侧 $\gamma$ 有
$$
 \boxed{\quad
 c\,\operatorname{dist}([V],\mathcal S)
       \le\operatorname{dist}([\mathcal A V],\mathcal A\mathcal S)
       \le \|[e+\Theta e]\|+
            \operatorname{dist}([g(d\zeta)+\Theta g(d\zeta)],
                                                  \mathcal A\mathcal S).
       \quad}                                                       \tag{7}
$$
第一步直接对 $V$ 扣任意一枚代表后应用 (4)，第二步用 (6)。具体取有限表的 $\gamma$ 时，$e$ 继承指数小的弱矩和固定阶运动导数界，来自[原四形式的上盖 (1)](../rayleigh/cartan.md#读数和支撑)。该事实本身没有给 (7) 的二阶零频界。

另一方面，[外点检测 (5)](../screening/zero.md#保球端项)在扣任意 $d\pi$ 后不变，因为
$J((d\pi)(\xi))=0$，见[李代数边界 (4)](../weakform/tetrahedron.md#读数和转移公式)及[球外极点 (8)–(9)](../rayleigh/endpoint.md#检测常数等于一枚赤道值)。用反射正平方的 Cauchy 及普通正平方比反射平方大，得
$$
            \operatorname{dist}([V],\mathcal S)
                           \ge c' |J(\gamma(\xi))| .                \tag{8}
$$
此处取固定的单位三次态。反射对合在普通零频上保范数，对任一正侧输入 $a$，
$\|[a+\Theta a]\|^2=2\|[a]\|^2+2Q(\Theta P^2a,P^2a)$，足用。

因此在 (7) 中只要误差项的普通零频范数趋零，且第二个距离趋零，即排除所测漂移。后者的一个充分条件是 $\mathcal A\mathcal S$ 在 $\mathcal S$ 中稠密。若允许在 $\mathcal S$ 的闭包里用正自伴扩张求逆，只能得到该扩张的解。还需光滑内支的图范数逼近才能用于 (7)。本页没有证明这项稠密性，也未用双线性式 (1) 直接对最小代表求导。
