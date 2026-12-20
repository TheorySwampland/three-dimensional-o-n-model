# 用多结果记录消去任意直线段的投影乘积

在[纵向消失定理](proof.md)的条件下取 $5\le N<\infty$。$\nu$ 为磁化 $me_X$ 的有序态，$m>0$。设 $D$ 为任意固定有限格轴线段，$E$ 为任意维数不超过 $N-4$ 的内部线性子空间。以 $P_K$ 表示保持 $e_X$ 的正交群 $K$ 的共同平均。若实多项式 $F$ 只读 $(\pi_E s_i)_{i\in D}$，则
$$
 \boxed{\qquad
         [P_K F]=0,\qquad [F]=\frac1m\sum_{a=1}^{N-1}\nu(D_a F)[Y_a].
 \qquad}                                                              \tag{1}
$$
这里长波向量、联合高斯自由场极限与全部混合矩均按[线段定理](line.md)。任意有界 Borel 读数也有相应的二阶逼近和强对偶联合依律收敛，其中转动导数用[边缘密度定义](../continuity/observable.md)。

直接推论是，对格轴上**任意两点**的任意有界读数均有[两点定理 (1)](edge.md)，无须两点相邻。事实上取 $E$ 一维已经给出[该文 (7)](edge.md#从共同方向到全部两点读数)，随后的配对收缩归纳照用。若 $N\ge7$，对同一直线上至多 $N-4$ 个点的全部读数也成立。每个固定多重次数的张量可由每点一个方向的幂乘积极化，这些方向共同张成的空间维数至多为点数。

下面给出多结果记录的构造。它直接使用仿射单点权，不需要在两点间添加相互作用。

## 一个有限维凸包

取 $n\ge2$，记 $I=\{1,\ldots,n\}$，用 $\varnothing\ne S\subseteq I$ 作坐标标号，写
$$
                  w_S(t)=\prod_{j\in S} t_j,\qquad |t_j|<\epsilon .
$$
固定任意 $\epsilon>0$ 及实数 $a_S$，$\varnothing\ne S\subsetneq I$。对所有充分大的 $M>0$，取超平面
$$
           H_M=\left\{w:\ \sum_{\varnothing\ne S\subsetneq I}a_S w_S
                                             + M w_I=0\right\}.
$$
则可取有限多个 $t^b$ 和严格正概率 $\rho_b$，使
$$
        w(t^b)\in H_M,\qquad
        \sum_b\rho_b w(t^b)=0,\qquad
        \operatorname{span}\{w(t^b)\}_b=H_M.                          \tag{2}
$$

只须证原点在这些允许向量的凸包的相对内部，此处内部相对于整个 $H_M$。若沿 $M\to\infty$ 的一列不成立，因原点本身允许，分离定理给出非零线性泛函在这些向量上非负。用超平面等式消去最后一项，再将其余系数归一到欧氏范数一，取收敛子列。得到非零的极限多仿射式
$$
                  b(t)=\sum_{\varnothing\ne S\subsetneq I} b_S w_S(t).
$$
对固定 $j$，任取其余坐标都非零且模小于 $\epsilon$。解超平面等式中的 $t_j$，其系数为 $M\prod_{l\ne j}t_l+O(1)$，常数项有界，故 $t_j\to0$ 且最终允许。于是 $b$ 在 $t_j=0$ 的开方块上非负，零坐标情形用连续性。对其余坐标取独立对称均匀平均得零，所以限制式恒零。对每个 $j$ 都如此，全部真子集系数只能为零，矛盾。取相对邻域内一组基的正负小倍数，各自用有限凸组合表示，再将这些组合等权混合并去掉零权即得 (2)。

## 稀疏记录的有限种结果

先说明[线段二元观测](line.md#稀疏观测的高频)可用有限结果代替。给定自旋，每个平移窗独立以 $p=t^2/R^2$ 抽中，抽中后按 $\{P_b\}$ 产生一个结果。每个 $P_b$ 是同一固定线段上的多项式，有一致正下界且 $\sum_bP_b=1$。若 $Q$ 是同一线段上的多项式且 $[Q]$ 正交于全部 $[P_b]$，则
$$
 \left\|\mathbb E\big(S_R(Q;\mathbf1_{[0,1)^3})\mid\omega\big)
                                                     \right\|_2\to0.   \tag{3}
$$

确实，取 $a_b=\nu P_b$，$x_{i,b}=(P_{b,i}-a_b)/(R\sqrt{a_b})$。参考律在每格的概率为空记录 $1-p$ 及各结果 $p a_b$。两份信号的似然重叠为
$$
       \prod_i\left(1+t^2\sum_b x_{i,b}x'_{i,b}\right)
          = e^{t^2\langle x,x'\rangle}(1+O_t(R^{-1})).
$$
高频证明中的投影只作用在位置坐标上，线段文 (4) 对向量信号仍成立。首式逐分量相加，次式对确定向量系数按分量用 Hölder，只付固定常数。其余截断和指数估计不变。竖向投影误差同样逐分量相加。平方根概率向量的导数在非空结果的概率参数远离零时仍有统一界，固定块坐标与目标有联合自由场极限，即得 (3)。

## 隐藏方向上的测试

先设 $1\le\dim E\le N-4$，$0<|\pi_E e_X|<1$。取 $c=|\pi_E e_X|$，$d=\sqrt{1-c^2}$，将 $E$ 中沿 $\pi_E e_X$ 的分量写作 $U=cX+dY$，取 $V=dX-cY$。其余 $E$ 轴既是横轴又正交于 $Y$。再取横轴 $Z$ 垂直 $E,V$。此时 $E,V,Z$ 之外尚余至少两轴。给定记录，若其似然是各点关于 $\pi_Es$ 的正对数凹权的乘积，则[条件矩阵序 (5)](proof.md#保留第三根受场轴的矩阵比较)仍成立。原证明只须将 $U$ 换成 $E$，所有附加权在 $V,Z$ 及 $V,T$ 的转动下仍固定，$T$ 为又一根剩余轴。

固定 $i\in D$，对任一投影多项式 $F$ 记
$$
          \lambda_i(F)=\frac{\nu(V_iF)}{dm},\qquad
          A_i(F)=V_i(F-\lambda_i(F)),\quad
          B_i(F)=Z_i(F-\lambda_i(F)).
$$
两读数均中心化，且 $[B_i(F)]=0$。确实 $B_i$ 在 $Z$ 反号下为奇，用 $Y,Z$ 间的转动，
$$
          \nu(Y_iF)=d\sum_{j\in D}\nu(Z_i Z_j\partial_{U_j}F).
$$
于是 $\nu D_Z B_i(F)=\nu(X_iF)-(c/d)\nu(Y_iF)-m\lambda_i(F)=0$，用[非标量横向定理](../continuity/observable.md)即可。

若上述 $P_b$ 的似然均符合单点对数凹要求，则
$$
 [A_i(F)]\in\operatorname{span}\{[P_b]\}_b
                     \qquad\left(F\in\operatorname{span}\{P_b\}_b\right). \tag{4}
$$
为证，写 $F=\sum_b z_bP_b$。在以 $x$ 平移的测试中，把权
$$
        \frac1p\sum_b z_b\mathbf1_{\{\omega_x=b\}}-\lambda_i(F)
$$
加到 $x+i$ 处，空记录的指示均为零。给定自旋，权的均值为 $F_x-\lambda_i(F)$，方差至多为 $\max_b z_b^2/p$，各窗独立。由条件矩阵序及 $[B_i(F)]=0$，$S_R(A_i(F);\mathbf1_{[0,1)^3})$ 到记录可测空间的二阶距离上极限至多为 $2\max_b|z_b|/t$。取 $Q$ 为 $A_i(F)$ 减去在所有 $[P_b]$ 上投影对应的线性组合。对 $Q$ 用 (3)，如[原内积论证](proof.md#以稀疏记录作权)先送 $R$ 后送 $t$ 得 (4)。

## 两份线性读数产生不同的响应

设 $u$ 是 $E$ 中任一单位方向，$L_j=u\cdot s_j$，$u_U$ 为其在 $U$ 方向的分量。用概率 $1/2\pm L_j/4$ 的两种结果，(4) 给
$$
             [A_i(L_j)]\in\mathbb R[L_j].
$$
因此它也是纯横向的。写 $a_{ij}=\nu(X_iX_j-Y_iY_j)$，并记 $\ell([F])=\nu(D_Y F)$，这是长波空间上的良定义线性泛函。直接计算得
$$
        \ell([L_j])=d m u_U,\qquad
        \ell([A_i(L_j)])=d^2 a_{ij}u_U.                              \tag{5}
$$
只需计算 $L_j=U_j$，因其余 $E$ 方向在翻转该方向时均值为零。此时 $\lambda_i(U_j)=c a_{ij}/m$，用 $D_Y V_i=-U_i,D_Y U_j=V_j$ 即得第二式。

对一切 $i\ne j$ 有
$$
                            a_{ij}>a_{ii}.                            \tag{6}
$$
由[三点半正定核 (2)](../embedding/association/response.md)，
$$
       D_{ij}=\nu(Y_iY_j)-\operatorname{Cov}(X_i,X_j)
             =m^2-a_{ij}
$$
为平移不变半正定核。由[严格纵横差 (1)](../embedding/association/gap.md)及 $\nu Y_i^2>0$，$D_{ii}>0$。若 $D_{ij}=D_{ii}$，则相应 Gram 向量相同。平移得在 $j-i$ 的所有整数倍处仍取同样正值，违反混合。由 Cauchy 得严格小于，故 (6) 成立。也可用 $a_L=0<a_T$ 排除 $D_{ii}=0$，因零对角会令整个半正定核恒零。

## 归纳消去标量

对次数 $n$ 归纳证明 (1)。常数和单点已由[单点定理](proof.md#纵向消失和单点读数)给出。现在取乘积
$$
       L_I=\prod_{j=1}^n L_j,\qquad L_j=u_j\cdot s_{r_j},\qquad
                    r_j\in D,\quad u_j\in E,\quad |u_j|=1 .
$$
允许点位重复，先假定有两个不同点 $r_1=i,r_2=j_0$，且 $u_{1,U},u_{2,U}$ 非零。记 $L_S=\prod_{j\in S}L_j$。在 (2) 取 $\epsilon=1/2$，$a_S=\ell([L_S])$ 对非空真子集定义。按 (2) 构造结果概率
$$
                   P_b=\rho_b\prod_{j=1}^n(1+t^b_j L_j).
$$
其和为一，每个有正下界，且按点位收集因子后为允许的对数凹单点权。由 (2)，函数 $\{P_b\}$ 的张成空间包含常数以及所有 $\sum_{S\ne\varnothing}w_S L_S$，$w\in H_M$。即使某些 $L_S$ 相同，此包含关系仍然成立。

设 $[P_K L_I]\ne0$。归纳假设使所有真子集项都为纯横向。于是对任一
$$
               v=\sum_{S\ne\varnothing}w_S[L_S],\qquad w\in H_M,
$$
其标量投影恰为 $w_I[P_K L_I]$。因此若 $v$ 纯横向必有 $w_I=0$，超平面等式再给 $\ell(v)=0$。由线性展开，所有 $[P_b]$ 的线性组合都具有这种表示。

但
$$
                       F=\frac{L_1}{u_{1,U}}-\frac{L_2}{u_{2,U}}
$$
的系数正落在 $H_M$ 中，因 (5) 的第一式给 $\ell([F])=0$。故 (4) 给 $[A_i(F)]\in\operatorname{span}\{[P_b]\}$。由线性读数的比较，$[A_i(F)]$ 是纯横向，而
$$
                    \ell([A_i(F)])=d^2(a_{ii}-a_{ij_0})\ne0,
$$
矛盾。于是 $[P_K L_I]=0$。用连续性允许两个方向的 $U$ 分量为零，也允许 $E$ 垂直或包含 $e_X$，后一步同时用趋向恒等的内部旋转逼近 $E$ 和给定方向。零维情形为常数。所有乘积的线性组合给 (1)。

在固定线段上由多项式按 $L^2$ 逼近任意给定投影的有界读数，再用[最大相关](../continuity/maximal.md)控制标量误差、用局部非标量定理控制其余部分，得到开头的推广。高阶矩的声明仅用于多项式。
