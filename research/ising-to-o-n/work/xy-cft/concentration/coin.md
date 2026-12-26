# 一张正负扰动表上的高斯主项

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$ 取标度协变磁场极限，实二点为 $\delta_{ab}|x-y|^{-q}$，无接触，$1<q=2\Delta<2$。以下试验每个位置只读一次有界磁函数，**无掩膜、无后验、无未知最优化**。特殊共形扰动每块只用一个公平符号，另用有界独立平移。共形性等价于回答和在体积平方根量级上仍有正概率。这个概率下界尚待由原格证明。

## 一盒试验

取 $N=2^n$，在 $Q=[0,N)^3$ 内作二进嵌套分块，最小边长为一，样点是半整数格心。令
$$
               \epsilon_n=\tau(1+n)^{-1/4},\qquad 0<\tau\ll1
$$
其中 $\tau$ 为固定几何常数。给定一根坐标单位向量 $e$。每个边长 $l$ 的块 $P$ 上，独立抽公平符号 $\sigma_P$ 和单位球内均匀向量 $a_P$，所有变量相互独立并与场独立。取
$$
             g_P(x)=c_P+\epsilon_n l^{1/2}a_P
                    +g_{\epsilon_n l^{-3/2}\sigma_P e}(x-c_P),
       \qquad
             g_b(x)=\frac{x-|x|^2 b}{1-2 b\cdot x+|b|^2|x|^2}.
$$
$c_P$ 为块心。令 $G_i$ 为从最低层中心 $i$ 的所在块至根依次作用所得的合映射。所有位置均保留。

