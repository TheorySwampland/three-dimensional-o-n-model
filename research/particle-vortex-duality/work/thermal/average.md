# 由稀疏尺度的二点上界取得全局电荷

**条件推导，待复核。** [原格电荷识别](detect.md)中临界标准柱曲率的一致界可以减至一个二点级数条件。连续的强局域流另有先取格距极限的版本。

## 原格的条件

在 $\beta_\chi$ 用[横向单频](../bound/selection.md#判据)
$$
      Y_S=S\,\big[\widehat K_{00}(0,1/S,0)+2-2\cos(1/S)\big],
                     \qquad S=2^j,\quad j\ge1 .
$$
其中 $K$ 是整数净流协方差。只要求
$$
 \boxed{\qquad
             \sum_{j\ge1}\frac1{1+Y_{2^j}}=\infty .
            \qquad}                                                \tag{1}
$$
例如任一条无界半径列上存在同一枚有旋窗方差上界便足够。由[方差与单步](../match/pair.md#一个窗读出尺度)，这是该列的 $Y$ 上界，邻近的二幂由单轴 Stieltjes 比较保持。这里没有要求该列有正密度。此推论只用该处方差与 $Y$ 的比较，不用磁见证。

于是对任意 $0<b_R\le\beta_\chi$，包括原格 $b_R=\beta_\chi$，取
$$
     a_j=(1+Y_{2^j})^{-1},\qquad
              Z_R=\sum_{j=I_R}^{J_R}a_j,\qquad
              \bar Q=Z_R^{-1}\sum_{j=I_R}^{J_R}a_j Q[2^j].
$$
可令 $2^{I_R}\ge e^R,\ Z_R\ge\exp(e^R)$，终点 $J_R$ 有限。以此代入[实际读数 (2)](detect.md)的中间平均，[结论 (3)](detect.md)全部成立。进一步在[特殊周期质量势](flux.md)中将 $D_R$ 换成所用最大半径或更大，并按同一组权重作正时间多项式，那里的一次磁通与反射平方检验也成立。实际上单磁通系数的总量估计仅需取非负权之和为一。

**证明。** 按[逐温度轴值](../bound/heating.md#二次型比较给逐温度的紧性)，任意 $s\ge1$ 的法向实流反射平方至多 $C s^{-3} b_{\rm c}(s)$，$b_{\rm c}(s)=Y_s/s$。由[单步的乘子控制](../../../ising-to-o-n/work/ward/step.md#从平面绝对和到各向点态上界)，
$$
          b_{\rm c}(s)\le C b_{\rm c}(S)(1+S^2/s^2).
$$
只在真空侧撤去 $s\asymp1/u$ 的传播，按面积求和，得对 $0<u\le2$，
$$
     \|P_u Q_{\chi,S}\Omega\|
         \le C\sqrt{1+Y_S}\left[(Su)^{3/2}+(Su)^{5/2}\right].
                                                                    \tag{2}
$$
$u$ 为固定正量或更大时直接用 $C S^2$。$\|F_R\|_\infty$ 的代价不进入 (2)。

按[厚度补偿后的真空向量](detect.md#真空代价) $v_S=e^{WH} Q[S]\Omega$，由时间测试及 (2) 在 $u\asymp 1/S$ 以下和以上分壳，
$$
 \begin{aligned}
    \|P_u v_S\|&\le C\sqrt{1+Y_S}\min(1,(S u)^{3/2}),\\
    \|(1-P_u)v_S\|&\le C_l\sqrt{1+Y_S}\,(1+S u)^{-l}
                     \qquad(l\ge0).
 \end{aligned}
$$
所以 $|\langle\sqrt{a_i}v_{2^i},\sqrt{a_j}v_{2^j}\rangle|
                    \le C2^{-3|i-j|/4}$，将能量在 $2^{-(i+j)/2}$ 切开即可。按此矩阵的行和，
$$
                 \|e^{WH}\bar Q\Omega\|^2\le C/Z_R .
$$
这就是所缺的真空代价。其余步骤的误差只读最小尺度及总权一，故在 (1) 下仍成立。这里没有证明临界 XY 满足 (1)。

## 连续空间与全局生成元

另在[强局域磁流实现](../insertion/strong.md)中工作，取实 $\chi$ 在空间半径二的球为一，实 $g$ 支在 $(-1,1)$，二者光滑紧支且 $\int g=1$。写
$$
     Q_L=\int j_M^0(t,x)L^{-1}g(t/L)\chi(x/L)\,dt\,d^2x,\qquad
         Q_{\rm int}\text{ 为全局内部旋转的自伴生成元}.
$$
令 $\sigma$ 是 $j_M^0$ 的真空点能量测度，$\int e^{-tE}d\sigma(E)=-S_{\tau\tau}(t,0)$。取任何 $L_j\ge1$，$L_{j+1}\ge2L_j$。只假设有 $B_j\ge1$ 满足
$$
 \begin{aligned}
       L_j^4 \sigma([0,u/L_j])&\le B_j(u^3+u^5)
                               \qquad(u>0),\\
                    \sum_j B_j^{-1}&=\infty .
 \end{aligned}                                                       \tag{3}
$$
例如标准柱界给全尺度 $B_j=C$。若同列格距 $R$ 对每个固定 $j$ 有
$\limsup_R Y_{L_j R}\le C B_j$，则 (3) 也成立，增大常数即可。确由 (2) 之前的单点反射估计先在固定物理时间 $t=L_j/u$ 取极限，再在正谱保留 $E\le1/t$ 即得。该尺度要求与原格 (1) 的取限顺序不同。

定义 $Z_{M,N}=\sum_{j=M}^N B_j^{-1}$，取 $M\to\infty,\ Z_{M,N}\to\infty$，则
$$
 \boxed{\quad
    \mathcal Q_{M,N}=Z_{M,N}^{-1}\sum_{j=M}^N B_j^{-1} Q_{L_j}
       \ \longrightarrow Q_{\rm int}
                          \quad\text{强预解收敛},\qquad
        e^{is\mathcal Q_{M,N}}\longrightarrow e^{is Q_{\rm int}}
                                             \quad\text{强收敛}.
        \quad}                                                     \tag{4}
$$
第二项在紧角度段一致。对任一固定紧支实时间磁流多项式 $A$ 的真空向量，第一项还有所有能量图范数中的收敛。

事实上真空向量中 $Q_L$ 的乘子为 $L^2\widehat g(\pm L E)\widehat\chi(\pm L\mathbf p)$。用 (3) 作前述同样的分壳，任取固定非负整数 $m$，有
$$
     \|(1+H)^m\mathcal Q_{M,N}\Omega\|
                                       \le C_m Z_{M,N}^{-1/2}.
$$
额外能量幂由 $L_j\ge1$ 和时间 Fourier 快降支付。对足够大的 $M$，按[内区交换子](../insertion/charge.md#局部电荷)，$\mathcal Q_{M,N}$ 与 $Q_{\rm int}$ 在 $A$ 上给出完全相同的导子，故
$$
        (\mathcal Q_{M,N}-Q_{\rm int})A\Omega
                        = A \mathcal Q_{M,N}\Omega .
$$
由[逐带能量估计](../insertion/strong.md#从板读出实时间算子)得图范数收敛。有限个局部荷的实线性组合也由该文的能量及对易子界得本质自伴。紧支磁流词是全局内部角荷的核心，因为其线性包稠密且每个词只有有限个内部 Fourier 荷，投影到每个荷后仍是这类词。对 $(Q_{\rm int}\pm i)A\Omega$ 用预解恒等式及自伴预解的范数界即得强预解收敛。酉群亦可在定荷词上直接用
$\|(e^{is\mathcal Q_{M,N}}-e^{isq})A\Omega\|
       \le |s|\|(\mathcal Q_{M,N}-q)A\Omega\|$，再按稠密性推广。

这给由分离流构造的荷的一种多尺度取限。单枚半径的截断电荷并未要求在真空上强趋于零。
