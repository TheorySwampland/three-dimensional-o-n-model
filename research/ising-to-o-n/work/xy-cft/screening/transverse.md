# 一个横向反对称方程

**S67，固定共形聚点上的条件推导，待复核。** 用[十个速度](velocity.md)和[保球分次](../rayleigh/cartan.md#保球子群的四个分量)。要在保球三次消去南极测试，足以将球面积分写成一个反对称张量的横向散度。任何满足十速度连续界的一形式提升都自动产生这样的张量。还没有解出带实矩控制的方程。

## 方程

使用[南极四分量](exterior.md#球外积分) $\mathcal J_a$ 及 $L_a$，$0\le a\le3$。令 $V$ 为 $H$ 的四维标准模。取真场实读数的线性泛函 $Q$，值在 $\Lambda^2 V$，用 $Q_{ab}=-Q_{ba}$ 表坐标。只需在严格内球的光滑读数上，常数可依赖球壁余隙。考虑
$$
   \boxed{\qquad
     Q_{ab}(X F)
        =\sum_c\{X_{ac}Q_{cb}(F)+X_{bc}Q_{ac}(F)\}
                   \quad(X\in\mathfrak h),\qquad
     \sum_b Q_{ab}(L_b F)=\mathcal J_a(F).
     \qquad}                                                        \tag{1}
$$
这两个分量均用标准**向量**指标，第二式不再乘 Lorentz 度量的号。

令 $\gamma$ 为相对四形式，$f_0=-\gamma(B_1,B_2,B_3,L_0)$，$f_i=\gamma(B_1,B_2,B_3,L_i)$，$g=f_0-\sum_i B_i f_i$。若 (1) 成立，则
$$
    \boxed{\quad
          \ell(g)=-\frac12 \sum_{a,b}
               Q_{ab}\big((d\gamma)(B_1,B_2,B_3,L_a,L_b)\big),
                 \qquad \ell(F)=Q_{\rm plane}(PW,P^2F).
           \quad}                                                    \tag{2}
$$
这里 $Q_{\rm plane}$ 是[平移与伸缩的零频](zero.md#定义和积分)，与本页的张量 $Q$ 区分。只需 (1) 对 $\gamma$ 系数的相应测试成立。用 $g$ 旋转不变及 $\mathcal J_0 B_i=\mathcal J_i$ 有
$$
       \ell(g)=-\sum_a \mathcal J_a\big(\gamma(B_1,B_2,B_3,L_a)\big).
$$
外微分中三枚推进和两枚横向的取值为 $d_H\gamma_2+d_M\gamma_3$。对 $d_H\gamma_2$ 按 $a,b$ 与 $Q$ 配对，(1) 第一式的两项恰与推进对横向槽作括号的两项抵消。推进之间的括号给相对性消掉的转动项。余下的 $d_M\gamma_3$ 按顺序给
$$
    -L_a\gamma(B_1,B_2,B_3,L_b)+L_b\gamma(B_1,B_2,B_3,L_a).
$$
按反对称性和 (1) 第二式即得 (2)。

因此在[实际四形式 (1)、(2)](../rayleigh/cartan.md#相对四形式)的系数上，只要有 (1)，且对每个所用的 $d\gamma$ 分量能以某个 $u>1$ 的实矩及有限次运动导数控制 $Q$，便有 $J(H_{\rm Cas})=0$。这里 $u$ 须在真实小量可用的范围内。确实此时 (2) 为指数小量，而由[南极值 (5)](zero.md#保球端项)及[原四形式上的取值 (9)](../rayleigh/endpoint.md#在原四形式上的取值)，有
$$
               \ell(g)=-\frac\pi3 J(H_{\rm Cas})+O(e^{-cN}).
$$
也允许 $Q$ 随 $N$ 改变，若所列测试上 (1) 的每份标量等式只差 $o(1)$，且 $Q(d\gamma)$ 仍为 $o(1)$，同样成立。

## 由速度提升得到反对称张量

假定[一形式提升 (1)](velocity.md#条件和结论)成立，且对每个较小内球和某个 $1<u<\infty$ 有
$$
              |\widehat{\mathcal J}_a(A)|
                   \le C\sum_{X\in\mathcal X}\|A(X)\|_u .
$$
用[速度表的分量 (5)](velocity.md#横向和强制一个二次项)，分解
$$
          w_a(F)=S_a(F)+\sum_b T_{ab}(F)L_b,\qquad
                            S_a(F)\in\mathfrak h .
$$
则
$$
                        Q_{ab}=T_{ab}-T_{ba}                         \tag{3}
$$
满足 (1)。第一式由 $[X,L_b]=\sum_c X_{cb}L_c$ 直接得到。为核对第二式，将 $\mathcal J_a(F)$ 的十个微分方向分开，取 $\mathfrak h$ 的固定基 $Y_i$，得
$$
        \mathcal J_a(F)=\sum_b T_{ab}(L_b F)
                          +\sum_i S_a(Y_i F)^{Y_i}.
$$
用等变律展开第二项。$\sum_i[Y_i,S_a]^{Y_i}$ 为伴随迹的负值，因所用李代数为半单而为零。其它项为
$\sum_{i,b}(Y_i)_{ab} S_b(F)^{Y_i}=\sum_b(S_b(F))_{ab}$。
而 (5) 第二行在 $L_a$ 上的分量是
$$
     \sum_b T_{ba}(L_b F)
                  =\sum_b [L_b,S_b(F)]^{L_a}
                  =-\sum_b(S_b(F))_{ab}.
$$
相加得证。这里没有反向构造全部一形式上的提升，(2) 已足以直接使用 $Q$。

## 不可省去的内部读数

即使只求 (1)，仍不能用球外预测的有限矩控制。事实上对 $a=0$ 用 $L_i=B_i+K_i$，由 $Q_{0i}(B_i F)=Q_{ii}(F)+Q_{00}(F)=0$ 得到
$$
                  \mathcal J_0(F)=\sum_i Q_{0i}(K_i F).              \tag{4}
$$
故在[高带试验](velocity.md#高带试验)的固定 $F$ 上必有
$$
             \sum_i Q_{0i}(U_s K_i F)=8\pi s^2+o(s^2)
                                       \quad(s\downarrow0),          \tag{5}
$$
而这三枚读数中每一枚向外的预测都为 $O(s^{2+\eta})$，$\eta>0$。特别不可能只靠球外点 $Z$ 的有限次光滑导数来给出 $Q$。对于固定紧外区的点态，留出一条内外间隙后，各次导数都可由外部球面芽上的有限阶实矩代表。这最后一步用[球外点态换元](../rayleigh/cartan.md#球外点态的记号)。
