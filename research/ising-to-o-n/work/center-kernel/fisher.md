# 相邻端面似然的整层梯度与条件熵

## 一　结论

取三维最近邻单位球面模型，$N\ge2$、$\beta>0$ 固定，横截面 $\Lambda$，$A=|\Lambda|$。用[能量读数](band.md)的真实自由柱，$T$ 按首值归一，沿一侧从中心向外走。将 $a_j=T^{L-j}b/\sqrt Z$ 延长到 $-L\le j\le L$，写
$$
       B_j=\log(a_j/a_{j-1}),\qquad
       M_j=p_j(B_j),\qquad m_j=M_j-M_{j-1}
$$
其中 $p_{-j}=p_j$。$B_j$ 要求 $j\ge-L+1$，$m_j$ 要求 $j\ge-L+2$。这里 $M_j$ 表示一步似然的平均，不是两分支的最大值。记 $\nabla$ 为乘积球面的梯度。

**定理。** 有常数 $C$ 只依赖 $\beta,N$，对 $-L+2\le j<L$ 和 $u\ge C$ 有
$$
 \boxed{\quad
    \mathbb E_{p_j}|\nabla B_j|^2
      \le C\sqrt A\left(
             u m_{j+1}+\frac{m_j}{u}+ A e^{-u^2/C}\right).
 \quad}                                                             \tag{1}
$$
左端是整层所有格点的梯度平方和，条件中没有删去格点或另加观测噪声。若 $A\le C_0 L^2$，则特别有
$$
       \boxed{\quad
       \sum_{|j|\le L/3}\mathbb E_{p_j}|\nabla B_j|^2
                         \le C' L\log^{5/2}(2L) .
        \quad}                                                       \tag{2}
$$
直接将一层的条件熵损失用于每点预报再求和，会在 (1) 右端付 $A$ 倍。本页通过真实中层通道的热扰动减小这个因子。式 (2) 是在全部相应的**真实层**上求和。

## 二　延长一层的条件熵

沿柱取三层 $U=X_{j-1},X=X_j,Y=X_{j+1}$，原律记为 $P$。定义 $Q$ 如下。先按同一个原律抽 $U$，再把从 $U$ 出发向正侧的柱延长一层，抽取前两步。于是
$$
 \begin{aligned}
 r&=\frac{dP}{dQ}
        =\exp(B_{j+1}(Y)-B_{j-1}(U)),\\
 g&=\frac{dP_{U,X}}{dQ_{U,X}}
        =\exp(B_j(X)-B_{j-1}(U)),\\
 D(P\Vert Q)&=m_j+m_{j+1},\qquad
 D(P_{U,X}\Vert Q_{U,X})=m_j .
 \end{aligned}                                                       \tag{3}
