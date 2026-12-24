# 擦环前的足迹和实际时间有一个精确二阶差

**研究推导，待复核。** 在[顺时擦环](erasure.md)给出的对角标记律下，占到一点的指示与该点总删量之比在一阶均值上恰为 $1+N/2$。二阶的误差是剩余真空的二荷核限制到旧足迹。在[磁极点](../arrival/puncture.md)的假设下，对所有标记按非负对角权求和后，窗上的这份误差趋零。此处的删圈规则和[按总时长删除](../arrival/law.md)不同，余图二荷的极限常数也不同。

## 给定标记的表

固定有限零场铁磁单位球面图，$N\ge2,\ \kappa=N/2$，沿用[对角标记](erasure.md#一份标记表)的 $P(h),p_S$。给定点集 $S$，取[根闭步 (7)](erasure.md#依次避开及任意标记的真实避开)的联合律。即按指定配对从每个根到它自身各开一条普通桥，后开的桥必须避开先前各根。归一前总质量是 $p_S$。记 $U$ 为全部原路经过的点，包括根。取 $T_i$ 为全部普通桥在 $i$ 的实际时间和，置
$$
      q_i=1-T_i,\quad a_i=\mathbf1_{\{i\notin U\}},\quad
      b_i=1-a_i,\quad d_i=b_i-(\kappa+1)T_i .
$$
剩余真空在平方半径 $q$ 取样。写
$$
        Q_{ij}=q_i q_j K^q_{ij},\qquad
        K^q_{ij}=\frac N{N-1}
             \left(\mathbb E_q(\omega_i\cdot\omega_j)^2-\frac1N\right),
$$
$\omega_i$ 是单位方向。$K^q_{ii}=1$，在零半径处的约定不影响 $Q$。

以下期望用给定 $S$ 的归一概率。任意 $i,j$，允许相同，有
$$
 \boxed{\begin{aligned}
       \mathbb E d_i&=0,\qquad
       \mathbb E d_i d_j=\mathbb E[b_i b_j Q_{ij}],\\
       \mathbb E d_i T_j&=-\frac1{\kappa+1}\mathbb E[b_i Q_{ij}],\\
       \mathbb E[b_i Q_{ij}]&=(\kappa+3)\mathbb E[T_i Q_{ij}].
 \end{aligned}}                                                     \tag{1}
$$
对[给定若干条互不交的擦环路 (6)](erasure.md#依次避开及任意标记的真实避开)也成立，取 $S$ 为所有擦环路经过的点，$U,T$ 仍读原路。

## 额外圈

以 $r$ 表取定之前的整份平方半径，Laplace 核为 $e^{-m\cdot r/2}$。用
$$
 \begin{gathered}
     C=V\setminus S,\quad L=\operatorname{diag}(m)-J,\quad
     A=L^{-1},\quad B=(L_{C,C})^{-1},\\
         W_S=\det L^{-\kappa}\frac{\det L_{C,C}}{\det L},
               \qquad R_I=\frac{\det B_{I,I}}{\det A_{I,I}} .
 \end{gathered}
$$
其中 $V$ 是点集，$B$ 在 $S$ 上补零，$m_i$ 取充分大。按[擦环路的变换 (4)](erasure.md#避开硬点的擦环)，$W_S$ 是上述根闭步与剩余径向配分一起的变换。第一因子是普通真空，第二因子给每个根一段零步停留，以及一份只含碰到 $S$ 的非零步圈的额外圈表，强度为一。确实第二因子先提出 $\prod_{i\in S}m_i^{-1}$，再取对数，剩下的闭步迹幂中完全不碰 $S$ 者均被扣除。按顺序把每枚额外圈归给它碰到的最早的根，按[擦环展开](erasure.md#避开硬点的擦环)恰给每条桥的足迹与时长总和。这里把根的零步停留也计入 $T$ 和 $U$。若固定若干有边的擦环路，变换只多乘这些路的边权积，不改变归一后的表。

在额外圈表上要求避开 $I$，第二因子改用 $L_{V\setminus I,V\setminus I}$ 及相应子阵，恰在 $W_S$ 上乘 $R_I$，由逆阵主子式公式可见。$S\cap I\ne\varnothing$ 时要求不可能，$R_I=0$。以下写 $R_i=R_{\{i\}},\ R_{ij}=R_{\{i,j\}}$，特别 $R_{ii}=R_i$。我们只在 $r=\mathbf1$ 比较，故在 $a_i$ 所指事件上可用 $q_i a_i$ 代替 $a_i$。取一般 $r$ 时则有 $q_i=r_i-T_i$。

## 二点的计算

用 $\longleftrightarrow$ 表示含径向配分的未归一变换除以 $W_S$，即普通真空和额外圈表独立的变换域矩。记
$$
             D=A-B,\qquad Y_i=q_i-\kappa T_i .
$$
在 $r=\mathbf1$ 有 $d_i=Y_i-q_i a_i$。以 $-2\partial_{m_i}$ 分别在两个因子上取时间，得到
$$
 \begin{aligned}
      q_i&\longleftrightarrow 2\kappa A_{ii},
            & T_i&\longleftrightarrow 2D_{ii},\\
      q_i q_j&\longleftrightarrow
                    4\kappa^2 A_{ii}A_{jj}+4\kappa A_{ij}^2,
            & T_i T_j&\longleftrightarrow
                       4D_{ii}D_{jj}+4(A_{ij}^2-B_{ij}^2),\\
      Q_{ij}&\longleftrightarrow 4\kappa(\kappa+1) A_{ij}^2 .
 \end{aligned}                                                       \tag{2}
$$
最后一式可对普通真空使用[高斯列积分](../arrival/wedge.md#全阶的恒等式)。具体地，普通自旋 $s_i=\sqrt{q_i}\omega_i$ 的每一列在变换内是协方差 $A$ 的独立实高斯列，$Q_{ij}$ 按定义是 $\frac N{N-1}[(s_i\cdot s_j)^2-q_i q_j/N]$ 的条件均值。用高斯四阶矩即得。普通真空用圈表示时还有
$$
             Q_{ij}=(\kappa+1)\mathbb E_q
                        \sum_{\gamma\ {\rm 普通}}T_i^\gamma T_j^\gamma .
                                                                    \tag{3}
$$
确实普通真空的对数变换乘 $4\partial_{m_i}\partial_{m_j}$ 得 $4\kappa A_{ij}^2$，这是在同圈上标两次的乘子。

由 $R_i A_{ii}=B_{ii}$，有 $Y_i,q_i a_i$ 的乘子都等于 $2\kappa B_{ii}$。再将 $a_i$ 的限制放进额外圈后加一次 $T_j$，乘子为
$$
       a_i T_j\longleftrightarrow
           2\left(R_i D_{jj}
                 -\frac{R_i A_{ij}^2-B_{ij}^2}{A_{ii}}\right).
$$
这是删 $i$ 的 Schur 补，$i\in S$ 时为零。记 $c=4\kappa(\kappa+1)$ 和 $F_{ij}=4\kappa^2(B_{ii}B_{jj}-B_{ij}^2)$，故
$$
 \begin{aligned}
   Y_iY_j&\longleftrightarrow F_{ij}+c A_{ij}^2,\\
   q_i a_i Y_j&\longleftrightarrow F_{ij}+c R_i A_{ij}^2,\\
   q_i a_i q_j a_j&\longleftrightarrow F_{ij}+c R_{ij} A_{ij}^2 .
 \end{aligned}
$$
第三行用了 $R_{ij}(A_{ii}A_{jj}-A_{ij}^2)=B_{ii}B_{jj}-B_{ij}^2$，同点时两边均为零。相减得 $(Y_i-q_i a_i)(Y_j-q_j a_j)$ 的乘子为 $c(1-R_i-R_j+R_{ij})A_{ij}^2$。同样由 (2) 得 $(Y_i-q_i a_i)T_j$ 的乘子为 $-4\kappa(1-R_i)A_{ij}^2$。与 $Q_{ij}$ 及其避开限制比较即得 (1) 的前两行。

最后，$b_i Q_{ij}$ 和 $T_i Q_{ij}$ 的变换分别为
$$
          c W_S(1-R_i)A_{ij}^2,\qquad
                        2 A_{ii}\, c W_S(1-R_i)A_{ij}^2 .
$$
固定其余 $m$，令 $A_{ii}=(m_i-u)^{-1}$。有 $A_{ij}/A_{ii}$ 与 $m_i$ 无关，$W_S(1-R_i)$ 是常数乘 $(m_i-u)^{-\kappa-1}$。确实若 $i\in S$，分子行列式不读 $i$。否则写 $B_{ii}=(m_i-v)^{-1}$，则 $1-R_i=(u-v)/(m_i-v)$ 恰消去分子的线性因子。故前一变换是常数乘 $(m_i-u)^{-\kappa-3}$，后一变换是前者的 $-2\partial_{m_i}$ 再除以 $\kappa+3$。取回 $r_i=1$ 即得 (1) 末行。各变换回到正正交域内的逐点式，用[擦环的收敛说明](erasure.md#避开硬点的擦环)即可。

## 所有根一起求和

取 $H_i\ge0,\ t>0$，先按
$$
        \frac{p_S \prod_{i\in S} t H_i}{P(tH)}
$$
抽 $S$，再用上面的律，记 $\mathbb E_t$。写
$$
     T_0=\sum_i H_i/N,\quad
     D_H=\sum_i H_i b_i/N,\qquad L_H=H\cdot T/2,\quad
     a=1+1/\kappa,\qquad
     R_H=\sum_{ij}H_i H_j a_i a_j Q_{ij}/N^2 .
$$
于是
$$
 \begin{aligned}
      \mathbb E_t D_H&=a\,\mathbb E_t L_H
                         =T_0-\frac{d}{dt}\log P(tH),\\
      \frac{d^2}{dt^2}\log P(tH)&=\operatorname{Var}_t D_H
                                                        -\mathbb E_t R_H,\\
      \mathbb E_t(D_H-a L_H)^2
         &= N^{-2}\mathbb E_t\sum_{ij} H_i H_j b_i b_j Q_{ij},\\
      0\le N^{-2}\mathbb E_t[H^{\mathsf T}Q H]-\mathbb E_t R_H
         &\le 2(\kappa+3)N^{-2}
                       \mathbb E_t\sum_{ij} H_i H_j T_i Q_{ij}.
 \end{aligned}                                                       \tag{4}
$$
前两行由[避开公式 (2)–(3)](erasure.md#一份标记表)对 $S$ 求和，因 $q_i=1$ 于 $a_i=1$。其余用 (1)，$Q_{ij}\ge0$ 由 (3)。第三行的右端也由末行上界控制。

现在取[磁极点](../arrival/puncture.md#两份多项式)的三维最近邻、[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$、固定有限 $N\ge3$、W 和可积二荷牛顿纪录。使用该页的增边图 $J'$、权 $H$ 和取限次序，先热力学和格距，再 $\delta\downarrow0$。有
$$
 \boxed{\begin{aligned}
    \mathbb E_t\sum_{ij}H_i H_j T_i Q_{ij}&\longrightarrow 0,
                       &\|D_H-a L_H\|_2&\longrightarrow0,\\
    \mathbb E_t R_H &\longrightarrow\frac a{(1+t/\kappa)^2},
                       &\mathbb E_t D_H&\longrightarrow
                   \frac{a t}{(1+t/\kappa)(1+a t)} .
 \end{aligned}}                                                     \tag{5}
$$
特别
$$
               \lim\frac{t\mathbb E_t R_H}{\mathbb E_t D_H}
                                      =\frac{1+a t}{1+t/\kappa}.
                                                                    \tag{6}
$$
这里的余图二荷是按足迹要求避开后的量。若改用[删圈行列式 (5)](../arrival/hole.md#在极点处分离两个量)中的半径，余图二荷对应的极限为 $a/(1+a t)^2$。两者不可替换。

## 两枚圈与同点四荷

为证 (5)，先将 $S$ 求和，但暂保留普通真空和额外表两组的**总时间向量各自的值**。它们的联合变换是
$$
       \det L_m^{-\kappa}\,
          \frac{\det(L_{m'}+t\operatorname{diag}H)}{\det L_{m'}},
           \qquad L_m=\operatorname{diag}(m)-J' .
$$
这是直接对 $W_S$ 的两个因子使用不同的变量 $m,m'$。故额外组可改抽为强度 $1-e^{-t x_\gamma}$ 的圈，$x_\gamma=H\cdot T^\gamma/2$，零步圈也计入，普通组强度仍为 $\kappa$。这里的强度是相对于无系数的裸圈测度。此重抽只宣称两组时间向量的联合律相同，普通组给定时间后仍为原真空。两组总和取 $\mathbf1$，由[正表示](../arrival/puncture.md#有限图的正表示)，相当于在 $J'$ 原真空先乘
$$
          \prod_\gamma w(t x_\gamma),\qquad
    w(y)=e^{-y/\kappa}\frac{\kappa+1-e^{-y}}{\kappa},
$$
再归一，最后每圈独立归入额外组，概率为 $(1-e^{-t x_\gamma})/(\kappa+1-e^{-t x_\gamma})$。这一步也可由迹幂以及零步 Gamma 部分的 Laplace 指数逐项得到，零步圈的额外强度在零处至多一阶。因 $0<w\le1$ 且乘积均值是 $e^{-tT_0}P(tH)$，由[极点公式 (1)](../arrival/puncture.md#两份多项式)，对固定 $t$，取限中这份归一密度有统一上界。

用 (3)，额外概率至多 $t x_\gamma/\kappa$，故
$$
 \begin{aligned}
  \mathbb E_t T_i Q_{ij}
    &\le C_{N,t}\sum_k H_k\,
       \mathbb E_{J'}\sum_{\eta\ne\gamma}
           T_i^\eta T_k^\eta T_i^\gamma T_j^\gamma\\
    &\le C'_{N,t}\sum_k H_k
              \langle z_i^4\bar z_j^2\bar z_k^2\rangle_{J'},
                  \qquad z=s^1+\mathrm i s^2 .
 \end{aligned}                                                       \tag{7}
$$
两圈和用有序对。确实在变换后除去真空配分，第一行的内层均值给 $16\kappa^2 A_{ik}^2 A_{ij}^2$，第二行的四荷矩由高斯列给 $4!\,2^4 A_{ik}^2 A_{ij}^2$。允许各位置重合。

令 $K'_{ij}=\langle z_i^2\bar z_j^2\rangle_{J'}$。从两枚同点负标签 $j,j$ 用[同点双抽取 (2)](../reconnect/exchange.md#同点双抽取也只付多项式)，因所有正标签都在 $i$，(7) 中的四荷矩至多 $C K'_{ij}K'_{ik}$。从而
$$
       \mathbb E_t\sum_{ij} H_i H_j T_i Q_{ij}
           \lesssim_{N,t}\left(\sup_{i:H_i>0}\sum_j H_j K'_{ij}\right)
                                   \sum_{ij} H_i H_j K'_{ij}.        \tag{8}
$$
末因子由[磁极点二次型](../arrival/polemode.md#逼近磁极点)有界。

对前一因子固定 $\delta>0$，取未增边的平移不变热力学态，令
$$
         Y_R=\left(\sum_j H_j\bar z_j^2\right)
                    \exp\!\left(\frac{1-\delta}2 |X_R(f)|^2\right),
$$
$X_R(f)$ 是该页未放大的单轴方差一向量。有某个 $p>1$ 使 $\sup_R\|Y_R\|_p<\infty$，且对每个固定整数平移 $v$，
$$
                         \|Y_R-\theta_v Y_R\|_1\to0 .
$$
第一式用[磁源高斯上界](../arrival/polemode.md#固定增边参数)和[二荷高矩](../../large-charge/tensorhardy.md#结论)作 Hölder。第二式先用窗的光滑性使两个线性读数和各自的平移差在二阶均方趋零。确实系数差至多为同一格距单位乘 $C_v/R$ 再乘稍大盒的固定光滑非负窗，用普通和二荷二点的非负性即可。再用 $p$ 阶界将依概率的收敛提升到一次平均。

增边配分比至少一，故只需一致地证明 $\langle z_i^2 Y_R\rangle\to0$。令 $B_m$ 为以零为中心边长 $2m+1$ 的格盒。由平移不变性对 $v\in B_m$ 平均，对任意固定 $m$ 有
$$
     \sup_i |\langle z_i^2 Y_R\rangle|
       \le \left\|\frac1{|B_m|}\sum_{v\in B_m}z_v^2\right\|_{p/(p-1)}
                         \|Y_R\|_p+o_m(1).
$$
盒平均有界，其二阶均方趋零，因为[二荷与普通二点比较](../../large-charge/tensorhardy.md#结论)及[临界上界](../../continuity/endpoint.md#定理)给出二荷二点趋零。先送 $R$ 再送 $m$ 即得所需结论。故 (8) 趋零，不需要相对于 $\delta$ 的格距收敛速度。

## 极点常数

由 (4)，剩下只须计算 $\mathbb E_t H^{\mathsf T}Q H/N^2$ 和一阶均值。由 (3) 和上述重新分组，前者为
$$
     \frac{\kappa+1}{\kappa^2}
       \frac{\displaystyle\mathbb E_{J'}\left[
              \prod_\gamma w(t x_\gamma)
           \sum_{\gamma}\frac{\kappa x_\gamma^2}{\kappa+1-e^{-t x_\gamma}}
                                            \right]}
            {\displaystyle\mathbb E_{J'}\prod_\gamma w(t x_\gamma)} .
$$
按[原圈长度 (6)](../arrival/law.md#未删以前的圈)，用 $\sum x_\gamma^2\delta_{x_\gamma}$ 的弱收敛，乘积为有界连续函数，因为 $\log w(t x)/x^2$ 有界且在零点可连续延拓。和式的一致可积性由同一页的矩界得到。Poisson 极限中，普通组的强度变成
$$
       \kappa e^{-x}w(t x)\frac{\kappa}{\kappa+1-e^{-t x}}
                                \frac{dx}{x}
           =\kappa e^{-(1+t/\kappa)x}\frac{dx}{x} .
$$
乘 $x^2$ 积分即得 (5) 的二荷极限。一阶均值用[极点公式的导数](../arrival/puncture.md#两份多项式)和 (4) 得到。这也说明，只用时长边缘时，$L_H$ 收敛到一份 Poisson 表的总质量，强度为
$$
                 \big(e^{-(1+t/\kappa)x}-e^{-(1+a t)x}\big)
                                                \frac{dx}{x} .
$$
直接用 $e^{-sL_H}$ 测试，在乘积的每圈因子再乘
$1-(1-e^{-s x})(1-e^{-t x})/(\kappa+1-e^{-t x})$ 即可，仍有相同的连续性。结合 (5)，$D_H$ 收敛到这份总质量的 $a$ 倍。
