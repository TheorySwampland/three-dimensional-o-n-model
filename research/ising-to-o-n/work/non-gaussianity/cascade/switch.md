# 把两份磁读数改成开关，直接在一份后验上交换

**研究推导，待复核。** 在[切向半径估计](drift.md)中，深点平均实际只用到有界的矩、无序对上的非负性和与其余信号的协方差估计。给两块磁源各加一个随机开关后，两个磁读数也有这些性质。由此可在一份后验上直接处理磁读数的创新，去掉[远点对检验](README.md)中的 $v^{-\varepsilon}$，并保留每个目标的量词。本页不需要先证明[异常点对必须很晚才放大](../discovery/tilt/delay.md)。

## 两个相反方向的开关

取三维最近邻铁磁 $O(N)$，$N=3,4$ 在[周期磁化率端点](../../continuity/endpoint.md)的全格态，或取 XY 的自由磁化率端点态。磁窗 $f$ 与前方报告盒 $I$ 有固定比例的空带，取[同侧几何](../discovery/front.md#逐面测量)。记号用[平衡双曲余弦倾斜](../discovery/tilt/bounded.md)的 $X,Y_{\rm spin},A,B,D,h_i$，第二根实磁轴在本页加下标，以 $Y=n b^2$ 表二荷盒和单位。$\mu$ 为原图，两个振幅块维数为 $d,e$，单色方差一，$q_i$ 为第一块平方振幅减去 $d/N$，并写
$$
      A=\cosh(\sqrt{d/N}\,X_f),\qquad
      B=\cosh(\sqrt{e/N}\,(Y_{\rm spin})_f),\qquad
      Z=\mathbb E_\mu (1+A)(1+B).
$$
引入两个二值变量 $P,Q$，与自旋的联合先验为
$$
       d\nu(P=p,Q=q,s)=Z^{-1}A^p B^{1-q}\,d\mu(s),
                      \qquad p,q\in\{0,1\}.
$$

在每个有限图上 $(P,Q,(q_i)_i)$ 的联合密度有 FKG 格条件。确实固定两个开关时，两块各自的角配分可将轴向双曲余弦改写成非负同轴场，因此每张切片满足[带场格条件](../spur/lock.md#第一枚根不能单独消失)。给定振幅后开关独立，$P$ 的条件胜算比是第一块开场与不开场的角配分比，随各 $q_i$ 递增。$Q$ 的相应比是第二块上述比的倒数，也递增。比值的单调性见[同一平衡倾斜的证明](../discovery/tilt/bounded.md#有界的两份删场读数)。这验证了全部两坐标截面，因而得到联合格条件。它在乘上任意逐点振幅正权后不变。在[无序对](../discovery/gap.md#一张非负密度)中可以同时给出每个开关的两份无序值，所以在本页的交换公式中，$P+P^*$ 和 $Q+Q^*$ 与振幅的两份和一样是已知量。先固定涉及的格点数和读数，由非负连续测试传递有限图的符号结论到全格即可。

有
$$
 \begin{aligned}
     0\le\operatorname{Cov}_\nu(P,Q)
       &= \frac{\mathbb E_\mu A\,\mathbb E_\mu B
                         -\mathbb E_\mu AB}{Z^2}\lesssim D,\\
     c b\le\operatorname{Cov}_\nu(P,q_i),\
                 &\operatorname{Cov}_\nu(Q,q_i)\le C b,\qquad i\in I .
 \end{aligned}                                                       \tag{1}
$$
第一行是二乘二表及[实方向根式](../discovery/tilt/bounded.md#有界的两份删场读数)。第二行意为**两份**协方差均在 $[cb,Cb]$ 内。确实 $\mathbb E_\mu AB q_i=0$，而 $a_i=\mathbb E_\mu A q_i,\ b_i=-\mathbb E_\mu B q_i$ 由该页的旋转、二次项及空带预测均与 $b$ 同阶。故两份分别为
$$
   Z^{-1}[(1-\mathbb E_\nu P)a_i+(\mathbb E_\nu P)b_i],\qquad
   Z^{-1}[(1-\mathbb E_\nu Q)a_i+(\mathbb E_\nu Q)b_i].
$$
上界也适用于小固定比例的扩盒 $\widetilde I$。初始振幅协方差逐项非负，并满足[薄层行和](exchange.md#合并)所用的二点界，在每个双曲余弦切片分别对未中心化读数用空带内的反射估计即可。

## 一份时钟

取 $0<\theta<1/2,\ 0<a<1$，$0<\eta<1/1000$ 充分小，沿[二荷纪录](response.md#设置)取 $b=b_R,\ n=R^3,\ Y=nb^2,\ \rho=1+\eta,\ \gamma=1-3\eta$。仍按面递增启用振幅，每面一个单位时段。活跃点 $k$ 上取可预测速率
$$
 \begin{aligned}
      d_k&=1+\frac{c_{Pk}+c_{Qk}}b+
          \frac1Y\sum_{v} v^{-\gamma}
                 \sum_{\substack{j\in\widetilde I\\|j_1-k_1|\le 4vR}}
                                    C_{jk},\\
       \omega_k&=d_k^{-p},\qquad
                         \lambda_k=\frac{\tau}{Y}\omega_k .
 \end{aligned}                                                       \tag{2}
$$
此处 $p\ge1$ 任意固定，$v$ 遍历 $1/R$ 至一的二进数，所有协方差均为这份开关先验下的当前后验。有限个有界信号的速率规则由[自适应报告](../symmetric/adaptive.md#振幅和旋转)构造。除活跃时段外速率为零。$d_k$ 的一次均值有统一上界，由超鞅性及初始薄层行和 $CYv^{1-2\eta}$。因此只要求 $d_k$ 的高分位有界，允许 $\mathbb E\,\omega_k^{-1}$ 很大。此规则既有[逐段时钟](response.md#设置)，又满足 $\lambda_k c_{Pk},\lambda_k c_{Qk}\le\tau b/Y$。

记 $v=v(j,k)$ 为[法向距离档](README.md#结论)，只在 $j_1\ge k_1$ 时使用。令
$$
 \begin{aligned}
        \mathcal G_j(v_0)
           =\sum_{T=P,Q}\int_{0}^{e_j}
               \sum_{\substack{k\in J_s:\ v=v(j,k)\le v_0\\
                      |j'-k'|_\infty>R v^\theta\\
                         C_{jk}\ge b^2 v^{-1+a}}}
                          \lambda_k |K_{T q_j k}|^2\,ds .
 \end{aligned}
$$
$e_j$ 为读完 $j$ 所在面的时刻，$K_{T q_j k}=\operatorname{cum}_s(T,q_j,q_k)$。若 $D/\tau\to0,\ \tau\to0$，任取固定 $v_0>0,\ u_0>0$，
$$
           \boxed{\qquad
        \limsup\mathbb E_\nu
          \frac{|\{j\in I:\mathcal G_j(v_0)\le u_0 b^2\}|}{|I|}
                           \ \lesssim_\eta u_0 .
              \qquad}                                                \tag{3}
$$
特别可以在 (3) 中将两个 $|K_{T q_j k}|$ 都放大成 $2C_{jk}$。因为对两副本用 $Z_{jk}$ 的非负性，$K_{T q_j k}=\mathbb E_s Z_{jk} T^+$，且 $|T^+|\le2$。因此这是只读这份开关先验的振幅协方差的检验。若在这一份报告的 (3) 所限区域能给[按档二次界](README.md#结论)，已经足够与 (3) 矛盾。这里只证明必要条件。

## 深点换成一个开关

令 $T=P$ 或 $Q$。取一个法向档 $v$，置 $z=v^\theta$。有
$$
    \boxed{\quad
        \mathbb E_\nu\sum_j\int_{D(j,v)}
           \sum_{\substack{k\in J_s\\|j'-k'|_\infty\le Rz}}
                   \lambda_k |K_{T q_j k}|^2 ds
                 \lesssim_\eta
               \tau Y\,v^{\theta/2-40\eta} .
             \quad}                                                  \tag{4}
$$
下面逐项说明代入[改进的近项](drift.md#改进的近项)时的变化。在该文的四个槽中以 $T$ 代替深点平均，$m_P=1$，相当于取 $t=1$，不再对深点求和。浅点和活跃点都不需要与任何深点有位置分离。

1. 浅点的平滑、截断用[响应 (6)、(9)](response.md#两枚未来点)。现在只平滑浅点 $q_j$。在真实过去之外再给出开关，$T$ 已知，因四种切片的倾斜都只看磁窗一侧，单点预测及其消矩误差仍从零场传来。因此给 $T(q_j-A_j)$ 的预测直接用 $q_j-A_j$ 的预测，免去两枚未来点的乘积差分。所有核都按 $v$ 的浅点半径选取。两副本公式对 $T$ 成立正是给出开关无序对的用处。
2. [按初值支付](weight.md#只按初值支付)及[漂移 (3)](drift.md#一对浅点上的漂移)也都允许 $T$ 作一枚线性读数，由联合格条件即可。浅点 $A_j$ 与开关的初始协方差上界为 $C b\lesssim m v$，其中 $m=b v^{-\rho-2\eta}$。这替代原来的法向分离。对以开关为系数累加的第二读数，[固定高阶上界 (6)](weight.md#用当前协方差作第二个系数)中的速率乘协方差改用 $\tau b/Y$。将其乘上整面累加的尺度 $n b v^{1-\eta}r^{1-\eta}$ 后至多为 $C\tau v^{1-\eta} r^{1-\eta}$，相应的二阶界和插值也成立。
3. 因此[一对浅点的改进绝对和 (2)](drift.md#一对浅点上的漂移)适用，$M=n b v^{1-\eta} z$。对全部 $j,l$ 求和，方块限制下的浅点对数为 $O(n^2 v z^2)$，初始绝对权协方差总和仍为 $O(nY v^{1-2\eta})$。故积分绝对和至多 $C n^3 b^3 v^{2-46\eta} z$。[两次 Cauchy (4)](exchange.md#交换量)中开关协方差的积分一次总量为 $O(n b)$，得到
$$
       \mathbb E_\nu\int\sum_k
          \sum_{\substack{j:\ s\in D(j,v)\\|j'-k'|_\infty\le Rz}}
             |K_{T A_j k}|\,ds
                  \lesssim_\eta n^2 b^2 v^{1-23\eta} z^{1/2}.
$$
   在[浅点截断](response.md#截断一枚未来点)的误差以外，速率乘单个三次量至多
   $C(\tau b/Y)b v^{-\rho-3\eta}$。误差及平滑回原点的平方积分按每对 $T,j$ 只付 $C\tau b^2 v^{10}$，故得 (4)。

## 每个目标的恢复费用

对开关 $T$，$c_{Tj}$ 的漂移为 $-\sum_k \lambda_k c_{Tk}C_{jk}$，故到测完 $j$ 为止的漂移绝对积分均值至多 $C\tau b$，用 (2) 和全盒初始行和即可。$\sum_j\mathbb E\int \lambda_j c_{Pj}c_{Qj}\le C D$，由 (1) 及后验正关联。在每个 $j$ 的活跃时段均匀抽一时刻，两份 $c_{Tj}$ 同时高于初值一半的格点平均概率至多
$$
                    C L^p D/\tau + C/L
$$
对任意 $L\ge1$ 成立，只须按 $d_j\le L$ 与否分开计算。先取尺度极限后送 $L\to\infty$，该概率趋零。

由 (4)，鞅部分的近项二次变差对目标求和后是 $O(\tau Y)$。$v>v_0$ 的有限档只须将 $q_j$ 换成相应末面的单点预测，在[平方积分 (2)](response.md#一段内的平方积分)中取 $T$ 和此预测即得 $C_{v_0}\tau Y$。尚未过 $C_{jk}$ 阈值的点对，按 $|K_{T q_j k}|\le2 C_{jk}$，再以阈值乘一次矩并用薄层行和，每档至多 $C\tau Y v^{a-2\eta}$。故取 $\eta<\min(\theta/80,a/2)$，这些误差都可略去。只保留 $\mathcal G_j(v_0)$ 中的部分，在累计量达到 $2u_0 b^2$ 时停止，按 Doob 及 (1) 的初值下界就得到 (3)，与[原来的停时](../discovery/tilt/cone.md#必须在切向带中积累的量)相同。这里的结论只涉及一次固定的有限分量数。