$$
确实，原后两步的条件密度为 $T(U,X)T(X,Y)a_{j+1}(Y)/a_{j-1}(U)$，新柱把两个 $a$ 指标都减一。只看第一步时同理。因而 $m_j,m_{j+1}\ge0$，分别是第一步、第二步的条件相对熵。这是[端部预测](../ising-ii/prism/bridge.md#沿柱的分解)在同一半长上的写法。

在实际模型上有
$$
                   |\log r|+|\log g|\le C A .                       \tag{4}
$$
因为 $a_{i-1}/a_i$ 是一次延长端部的权在原臂上的条件平均，端部新层以及新层与上一层之间的总指数绝对值至多 $C_\beta A$。首值归一的对数常数也是 $O_\beta(A)$，而且在 (3) 中相消。

## 三　热扰动的恒等式

两律中给定 $U,Y$ 后 $X$ 的条件密度完全相同，记为 $k$，则
$$
 k(x\mid U,Y)\ \propto\
       \exp\left(\beta\sum_{\{i,l\}\text{ 水平边}} x_i\cdot x_l
                       +\beta\sum_i x_i\cdot(U_i+Y_i)\right).
$$
令 $\Delta_i$ 为第 $i$ 点球面的 Laplace 算子，号数约定为非正，置
$$
     S_i=\frac{\Delta_i k}{k},\qquad
           S=\sum_i S_i,\qquad
     H=r\log(r/g)-r+g .
$$
有
$$
 \boxed{\qquad
       H\ge0,\qquad \mathbb E_Q H=m_{j+1},\qquad
          \mathbb E_{p_j}|\nabla B_j|^2=\mathbb E_Q[H S] .
       \qquad}                                                       \tag{5}
$$
前两项由 (3) 和 $g=\mathbb E_Q[r\mid U,X]$ 即得。为证末式，先注意 $r$ 不读 $X$，于是 $\mathbb E_Q[r S]=\mathbb E_Q[r\log r\,S]=0$。把两律在 $U,X$ 上的密度分别写为 $p,q$，则
$$
       \mathbb E_Q[H S]=\int\big(-\Delta_X p\,\log g+g\,\Delta_X q\big)
                      =\int p|\nabla_X\log g|^2 .
$$
第一步先按 $Y$ 积分，第二步在球面上分部积分。由 (3)，$\nabla_X\log g=\nabla B_j$。所有密度在固定有限柱上严格正且光滑。也可理解为将 $X$ 各点的通道在零处以热方程作一次微扰，输出相对熵的负导数就是 (5)。

给定水平层的一种无内部边的颜色以外的自旋和 $U,Y$，这一颜色上的 $S_i$ 条件独立、均值为零且一致有界。事实上单点场 $h_i$ 的模至多 $6\beta$，
$$
               S_i=|\Pi_{X_i}h_i|^2-(N-1)h_i\cdot X_i ,
$$
$\Pi_x$ 表示向球面切空间的投影。故两种颜色分别取条件指数矩再用 Cauchy 给出
$$
       \max\{P(|S|>t),Q(|S|>t)\}\le C e^{-c t^2/A}
                       \qquad(t\ge0) .                               \tag{6}
$$
此处用横向矩形自由格；一般有界度图可作有界数目的着色，结论也成立，常数再依赖于度数界。

## 四　对补项换密度

令 $\widehat Q=g Q$。它在 $U,X$ 上与 $P$ 一致，且 $D(\widehat Q\Vert Q)=m_j$。不能把 $\widehat Q$ 下的 $S$ 尾直接当成 (6)，因为 $Y$ 的条件律已经变动。在 $t\ge C_1\sqrt A$ 时，二元相对熵给出
$$
         \widehat Q(|S|>t)
            \le C e^{-c' t^2/A}+\frac{C A m_j}{t^2}.                  \tag{7}
$$
例如若 $q_0=Q(|S|>t)$，则在 $\widehat Q(|S|>t)>\sqrt{q_0}$ 时，将相对熵投影到此事件，得下界
$\widehat Q(|S|>t)(\tfrac12\log(1/q_0)-1)$。选 $C_1$ 充分大即得。其余情形直接用 $\sqrt{q_0}$。

由 (4)，$0\le H\le C A r+g$。结合 (6)、(7)，对 $s=u\sqrt A$ 有
$$
 \begin{aligned}
    \mathbb E_Q[H |S|]
       &\le s\,m_{j+1}
           + \int_s^\infty\big(C A P(|S|>t)+\widehat Q(|S|>t)\big)\,dt\\
       &\le C\sqrt A\left(u m_{j+1}+A e^{-u^2/C}+m_j/u\right).
 \end{aligned}
$$
与 (5) 合并就是 (1)。这里线性主项付第二步熵损失，换密度的代价只付第一步损失乘 $1/u$。

## 五　对实层求和

每个 $M_j$ 都非负。确实 $p_j(e^{-B_j})=\langle b,T^{2L+1}b\rangle/Z\le1$。又由[自耦合检验](../center-time/concave.md#联合凸性)取测试 $a_j$，有 $M_j\le V_j=V_T(p_j)$。写 $\mathcal A_j$ 为[真实路径代价](action.md#结论)的第 $j$ 步代价。由 $V_j\le2\mathcal A_j$ 和[端部上界](../ising-ii/center.md#结论)，
$$
         \sum_{j=1}^{\lfloor L/2\rfloor} M_j
                \le 2\sum_{j=1}^{\lfloor L/2\rfloor}\mathcal A_j
                \le q_L\le C A\log^2(2L)/L .
$$
$M_j$ 随 $j$ 不减，所以 $M_{\lfloor L/3\rfloor+1}\le C_{C_0}\log^2(2L)$，全部所需的 $m_j$ 之和也至多为这个界。取 $u$ 为 $\sqrt{\log(2L)}$ 的充分大固定倍数求和，得 (2)。有界的过小 $L$ 只在指标已定义时使用结论。

此外，由 $d_j/d_{j-1}=a_{-j}/a_{1-j}$，整层边缘之间有
$$
                     \log(p_j/p_{j-1})=B_j-B_{1-j}.
$$
但 $B_{1-j}$ 的 (1) 使用的是 $p_{1-j}=p_{j-1}$，$B_j$ 的 (1) 使用的是 $p_j$。两项在不同边缘上受到控制，尚不能直接得到对同一边缘的相对 Fisher 信息上界。
