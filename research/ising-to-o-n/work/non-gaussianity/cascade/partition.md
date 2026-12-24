# 零场逐面分割精确恢复两份磁平方

**研究推导，待复核。** 取三维最近邻零场铁磁 $O(N)$，$N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md#定理)取全格态。沿 $1<\rho=1+\eta<6/5$ 的[二荷纪录](../discovery/tilt/leg.md#结论)，假设 W 及 $K_0=0$，例如[牛顿平台](../plateau/selector.md)。原有[零场全磁矩投影](../discovery/table.md)在这里可提升为联合律中二阶范数的恢复，允许逐面决定选点和中心化，不需要纵场。

## 结论

用[逐面磁窗](window.md)的盒、符号和规范。$A,B$ 两块维数为 $d,e\le2$，$p=d/N,\ p'=1-p$，$q_i=|P_A s_i|^2-p$。置 $b=b_R,\ m=n b,\ Y=n b^2$。对固定光滑窗 $v$ 紧支于盒内，令
$$
        H_E(v)=\frac1m\sum_{i\in E}v(i/R)q_i,\qquad H(v)=H_I(v).
$$
在磁场一侧写
$$
   F_A(v)=\frac{\alpha p'}2\sum_{a\in A}\int v(x){:X_a(x)^2:}\,dx,\qquad
   F_B(v)=-\frac{\alpha p}2\sum_{a\in B}\int v(x){:X_a(x)^2:}\,dx .
$$
$F_{A,R}^\epsilon,F_{B,R}^\epsilon$ 是这两个式子的格点逼近。先以非负光滑单位积分窗在半径 $\epsilon$ 内平滑每根磁腿，取格点磁窗 $\Phi_R$，减去各平方的原图真实均值。积分可用正权有限和逼近，随 $\epsilon\downarrow0$ 取对角列，使高斯一侧误差趋于零。涉及任一固定过去支撑时，平滑窗仍可放在过去。

存在零场逐面报告及每个格点在本面内决定的指示 $S_i$。令 $S=\{i:S_i=1\}$，$u_i$ 是本面内的选择时刻。令
$$
          L_E(v)=\frac1m\sum_{i\in E}v(i/R)
                                    (q_i-\widehat q_i(u_i)).
$$
则同一实验和同一选点对每个固定窗满足
$$
  \boxed{\begin{aligned}
       \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
                        \|L_S(v)-F_{A,R}^\epsilon(v)\|_2 &=0,\\
       \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
                        \|L_{S^c}(v)-F_{B,R}^\epsilon(v)\|_2 &=0.
  \end{aligned}}                                                       \tag{1}
$$
左侧的 $L_E$ 也可换为 $H_E$ 减去所有相关权确定后任一报告时刻的后验均值。这与[普通磁窗的结论](window.md#结论)可同时使用。故同一份选点在两个块中保留相同的普通磁窗体积比例，却精确分开了两块的磁平方。

## 时钟和两组递增读数

取 $\rho/2<\gamma<3-2\rho$。逐面启用，每面一个单位时段，在点 $j$ 活跃时置
$$
      \frac{\tau}{\lambda_j}
           = Y+\sum_{l=1,2,4,\ldots,R}(l/R)^{-\gamma}
                          \sum_{i\in I:\ i_1\in B_l(j_1)} C_{ji}(s).
$$
$B_l(j_1)$ 为含该面的对齐 $l$ 面块，$C$ 为后验振幅协方差。由[顺序时钟](../discovery/tilt/clock.md#伴随估计)满足 (1) 所需的最大相关平方上界 $\tau$，又满足[一根普通腿的时钟 (1)](../discovery/tilt/leg.md#结论)。且每点活跃时
$$
                  \mathbb E\lambda_j^{-1}\lesssim Y/\tau .           \tag{2}
$$
确实协方差逐项非负、漂移非正，初始在法向距 $r$ 的一张面上行和至多
$C b^2 R^2 ((1\vee r)/R)^{2-2\rho}$，由轴值比较沿切向求和。合并 $l$ 面为 $C Y(l/R)^{3-2\rho}$。所以 (2) 收敛。

取[同一个选集](../discovery/table.md#同一个选集)中的两组可数稠密磁窗，取第一块实轴磁平方的条件角均值及第二块相反数。对于二维块，实轴条件角二点等于平衡复二点的一半。两组均为递增的振幅函数，按该文取正系数之和 $F_*,G_*$，使
$$
             0\le D_*=\operatorname{Cov}(F_*,G_*)\to0.
$$
这一步也可把两组扩到该文的全部词。先取 $\tau\downarrow0$ 且 $D_*/\tau\to0$。选点时刻 $u_i$ 是各自面内的独立均匀时刻，种子不影响报告实验，可以开始前给出。写 $c_i^P(s)=\operatorname{Cov}_s(P,q_i)$，取
$$
                     S_i=\mathbf1_{\{c_i^{F_*}(u_i)\ge c_i^{G_*}(u_i)\}}.
$$
因 $F_*,G_*$ 的后验协方差非负，两者的创新协变差积分期望至多 $D_*$。由 (2) 得
$$
 \mathbb E\frac1m\sum_{i\in I}\min(c_i^{F_*}(u_i),c_i^{G_*}(u_i))
      \le\left(\mathbb E\frac1{m^2}\sum_{i\in I}\frac1{\lambda_i(u_i)}
                                         \right)^{1/2}D_*^{1/2}
      \lesssim\sqrt{D_*/\tau}.                                       \tag{3}
$$
每个 $c_i^P$ 对所列递增读数为非负上鞅，因漂移为两列非负协方差乘积的负和。故从自己的选择时刻推进到共同终时 $T$ 后，错侧之和的期望仍趋于零。每个固定正系数项都可单取，任一固定的非负磁平方逼近亦如此。为从稠密表过渡，用 $H_E(v)$ 在终时条件中心化后有一致二阶矩，此由[递增函数的凸比较](../discovery/table.md#可在另一块乘任意磁词)及[张量矩界](../../large-charge/tensorhardy.md#结论)给出。磁平方的二阶逼近误差则用普通高矩。

## 在同一份联合律中逼近

先取 $v\ge0$，略去窗参数，在 $T$ 的后验中写 $U=F_{A,R}^\epsilon,\ V=F_{B,R}^\epsilon,\ X=H_S,\ Z=H_{S^c}$。给定全部振幅后，$U,V$ 的角度来自两个独立块，角均值递增。因此 $\operatorname{Cov}_T(U,V)\ge0$。展开方差有
$$
 \begin{aligned}
 &\operatorname{Var}_T(X-U)+\operatorname{Var}_T(Z-V)
                                      +2\operatorname{Cov}_T(X,Z)\\
 &\hspace{6mm}\le \operatorname{Var}_T(H-U-V)
                    +2\operatorname{Cov}_T(Z,U)+2\operatorname{Cov}_T(X,V).
 \end{aligned}                                                       \tag{4}
$$
取期望，末两项按 (3) 对固定 $\epsilon$ 趋零。右首项期望至多 $\mathbb E|H-U-V|^2$。由[余核分解](../frequency/residual.md#等式)及 $K_0=0$，其双极限为零。左边三项非负，故各自趋零。又 $U,V$ 的后验均值在固定 $\epsilon$ 时按时钟趋零于二阶范数。这就得到 (1) 用终时后验中心化的版本。带号 $v$ 按两个非负光滑窗之差处理。

最后，写 $\widehat H_{E,T}=\mathbb E[H_E\mid\mathcal F_T]$。有
$$
   \widehat H_{E,T}-\frac1m\sum_{i\in E}v(i/R)\widehat q_i(u_i)
       =\int_0^T\sum_k\sqrt{\lambda_k(s)}
           \left(\frac1m\sum_{i:\ u_i<s}\mathbf1_{\{i\in E\}}
                                      v(i/R)C_{ik}(s)\right)dW_k(s),
$$
其中 $W$ 是创新布朗运动。系数可预测，括号绝对值至多 $c_k^{H(|v|)}(s)$。由整段时钟，右侧二阶范数平方至多 $\tau\operatorname{Var}H(|v|)=O_v(\tau)$。这证明了 (1)，也同时证明可任取所有相关选点完成后的后验中心化时刻，用同一积分及 Doob 即可。

## 选点所增加的标量

在 (1) 的二阶范数意义下，
$$
         L_S(v)-p' L_I(v)\quad\longrightarrow\quad
          \frac{\alpha pp'}2\sum_{a=1}^N\int v(x){:X_a(x)^2:}\,dx .
$$
因而[早先的标量投影](../discovery/table.md#设置与结论)现在已没有与全部磁多项式正交的误差。这里的 $\widehat q_i(u_i)$ 不能直接删去。对 $E=I$ 整个中心项二阶范数趋零，而对两份随机的 $E$ 单独只估计了改动中心化时刻所需的费用。
