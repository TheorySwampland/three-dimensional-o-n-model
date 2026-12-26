# 在同一份后验图上让四阶响应承载真实穿带流

**研究推导，待复核。** 将[报告回归](../onset/pulse.md)的平方增量作为[未接场桥](current.md)中的逐点费用。可以用原来的非负镜像磁窗，取得同一时刻的必要条件。与[预定窗检验](filter.md)相比，外腿仍要扣当前的二次回归，换得每处与同一张图上的实际桥比较。报告测度及其删点规则不需要额外倾斜。

## 试验

在三维最近邻零场单位球面模型，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的周期极限态。假定 W，沿[镜像两窗](../onset/noisy.md)的 $3/2<\rho<2$ 宽纪录及共同子列工作。用非负单层窗 $f$ 及其镜像 $f'$，按该文的 $g_R$ 单位。令
$$
          U_+=X(f),\quad U_-=X(f'),\quad U=(U_++U_-)/2,
                      \qquad \mathcal B>\mathcal L .
$$
最后的不等式是多质量假设。$X_i=\sqrt2s_i^1$，$q=(\sqrt2 s_i)_{i\in S}$ 包含带内所有分量，$S=Q_{\lfloor MR\rfloor}\cap\{|i_1|\le d\}$，$M$ 固定充分大，$d\to\infty,\ d/R\to0$。用 $td\to\infty,\ t\log R\to0$ 的总时段 $[0,t]$。

如[未接场桥的试验](current.md#有限图上的试验)，$\mu_s$ 是报告后的 $f\to f'$ 未接场普通桥，限步列留在 $Q_{\lfloor MR\rfloor}$，$B_i(s)=\int T_i^\gamma\,d\mu_s$。在报告前选 $j=1$ 或 $2$，全过程固定。以下在后验平方可积空间中，$\Pi_{j,s}$ 是向 $q$ 的次数至多 $j$ 的多项式投影，常数也包含在内。取
$$
 \begin{aligned}
    r_s&=U-\Pi_{j,s}U,\qquad Q_s=q-\mathbb E_s q,\\
    d_i(s)&=\sum_{a=1}^N\|\Pi_{j,s}(r_s Q_{s,i,a})\|_{2,s}^2 .
 \end{aligned}
$$
$\|\cdot\|_{2,s}$ 指条件二次均值范数。仍按[左端网格](current.md#有限图上的试验)，在每个小时段同时报告各点全部分量，速率为
$$
          \lambda_i(s)=\mathbf1_{\{d_i(s_-)\le\delta B_i(s_-)\}} ,
                                                                    \tag{1}
$$
其中 $\delta>0$ 为固定充分小常数。允许以后重开。由[多项式投影的漂移](../positive/regression.md#回归的漂移与噪声)，
$$
   \mathbb E\|\Pi_{j,v}U\|_{2,v}^2
       =\|\Pi_{j,0}U\|_{2,0}^2+
                  \mathbb E\int_0^v\sum_i\lambda_i(s)d_i(s)\,ds .   \tag{2}
$$
该式适用于可预测速率。被乘的 $r_s$ 与次数小于等于 $j$ 的多项式正交，故 $r_sQ_{s,i,a}$ 的投影只在恰为第 $j$ 次的正交部分上。也可用[已白化累积量](../onset/pulse.md#有限维的定义)表示 $d_i$。

## 同时保留一份穿带流

存在 $0<b<K<\infty$，使在充分细网格的试验中，取独立均匀 $s\in[0,t]$ 后，有事件 $\mathcal G$ 的概率下极限为正，在其上
$$
 \boxed{\begin{gathered}
     b\le\|\mu_{s_-}\|\le K,\qquad
     \nu_s=\mu_{s_-}/\|\mu_{s_-}\|,\qquad
                  \mathbb E[\mathbf1_{\mathcal G}\nu_s]\le b^{-1}\mu_0,\\
     p_i:=\nu_s\{\gamma:i\in\operatorname{Tr}\gamma\}
             \le K d_i(s_-)+e_i,\qquad
                 e_i\ge0,\quad \sum_{i\in S} e_i\le K/t.
 \end{gathered}}                                                    \tag{3}
$$
可在同一事件上要求 $\max_i |h_i(s_-)|\le1$，$h_i$ 是[真实报告中的实场](pass.md#自适应报告的分隔作用)。因此还可把 (3) 中的 $d_i$ 上控为
$$
           C\sum_{a=1}^N\left\|
                \kappa_{s_-}(r_{s_-},q_{i,a},
                                  \underbrace{q,\ldots,q}_{j})
                             \right\|^2 .                           \tag{4}
$$
范数对其余全部有序坐标取平方和。由[去掉逆矩阵 (4)](../onset/pulse.md#去掉逆矩阵)，一、二次 Gram 在去除恒等关系后有统一正下界。正是同一点全轴同速率使每份后验只加实场。$r_s$ 已与常数和全部线性坐标正交，故在第 $j$ 次投影的内积中恰好得到 (4) 的累积量。

### 证明

反号对称使 $\Pi_{2,0}U=\Pi_{1,0}U$。而由[整条薄带的投影](../schur/strip.md#结论)，初始预测方差的上极限至多 $\mathcal L$。另一方面，
$$
  \mathbb E\int_0^v\sum_i\lambda_i(s)d_i(s)\,ds
        \le\delta\,\mathbb E\int_0^v\sum_i\lambda_i(s)B_i(s)\,ds+o(1)
        \le\delta\|\mu_0\|+o(1),
$$
由[报告下的剂量恒等式 (1)](current.md#有限图上的试验)。网格误差可一致于 $v\le t$ 地取小。$B_i$ 照所引证明。$d_i$ 在固定 $R$ 时有确定上界，因为乘法坐标和 $U$ 有界，正交投影收缩。有限实场上的各个后验 Gram 在去除初始零方向后正定，零方向不变是因为似然严格正。因此 $d_i$ 是实场的连续函数。在任意固定紧区用一致连续性，区外由实场的鞅尾控制。固定 $R$ 增大紧区再缩小网格即可。

由 (2) 及 $\|\mu_0\|=O(1)$，
$$
  \sup_{v\le t}\mathbb E|\mathbb E_v U|^2
        \le \mathcal L+C\delta+o(1).
$$
由 $xy\le(x+y)^2/4$，取 $\delta$ 充分小后，
$$
     \inf_{v\le t}\mathbb E\operatorname{Cov}_v(U_+,U_-)
                   \ge (\mathcal B-\mathcal L)/2 .
$$
其余逐项如[未接场流 (4)–(6)](current.md#在一份报告上同时保留所有割)，将 $c_i$ 换为 $d_i$ 即得 (3)。具体地，出盒质量由 $M$ 选大，剩下 $\|\mu_{s_-}\|$ 有统一正概率正底。活动点的总占时强度期望至多 $(\|\mu_0\|+o(1))/t$；在有界场事件上每次触点有固定正概率获得固定正时间，故可把活动点全部访问概率计入 $e_i$。未活动点上用 $B_i\le d_i/\delta$。对每个 $R$ 可先取热力学极限，按所引文末的重放方式计算即可。

### 真实首次入步

对 $\mathcal G$ 上的每份报告，从 $\nu_s$ 抽一条路，另从 $[-d,d]$ 的整数高度均匀取 $k$，看从负端第一次到达该高度的位置 $I$。则对任意 $a>0$，
$$
   \boxed{\quad
      \Pr\{R^2 d_I(s_-)\le a\mid\text{报告},s\}
                                  \le C_M a+\frac{C}{td}.
         \quad}                                                    \tag{5}
$$
确实任一位置作为该点的概率至多 $p_i/(2d+1)$，而 $|S|\le C_M R^2d$。在 (3) 直接按所选位置集合求和即可，未用首达后的下界。若只要求选出一正份量的初图桥及一份同时控制的报告，这些桥的边缘仍受 (3) 中原始桥质量上控。这里还须排除后验在真实首达点获取这份三阶或四阶响应，不能以初图的同阶累积量替代。
