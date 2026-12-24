# 两路递归分拆以指数速度恢复两块平方

**研究推导，待复核。** 在[多层凸截断](rectify.md)中，每个中间读数都可同时保留截出的两份，再分别作下一步截断。这样不保证最后读数凸，但全部梯度仍在原线性量的斜率之间。对牛顿极限可以把分拆误差与所需的最小平滑半径一起估计。

## 结论

取独立实牛顿场 $X_i$、两块 $A,B$、各块平方 $P_A,P_B$ 及 $D=aP_A-bP_B$ 如[凸截断的结论](rectify.md#结论)。取非负光滑紧支窗 $v$。有常数 $c,C>0$，每个充分大的整数 $m$ 都有光滑柱函数 $F_m(d)$，使
$$
  \begin{aligned}
      \|F_m(D)-aP_A(v)\|_2&\le Ce^{-cm},\\
      F'_m(d)h=h(V_d),\qquad
          0\le V_d\le v,\qquad
          \|\nabla_x V_d\|_\infty&\le e^{Cm^2},\\
                \sup_x\mathbb E |V_D(x)-\tfrac12v(x)|
                                           &\le Ce^{-cm}.
  \end{aligned}                                                     \tag{1}
$$
中间一行对**所有实分布** $d$ 成立，$\nabla_x$ 是对测试窗的空间导数。最后一行的 $1/2$ 可换成任意预定的 $s\in[0,1]$。把 $F_m$ 从 $D(v)$ 中减去就逼近 $-bP_B(v)$。

还可将场改为[逼近磁极点](polemode.md#逼近磁极点)的高斯律，余量 $\delta$ 满足 $e^{-c m}\le\delta\le1$。此时第一行的右端乘 $1/\delta$ 即可，常数可改，Wick 扣除仍用原律。以下先处理原律。

## 概率的分拆

沿用[一层的系数](rectify.md#一层的系数变换)中的 $\eta,\lambda_j,p_j,Z_{ij}$，取 $\eta$ 对称。令
$$
       R_{u,v}=uP_A(\eta)-vP_B(\eta),\qquad
       g(t)=\frac12+\frac14\tanh t .
$$
在本节 $u,v\ge0$ 为数，$u+v=1$。记
$$
   p_E=\sum_j p_j^2\mathbb E[Z_{ij}^2 g(R_{u,v})]\quad(i\in E),
                    \qquad p_0=\mathbb E g(R_{u,v}).
$$
这些概率均在 $[1/4,3/4]$ 中，且
$$
    p_A-p_0=u L_A,\qquad p_0-p_B=v L_B,\qquad
    L_E=\sum_j p_j^2\lambda_j\mathbb E[Z_{ij}^2g'(R_{u,v})].
$$
由逐项高斯分部即得。两份 $L_E$ 在整个闭线段上连续且严格正。因此 $p_A-p_B$ 有统一正下界，即使一个块的系数已经很小。

根节点有 $(a_\varnothing,b_\varnothing)=(a,b)$。节点 $\sigma$ 的概率用
$$
               u=\frac{a_\sigma}{a_\sigma+b_\sigma},\qquad
                  v=\frac{b_\sigma}{a_\sigma+b_\sigma}
$$
计算。其第一子节点分得 $(a_\sigma p_A,b_\sigma p_B)$，第二子节点分得剩下的份额。另从根质量一出发，每步按 $p_0,1-p_0$ 分成两份，所得质量记为 $d_\sigma$。这定义了三份叶子上的概率律 $a_\sigma/a,b_\sigma/b,d_\sigma$。

置 $L_\sigma=\log(a_\sigma/b_\sigma)$。有小的常数 $\epsilon,c_1>0$，使在深度 $m$ 上
$$
       \sum_{L_\sigma\le\epsilon m}a_\sigma
       +\sum_{L_\sigma\ge-\epsilon m}b_\sigma
       +\sum_{|L_\sigma|\ge\epsilon m}d_\sigma
                                  \le Ce^{-c_1m}.                  \tag{2}
$$
事实上每次分拆使 $\sqrt{a_\sigma b_\sigma}$ 的和至多乘
$\sqrt{p_Ap_B}+\sqrt{(1-p_A)(1-p_B)}\le1-\gamma$，其中 $\gamma>0$，故前两项满足要求。对于第三项，在 $L_\sigma$ 充分大时，$p_0$ 一致靠近 $p_B$。在 $p_B$ 下，新旧对数比的增量 $\xi$ 的期望是
$$
       p_B\log(p_A/p_B)+(1-p_B)\log((1-p_A)/(1-p_B)) .
$$
由严格凹性及两概率的间隙，它有严格负的统一上界。故在 $p_0$ 下也有。$L_\sigma$ 充分负时，对 $-\xi$ 有相同结论。因 $|\xi|\le\log 3$，对小的 $t>0$，在 $|L_\sigma|$ 足够大时 $\mathbb E_0 e^{t|L_{\rm 子}|}\le(1-\gamma')e^{t|L_\sigma|}$，其余位置左端有统一上界。迭代再用指数尾即证 (2)。

给深度 $m$ 的叶子赋值 $s_\sigma$，当 $L_\sigma>\epsilon m$ 时为一，当 $L_\sigma<-\epsilon m$ 时为零，其余为 $s$。于是
$$
        \sum_\sigma \{a_\sigma(1-s_\sigma)+b_\sigma s_\sigma
                            +d_\sigma|s_\sigma-s|\}\le Ce^{-c_1m}. \tag{3}
$$

## 有限半径的分拆

以下取大常数 $K$，写 $q=e^{-Km}$ 及
$$
             r_k=q^{m+1-k}\qquad(1\le k\le m).
$$
第 $k$ 次分拆在 $r_k$ 进行，上一层在 $q r_k$。根读数为 $Y_\varnothing=D$。对深度 $k-1$ 的节点取
$$
      T_\sigma(x)= r_k Y_\sigma(\eta_{r_k,x}),\qquad
      f_\sigma(0)=0,\quad f'_\sigma(t)
                  =g(t/(a_\sigma+b_\sigma)).
$$
第一份子读数为 $r_k^{-1}(f_\sigma(T_\sigma(x))-\mathbb E f_\sigma(T_\sigma(x)))$，第二份由 $T_\sigma/r_k$ 减去第一份。减去的均值始终按原律计算。两子读数平移不变且均值为零，各色反号下不变，其和是父读数的一次平滑。两子读数都递增。

为追踪实际系数，对深度 $k$ 的非根节点，分别在 $A,B$ 内的一根场上加常数 $t$，取 $Y_\sigma(x)$ 的均值在零处的二阶导数，记作 $\tilde a_\sigma,-\tilde b_\sigma$。根的两系数直接取 $a,b$。先证
$$
     \max_{|\sigma|=k}
       \big\{|\tilde a_\sigma-a_\sigma|+
              |\tilde b_\sigma-b_\sigma|\big\}
                           \le C_0^k q^{1/4}.                       \tag{4}
$$
$C_0$ 与 $m,K$ 无关。按[两个小球](rectify.md#两个小球)的能量配对，在半径 $r=r_k$ 处，$rY_\sigma$ 是在单位尺度半径二的球上的函数。这里把 $X_i(x+r\,\cdot)$ 乘 $\sqrt r$，其均值的二阶导数对单位球上的常数位移计算即为 $\tilde a_\sigma,-\tilde b_\sigma$。导数只须与一个固定的二次高斯多项式配对，故其绝对值至多 $C\|rY_\sigma\|_2$。

在原律还有统一界 $\|rY_\sigma(x)\|_p\le C_p$ 对每个固定 $p\ge2$ 成立。事实上它与同层其余读数之和都递增，所有读数的总和是 $D$ 用前 $k$ 个核卷积的结果。按[高矩的支撑线估计](rectify.md#高矩与格点应用)，只需估计此总和。最后一次平滑后乘 $r$ 的范数有界，前面各次卷积由 Minkowski 处理。对连续位置积分可先取有限正的 Riemann 和再取限。每层只涉及固定半径且为 Lipschitz 变换，故此近似在每个固定阶平均范数下成立。

现在扣去实际二次系数，写
$$
      Z_\sigma(x)=Y_\sigma(x)
            -\tilde a_\sigma P_A(\eta_{r,x})
            +\tilde b_\sigma P_B(\eta_{r,x}).
$$
单位尺度下 $rZ_\sigma$ 的均值、常数位移的一阶与二阶系数都为零，且二阶范数一致有界。按同页[两球估计 (4)](rectify.md#两个小球)，$rZ_\sigma(x)$ 与 $rZ_\sigma(y)$ 的协方差至多 $C\min(1,(r/|x-y|)^3)$。故若 $r/\rho=q$，则
$$
 \big\|\rho Z_\sigma(\eta_{\rho,x})\big\|_2
                    \le C\sqrt{q(1+|\log q|)}\le C q^{1/4}.
$$
在此读数中把 $P_E$ 的额外 $r$ 平滑去掉只花 $O(q)$，因在 $\rho$ 的单位下仅是固定窗的 $O(q)$ 平移。对根没有误差。因此在第 $k$ 次分拆前，
$$
 \left\|T_\sigma(x)-r_k
          (a_\sigma P_A-b_\sigma P_B)(\eta_{r_k,x})\right\|_2
                     \le C(q^{1/4}+E_{k-1}),                        \tag{5}
$$
$E_j$ 表示 (4) 左端。

对两子读数用 (5)，因 $f_\sigma$ 和恒等映射减 $f_\sigma$ 都是 Lipschitz 常数一的函数，中心化后在单位尺度下花费至多右端的两倍。在半径二的单位球上取均值二阶导数也只乘统一常数。换成目标平方差后，两个导数由[一层计算 (3)](rectify.md#一层的系数变换)精确给出相应的子系数。由此 $E_k\le C(q^{1/4}+E_{k-1})$，即得 (4)。最后将 $\rho=1$ 及 $\eta_{\rho,x}$ 换成任意支撑在固定盒、具有有界一阶范数和一致上界的光滑窗 $v_0$，同一两球积分给
$$
    \|Y_\sigma(v_0)-a_\sigma P_A(v_0)+b_\sigma P_B(v_0)\|_2
                                      \le C C_0^m q^{1/4}
                     \qquad(|\sigma|=m).                           \tag{6}
$$

## 体积上的梯度

将输入加上常数，取一阶导数，给每个节点一个随机函数 $J_\sigma(x)$。从 $J_\varnothing=1$ 出发，每次先取 $J_\sigma(\eta_{r_k,x})$，再按 $f_\sigma'(T_\sigma)$ 和 $1-f_\sigma'(T_\sigma)$ 分给两份。故 $0\le J_\sigma\le1$。每个 $J_\sigma$ 的依赖半径同 $Y_\sigma$。深度 $k-1$ 时，将 $J_\sigma(\eta_{r_k,x})$ 换成 $\mathbb E J_\sigma$ 的二阶误差范数至多 $Cq^{1/2}$，因为中心化后两球相关至多 $C\min(1,r_{k-1}/|x-y|)$。根的此误差为零。

另一方面，$f'_\sigma$ 的 Lipschitz 常数至多 $C4^k$。由 (5)，$\mathbb E f'_\sigma(T_\sigma)$ 离 $p_0$ 至多 $C^k q^{1/4}$。因此逐步计算导数的均值可得
$$
                 \max_{|\sigma|=m}
                        |\mathbb E J_\sigma-d_\sigma|
                              \le C^m q^{1/4}.                      \tag{7}
$$
令 $F=\sum_{|\sigma|=m}s_\sigma Y_\sigma(v_0)$。其微分的窗 $V_D$ 不超过 $v_*=v_0*\eta_{r_m}*\cdots *\eta_{r_1}$。对每个叶子，从位置 $x$ 反向追踪其微分到原输入位置 $y$，得到一个非负核，向 $y$ 积分即为 $J_\sigma(x)$。此核的期望平移不变，故固定 $y$ 向 $x$ 积分也得 $\mathbb E J_\sigma$。从而
$$
       \sup_y\mathbb E|V_D(y)-s v_*(y)|
          \le\|v_0\|_\infty
                  \sum_{|\sigma|=m}|s_\sigma-s|\,\mathbb E J_\sigma
                              \le C(e^{-c_1m}+C_2^m q^{1/4}).      \tag{8}
$$
最后一个核 $\eta_{r_1}$ 以前的反向权不超过 $\|v_0\|_\infty$，故 $\|\nabla V_d\|_\infty\le C/r_1$ 对每份输入成立。取 $K$ 足够大，(6)、(8) 中即使再乘 $2^m$ 的含 $q$ 误差也可忽略。

取 $v_0$ 为 $v$ 先减去 $O(q)$ 再做光滑正部的函数，使 $0\le v-v_0\le Cq$，且 $v_0$ 为正处至少留出 $4q(1+\|\nabla v\|_\infty)$。可令 $v_0$ 的一阶范数一致有界。因为各次平滑的半径和小于 $2q$，得到 $0\le v_*\le v$，且在平滑后的支撑上有严格余量。又 $\|v-v_*\|_\infty\le Cq$。用 (3)、(6) 得第一行的估计。固定各个半径后，按[有限正和的构造](rectify.md#层的次序与窗的约束)换成柱函数。微分窗仍由把全部梯度换成一时的总窗控制，空间导数只须对最内层的 $\eta_{r_1}$ 求导，故可同时保持这两个确定的界，至多改动常数。各固定空间点的微分窗也在一阶平均下由 Riemann 和逼近，因每次乘的梯度有界连续。用梯度窗的空间导数界和有限网格，取足够细的 Riemann 和即可在 (8) 保持一致估计。至此证明原律的 (1)。

## 带磁极点的权

按[极点分解](polemode.md#逼近磁极点)，倾斜后的场等于原场再加独立标准正态向量 $Z$ 乘 $\sqrt{\delta^{-1}-1}\,p_f$。取最外层 $r=r_m=q$。在以 $x$ 为中心、$r$ 为单位的球上，给定 $Z$ 后此位移是
$$
       h_x=\sqrt{r(\delta^{-1}-1)}\,Z p_f(x+r\,\cdot).
$$
在[牛顿能量的对偶范数](rectify.md#两个小球)中，设 $e$ 为常数位移的代表元，各色分别使用。有 $h_x=\zeta_x e+h'_x$，其中
$$
       |\zeta_x|\le C\beta |Z|,\quad
       \|h'_x\|\le Cr\beta |Z|,\qquad
                       \beta=\sqrt{r/\delta}.
$$
因为 $p_f$ 光滑，在固定球的邻域乘光滑截断即可。每个位置的梯度窗只依赖其 $4r$ 邻域内的场，且一致有界。高斯位移的似然是 $e^{X(h)-\|h\|^2/2}$，这里 $X(h)$ 表代表元对应的线性高斯量。其与一之差的二阶范数为 $\sqrt{e^{\|h\|^2}-1}$。先给定 $Z$ 再积分，梯度的估计 (8) 只需另加 $C\beta$。

为把 (6) 传到倾斜律，需将 $U_x=r Z_\sigma(x)$ 在两球中的乘积重新估计。此处 $\sigma$ 为叶子。对 $|x-y|\gg r$，写 $\tau=r/|x-y|$，断言
$$
          |\mathbb E_\delta U_x U_y|
                                \le C(\tau+\beta^2)^3 .              \tag{9}
$$
近处只须统一上界，用原律的四阶矩和位移似然即得。证明 (9) 时先固定 $Z$，将位移后的函数在原球的高斯空间分解。记 $L_Z=C(1+|Z|)^C e^{C\beta^2|Z|^2}$，它的二阶矩一致有界。总二阶范数至多 $L_Z$。还可直接控制以下各项。

* 零次项至多 $L_Z\beta^4$。
* 一次投影范数至多 $L_Z\beta$，在每根 $e$ 上的系数至多 $L_Z\beta^3$。
* 二次投影向任两根 $e$ 的张量积的配对至多 $L_Z\beta^2$。

事实上将 $U_x$ 经位移的均值对位移作 Taylor 展开。任意固定阶导数都可移到高斯似然上，按原律二阶矩得沿线段的算子范数界 $L_Z$。奇阶导数在零处全消失，二阶导数在任两根 $e$ 上也为零。将 $h_x=\zeta_x e+h'_x$ 代入，注意 $r\le\beta^2$，即得三项。一次、二次投影的配对就是相应导数，至多差归一常数。

两球跨协方差的主项是各色 $\tau e\otimes e$，算子误差 $O(\tau^2)$。故零、一次、二次及其余次交叉项依次至多为
$$
       C L_Z^2\left\{\beta^8,\,
          \tau\beta^6+\tau^2\beta^2,\,
          \tau^2\beta^4+\tau^3,\,
          \tau^3\right\}
$$
中的相应一项。对 $Z$ 平均即证 (9)。因此 $Z_\sigma(v_0)$ 在倾斜律下的二阶范数至多
$C\sqrt{r(1+|\log r|)+r/\delta^3}$。各平滑平方在统一有界紧支窗下的二阶范数为 $O(1/\delta)$，原窗与其 $r$ 平滑之差另得 $O(r)$ 因子。按 (4)、(6) 的相同步骤完成求和即可。这里先选 $c>0$ 小于 (2) 的指数，再令 $K$ 相对 $c$ 和各固定常数充分大。固定 $m,\delta$ 时同样可以取有限的正和，使倾斜律下逼近误差足够小。若希望同一份柱函数覆盖这一整段 $\delta$，其密度均被固定倍数的最小 $\delta$ 对应密度控制，按此份密度作近似即可。

## 短报告下的逐点结论

在三维最近邻、[周期磁化率端点](../../continuity/endpoint.md)、W 与[纯牛顿平台](../plateau/selector.md)下，按[凸截断的格点应用](rectify.md#高矩与格点应用)把 $D$ 换为格点振幅 $D_R$，取 $a=\alpha(1-|A|/N), b=\alpha |A|/N$。固定 $m$，在热力学和格距极限后 (1) 的后两行仍成立。用极点列时同样先固定 $m,\delta$。最后一行的空间一致性来自第二行及有限网格。此处所有关于格距的极限均没有对 $m$ 一致的速率要求。

限于三、四分量且每块至多二维，使用[按当前方差分配精度的报告](../discovery/budget.md)，取 $s=1/2$。记 $\mathbb E_t$ 为读到时刻 $t$ 的后验均值。对 $T=m^{-4}$，
$$
 \Pr\left\{\sup_{0\le t\le T}\sup_y
     \mathbb E_t |V_{D_R}(y)-v(y)/2|>C m^{-1/2}\right\}
                                           \le Ce^{-c' m^3}         \tag{10}
$$
对充分大 $m$ 及其后充分大的图成立。实际只需在支撑内取网格距离 $e^{-C' m^2}$，共至多 $e^{C''m^2}$ 个位置。每个预定位置的有界非负误差均值至多 $Ce^{-cm}$，由该页 (5) 的最大不等式及并集界即得。故允许按报告历史选位置，再给出斜率在未标记先验下的近似。这里仍然是先给报告、再对真实振幅取条件均值。若在后验内还用依赖真实振幅的 [Stein 核](../plateau/stein.md) 加权，则 (10) 尚不适用。
