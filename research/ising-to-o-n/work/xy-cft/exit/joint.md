# 整表与粗检验只需保留一次共同噪声

**条件推导，待复核。** 沿用[相接格表](globe.md)与[双侧比较](assemble.md)的 $P,Q,Q'$、$D=\epsilon^K$、短盒半径 $M=\lceil\epsilon^{-\kappa}\rceil$，$n\lesssim\epsilon^{-6}$。下文只用
$$
   H(p,q)\le C D\epsilon^{-12},\qquad e_{j,R}\le D^8,\qquad
   H(p_{B_j},q_{B_j})\le C D M^{C_0},
                                                          \tag{1}
$$
以及[一根的稀有事件界](factor.md#三种几何)。$R=p,q$ 表两场的真实报告密度，$B_j$ 为含第 $j$ 格的短盒，事件只需在下文所用的平坦中心区。$e_{j,R}$ 为[真实单点条件距离](globe.md#一张相接的表)。短盒在此区按平移选择，$C_0$ 固定。无需整块条件屏蔽，也未使用局部原函数。

取[两个真实概率](factor.md#两个真实概率)的有界函数
$$
   \ell=(q-p)/(q+p),\quad A_p=2\ell+\ell^2,\quad A_q=\ell^2 .
$$
$Y=X+Z$ 为细格报告，$Z$ 为标准独立高斯。真实场 $P,Q'$ 下，任取[粗表及解码](decode.md#细格中解码粗表)
$$
   S_a=\Phi(\varphi_a),\quad G(v)=\mathbb E_\xi f(v+\xi),
        \quad F=G(S),\quad A_{aj}=\epsilon^{3-\Delta_P}\varphi_a(x_j),
        \quad \widehat S=AX .
$$
实分量展平，$j$ 在平坦格中一一对应一处坐标和一个分量，其余列置零。这里 $\xi$ 为标准高斯，$|f|\le1$，$f$ 内部不变，粗支撑半径 $C m$，$1\le m\le\epsilon^{-1/20}$，$D/2\le\omega\le1$。要求 $\|f(S+\xi)\|_2\le C\omega$ 在 $P$ 上，在 $Q'$ 上可放宽至 $C\epsilon^{-1}\omega$，真实粗 Hellinger 最优检验满足此项。置
$$
   J(Y)=\mathbb E_\xi f(AY+(I-AA^*)^{1/2}\xi),\qquad
   \overline A_R(X)=\mathbb E_Z A_R(X+Z).
$$
取[粗表响应](broad.md)的 $\eta>0$，再生阶 $k>3K+50$，$K$ 充分大后取 $\kappa$ 充分小。下文 $\mathbb E_*$ 平均空间旋转和格移，格表允许在固定比例的中心区外变化。则有同一常数 $c_\epsilon$，使任意小的固定 $\theta>0$ 都有
$$
\begin{aligned}
 \mathbb E_*\operatorname{Cov}_R(A_R(Y),J(Y))
   &=\mathbb E_*\operatorname{Cov}_R(\overline A_R(X),F)
      +\mathbf1_{\{R=p\}}c_\epsilon N_P(F)\\
   &\quad +O_\theta(D\epsilon^{\eta/2}m^B\omega^{1-\theta}).
                                                               \tag{2}
\end{aligned}
$$
$N_P$ 是磁振幅导数。$B$ 固定，可与 $\theta$ 无关。$c_\epsilon$ 与粗表无关。因此对[插值余项](far.md#增加严格收缩的坐标) $R_F$ 可直接把 $J$ 换成只读真实场的 $F$，对表上各项线性组合即可。$R=q$ 时右边第一项仍保留，本文没有把整表 $\ell^2$ 的配对直接抛掉。

## 共同噪声参数

记 $U_t=tAZ+(I-t^2AA^*)^{1/2}\xi$，$0\le t\le1$。给定场后 $Z,U_t$ 均为标准高斯，交叉协方差为 $t A^*$。对任意光滑 $B_0=B_0(Y)$，按高斯协方差微分得
$$
     \frac{d}{dt}\mathbb E_R[B_0(Y) f(\widehat S+U_t)]
          =\sum_{a,j} A_{aj}\,
                        \mathbb E_R[\partial_j B_0(Y)
                                         \,\partial_a f(\widehat S+U_t)].
                                                               \tag{3}
$$
测试导数统一理解为先对 $\xi$ 积分。因 $\operatorname{tr}(AA^*)\le C m^3\epsilon^{3-2\Delta_P}=o(1)$，该条件高斯协方差介于 $I/2$ 和 $I$。对任意单位方向的固定一、二阶导数，条件积分 $G_{t,I}$ 满足
$$
    |G_{t,I}|\le C,\qquad \|G_{t,I}\|_{2,R}\le C\epsilon^{-1}\omega .
$$
事实上用条件 Hermite 多项式和条件 Cauchy 即可，$\widehat S$ 与 $S$ 的高斯卷积距离由再生误差 $O(m^{3/2}\epsilon^k)$ 控制。并且，若 $E$ 只读任一参与格的短盒，则
$$
       \mathbb E_R[\mathbf1_E |G_{t,I}|]
                  \le C\epsilon^{-2}\omega\Pr_R(E)+C D^8.            \tag{4}
$$
在 $|\widehat S-S+t A Z|\le1$ 时，条件导数核对中心为 $S$、协方差 $I$ 的高斯有一致二阶范数。具体地把核写成 Hermite 因子乘移位高斯，缩协方差的密度比至多 $\det(I-AA^*)^{-1/2}$，移位的各固定阶矩一致有界，因子只用所给固定个方向。故 $|G_{t,I}|\le C(\mathbb E_\xi |f(S+\xi)|^2)^{1/2}$。补集由再生和噪声的任意高阶界为 $O(D^8)$，再用[空环 (2)](rare.md#粗读数)得 (4)。上述解释使 (3) 对有界可测 $f$ 同样成立，也可先行高斯光滑。

在 (3) 取 $B_0=A_R$。代入[含一根的导数差 (3)](factor.md#只需一根满足局部事件界)，由 (4) 可在右侧将 $\partial_j A_p$ 换为 $2\partial_j\ell_{B_j}$，$\partial_j A_q$ 换为零，合计代价至多 $C\epsilon^{-C_1}D^{1.1}\omega$，$C_1$ 可在 $K$ 前固定。这里 $\ell_{B_j}$ 由短盒的两密度同式组成。这一步可以直接使用，因 $A_{aj}\ne0$ 的 $j$ 全在平坦中心区，事件与 $G_{t,I}$ 可以共用所有报告噪声。

## 第二次微分只有相邻格

只剩第一场。对 $\partial_j\ell_{B_j}$ 再用 (3)，此时 $\partial_a f$ 的再一次微分仍由 $G_{t,I}$ 解释。将 $t$ 换回零的代价至多
$$
    C\sum_{a,j}\sum_{b,l\in B_j}^{*}
            |A_{aj}A_{bl}|\,\|\partial_{jl}\ell_{B_j}\|_2
                                       \sup_t\|G_{t,ab}\|_2 .
$$
星号表示 $l\in B_j$，$b$ 遍历所有粗坐标。固定 $0<\zeta<\eta/20$，由[短盒高阶导数 (7)](turn.md#混合导数的局部版本)与 (1)，取 $\kappa$ 足够小，所有这些二阶导数和一阶导数的某个 $p_1>2$ 阶范数至多 $C D\epsilon^{-\zeta}$。在第一场条件 Cauchy 直接给 $G_{t,ab}$ 的二阶范数 $O(\omega)$。可用的 $j$ 至多 $C m^3\epsilon^{-3}$ 个，$l$ 至多 $C M^3$ 个，每处有界个非零粗坐标，因此总代价至多
$$
                 C D\omega m^3 M^3\epsilon^{3-2\Delta_P-\zeta}.
$$
这一步没有对整表的任意两列同时付出一次阶数二的误差。

在所得零次和一次项中，用 $S$ 代 $\widehat S$ 的合计代价至多 $C\epsilon^{-10} m^3\epsilon^k$，仅需有界核与再生。零次就是 (2) 中的 $\operatorname{Cov}_R(\overline A_R(X),F)$。一次为
$$
          \sum_{a,j} A_{aj}
              \left\langle V_j\,\partial_a G(S)\right\rangle_P,
                \qquad V_j=\mathbb E_Z[2\partial_j\ell_{B_j}(X+Z)] .
$$
在真场中 $V_j$ 是支在半径 $s=C M\epsilon$ 内、$p_1$ 阶范数至多 $C D\epsilon^{-\zeta}$ 的内部向量分量。由[最低磁层投影 (3)](broad.md#插值与结论)首项为 $s^{\Delta_P}$ 乘同一标量 $b(V)$ 及点磁腿。所有平坦短盒均为同一局部规则在整格中的平移，转动整个表时也取同一规则。格移平均后，首项恰为
$$
    \epsilon^{-\Delta_P}s^{\Delta_P}b(V)
        \sum_a\int\big\langle
              \varphi_a(x)\cdot\phi(x)\,\partial_a G(S)\big\rangle_P\,dx
                     =c_\epsilon N_P(F).
$$
余量至多 $C_\theta D\epsilon^{-\zeta-\Delta_P}s^{\Delta_P+\eta}m^{B}\omega^{1-\theta}$。令 $\kappa$ 充分小并在前面选 $K/10>C_1+10$，即得 (2)。

同一结论适用于固定支撑、固定 $C^k$ 界的复指数窗，取 $m=\omega=1$。可对实部与虚部各放一行，取复系数向量 $v$ 使 $\Phi(f_0)=v\cdot S$，把 $f(y)$ 换成 $\exp(\mathrm i v\cdot y+v\cdot v/2)$，点积双线性。$\xi$ 积分后是[复指数去噪](entire.md#保留复振幅的格胞证明)。各阶导数的统一固定矩由磁窗和高斯指数矩得出，在 (4) 的用途上直接用[导数差的高矩版本](factor.md#只需一根满足局部事件界)。其余步骤只用 Cauchy 和对应的点磁腿公式。

平坦区随整张网格共同作固定正倍率 $\lambda$ 的伸缩和有界平移时，以上将实际格宽写成 $\lambda\epsilon$ 即可。若 $Q'$ 采用全局固定的 $\epsilon^{\Delta_Q-\Delta_P}$ 改幅而离散报告按各自维数归一，则换用 $(\lambda\epsilon)^{\Delta_Q-\Delta_P}$ 的 $Q'$ 来解码。两者差异须在最终撤回磁场单位时处理。每项 $c_\epsilon N_P$ 在各次伸缩下分开消失，不要求常数相同。
