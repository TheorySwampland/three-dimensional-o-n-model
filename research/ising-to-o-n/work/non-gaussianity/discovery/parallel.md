# 对同一原图独立重复短报告后，必须突然恢复信息

**研究推导，待复核。** 同一份隐藏信号上，独立使用多次[方差控制的报告](budget.md)。每一次只按自己的历史算速率。每份报告本身的最大相关平方至多 $T$。下文证明 W 迫使仅 $O(\log(1/T))$ 份这样的报告合起来就能获得固定正信息。四分量时它们必须同时恢复两个磁窗，尽管各份报告的最大相关平方之和趋零。这里使用同一个隐藏信号，不能套用独立输入的最大相关张量化。

## 有限图的重复试验

取[平衡场](split.md#平衡场与三个方向)的 $F,G_1,H,U$。在有限图上只需 $c_i^F,c_i^{G_1}$ 和 $\operatorname{Cov}_s(F,G_1)$ 在所有逐点报告后非负，先验中心化且方差有统一上界。令
$$
                 D=\operatorname{Cov}(F,G_1),\qquad
              \delta=1,\qquad 0<T\le1 .
$$
独立重复 $m\ge4$ 次 (1) 的抽样，独立是给定原图全部资料后的条件独立，特别给定 $q$ 后的噪声独立。用 $c_i^{P,j}(s)$、$\lambda_i^j=w_i/v_i^j$ 表第 $j$ 份报告单独所用的后验量及控制。用 $c_i^{P,*}(s)$ 表给定所有报告直至 $s$ 的联合后验协方差，$\Lambda_i=\sum_j\lambda_i^j$。记
$$
   g_i^{P,*}(s)=\mathbb E c_i^{P,*}(s).
$$
对 $P=F,G_1$ 和 $H$，这些数都非负，关于 $s$ 非增。取
$$
                   b_m=C\left(m\sqrt{D/T}
                     +\sqrt{\frac{T+e^{-c m}}{m T}}\right)
$$
其中 $C,c>0$ 只用上面的方差界。有
$$
      \boxed{\quad
        \sum_i w_i\min(g_i^{F,*}(T),g_i^{G_1,*}(T))\le b_m .
               \quad}                                                \tag{1}
$$
若单份报告的两组响应逐点同分布且联合律关于交换不变，右边乘二即可上控两组的和。四分量平衡场满足这一条，交换两块且对报告全反号，$Cw$ 及速率不变，$F,G_1$ 对调并反号。

## 多份报告的共同限制

固定时间 $s$，第 $j$ 份对每个 $i$ 选一个标号 $L_i^j\in\{F,G_1\}$，取单份 $c_i^{P,j}(s)$ 中较大者，平局独立公平抽取。给定单份报告直至 $s$ 后，再读其它报告至同一时刻，始终保持逐点倾斜。故
$$
      \mathbb E[c_i^{P,*}(s)\mid\text{第 }j\text{ 份至 }s]
                         \le c_i^{P,j}(s) .                         \tag{2}
$$
这是在这次再读中，$P$ 和 $q_i$ 的后验均值鞅各创新系数非负。其它报告仍按各自既定的历史函数选速率，可以从零时刻起重放。于是对每个 $j$，
$$
 \frac1T\int_0^T \mathbb E\sum_i w_i\,
              c_i^{P,*}(s)\mathbf1_{\{L_i^j\ne P\}}\,ds
            \le C\sqrt{D/T},\qquad P\in\{F,G_1\}.                    \tag{3}
$$
因单份的较小响应不超过乘积的平方根，逆速率预算有界，乘积乘速率的时间积分至多 $D$，同[逐点选边 (3)](table.md#同一个选集)。另一方面在联合历史中，创新过程给
$$
       \int_0^T \mathbb E\sum_i\Lambda_i (c_i^{P,*})^2\,ds
                                    \le\operatorname{Var}P .        \tag{4}
$$

## 共同选中一枚稀有标号时的逆速率

对每个 $i,s$，确定性地选取单份概率不超过 $1/2$ 的标号 $P_i$，选取允许依赖 $i,s$。用 $E_i$ 表全部 $m$ 份都选中此标号的事件。则
$$
        \boxed{\qquad
           \mathbb E\sum_i\frac{w_i^2}{\Lambda_i}\mathbf1_{E_i}
                              \le\frac C m(T+e^{-c m}).
               \qquad}                                              \tag{5}
$$
重点是各份的逆速率可以很大，直接以小概率乘单份预算并不成立。

固定 $i$，简写 $v_j=v_i^j$。由调和平均不超过几何平均，再将几何平均按所有不同的两份作算术平均，
$$
       \frac{w_i^2}{\Lambda_i}
          \le\frac{w_i}m\left(\prod_j v_j\right)^{1/m}
          \le\frac{w_i}m\binom m2^{-1}\sum_{j<l}\sqrt{v_j v_l}.
$$
给定原图，令 $a$ 为一份报告选中 $P_i$ 的条件概率，$z$ 为 $\sqrt{v_1}$ 的条件均值。按[最大相关的对偶](budget.md#全部函数的小时间上界)，
$$
         \mathbb E a\le 1/2,\qquad
         \operatorname{Var}a\le T,\qquad
         \operatorname{Var}z\le T\,\mathbb E v_1 .
$$
因而
$$
 \begin{aligned}
       \mathbb E[\mathbf1_{E_i}\sqrt{v_1v_2}]
            &\le\mathbb E[z^2 a^{m-2}]\\
            &\le 2\operatorname{Var}z+
                       2(\mathbb E z)^2\big((3/4)^{m-2}+16T\big)\\
            &\le C(T+e^{-c m})\mathbb E v_1 .
 \end{aligned}
$$
先后去掉第一、二份的标号约束才用条件独立。按 $i$ 求和，$\sum w_i\mathbb E v_i^1\le1+\operatorname{Var}H$，得到 (5)。

## 完成估计

对每个 $s$，$\min(g_i^{F,*}(T),g_i^{G_1,*}(T))$ 至多 $g_i^{P_i,*}(s)$。后者在 $E_i^c$ 上用 (3) 对 $m$ 份求和，在 $E_i$ 上用 (4)、(5) 作 Cauchy，时间平均即得 (1)。在交换对称时两种标号都可单独当作所选标号。

## 平衡场的后果

令 $\epsilon=\|J-H\|_2$。由[正交 (1)](split.md#平衡场与三个方向)，
$$
         c_i^F(0)=p'\operatorname{Cov}(J,q_i),\qquad
         c_i^{G_1}(0)=p\operatorname{Cov}(J,q_i).
$$
故 (1) 意味着
$$
    \boxed{\quad
          \mathbb E\operatorname{Var}_*(U)
                  \le \max(p,p')\operatorname{Var}H+C_N(\epsilon+b_m+D).
         \quad}                                                      \tag{6}
$$
这里 $\operatorname{Var}_*$ 取在终时。取两组余下的响应
$\sum w_i g_i^{F,*}=\mathbb E\operatorname{Cov}_*(F,H)$ 及 $G_1$ 的相应量。它们与 $\mathbb E\operatorname{Var}_*(F),\mathbb E\operatorname{Var}_*(G_1)$ 的差在绝对值下至多 $D+C_N\epsilon$。对每点，分别先乘 $p/p'$ 和 $p'/p$，再取较小者用 (1)。两种加权先验响应恰是 $p,p'$ 乘 $\operatorname{Cov}(J,q_i)$，故剩余加权和最多
$\max(p,p')\operatorname{Cov}(J,H)+C_N b_m$。它上控 $\mathbb E\operatorname{Var}_*(U)$ 到 $O_N(\epsilon+D)$，由后验协方差非负即得。结合
$\operatorname{Var}U,\operatorname{Var}H\to1$，得到
$$
            \liminf\operatorname{Var}\widehat U_*
                                    \ge \min(p,p').
$$
等维时由两组的和也趋零，得 $\mathbb E\operatorname{Var}_* A+\mathbb E\operatorname{Var}_* B\to0$，因而同时恢复 $A^\circ,B^\circ$ 和 $U$。

上述极限在 W、可积纪录上先令格距趋零，再取大场强和短时间，使 $\epsilon,D\to0$。具体可取 $m=\lceil C_0\log(1/T)\rceil$，$C_0$ 足够大，$T\downarrow0$ 充分慢以使 $m^2D/T\to0$。于是 $b_m\to0$，而 $m(1-e^{-T})\to0$。尚未证明对于这种重复自适应通道，联合信息能用各份的最大相关平方之和控制。
