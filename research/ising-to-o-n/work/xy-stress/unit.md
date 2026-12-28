# 两个立方分量的常数定标

**研究推导，待复核。** 三维零场最近邻铁磁 XY，取磁化率端点 $\beta_\chi$ 的全格自由态。假定方差归一的磁场有[唯一全格距极限 W](../xy-cft/uniqueness.md#结论)。以下使用本单元已有的研究命题。具体输入为

* [W 下的共形性](../xy-cft/comparison/fixed.md#从直臂到共形不动场)、[W 下的柱曲率界](../xy-cft/comparison/entry.md)、[单盒恢复](../xy-cft/aperture/cube.md)和[非零应力与单盒定理](../xy-cft/stress/singlebox.md)。其中 $B>0$ 用[共形时的非零性](../xy-cft/separated/sensor-ward.md)，见[结果表 T26、T27](../xy-cft/result.md)。
* [真格无迹应力 (2)–(4)](../xy-cft/copy/stress.md)及其[无散 Ward 式 (1)](../xy-cft/copy/ward.md)。只用两个互离光滑磁窗，两窗邻域内各自为常速度。

用[固定基准](../xy-cft/stress/ratio.md)的记号。对 $\tau=D,F$ 分别取
$$
 A_D=\operatorname{diag}(1,-1,0),\qquad
 A_F=(e_1e_2^t+e_2e_1^t)/2.
$$
$U_\tau$ 是对应的固定充分大六对模板，$w_\tau(n)=\ell_n(U_\tau)$ 是[反足系数](../xy-cft/stress/gap.md#有限格点上的统一形式)。则
$$
 \boxed{\qquad
         w_\tau(n)\longrightarrow l_\tau\in(0,\infty).
       \qquad}                                                       \tag{1}
$$
故每个同型的固定有界格点读数 $X$ 都有**有号常数** $L_X=l_\tau\lambda_X$，$a^{-3}X$ 的分离核、位置差商及单应力重叠磁窗逐槽给 $-L_X T(A_\tau)$。最近邻一圈的两项 $L_X$ 的符号只取决于 $\lambda_X$。这里的 $l_\tau$ 随所选基准而定。

证明采用 [Ising III 固定单位](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Unit/Calibration.lean#L69) 的次序，先对原格仿射响应的投影系数求和。XY 中使用自由盒一阶预测和可求和的换网误差。无需相邻格长的磁场误差可和，也无须先在任何指定的一圈读数上有下界。

## 把换网误差投到同一枚基准

暂略去 $\tau$。写 $m_s$ 为[自由盒一阶预测](../xy-cft/stress/gate.md)，$c(X)=\lambda_X$，$c(U)=1$。由[有号泛函 (7)](../xy-cft/stress/dual.md#立方投影及极限)，当 $X$ 支在 $Q_s$，$s$ 充分大时
$$
                 |c(X)| w(s)\le C s^3 m_s(X).                       \tag{2}
$$
这个估计对模板及其大小一致。以下 $X$ 总取相同极化。对有界读数先定义 $c$，固定支撑时它也延拓到自由盒可积的读数，只须在支撑盒用截断逼近再投到同型。具体地，任意固定有限组盒上的真律及自由边缘都有相对于乘积先验的有界正密度及有界倒数，故该逼近在所有固定大盒上相容。(2) 与下文使用的[一致消元式 (3)](../xy-cft/stress/moving.md#模板的一致比较)均可逐个有限半径取极限。截断时无需关于格长一致的密度比。

对大整数 $R$，写 $h_R=\zeta_R$，$M_R=(1+\log(1/h_R))^A$，$\mathcal T_R$ 为真格无迹应力，令
$$
 X_R=-R^{-3}\mathcal T_R(A_\tau),\qquad c_R=c(X_R).
$$
这里 $\mathcal T_R(A)=A:\mathcal T_R$，包含格胞强度。$X_R$ 支在 $Q_{r_R}$，$r_R=\lceil C_*R h_R M_R\rceil$，$C_*$ 充分大。$\log(1/h_R)\asymp(\log R)^\delta$，$0<\delta<1$，见[报告参数](../xy-cft/copy/rigid.md)。由真格应力的 (3)、(4)，对 $R\le S\le2R$，
$$
 R^3m_R(X_R)\le C,\qquad
 S^3m_S(X_S-X_R)\le C h_R^\epsilon.
$$
第二式中 $S^3/R^3$ 正好是换格长的因子。两支撑均在 $Q_S$ 中。由 (2) 和慢变的固定倍率一致性得
$$
 \boxed{\quad |c_R| w(R)\le C,\qquad
          |c_S-c_R| w(R)\le C h_R^\epsilon .\quad}                  \tag{3}
$$
这还没有给 $c_R$ 的相对误差，须先证明 $c_R w(R)$ 远离零。

## 在固定正距换成基准

取 $r=r_R$，$t=K r$，$K$ 为[一致消元式 (3)](../xy-cft/stress/moving.md#模板的一致比较)中足够大的固定整数。用从 $r$ 起算的
$$
       N_n(Y)=\max_{r\le k\le n}(k/n)^\nu k^3m_k(Y),
$$
$\nu$ 为[统一空隙](../xy-cft/stress/gap.md)内的固定小正数。由[局部自由盒矩](../xy-cft/copy/stress.md#网和原格模板)及 $m_k\le C m_r$ 对 $k\ge r$ 成立，
$$
      m_r(X_R)\le C (R h_R)^{-3}M_R^C,\qquad
      N_t(X_R)\le C_K M_R^{C+3}.
$$
因此对任意固定 $\rho>0$，$n=\lfloor\rho R\rfloor\ge t$ 时有
$$
 \begin{aligned}
 R^3m_n(X_R-c_R U)
    &\le C_\rho (t/n)^\eta N_t(X_R)\\
    &\le C_\rho h_R^\eta M_R^{C+3+\eta}
      \le C_\rho h_R^{\eta/2}.                                     \tag{4}
 \end{aligned}
$$
这一步保留了起始支撑的半径。只对每个固定模板分别给一个依赖模板的误差常数，不能推出 (4)。

## 两种无散速度确定两个系数

同时抽取两型的 $c_R w(R)$ 趋于 $b_D,b_F$ 的子列，由 (3) 可行。按 (4) 和[固定基准极限](../xy-cft/stress/ratio.md#全分离核与单应力磁窗)，在分离两磁腿上
$$
       \mathcal T_R\ \longrightarrow\ b_D\Pi_D T+b_F\Pi_F T .
$$
$\Pi_D,\Pi_F$ 分别保留无迹对角和非对角部分。确实在两磁腿及根的互离紧集上可各放固定比例小盒，由[多盒预测](../xy-cft/stress/fixed.md#用一阶预测控制全分离核)乘出 (4) 的误差。各立方像用同一系数。把两腿换成互离光滑窗并取在窗旁分别恒定的 $v=\operatorname{curl}U_0$，$U_0$ 光滑紧支，则 $\partial_i v_j$ 的支撑还与两窗有正距。故可直接作 Riemann 求和，不涉及应力接触。磁窗用格胞平均或中心值有相同极限。

比较[真格无散公式](../xy-cft/copy/ward.md#结论)与[标准 Ward 式 (8)](../xy-cft/stress/diagonal.md#非零性与-ward)，得
$$
     \int \partial_i v_j(y)\,
       \left\langle
          [(b_D-1)\Pi_D T+(b_F-1)\Pi_F T]_{ij}(y)
                       \Phi^1(f_1)\Phi^1(f_2)
       \right\rangle d^3y=0 .                                      \tag{5}
$$
两窗各用同一磁单位，整体乘常数不影响 (5)。

给出[两项定标的满秩计算](../xy-cft/extended/stress.md#两次线性求解)在这里所需的部分。先让 $v$ 避开两窗，再将窗收至 $0,x$，$x\ne0$。完整 $T$ 守恒。若 $b_D\ne b_F$，分离区内对角部分的散度必须无旋。由标准三点式，在 $y\to0$ 时，核的首项是非零常数乘
$$
        H_{ij}=y_i y_j|y|^{-5}-\tfrac13\delta_{ij}|y|^{-3}.
$$
余项及其 $k\le2$ 阶导数为 $O_x(|y|^{-2-k})$。令 $d_i=\partial_i H_{ii}$，此处不求和，则对 $i\ne j$，
$$
       \partial_j d_i-\partial_i d_j
            =35 y_i y_j(y_i^2-y_j^2)|y|^{-9}.
$$
取一条右边非零的射线，足够小半径处该项不可能被余项抵消。于是 $b_D=b_F$。再取 $v$ 在第一窗旁等于沿两点连线的常向量，在第二窗旁为零。可将 $\tfrac12 v_0\times y$ 乘局部截断再取旋度实现。此时标准 Ward 右端在两窗收点后是 $|x|^{-2\Delta}$ 的非零方向导数，故共同系数为一。于是全列有
$$
                       c_R w(R)\longrightarrow1.                   \tag{6}
$$

## 对相对误差求和

由 (6)，$c_R$ 最终严格正。现在 (3) 才给
$$
       \sup_{R\le S\le2R}|\log c_S-\log c_R|
                                     \le C h_R^\epsilon .
$$
取二幂区间并在每个区间内用同一估计。因为
$$
       \sum_{j\ge0}h_{2^j R}^\epsilon
          \le C\sum_{j\ge0} e^{-c(\log R+j)^\delta}
          \le C' e^{-c'(\log R)^\delta},
$$
$\log c_R$ 趋于有限实数，$c_R$ 趋于正常数 $c_\infty$。代回 (6) 即得 (1)，$l_\tau=c_\infty^{-1}$。这里有速率的是 $c_R$，没有给 $w(R)$ 或磁场收敛附加速率。

还有一个可直接用于原格的定量结论。由 (4)、刚求的尾界及 $\sup_n n^3m_n(U)<\infty$，对每个固定 $\rho>0$，
$$
 \boxed{\quad
     m_{\lfloor\rho R\rfloor}
        \left(\mathcal T_R(A_\tau)+R^3 U_\tau/l_\tau\right)
                       \le C_\rho e^{-c(\log R)^\delta} .
       \quad}                                                       \tag{7}
$$
任一同型固定 $X$ 若 $L_X\ne0$，按[严格余幂 (2)](../xy-cft/stress/ratio.md)可在 (7) 中用 $X/L_X$ 代 $U_\tau/l_\tau$。若 $L_X=0$，则 $m_n(X)=O_X(n^{-3-\eta})$。已知的[移动宽度](../xy-cft/stress/moving.md)中，$R\to\infty$、$R/n\to0$ 时亦可直接去掉 $w(R)/w(n)$。上述结论均未用磁二点的纯幂振幅。
