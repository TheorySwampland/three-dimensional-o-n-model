# 振幅、无标号分区与弱白表共享的信息

**条件推导，待复核。** 在[稀少位置](selection.md)的 W、H 上，固定自然剂量的一色白表对纯噪声的相对熵有界。但是它与一轴振幅共享的信息至少按严格正幂增长，和无标号簇分区共享的信息还有双边同阶估计。在比较跨时刻记录时，不能把完整的局部真振幅和本处白表当作只有固定信息费用的两份记录。

## 结论

用第一色，记 $s_i^1=r_i\sigma_i$，在边长 $N$ 的格盒 $D_N$ 内读
$$
              Y_i=\sqrt v\,s_i^1+W_i,\qquad v=t/X_N,\quad 0<t<\infty .
$$
$W$ 为独立标准高斯，$X_N=N^3 g_N$，$V_N=N^3\sqrt{g_N}$。$\mathcal D$ 是盒内所有 $r_i$，$\mathcal P$ 是[由全图簇诱导的无标号分区](divide.md#三种报告)。取二进 $R$ 使 $v V_R\asymp1$，由正规变化可取且 $R=N^{(3-2\Delta)/(3-\Delta)+o(1)}$。则
$$
 \boxed{\begin{aligned}
   I(\mathcal D:Y)&\ge c N^\epsilon,\\
   I(\mathcal P:Y)&\asymp I(\mathcal P,\mathcal D:Y)
             \asymp (N/R)^3=N^{3\Delta/(3-\Delta)+o(1)} .
 \end{aligned}}                                                     \tag{1}
$$
第一行某个 $\epsilon>0$，常数允许依赖 $t$。连续极限中，单个二荷实分量和一色白表的联合律相对于边缘积奇异，此项只需 W。

## 白表的参考律

记 $\gamma$ 为纯噪声，$p=dP_Y/d\gamma$。由[白报告的密度矩](../arm/moment.md#全阶与报告)，
$$
           D(P_Y\Vert\gamma)\le\log\int p^2\,d\gamma\le C_t .
$$
对任意额外资料 $L$，
$$
             I(L:Y)= E D(P_{Y\mid L}\Vert\gamma)
                          -D(P_Y\Vert\gamma).                      \tag{2}
$$

## 仅给振幅

在盒内固定一只非零光滑磁窗 $f$，取[第一色的标记](selection.md#结论)。记
$$
      B=\sum_i M_i^1,\qquad
      F=\frac1{\sqrt v\,V_N}\sum_i f(i/N) M_i^1 Y_i ,
$$
只在窗支撑上求和。对充分大 $N$，所有标记只读 $\mathcal D$。真实联合律下 $F$ 的均方恢复误差趋零，$E B\le C N^{3-c}$。由磁窗的非退化性和四阶矩，可取 $a,p_0>0$ 和充分大固定 $C_1$ 使
$$
                   \Pr\{|F|\ge a,\ B\le C_1 N^{3-c}\}\ge p_0 .
$$
在 $P_{\mathcal D}\otimes\gamma$ 下，给出标记且 $B\le C_1 N^{3-c}$，$F$ 是方差至多 $C N^{-c}$ 的中心高斯，因为 $v V_N^2=t N^3$。故该事件的参考概率至多 $C e^{-c' N^c}$。把相对熵投影到此一位事件，再用 (2) 即得 (1) 第一行。事实上这一行只用到整组标记而非真实振幅数值。

## 分区的上界

给定 $\mathcal P,\mathcal D$ 后，各簇号独立公平。每块 $C$ 的报告在其信号方向是一维混合高斯，两个均值为 $\pm\sqrt{u_C}$，其中 $u_C=v\sum_{i\in C}r_i^2$。对纯噪声的相对熵至多 $\min(u_C/2,\log\cosh u_C)$，分别用混合凸性与密度二阶矩即可。记 $m_C$ 为块在盒内的点数。由 (2)，
$$
  I(\mathcal P,\mathcal D:Y)
      \le C v\sum_{i\in D_N} E\min(1,v m_{C(i)}).
$$
若 $i$ 的全图簇走到距它 $R$ 的壁，按[单臂 (2)](../erasure/mass.md#单臂的代价)去掉振幅后付 $C\sqrt{g_R}$。否则对本盒内的块大小用半径 $R$ 内真号二点求和，至多付 $C v X_R$。二者同阶，因 $vV_R\asymp1$。于是总和至多 $C v N^3\sqrt{g_R}\le C'(N/R)^3$。

## 分区的下界

铺入 $c(N/R)^3$ 个互不相交的边长 $R$ 盒 $B$，用全图分区在 $B$ 上的限制。每个盒有统一正概率出现一块 $C$ 满足 $|C\cap B|\ge c_1 V_R$。为证明这一点，写 $m_C(B)=|C\cap B|$。则
$$
   E\sum_C m_C(B)^2\gtrsim V_R^2,\qquad
   E\left(\sum_C m_C(B)^2\right)^2\lesssim V_R^4 .
$$
第一式由 $E\sigma_i\sigma_j\ge E s_i^1s_j^1$ 和二点盒和，第二式由给定分区后公平号的四阶矩及[真号矩 (4)](../risk/mask.md#混合符号矩)。直径小于 $\delta R$ 的块在第一式的贡献可用局部二点和压至一半，$\delta>0$ 小且固定。其余块个数期望至多为 $C_\delta$，见[分区阈值的上界](divide.md#只用分区的上界)。用 Cauchy 或 Paley–Zygmund 取得以正概率大块平方和至少 $cV_R^2$，再以 Markov 排除块数过多，即得所称事件。

在此事件中按分区选出一块，测该块在 $B$ 中的报告和除以 $\sqrt{m_C(B)}$。给定分区，此标量均值零，方差为
$$
        1+\frac v{m_C(B)}E\left[\left(\sum_{i\in C\cap B}r_i\right)^2
                                          \ \middle|\ \mathcal P\right]
                   \ge 1+c_2 v m_C(B)\ge 1+c_3 .
$$
用[开闭给定后的振幅下界](divide.md#只用分区的上界)再按分区条件平均即可。参考律下这一坐标是标准高斯。实际方差为 $1+x$ 的中心标量对标准高斯的相对熵至少为 $(x-\log(1+x))/2$，直接对二次函数作熵变分。因此每盒平均相对熵至少为常数。给定全分区后，参考噪声仍为各盒的乘积，联合相对熵不小于边缘相对熵之和。由 (2) 完成下界。没有要求不同盒里的大簇独立。

## 连续联合律的奇异性

取[连续恢复式](axis.md#连续的恢复式)中的 $O$ 和 $V_\psi$，只读一色白表 $Y^a=\sqrt t Z^a+W^a$。沿 $m=2^k$ 的壳平均，对可数多个光滑窗同时几乎必然恢复 $(L_\psi Z)^a$。确实该处的二阶误差平方为 $O_f(1/m)$。在 $P_{V_\psi}\otimes\gamma$ 下，用同一公式，只有独立噪声，故几乎必然恢复为零。真实白表的边缘相对 $\gamma$ 绝对连续，故在两边缘积下也为零。

为说明真实恢复的分量在任一固定开盒上几乎必然不恒为零，在盒内取一列按几何比缩向同一点的非负光滑小窗，按各自磁单位归一，读数为 $A_j$。伸缩律给共同的二阶矩 $c_4>0$。由[单色 Wick 界](../../os/cluster.md#分量不等式)，
$$
       \operatorname{Cov}(A_j^2,A_l^2)\le 2(E A_j A_l)^2
                                   \le C 2^{-2\Delta |j-l|}
$$
对二进缩放成立，末界用纯幂二点和 $2\Delta<3$。于是前 $k$ 项平方的平均在二阶趋于 $c_4$，所有读数同时为零是零概率事件。将这批窗放入上述可数族，便得真实联合律与边缘积互相奇异。这不影响单独白表与纯噪声的等价性。
