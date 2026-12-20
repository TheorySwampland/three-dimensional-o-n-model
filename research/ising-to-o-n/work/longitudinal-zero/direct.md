# 不用无穷路径的高分量有限窗证明

本页在 $5\le N<\infty$ 证明[全部局部读数定理](local.md#定理)。模型仍为三维最近邻单位球面铁磁，任意固定 $0<\beta<\infty$，零场平移遍历态 $\nu$ 的磁化为 $m e_X$，$m>0$。本页不用预先给定的一切横向读数的一维性，也不用向量值的 Gibbs 条件重构。所需重构只有[单轴平方重构](../embedding/association/projection.md)的标量版本。

关键在于多结果稀疏记录中，**只对少数已知的低次测试**作带权方差比较。记录本身的似然可以有很高的次数。这样可以同时排除未知标量和未知向量模式。

## 记号和低次输入

以单位立方体指示测试记中心化的长波半范数
$$
               \|F\|_*=\limsup_R\|S_R(F;\mathbf1_{[0,1)^3})\|_2 ,
         \qquad S_R(F;f)=R^{-5/2}\sum_x f(x/R)(F_x-\nu F) .
$$
记 $[F]$ 为模掉零半范数的向量。由[最大相关](../continuity/maximal.md)，$F$ 支在半径 $b\ge1$ 的立方体上时
$$
               \|F\|_*\le C\sqrt b\,\|F\|_2 .                         \tag{1}
$$
固定平移及固定范围内的平移平均不改变向量。记 $\mathcal T=\operatorname{span}\{[Y_a]\}_{a=1}^{N-1}$，其中 $Y_a$ 为正交横轴。它有限维，故在此商中闭。对[有限窗指数矩定理](moment.md)覆盖的读数，可在整个联合极限上使用 Gram 内积，去掉单位盒的公共牛顿核积分即可。

设 $D_Y X=-Y,D_Y Y=X$ 为共同内部转动。$\ell_Y([F])=\nu(D_Y F)$ 在光滑局部读数的商上良定义。确实，零半范数给每个光滑紧支测试下二阶趋零，用固定立方体阶梯逼近及 (1) 的同类测试界即可。按[格点 Ward 下界](../continuity/ergodic.md#五格点-ward-下界)，取角速度 $R^{-1/2}g(x/R)$ 作无穷小转动，得分二阶范数一致有界。与 $S_R(F;g)$ 配对的极限为 $\nu(D_Y F)\int g^2$，因为对固定窗的每个偏导，只把一份 $g$ 平移了 $O(R^{-1})$。于是零半范数蕴含该导数为零。特别地，若已知 $[F]\in\mathcal T$，其第 $a$ 个系数一定是 $\nu(D_aF)/m$。

使用[四次以内的单点证明](short.md)，只取该文的低次结论。固定 $-1<c<1$，写 $d=\sqrt{1-c^2}$，
$$
                   U=cX+dY,\qquad V=dX-cY,\qquad Z\perp X,Y .
$$
其中 $Z$ 是又一单位横轴。已知
$$
   [X]=0,\qquad [U]=d[Y]\ne0,\qquad
   [U^j],[VU^j]\in\mathbb R[Y],\qquad [ZU^j]\in\mathbb R[Z]
                          \quad(0\le j\le3).                          \tag{2}
$$
这里 $[VU^3]$ 可直接由该文 (4) 读出。低次证明只用单点次高斯、联合自由场、双色四腿界、有限图矩阵比较和稀疏二元观测。以下所有次数均在 (2) 得到后引入。

## 只在已知测试上作带权比较

令 $P_b$ 是某一固定有限窗内仅依赖 $U$ 的有限组结果概率多项式，有统一正下界，且每种结果都分解成正连续对数凹单点权的乘积。对 $F\in\operatorname{span}\{P_b\}$ 和固定格点 $i$ 写
$$
   \lambda_i(F)=\frac{\nu(V_iF)}{dm},\qquad
   A_i(F)=V_i(F-\lambda_i(F)),\qquad B_i(F)=Z_i(F-\lambda_i(F)).
$$
只要当前的 $[Z_i F]\in\mathbb R[Z]$，就有
$$
              [A_i(F)]\in\operatorname{span}\{[P_b]\}_b .             \tag{3}
$$

事实上，在 $Y,Z$ 平面转动给
$\nu(Y_i F)=d\sum_j\nu(Z_iZ_j\partial_{U_j}F)$，所以
$$
   \ell_Z([Z_i F])=\nu(X_i F)-(c/d)\nu(Y_i F)=m\lambda_i(F).
$$
故 $[B_i(F)]=0$。按[有放回抽样的方差计算](local.md#投影乘积)，对 $F=\sum_b z_bP_b$ 使用记录权，在 $x+i$ 加入
$$
          \frac{R^3}{L}\sum_{r:x_r=x}z_{b_r}-\lambda_i(F),
                        \qquad L=\lfloor TR\rfloor .
$$
两份带权读数只用到[条件矩阵序](proof.md#保留第三根受场轴的矩阵比较)和给定自旋的抽样方差。故 $A_i(F)$ 的归一盒和到记录可测空间的二阶距离上极限至多为 $2\max_b|z_b|/\sqrt T$。另一方面，减去在 $[P_b]$ 上的 Gram 投影后，余量满足[有限窗稀疏观测定理](window.md)，取 $E=\operatorname{span}(X,Y)$ 即可。于是按固定 $T$ 先送 $R$ 再送 $T$ 得 (3)。这里没有对一般 $P_b$ 假设 $[Z_iP_b]$ 已知。

## 三种结果恢复全部单点次数

先限 $i=0$，$F=f(U_i)$，略去点标号。对稠密的一组 $c\in(-1,1)$，存在次数至多三的多项式 $f$ 使
$$
                     [f(U)]=0,\qquad [A(f(U))]\ne0 .                 \tag{4}
$$
否则在一个非空开区间内，映射 $f\mapsto[A(f(U))]$ 消去 $f\mapsto[f(U)]$ 的核。由 (2)，第二映射的秩为一，两者都落在同一条直线上，故前者是后者的倍数。对 $f(u)=u,u^2,u^3$ 应用 $\ell_Y$，正是[三次读数的矩矛盾](proof.md#只用一二三次读数排除秩二)中的 (8)–(9)。这里仅用这两式的单点矩计算。它们排除在任何开区间上存在这样的倍数关系，证得 (4)。

取满足 (4) 的 $c$ 和任意实多项式 $h$。置 $g(u)=u+\delta h(u)$，取 $\kappa=1/4$，用三种结果
$$
       P_\pm=\tfrac14(1+\kappa g(U)\pm\epsilon f(U)),\qquad
       P_0=\tfrac12(1-\kappa g(U)).
$$
对充分小的非零 $\delta,\epsilon$，三者严格正且对数凹。因为 $\delta=\epsilon=0$ 时各自是斜率非零的正仿射函数，闭区间上对数二阶导数一致严格为负。对两种结果的差所给的 $f(U)$ 用 (3)，条件由 (2) 满足。于是
$$
              0\ne[A(f(U))]\in\operatorname{span}[g(U)]
                            \quad\text{且}\quad [A(f(U))]\in\mathbb R[Y].
$$
因而 $[h(U)]\in\mathbb R[Y]$。用稠密性与固定次数下的连续性，得到所有 $c$ 的同一结论。

## 两点线性测试

任意固定 $i,j$ 都有
$$
                 [X_iY_j]\in\mathbb R[Y],\qquad [Z_iY_j]=0 .          \tag{5}
$$
第二式是[双色估计 (3)](../os/vector/shear.md#任意固定两点的无迹部分)。在 (3) 取 $c=0$、两种概率 $1/2\pm Y_j/4$、测试 $F=Y_j$，则 $V=X,\lambda_i(Y_j)=0$，第二式正给出比较所需条件。由此得首式。改变横轴，也有 $[Z_iX_j]\in\mathbb R[Z]$。所以对所有 $c$，
$$
               [Z_i U_j]\in\mathbb R[Z],\qquad
               [A_i(U_j)]\in\mathbb R[Y].
$$
第二式仍用 (3)，取结果 $1/2\pm U_j/4$。按[两份线性读数的响应](product.md#两份线性读数产生不同的响应)，
$$
       \ell_Y([U_j])=dm,\qquad \ell_Y([A_i(U_j)])=d^2 a_{ij},
       \qquad a_{ij}=\nu(X_iX_j-Y_iY_j)>a_{ii}\quad(i\ne j).           \tag{6}
$$
严格不等式只用平移混合及[半正定核](../embedding/association/response.md) $m^2-a_{ij}$ 非零。非零性由 (2) 中纵向零、横向非零给出。

## 乘积不可能有第二个方向

对任意固定点列 $r_1,\dots,r_n$，令 $I=\{1,\ldots,n\}$，$L_S=\prod_{j\in S} U_{r_j}$。证明
$$
                            [L_I]\in\mathbb R[Y].                      \tag{7}
$$
按 $n$ 归纳。全部点相同时上面已证，故可设 $i=r_1\ne r_2=j_0$。假定真子集都满足 (7)。用[有限维凸包](product.md#一个有限维凸包)选取结果概率
$$
        P_b=\rho_b\prod_{j=1}^n(1+t_j^b U_{r_j}),\qquad |t_j^b|<1/2 ,
$$
其张成空间为常数加以下超平面在读数上的像，
$$
           \sum_{\varnothing\ne S\subseteq I} w_S L_S,\qquad
           \sum_{\varnothing\ne S\subsetneq I}
                      w_S\ell_Y([L_S])+M w_I=0
$$
其中 $M$ 是固定的充分大数。每种结果符合 (3) 的单点权条件。

若 $[L_I]\notin\mathbb R[Y]$，则任何上述长波组合要落在 $\mathbb R[Y]$，必有 $w_I=0$。这又迫使其 $\ell_Y$ 为零。可是 $F=U_i-U_{j_0}$ 的系数落在超平面中，且由 (5) 已知 $[Z_iF]\in\mathbb R[Z]$。所以 (3) 使 $[A_i(F)]$ 落在上述像空间。同时它属于 $\mathbb R[Y]$，并由 (6) 有
$$
                   \ell_Y([A_i(F)])=d^2(a_{ii}-a_{ij_0})\ne0 .
$$
矛盾证明 (7)。除两点线性式外，没有假定任何多点读数的向量维数。

对 $c=\pm1$ 用连续性。改变横轴的选择，得到任意固定单位轴 $u$ 上的全部有限窗投影多项式长波都在 $\mathcal T$ 内。

## 将标量重构用于向量

记 $\mathcal H_u$ 为保持无向直线 $\mathbb R u$ 的正交群。由[单轴平方重构 (1)](../embedding/association/projection.md)，任意固定有限窗有界 $\mathcal H_u$ 不变读数 $F$ 满足
$$
                             [F]\in\mathcal T .
$$
事实上可在一个固定格球上用共同方向的平方多项式逼近条件均值，误差由 (1) 一致传到长波，条件中心化部分的远距平移互相正交，见[有限窗误差到长波](../embedding/association/axis.md#三维长波的局部重构)。再用 $\mathcal T$ 闭。

若 $u\cdot e_X\ne0$，只要求 $F$ 保持**有向**轴 $u$ 不变，也有这一结论。将 $F$ 按 $u$ 反号分解，只需处理奇部。以 $M_b$ 表示边长 $b$ 的盒内的自旋平均，$\bar F_b$ 表示平移平均。则 $\bar F_b(u\cdot M_b)$ 在 $\mathcal H_u$ 下不变。展开得
$$
 \bar F_b(u\cdot M_b)
   =m(u\cdot e_X)\bar F_b+(\nu F)\,u\cdot(M_b-me_X)
        +(\bar F_b-\nu F)\,u\cdot(M_b-me_X).
$$
末项的二阶范数为 $o(b^{-1/2})$，因为 $\bar F_b-\nu F$ 一致有界且二阶趋零，而 $M_b-me_X$ 的四阶范数由[高斯支配](../continuity/ergodic.md#一任何平移不变态的高斯支配)为 $O(b^{-1/2})$。再用 (1)，该项在长波商中趋零。因此 $[F]\in\mathcal T$。

特别地，若有限窗有界向量 $B(s)$ 对全部内部正交变换协变，则 $u\cdot B$ 在固定有向轴 $u$ 的群下不变。取 $N$ 根与 $e_X$ 不正交且线性无关的轴即可知 $B$ 的每个分量都在 $\mathcal T$ 中。

## 从全正交群到稳定子

设 $V(s)$ 为取值于 $e_X^\perp$ 的有限窗多项式向量，满足 $V(Os)=O V(s)$ 对 $O\in K$ 成立，其中 $K$ 是固定 $e_X$ 的群。对单位向量 $n$ 取任意 $A\in O(N)$ 使 $Ae_X=n$，定义
$$
                        V(s,n)=A V(A^{-1}s).
$$
因 $K$ 协变性，右边与 $A$ 的选择无关。局部可光滑选 $A$，故 $V(s,n)$ 有界连续，且在 $n=e_X$ 附近的固定邻域中有关于 $n$ 的一致二阶导数界。沿自旋及 $n$ 的共同正交变换此向量协变。

取 $n_b=M_b/|M_b|$，定义 $B_b$ 为 $V(\tau_xs,n_b)$ 在同一盒内的平均，$M_b=0$ 时直接令 $B_b=0$。这是全正交群协变的有界局部向量。令 $\Delta_b=M_b-me_X$。按映射 $v\mapsto V(s,v/|v|)$ 在 $m e_X$ 处作展开，
$$
                 B_b=\bar V_b+\sum_\alpha\Delta_b^\alpha
                          \bar C_{\alpha,b}+O_V(|\Delta_b|^2),
$$
其中 $C_\alpha$ 是对应一阶导数的局部向量。余项在邻域外同样有此界，因为各项有界而 $|\Delta_b|$ 有正下界。用上节的误差估计，$\Delta_b^\alpha(\bar C_{\alpha,b}-\nu C_\alpha)$ 的二阶范数为 $o(b^{-1/2})$，余项为 $O(b^{-1})$。由 (1)，$B_b$ 和 $\Delta_b$ 各分量属于 $\mathcal T$，可知 $V$ 的各分量也属于 $\mathcal T$。

对任一局部实多项式 $F$，在其 $K$ 轨道张成的有限维空间上，[两次横向反号](../os/vector/shear.md#横向表示的限制)说明长波商中只有标量和标准向量表示。该文先模掉二阶矩为 $O(R^{-1})$ 的项，这里再取商不会产生新表示。标量部分是 $K$ 平均，已由有向 $e_X$ 的情形处理。向量部分可显式写出。令 $e_a$ 依次为横轴，$n=N-1$，则
$$
             V_a(s)=\int_K O^{-1}e_a\,F(Os)\,dO
$$
是上述 $K$ 协变多项式向量，$n\sum_a e_a\cdot V_a$ 在长波商中恰给标准部分。确实这就是以 $n\operatorname{tr}(O|_{e_X^\perp})$ 为权的群平均。在标量上为零，标准表示上用 $\int O_{ij}O_{kl}\,dO=\delta_{ik}\delta_{jl}/n$ 可知为恒等。由此 $[F]\in\mathcal T$。

对多项式用首节的 Ward 泛函读出系数，对任意固定窗 $L^2$ 读数以多项式逼近，导数按边缘密度定义后连续。由 (1) 和强对偶的二阶紧性，得[有限窗定理](local.md#定理)的全部结论。