取支在单位球的固定实两分量光滑窗 $f$。令 $A$ 为[两色反号各自偶的中心奇余弦差](letter.md#试验)，$|A|\le1$，写
$$
        F(b)=E_\Phi A(\mathscr M_{g_b}\Phi),\qquad
        w=e\cdot\nabla F(0),\qquad
                \mathscr M_g\Phi=\omega_g^\Delta\Phi\circ g.
$$
$F$ 在零附近光滑，且 $F(-b)=-F(b)$。令 $T_i(x)=i+x$。给定场和整张几何表 $\Gamma$，各处符号 $Y_i\in\{-1,1\}$ 独立生成，均值为
$$
                   \lambda A(\mathscr M_{G_i\circ T_i}\Phi),
                              \qquad 0<\lambda\le1/2
$$
其中 $\lambda$ 可从开始固定。也可直接取上式的值作 $Y_i$，省去最后的私有随机数。

定义一个实际回答和与一个只用几何符号的和
$$
       X_n=N^{-3/2}\sum_i Y_i,\qquad
       Z_n=\sum_{l=1,2,\ldots,N}
                      (l/N)^{3/2}\sum_{P:\,|P|=l^3}\sigma_P .
$$
$l$ 只遍历二幂。则
$$
 \boxed{\qquad
        \|X_n-\lambda\epsilon_n w Z_n\|_2\le C,\qquad
         \frac{X_n}{(1+n)^{1/4}}
                \ \Longrightarrow\ \mathcal N(0,\lambda^2\tau^2 w^2).
 \qquad}                                                            \tag{1}
$$
$C$ 可依赖 $f$ 和场。每个固定 $n$ 的试验可先用原格光滑磁窗作和，沿该格距列取极限，再送 $n$ 趋于无穷。使用符号时，整个 $(X_n,(\sigma_P)_P)$ 的离散联合概率都收敛，只须固定几何参数后用有界连续函数再对参数积分。

## 磁涨落

有
$$
              E_\Gamma\operatorname{Var}(X_n\mid \Gamma)\le C.      \tag{2}
$$
私有回答噪声只付一。其余按[不删点的支链方差 (2)](free.md#无掩膜时控制跨缝相撞)，位移幂取 $1/2$；[偶部相消](cancel.md#关于-b-的奇部)只用各层中心反演对称及几何上界，余弦由[阶乘求和](letter.md#一块的符号和)处理。这里不必让特殊参数有密度。说明平移幅度 $\epsilon_n$ 趋零时常数的一致性。

在该文的成块比较中，若分叉的最高层为 $M$，只有中心原距离不超过 $C \epsilon_n \sqrt M$ 时才需单独处理相撞。其余远块仍可用同一反射界，因为非共同位移至多 $C_1\epsilon_n \sqrt M$。写 $d=\epsilon_n\sqrt M$，相撞项出现时 $d\ge c_1>0$。跨一张 $M$ 面的有序对数至多 $C N^3 d^4/M$。在一侧对 $a_P$ 积分，单对协方差绝对值平均至多 $C_p d^{-p}$，$2<p<\min(2q,3)$。因此除去 $N^3$ 后此层的费用至多
$$
                      C_p\,\epsilon_n^{4-p} M^{1-p/2}.
$$
沿二幂可和，给出 (2)。

## 对每层符号的一次线性项

把 $G_i\circ T_i$ 在中心拆成左侧相似映射与 $g_{b_i}$，其中 $b_i=\tfrac12\nabla\log\omega_{G_i}(i)$。于是给定 $\Gamma$，
$$
                        E[Y_i\mid\Gamma]=\lambda F(b_i).
$$
各层尺度导数偏差之和为 $O(\epsilon_n)$，且 $|b_i|\le C\epsilon_n$。设 $\Delta_P$ 表重抽一枚边长 $l$ 的块的整组参数，$i\in P$。有
$$
       \Delta_P b_i = \epsilon_n l^{-3/2} \Delta_P\sigma_P\,e
                               +O(\epsilon_n^2 l^{-3/2}).           \tag{3}
$$

确实，把更细层合映射记 $h$，更粗层合映射记 $U$。[标架公式](cancel.md#有限树与块心标架)给
$$
  b_i=b(h,i)+Dh(i)^\top\!\left[
              b(g_P,h(i))+Dg_P(h(i))^\top b(U,g_P(h(i)))\right] .
$$
$Dh(i)=I+O(\epsilon_n)$。第一枚方括号内的项在整个 $P$ 的固定倍范围等于
$\epsilon_n l^{-3/2}\sigma_P e+O(\epsilon_n^2 l^{-2})$。第二项中 $b(U,\cdot)$ 及其一阶导数分别为 $O(\epsilon_n l^{-3/2}), O(\epsilon_n^2 l^{-3})$，由 Möbius 公式在中心移心即可。改变的自变量与导数矩阵幅度至多 $C\epsilon_n l^{1/2},C\epsilon_n l^{-1/2}$，故得 (3)。

令 $R_n=E[X_n\mid\Gamma]-\lambda\epsilon_n wZ_n$。由 (3) 及 $F$ 的二阶导数有界，
$$
                   |\Delta_P R_n|\le C\epsilon_n^2(l/N)^{3/2}.
$$
全表关于盒心反演时，相位符号及平移向量反号，$R_n$ 的均值为零。独立变量方差分解给
$$
             E R_n^2\le C\epsilon_n^4
                      \sum_{l\le N}(N/l)^3(l/N)^3\le C .
$$
这与 (2) 合并给出 (1) 首式。$Z_n$ 的每层方差为一，全部项独立，最大单项除以 $\sqrt{1+n}$ 后至多 $(1+n)^{-1/2}$，故 $Z_n/\sqrt{1+n}$ 收敛到标准正态，证明 (1)。

## 只看一个区间或一个符号

若 $w=0$，则 (1) 给出全部 $X_n$ 一致二阶有界。若 $w\ne0$，则对任意固定 $T$，
$$
                   \Pr(|X_n|\le T)\longrightarrow0 .
$$
于是全场共形性等价于对每个 $f$ 与坐标方向 $e$ 存在 $T<\infty$ 使
$$
                     \boxed{\quad
             \limsup_{n\to\infty}\Pr(|X_n|\le T)>0 .
                     \quad}                                         \tag{4}
$$
只须一套可数稠密窗。因为 $w$ 对所有窗均为零等价于[分离磁矩的无穷小共形律](../packing.md#构造局部读数)，再由无接触及矩确定性得到全场结论。这里可逐窗逐方向选择不同的子列。

若采用真正的符号回答，还可只看一次符号相关。约定 $\operatorname{sgn}(0)=0$。$w\ne0$ 时由 (1)，
$$
          E\big[\operatorname{sgn}(X_n)\operatorname{sgn}(Z_n)\big]
                               \longrightarrow \operatorname{sgn}(w).
$$
$w=0$ 时这个相关的绝对值一致远离一。确实给定场与几何后，条件均值的二阶矩一致有界，因此以至少 $1/2$ 的概率落在某个固定有界区间。给定这些资料，归一化私有回答噪声的方差在 $[3/4,1]$，各项绝对值至多 $2N^{-3/2}$。故在上述事件上正负两种符号的条件概率都有一致正下界。可由任意违反者子列再令其条件方差和条件均值收敛，对有界小项作独立中心极限定理，得到非退化正态的两侧概率，产生矛盾。因此也可用每个 $f,e$ 的相关绝对值下极限严格小于一代替 (4)。
