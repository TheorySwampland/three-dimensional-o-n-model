# 闭四形式与线性漂移

**固定共形聚点上的推导，待复核。** 采用[Casimir 势](../modulus/casimir.md#记号和结论)的光滑真场报告 $T$、字母律 $q=q_T$ 与闭合改字根 $h\in\mathcal S_p(q)$，$p>1$。本页将维三标量读数写为一份快速局部化的闭四形式的配对。在有限字母表上，一切严格闭合的有限柱四形式均给零。把无限体积的闭形式逼近到所需精度仍待证。

## 字母微分

各格 $i$ 有一份概率单纯形，非参考字母 $c$ 的概率作坐标 $T_{i,c}$。有限字母测试经逐格独立平均 $\mathcal U$ 后是各格分别仿射的函数。对它取外微分有
$$
              d\mathcal U F
                   =\sum_{i,c}\mathcal U(\nabla_{i,c}F)\,dT_{i,c}.
$$
用此复形的张量积约定，一格一次微分后不再含该格的坐标，同格两次微分为零。把 $T$ 换回真场报告，并以共形生成元代入 $dT$，此式也是相应的真场导数。

对互异有序格列 $I=(i_1,\dots,i_l)$ 和字母列 $\mathbf c$，写
$$
 \begin{aligned}
 h_{I,\mathbf c}
      &=\nabla_{i_l,c_l}\dots\nabla_{i_2,c_2}\tau_{i_1}h_{c_1},\\
 \omega_I
      &=\sum_{\mathbf c}\mathcal U h_{I,\mathbf c}\,
                   dT_{i_1,c_1}\wedge\dots\wedge dT_{i_l,c_l}.
 \end{aligned}
$$
闭路条件使第一行在同时置换位置和字母时不变，故 $\omega_I$ 交错。有重位时置 $\omega_I=0$。有
$$
                        d\omega_I=\sum_j\omega_{j,I}.                \tag{1}
$$
固定总位数时，作固定次数改字的代价由单字条件概率下界控制。以 $i_1$ 为心作层展开，凡未盖住 $I$ 的层消失，故以 $\operatorname{diam}I$ 计有任意多项式衰减。将生成元代入时只多付位置多项式，在任一略低的 $L^s$ 中成立。这也给 (1) 两边各阶所需的绝对收敛和导数换序，见[有限改写与光滑性](../modulus/casimir.md#有限改写与光滑性)。

对四点 $I$ 取 $c(I)$ 为定向四面体 $[i_1,i_2,i_3,i_4]$ 落在 $Q=[-1/2,1/2]^3$ 中的带号体积。令 $\delta$ 为交错删点和，删首点取正号。则
$$
 \delta c=0,\qquad
 \sum_{a\in\mathbb Z^3} c(I+a)
             =\tfrac16\det(i_2-i_1,i_3-i_1,i_4-i_1).
$$
前式为四维单形到三维空间的仿射映射上对体积形式用 Stokes，再逼近立方窗。退化四面体给零。置
$$
         \alpha_h=\frac1{4!}\sum_{I\in(\mathbb Z^3)^4}
                                    c(I)\omega_I,\qquad
                d\alpha_h=\frac1{5!}\sum_I(\delta c)(I)\omega_I=0. \tag{2}
$$
四点中若有远点而 $c(I)\ne0$，直径也须同比大。故 $\alpha_h$ 关于原点有全部多项式层权。仅截四点在半径 $R$ 内时，(2) 的五点和中全内项仍消，留下四内一外的项。它们有同样快速的小尾。若 $h$ 有指数层尾，这些尾可取指数小。

## 读数和转移公式

取能量三标量初级态 $Z$，写 $J(F)=\langle Z,j_3(F)\rangle$。记 $H$ 为[Casimir 势 (4)](../modulus/casimir.md#得到真正的势)。则
$$
         \boxed{\qquad JH=3J\big(\alpha_h(D,P_1,P_2,P_3)\big).\qquad} \tag{3}
$$
在[线性漂移 (5)](../modulus/driftindex.md#正负号和实际系数)中，右端除以三就是 $-\langle Z,z\rangle/\log b$。无须假定 $h$ 有普通局部势。

记 $\eta=\omega_{(0)}$，$B_0=\frac12\sum_i P_i\wedge K_i$。由
$JP_i=JM_{ij}=0$、$JD=3J$、$[P_i,K_i]=-2D$ 及[单点公式 (6)](../modulus/driftindex.md#只用一枚位置导数的等式)，
$$
                   JH=3J\eta(D)-\tfrac12\sum_i JK_i\eta(P_i)
                          =J(d\eta)(B_0).
$$
最后一步用 $d\eta(X,Y)=X\eta(Y)-Y\eta(X)-\eta([X,Y])$。

在平移、旋转及伸缩生成的子代数 $\mathfrak p$ 上取特征 $\chi(D)=3$，其余为零。链边界 $\partial_\chi$ 由
$$
       \partial_\chi(X\wedge U)
             =\chi(X)U-\operatorname{ad}_X U-X\wedge\partial_\chi U,
                      \qquad \partial_\chi 1=0
$$
给出，则 $J(d\omega)(V)=J\omega(\partial_\chi V)$，$V$ 只含 $\mathfrak p$。对含 $r$ 个平移因子、其余为旋转或伸缩的 $U$，
$$
                \partial_\chi(D\wedge U)
                       =(3-r)U-D\wedge\partial_\chi U.              \tag{4}
$$
以下用 $P_x=\sum_i x_iP_i$。取
$$
 \begin{aligned}
  D_x&=\operatorname{Ad}_{\exp P_x}D=D-P_x,\\
  B_x&=\operatorname{Ad}_{\exp P_x}B_0
        = B_0+\sum_i P_i\wedge
                       \left(-x_iD+\sum_jx_jM_{ji}\right),\\
  A&=d_x B_x .
 \end{aligned}
$$
确实 $[P_l,M_{ji}]=\delta_{li}P_j-\delta_{lj}P_i$，故第二行的一次项与所有平移对易。$A$ 是常值的一形式，取值在 $\bigwedge^2\mathfrak p$，且 $\partial_\chi A=0$。后一点中 $-P_x\wedge D$ 给 $2P_x$，旋转项给 $-2P_x$。

以定向单形为积分域，设
$$
 \begin{aligned}
   u_1(i)&=B_i,\\
   u_2(i,j)&=\tfrac12\int_{[i,j]}D_x\wedge A,\\
   u_3(i,j,k)&=\tfrac12\int_{[i,j,k]}D_x\wedge d_xD_x\wedge A .
 \end{aligned}
$$
这里同时作位置形式的外积和李代数链的外积，两份因子各按原顺序排放。它们按共同平移协变，且
$$
            \partial_\chi u_2=\delta u_1,\qquad
            \partial_\chi u_3=\delta u_2,\qquad
            (\delta u_3)(I)=\tfrac12\det(i_2-i_1,i_3-i_1,i_4-i_1)
                                   \,D\wedge P_1\wedge P_2\wedge P_3.
                                                                    \tag{5}
$$
前两式由 (4) 分别在 $r=1,2$ 得到，因 $\partial_\chi A=\partial_\chi(d_xD_x\wedge A)=0$，且 $A$ 对平移不变。最后一式中
$\frac12d_xD_x\wedge d_xD_x\wedge A$ 只剩 $A$ 的 $-P_{dx}\wedge D$ 项，等于
$3\,dx_1\wedge dx_2\wedge dx_3\otimes D\wedge P_1\wedge P_2\wedge P_3$。

对位置协变的链 $u$ 定义锚定和
$$
              [\omega,u]_l=
                 \frac1{l!}\sum_{I:\ |I|=l,\ i_1=0}
                                  J\omega_I(u(I)).
$$
对 $d\omega$ 用相同约定。由 (1)，
$[d\omega,u]_l=[\omega,\delta u]_{l+1}$。事实上右侧每个删点项经重排把该点置于最前，再共同平移把余列的第一点置零，$J$ 在共同平移下不变。每项给同一个和，恰消阶乘的比。于是
$$
      JH=[d\omega,u_1]_1=[\omega,\delta u_1]_2
        =[d\omega,u_2]_2=[\omega,\delta u_2]_3
        =[d\omega,u_3]_3=[\omega,\delta u_3]_4 .
$$
在 $\alpha_h$ 中将每列平移到首点为零。$D$ 的平移修正与三个 $P_i$ 外积为零，故只需对 $c$ 作平移求和。与 (5) 比较即为 (3)。

## 有限闭形式的充分条件

一格的复形是仿射函数到常系数一形式，核为常数，映射为满射。故有限多格的张量积在正次数无上同调。对一切有限闭四形式 $\alpha=d\beta$，
$$
       J\alpha(D,P_1,P_2,P_3)
          =J\beta\big(\partial_\chi(D\wedge P_1\wedge P_2\wedge P_3)\big)
          =0
$$
由 (4) 在 $r=3$ 给出。

截 $\alpha_h$ 至半径 $R$，只留四点全在内的项，并把各系数截成该盒以内的字母柱，写成 $\alpha_R$。可固定首点在距离原点 $R/4$ 内时保留以它为中心到半径 $R/2$ 的层，其余丢弃，再对四个点的顺序交错化。等价地，形式上的每个有序槽系数按外积符号统一后取平均。由 (1) 的层估计，系数误差在按四点和字母取 $\ell^1$、按其余字母取 $L^p(q)$ 的范数中小于任意负幂，$d\alpha_R$ 在五点同类范数中也如此。求导仅多付层体积，指数层尾时可取指数精度。

于是若某个 $1<s<p$ 下的有限复形有
$$
            \operatorname{dist}_{\ell^1 L^s(q)}
                         (\alpha_R,\ker d_4)=o(R^{-4}),             \tag{6}
$$
则 $JH=0$。确实在盒内，代入四个生成元付 $O(1+R)$ 及一次可任取的小降矩，读 $J$ 再付 $O((1+R)^3)$。对全尾按层用同一估计即可。(6) 只要求这一族近闭形式能逼近到有限闭形式，不需要其原形式的范数界。固定盒有限维精确性本身未给 (6) 的维数依赖。
