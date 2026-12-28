# 原格自旋与正向键流的三个读数

**研究推导，待复核。** 三维零场最近邻铁磁 XY，取自由磁化率阈值 $\beta_\chi$ 的无限体积自由态，期望记为 $E$。取[非零全格距极限 W](../xy-cft/normalization.md#只需要哪一种唯一性)，按每个实分量二点系数一选磁单位 $z(a)$。从模型出发时用 [X1462](../xy-cft/uniqueness.md#结论) 取得 W。以下 $\Delta,C_T,C_J$ 均取自这一份场，按 [X627 式 (1)](../xy-cft/oddgain/fixed.md) 的 Ward 单位，
$$
 \frac12<\Delta<\frac34,\qquad
 C_T=\frac{9\Delta^2}{64\pi^2 B}>0,\qquad
 C_J=\frac{1}{16\pi^2 B_J}>0 .
$$

下列测量只用原格二、四自旋期望。式 (1)–(3) 和取 $R=\lfloor\sqrt n\rfloor$ 的式 (6) 可直接使用，无须知道 $z,B,B_J$ 或某个固定宽度的投影是否非零。所有整数距离都沿整列取极限。

## 自旋和角流

写 $q(x)=E[s_0^1s_x^1]=E[s_0\cdot s_x]/2$，$q_n=q(ne_1)$。由[磁二点 (4)](../xy-cft/normalization.md#标度和指数)，$z(1/r)^2q(x)=1+o(1)$、$z(1/r)^2q(2x)=2^{-2\Delta}+o(1)$，其中 $r=|x|\to\infty$，误差对方向一致。因此 $q(x),q(2x)$ 最终严格正，且
$$
 \boxed{\quad \Delta(x)=\frac{\log(q(x)/q(2x))}{2\log 2}
            \longrightarrow\Delta .\quad}                            \tag{1}
$$
记 $\Delta_n=\Delta(ne_1)$。这里两个自旋期望共用格距 $1/r$，未取纯幂振幅的极限。

正向键取 $j_i(x)=\beta_\chi(s_x^1s_{x+e_i}^2-s_x^2s_{x+e_i}^1)$。按[原格角流的互离核](../xy-cft/oddgain/current.md#结论)与[实格距和真角流的单位 (1)、(3)](noether.md)，令 $I_x=I-2xx^t/|x|^2$，有
$$
 |x|^4 E[j_i(0)j_k(x)]=C_J(I_x)_{ik}+o(1).
$$
误差同样对方向一致。键首和键中点的位移差有界，缩放后不改互离核。取迹或固定一根测量轴，得
$$
 \boxed{\begin{aligned}
 |x|^4\sum_{i=1}^3 E[j_i(0)j_i(x)] &\longrightarrow C_J,\\
 n^4 E[j_1(0)j_1(ne_3)] &\longrightarrow C_J,\\
 -n^4 E[j_3(0)j_3(ne_3)] &\longrightarrow C_J .
 \end{aligned}}                                                     \tag{2}
$$
第一行用 $\operatorname{tr} I_x=1$。三行左侧最终均严格正。

还可约去 $\beta_\chi$。令 $H_n=E[j_1(0)s_{ne_1}^1s_{-ne_1}^2]$。在[流的三点式 (1)、(3)](../ising-iii/internal.md#自旋一的下界与双磁模板)中取 $z=0,\ x=e_1,\ y=-e_1$。分子向量为 $2e_1$，除以磁二点 $2^{-2\Delta}$ 后总几何因子为四。于是
$$
 \frac{n^2 H_n}{q_{2n}}\longrightarrow-\frac1\pi,\qquad
 \boxed{\quad
 \frac{q_{2n}^2\,E[j_1(0)j_1(ne_3)]}{\pi^2 H_n^2}
                   \longrightarrow C_J .\quad}                       \tag{3}
$$
$H_n$ 最终严格负。比值中的每根键可一律改用 $\sin(\theta_{x+e_1}-\theta_x)$。也可同时把 $q_{2n}$ 改成点积期望，把 $H_n$ 的两枚远自旋改成按原次序取的行列式，两者各乘二。以上均为互异键的普通乘积，不含同键源导数的接触项。

## 应力的两种极化

取
$$
 A_D=\operatorname{diag}(1,-1,0),\qquad
 A_F=(e_1e_2^t+e_2e_1^t)/2,\qquad
 v_D=e_1,\quad v_F=e_1+e_2 .
$$
写 $T(A)=A:T$，$a_A=A:A$，$h_A(v)=v^t A v/|v|^5$，$k_A(d,v)=3d\,h_A(v)/\pi$。两组 $(a_A,h_A(v))$ 分别是 $(2,1)$ 与 $(1/2,1/(4\sqrt2))$。特别 $T(A_F)=T_{12}$。

取 $(A,v)=(A_D,v_D)$ 或 $(A_F,v_F)$。令 $X_n$ 为以原点为中心的内部单态格点读数，$X_n(x)$ 为其平移。假设有实数 $c_n\ne0$，使 $n^3 c_n X_n$ 在格距 $1/n$ 的互离核中给 $-T(A)$。这里只用两枚同型读数的二点和一枚读数配两磁腿的三点。定义
$$
 Q_n(v)=q(2nv),\qquad
 M_n(X_n,v)=E[X_n(0)s_{nv}^1s_{-nv}^1],\qquad
 P_n(X_n)=E[X_n(0)X_n(ne_3)] .
$$
由[反足三点公式](../xy-cft/stress/meter.md#单枚投影)和 $I_{e_3}A I_{e_3}=A$，
$$
 n^3 c_n\,\frac{M_n(X_n,v)}{Q_n(v)}\longrightarrow k_A(\Delta,v),
 \qquad n^6 c_n^2 P_n(X_n)\longrightarrow a_A C_T .                  \tag{4}
$$
两个极限严格正，故最终 $P_n,Q_n>0$ 且 $M_n\ne0$，$M_n$ 与 $c_n$ 同号。消去 $c_n$ 得
$$
 \boxed{\quad
 \frac{k_A(\Delta_n,v)^2}{a_A}\,
          \frac{Q_n(v)^2 P_n(X_n)}{M_n(X_n,v)^2}
                      \longrightarrow C_T .\quad}                    \tag{5}
$$
两磁腿一同改成点积时 $Q_n,M_n$ 各乘二。仅用两种给定极化时，前因子依次为 $9\Delta_n^2/(2\pi^2)$ 与 $9\Delta_n^2/(16\pi^2)$。

## 不用预选宽度的原格公式

给出只在第一、第二轴取键差的一例。对正整数 $R$ 置
$$
 P_{i,R}(x)=\tfrac12 s_x\cdot(s_{x+Re_i}+s_{x-Re_i}),\qquad
 X_R^D=P_{1,R}-P_{2,R}.
$$
取任意 $R=R(n)\to\infty$ 且 $R/n\to0$，例如 $R=\lfloor\sqrt n\rfloor$。则
$$
 \boxed{\quad
 \frac{9}{8\pi^2(\log 2)^2}
       \left(\log\frac{q_n}{q_{2n}}\right)^2
       \frac{q_{2n}^2\,P_n(X_R^D)}{M_n(X_R^D,e_1)^2}
                              \longrightarrow C_T .\quad}          \tag{6}
$$
分母中的 $M_n$ 最终严格正。

为核对移动尺度，在[移动磁点对 (5)–(6)](../xy-cft/stress/moving.md#移动的磁点对)中取 $A=A_D$ 及点对 $0,Re_1$。该文的矩阵元投影满足
$$
                2 P_A(s_0\cdot s_{Re_1})=X_R^D(0).
$$
事实上固定立方像 $ge_1=\pm e_i$ 时，$A:gAg^t$ 在其余像上的平均为 $3A_{ii}/2$，投影前因子 $d_D/(A:A)=1$。故 $R^{-3}z(1/R)^2 X_R^D$ 的系数 $b_R$ 在该文 (6) 中为
$$
           b=\frac{16\pi B}{3\Delta}=\frac{3\Delta}{4\pi C_T}>0 .
$$
由该文 (5) 的一致预测误差和[常数定标 (1)](unit.md)，$w_D(R)/w_D(n)\to1$，故 (4) 的前提成立，可取 $c_n=R^{-3}z(1/R)^2/b$。这就证明 (6)，也允许同时保留任意有限个这样的槽和轴置换。这里用到移动模板的一致估计，逐个固定 $R$ 的收敛本身不给此结论。

还可以直接读出剪切系数 $B$。同一 $R(n)$ 下，$z(1/R)^2q_R\to1$。将上面的 $c_n$ 代回 (4)，有
$$
 \boxed{\quad
 \frac{n^3 M_n(X_R^D,e_1)}{R^3 q_R q_{2n}}\longrightarrow 16 B,
 \qquad
 \frac{n^6 P_n(X_R^D)}{R^6 q_R^2}\longrightarrow 8 B .
 \quad}                                                            \tag{6a}
$$
这里 $q_R$ 必须按一个实分量取。两式分别用 $3\Delta b/\pi=16B$ 和 $2C_T b^2=8B$。故用第二式和 (1) 已可测 $C_T$，只需两条横向键差的自相关与自旋二点。

若希望 $R$ 恒定，由[远处逐分量的正号 (1)](../xy-cft/stress/sign.md)及[有号泛函 (4)](../xy-cft/stress/dual.md)，对所有充分大的固定 $R$ 均有 $L_{X_R^D}>0$。取 $c_n=1/L_{X_R^D}$ 仍得 (6)。式 (6a) 用了 $R\to\infty$，固定宽度不作这种换算。

两个立方类型还能统一用[六对面对角权重 (1)](../xy-cft/stress/diagonal.md#模板和四磁腿量)。在 (5) 取
$$
 X_R(A,x)=\sum_{i<j,\ \epsilon=\pm1}(-A_{kk}+\epsilon A_{ij})
           s_{x+R(e_i+\epsilon e_j)}\cdot s_{x-R(e_i+\epsilon e_j)}
$$
即可，$k$ 为剩下的坐标。确实[固定基准](../xy-cft/stress/ratio.md#一枚基准)是这份读数乘
$$
    \frac{3\Delta}{16\pi B}\,(2\sqrt2)^{2\Delta-3}R^{-3}z(1/R)^2 .
$$
由[移动宽度 (2)](../xy-cft/stress/moving.md)及常数定标，这个正因子可作 $c_n$。固定任一充分大的 $R$ 也适用 (5)，此时按[固定格步 (1)–(2)](../xy-cft/stress/ratio.md)及常数定标，$c_n$ 取相应固定读数的正应力系数的倒数。各自的未知因子均已在 (5) 中约去。

## 指定的半径一

把 (6) 中的 $R$ 恒取一，所得正是[最近邻键差公式](../ising-iii/transfer.md#两个无量纲读数)。按[有号定标](unit.md)，只要 $L_{X_1^D}\ne0$，(4) 取 $c_n=1/L_{X_1^D}$ 即证该公式。取[四面元平均](../ising-iii/transfer.md#固定模板) $F_{12}$ 时，(5) 的 $F$ 型同理只须 $L_{F_{12}}\ne0$。两个条件可分别使用。若要求各自 $M_n$ 最终严格正且保留 (4) 的非零主项，或要求以正单位实现 $-T(A)$，则相应的 $L_X$ 须严格正。

当 $L_X=0$ 时，$n^3 M_n/Q_n\to0$ 且 $n^6P_n\to0$，[逐距严格正](../ising-iii/transfer.md#平面自相关严格正)仍给 $P_n>0$。这些结论未决定 $M_n$ 是否最终非零或比值 (5) 的极限。半径一的非退化与正号仍须另证。

## 任意远距与三点读数

对上述任一满足前提的模板，用格点期望定标
$$
       \widehat T_n(A,x)=
           -\frac{k_A(\Delta_n,v)\,Q_n(v)}
                        {M_n(X_n,v)}\, X_n(x).                       \tag{7}
$$
其系数与 $-n^3 c_n$ 之比趋于一。对立方像作同一变换，再按极化线性组合，便可在互离核中读出 $T$。例如两类均取上述移动六对模板，取无迹实对称矩阵空间的任一标准正交基 $E_1,\ldots,E_5$。当 $|x|\to\infty$，令 $n$ 为 $|x|$ 的最近整数，则
$$
       \sum_{\alpha=1}^5 E[\widehat T_n(E_\alpha,0)
                            \widehat T_n(E_\alpha,x)]\longrightarrow C_T .
$$
确实 $x/n$ 只在单位球面附近移动，互离核局部一致收敛。反射共轭 $A\mapsto I_x A I_x$ 在这个五维空间有三个正、两个负特征值，迹为一。对 (1)、(2) 及这里的结论，任取趋于无穷的格点位移均可。对于[应力三点的两个轴值](trilinear.md)，只用 (7) 的对角型及其轴置换就已足够。
