# 一份真实终时图上同时保留弱二点和强三阶的首达位置

**研究推导，待复核。** 在[线性反馈](feedback.md)的后验中，逐点设置还可使用的报告剂量。若二点太强就把这个位置从将来的检验中永久删去。删点时丢掉的预测费用直接控制真实桥会用到多少删点。剩下的每个位置在同一终时都必须从**剩下的位置之间**取得三阶响应。这里两枚带内标记可以在同一份筛选中，且用真正的终时桥读取首达点。

## 结论

取[最小割报告](cheap.md#试验和结论)的三维零场最近邻单位球面模型、固定有限整数 $N\ge3$、偶周期磁化率端点及周期极限态。沿 W 和宽纪录，若磁谱有至少 $r+1$ 个不同支撑点，沿用该文的预定带外窗 $U=(U^-+U^+)/2$、带 $S$、$d,t$ 和固定大 $M$。只需该文 (1) 的小初值和正预测方差。这里 $t$ 表示每点的剂量预算，试验本身用更长的时段。仍用 $q_i=\sqrt2s_i$，$q=(q_i)_{i\in S}$。

采用[真实报告后的桥](current.md#有限图上的试验) $\mu_s$，初始权为两侧绝对值窗，保留内盒端点及大盒内步列。记 $i=(i_1,i')$，$I_k^\gamma$ 为路径从负端首次入高度 $k$ 的位置，$T_i^\gamma$ 为整条桥在 $i$ 的实际时间。只计首达位置的占时强度
$$
             B_i(s)=\int \mathbf1_{\{I_{i_1}^\gamma=i\}}
                                    T_i^\gamma\,d\mu_s .
$$
各 $B_i$ 为连续非负超鞅，由逐路密度的公式可知。$\sum_iB_i(s)\le(2d+1)\|\mu_s\|$。以 $\tau$ 记下面试验的终时，$w_i$ 为累计剂量，$h_i$ 为后验实场。取[反馈 (1)](feedback.md#任意可预测速率)中的 $b_\tau$，令
$$
   U_* = U+b_\tau^\top q,\qquad
   g_i=\operatorname{Cov}_\tau(q_i,U_*),\qquad
   H_{ij}=\kappa_\tau(U_*,q_i,q_j),\qquad B_i=B_i(\tau).
$$
均按实分量计范数。置 $A=td\to\infty$。

存在固定 $c,C>0$，任意固定充分小 $\delta>0$，任意 $0<\epsilon\le1$，在充分大 $R$ 可作一份报告，使以至少 $c$ 的概率同时有
$$
 \boxed{\begin{aligned}
        &c\le\|\mu_\tau\|\le C,\qquad
             \max_i|h_i|\le1,\qquad 0\le w_i\le t/2,\\
        &|\mathbb E_\tau U|^2+
              \operatorname{Var}_\tau(b_\tau^\top q)+
                         \sum_i |b_{\tau,i}|^2/w_i\le C\delta,\\
        &\exists D\subset S,\quad
        \int\sum_{k=-d}^d \mathbf1_{\{I_k^\gamma\notin D\}}
                         \,d\nu(\gamma)
                           \le C d(\epsilon+A^{-1/2}),
                     \qquad \nu=\mu_\tau/\|\mu_\tau\|,\\
        & B_i\ge\epsilon/R^2,\qquad
          |g_i|^2\le\frac{\delta}{\sqrt A} B_i,\qquad
          t\sum_{j\in D}\|H_{ij}\|^2\ge\delta B_i
                                  \qquad (i\in D).
 \end{aligned}}                                                     \tag{1}
$$
这里 $0/0=0$。可取 $\epsilon=A^{-1/2}$，也可另在 $\epsilon/R^2$ 加上 $\epsilon$ 倍的初始首达质量 $\mu_0\{I_{i_1}^\gamma=i\}$。取固定 $\epsilon$ 充分小则在留下的位置上有 $\sum_{j\in D}\|H_{ij}\|^2\gtrsim 1/(tR^2)$。关于 $t$、$d$ 的幂没有来自回归白化的额外损失。

在成功条件下抽取 $\nu$ 中的一条桥，未给定报告的路径测度仍被 $C\mu_0$ 控制。并可在同一事件上要求
$$
             \int \left(\sum_{i\in S\cap\operatorname{Tr}\gamma}
                          |b_{\tau,i}|\right)^2d\nu(\gamma)
                                                  \le C\delta .     \tag{2}
$$
即使 $D$ 只按首达检验，(2) 仍计入全部访问点。

## 每个位置何时读、何时删

取初始保留集 $D=S$。在任何决策时刻，读到现在为止的剂量为 $w_i(s)$，对保留点设 $v_i(s)=t-w_i(s)$，删去后永久设 $v_i=0$。用 $g(s),H(s)$ 表当时的反馈量。预定非负数 $\alpha_i$，$\sum_i\alpha_i\le C\epsilon d$，取上述 $B_i$ 门槛即可。

* 若有 $|h_i|>1$，停止整场试验。
* 从 $D$ 永久删去所有满足下列任一条件的位置，已花费 $w_i=t/2$，或 $B_i(s)<\alpha_i$，或 $|g_i(s)|^2\ge\delta B_i(s)/\sqrt A$。
* 在更新后的 $D$ 内寻找满足
    $$
              \sum_{j\in D}v_j(s)\|H_{ij}(s)\|^2<\delta B_i(s)       \tag{3}
    $$
    的点。没有就结束。有则按预定编号选第一个，在接下来一个小时段只在这一点全色同时报告，速率一。之后重新决策。

取每段长度 $\Delta=t/(2l)$，$l$ 为充分大的整数。至多 $l|S|$ 次读数就结束，因为每点最多被读 $l$ 次。以下固定 $R$ 后可以取 $l$ 任意大。全试验时长至多 $|S|t/2$，每点场的鞅部分总括号至多 $t/2$，故任意位置实场曾经越一的概率至多 $C|S|e^{-c/t}=o(1)$，与时段数无关。终时未因实场越界而停止时，剩下所有行都不满足 (3)，逐项有 (1) 的最后一行。

## 支付高二点处的删点

把保留的预测费用记为 $P=\sum_i v_i|g_i|^2$，每次实际删点的非负费用跳差为 $v_i|g_i|^2$，取删去前的 $v_i$。逐次累加这些跳差得到 $J$。在一段只读 $i$ 的时刻，由[反馈恒等式](feedback.md#任意可预测速率)知，$g$ 没有漂移、噪声为 $H$ 乘实际报告创新。于是
$$
        |\mathbb E_s U|^2+b_s^\top C_s b_s+P+J
$$
在删点时不跳，在读 $i$ 时的漂移率恰为 $\sum_j v_j\|H_{ij}\|^2$。这是因为前两项合计的漂移率为 $|g_i|^2$，正好抵消 $v_i'=-1$ 的项。

以 $\lambda_i(s)$ 记实际速率，由 (3)、$P(0-)=o(1)$ 及[报告剂量 (1)](current.md#有限图上的试验)，
$$
  \begin{aligned}
    &\mathbb E\left[|\mathbb E_\tau U|^2+
             b_\tau^\top C_\tau b_\tau+P(\tau)+J(\tau)\right]\\
    &\qquad\le o(1)+\delta\mathbb E\int_0^\tau
                      \sum_i \lambda_i(s)B_i(s)\,ds
             \le o(1)+\delta\|\mu_0\| .
  \end{aligned}                                                       \tag{4}
$$
最后一步只把首达条件放开。网格误差在每个固定 $R$ 先取小，因为试验时段有给定的有限上界，反馈系数和导数有确定上界，$B_i$ 的时间模按[逐点强度](current.md#有限图上的试验)处理。先在周期极限上定义保留步列的各个连续权，按该文的有限图重放论证即可，未留盒的路径只用其质量上极限。由反馈公式的 (1) 与 (2)，还有
$$
     \mathbb E\sum_i |b_{\tau,i}|^2/w_i
           \le\mathbb E\int_0^\tau\sum_i\lambda_i(s)|g_i(s)|^2\,ds
           =\mathbb E\left[|\mathbb E_\tau U|^2+
                                 b_\tau^\top C_\tau b_\tau\right].
$$

取 $\delta$ 充分小，则 (4) 仍使 $\mathbb E\operatorname{Cov}_\tau(U^-,U^+)$ 有固定正底。由[真实未接场质量的下界](current.md#下界与概率)，存在统一正概率的报告事件 $\mathcal G$ 使 $c\le\|\mu_\tau\|\le C$ 且实场没有越界。该证明可在确定的最后时刻 $|S|t/2$ 用，$\tau$ 后的速率全取零。此时给出报告及步列后，每个访问位置的条件时间均值有统一正下界，故
$$
            \mathbf1_\mathcal G\,\nu\{I_{i_1}^\gamma=i\}
                         \le C B_i(\tau).
                                                                    \tag{5}
$$

## 有多少真点被删

对高二点或低强度而删除的点，设删时为 $\tau_i$。在其删除事件上，对非负超鞅 $B_i$ 用可选取样，将 (5) 右端的期望退到 $\tau_i$。低强度点的贡献合计至多 $C\sum_i\alpha_i$。高二点处 $v_i(\tau_i-)\ge t/2$，因而
$$
    \sum_{\text{高二点删去的 }i} B_i(\tau_i)
           \le\frac{2\sqrt A}{\delta t}\,J(\tau).
$$
由 (4)，其期望为 $O(d/\sqrt A)$。

已花费 $t/2$ 的位置则用[终时路径预算](history.md#终时的两个预算)，在 $\mathcal G$ 上有
$$
    \mathbb E\left[\mathbf1_\mathcal G
          \int\sum_{i\in S\cap\operatorname{Tr}\gamma}
                                  w_i\,d\nu(\gamma)\right]\le C .
$$
所以这类访问点数的期望至多 $C/t$。取 Markov，可在仍有正概率的子事件上同时要求访问剂量积分有统一上界、删去首达数的条件期望有 (1) 的上界，并保留 (1) 的第二行。逐条路径作 Cauchy，
$$
    \left(\sum_{i\in S\cap\operatorname{Tr}\gamma}|b_{\tau,i}|\right)^2
         \le
     \left(\sum_i |b_{\tau,i}|^2/w_i\right)
       \sum_{i\in S\cap\operatorname{Tr}\gamma} w_i ,
$$
即得 (2)。初始桥的支配只用 $\mathbb E\mu_\tau\le\mu_0$ 及成功概率和 $\|\mu_\tau\|$ 的下界。

(1) 推出在所保留的同一位置集上
$$
      \sum_{i\in D}|g_i|^2\le C\delta d/\sqrt A,\qquad
      \sum_{i,j\in D}\|H_{ij}\|^2\ge c\delta d/t
$$
于充分小 $\epsilon$，因为 (5) 给 $\sum_{i\in D}B_i\ge c d$。这一步没有要求两枚带内标记由同一条路径抽出。还须排除这样一张图上，弱二点的全部保留行都在彼此之间有足够的三阶响应。
