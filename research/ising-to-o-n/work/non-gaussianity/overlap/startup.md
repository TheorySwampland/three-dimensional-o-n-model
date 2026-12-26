# 任意厚度薄带上的线性反馈与预定磁窗

**研究推导，待复核。** 在[四阶反馈](feedback.md)的初始时刻扣去一个确定的线性预测，可在任意 $o(R)$ 厚的带中工作，消去[预定带外窗](outside.md)的幂次要求。所需额外确定窗的原图方差和系数平方和除以每点预算均趋于零。逐行筛选及给定报告后的真实桥仍然可用。

## 初始回归

取三维零场最近邻单位球面，固定有限整数 $N\ge3$，偶周期磁化率端点的周期极限态，W，宽二荷纪录 $3/2<\rho<2$。假定磁谱有至少两种质量，取[带外窗 (2)](outside.md#消掉法向导数)中 $r=1$ 的两侧窗 $U^\pm$ 和 $U=(U^-+U^+)/2$。取任意
$$
           d=o(R),\qquad td\to\infty,\qquad t\log R\to0
$$
及固定充分大的 $M$，仍用 $S=Q_{\lfloor MR\rfloor}\cap\{|i_1|\le d\}$ 和 $q_i=\sqrt2 s_i$。记
$$
       K=\operatorname{Cov}_0(q,q),\quad z=\operatorname{Cov}_0(q,U),
           \qquad \beta=-(K+t^{-1} I)^{-1}z .
$$
则
$$
 \boxed{\qquad
       \mathbb E(\beta^\top q)^2+t^{-1}|\beta|^2+
                       t|z+K\beta|^2=o(1).
       \qquad}                                                     \tag{1}
$$
事实上 $U$ 对整张零层的线性投影在截断以前严格为零，截断只付任意负幂。由[整带的线性预测 (1)](../schur/strip.md#结论)，$U$ 在线性空间 $\operatorname{span}(q)$ 上的投影范数趋于零。

详细地，在该文[单频估计 (3)](../schur/strip.md#单一切频的带宽估计)的切频上，任一距带中心 $n\ge cR$ 的层标签 $Y_n$ 满足
$$
  \|(\Pi_{D_d}-\Pi_P)Y_n\|^2
       \le \left(\frac{C_n}{\sqrt{C_{2d}}}
                    +\sqrt{2(C_{2n-2d}-C_{2n})}\right)^2
                                  - C_n^2/C_0 ,
$$
其中 $\Pi_{D_d},\Pi_P$ 分别为整带和真面的线性投影。层标签已按切频拆开，此处采用该文的单频单位。右端除以 $R^2 g_R$ 后在带外窗的固定紧切频区趋于零，对所用 $n/R$ 的紧区一致，这由该文 $n/R$ 收敛时的结论和紧性得到。实际差投影平方还可用 $C_0$ 上界，在所用区域同样归一以后有一致常数。对带外窗的切频权积分并在法向按有界总权取和，即得所需结论；用整带上界不需要实际报告保持切向平移性。

令 $\ell$ 为 $U$ 在 $\operatorname{span}(q)$ 上的投影方差。则
$$
   \beta^\top K\beta+t^{-1}|\beta|^2
            = z^\top(K+t^{-1}I)^{-1}z\le\ell,\qquad
                        z+K\beta=-\beta/t .
$$
由 $\ell=o(1)$ 得 (1)。这一步不要求 $\|K\|_{\rm op}$ 与 $1/t$ 同阶。

## 传到真实终时和最小割

在[反馈](feedback.md#任意可预测速率)中改用 $b_0=\beta$，仍令 $U_s=U+b_s^\top q$ 和 $b_s'=\Lambda_s g_s$，其中 $g_s=\operatorname{Cov}_s(q,U_s)$。原来的两条导数恒等式不变，预测恒等式和时间 Cauchy 变成
$$
 \begin{aligned}
   \mathbb E\big[|\mathbb E_\tau U|^2+b_\tau^\top C_\tau b_\tau\big]
      &= \beta^\top K\beta
             +\mathbb E\int_0^\tau g_s^\top\Lambda_s g_s\,ds,\\
   \sum_i |b_{\tau,i}-\beta_i|^2/w_i(\tau)
      &\le\int_0^\tau g_s^\top\Lambda_s g_s\,ds .
 \end{aligned}
$$
这里 $C_\tau$ 为终时后验协方差。初始 $H_0=\kappa_0(U_0,q,q)=0$ 仍由反号对称，且 $t|g_0|^2=o(1)$。

因而以下结论都对本页任意 $d,t$ 成立。

* [给定终时报告的弱二点强三阶集合 (1)](reserve.md#结论)。
* [同时只有弱二、三阶行的四阶集合 (1)–(3)](survivor.md#试验)。
* [同一割的线性外腿四阶检验 (4)–(5)](feedback.md#四阶检验)。

其中涉及 $w_i$ 分母的平方和要将 $b_{\tau,i}$ 换成 $b_{\tau,i}-\beta_i$，但 $t^{-1}|b_\tau|^2\le C\delta$ 之类的结论可保留原系数。前两项的 $\delta>0$ 取固定小量，第三项用该文的 $a$。在前两项的[全部访问位置 (2)](reserve.md#结论)中同样先对 $b_\tau-\beta$ 使用。若只求首达位置的一次和，还可取全部 $b_\tau$，如下所述。

## 确定初值在真点的代价

对[留盒桥](current.md#在一份报告上同时保留所有割)的初始绝对值窗有一致界
$$
                   \mu_0\{I_{i_1}^\gamma=i\}\le C/R^2 .              \tag{2}
$$
确实固定两端法向高度 $n_-,n_+$，再固定切向位移 $z$。在起端的所有切向平移中，平移回共同起端后，首达指定层到指定点的各事件两两不交。去掉位置权，保留这些事件的质量和至多为共同两端的普通二点，因法向相隔至少 $cR$ 而至多 $C g_R$，由[轴值比较](../overlap/shield.md#去掉小直径三元组)。这可先在任意充分大偶周期图上对盒内步列做，再取极限。两窗位置权的乘积至多 $C R^{-6}g_R^{-1}(1+|z|/R)^{-4}$。按 $z,n_-,n_+$ 求和即得 (2)。

于是
$$
  \int\sum_{k=-d}^d |\beta_{I_k^\gamma}|\,d\mu_0
        \le C R^{-2} |S|^{1/2} |\beta|
                 =o(\sqrt{td}/R)=o(1).
$$
由前两项终时桥和第三项对偶流的成功条件下路径边缘上界，均可在仍有统一正概率的报告上要求这一积分在所选路径概率下为 $o(1)$。故[终时桥 (2)](reserve.md#结论)在只计首达点且取一次和时，$b_\tau$ 本身的路径积分至多 $C\sqrt\delta$。这没有给出对任意停点或整条访问迹的确定初值估计。
