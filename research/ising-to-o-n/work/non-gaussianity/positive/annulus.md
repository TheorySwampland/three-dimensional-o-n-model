# 用两份样本的中间重叠区控制后验均值的首次穿越

**研究推导，待复核。** 在[带附加读数的检验](probe.md)中，若要从先验传递一族稀有事件，足以在后验均值平方第一次经过某个量级时检验一份协方差的 Hilbert–Schmidt 范数。对于[两份独立的平面窗口](overlap.md)，所需先验输入在小幂范围内成立。此处没有验证首次穿越时的协方差条件。

## 设定

给出概率律 $\mu$、有界信号 $A\in\mathbb R^M$，观察
$$
              dV_s=A\,ds+dW_s,\qquad V_0=0,\qquad 0\le s\le t.
$$
$W$ 为独立标准布朗运动。记 $\pi_s$ 为给定报告至 $s$ 的后验，$p_s(F)=\pi_s F$。对预定的 $0\le F\le1$，$\mu F>0$，置
$$
       d\pi_s^F=F\,d\pi_s/p_s(F),\qquad
       m_s^F=\pi_s^F A,\qquad C_s^F=\operatorname{Cov}_{\pi_s^F}(A).
$$
有限时间内各分母严格正。允许 $F$ 同时读取原信号以外的隐藏量，报告噪声独立于原图全部资料。普通后验对应 $F=1$。若先有一份实际历史，以下可在这份历史给定后使用，$\mu$ 是这时的初始律。

以两份独立样本的内积为重叠。给 $B>0$，令
$$
      \mathcal R_B=\{B/2\le A\cdot A'\le2B\},\qquad
      \omega_B=\mu^{\otimes2}(\mathcal R_B),\qquad
      \tau_F=\inf\{0\le s\le t:|m_s^F|^2\ge B\}.
$$
未达到时记无穷。假定 $|m_0^F|^2\le B$。对任何 $L>0$，
$$
\boxed{\begin{aligned}
 \Pr\bigg(\tau_F\le t,\ p_{\tau_F}(F)\ge e^{-L},
          \ \|C_{\tau_F}^F\|_{\rm HS}\le B/100\bigg)
                   \le e^{-L}+2\omega_B e^{3L+2tB}.
\end{aligned}}                                                     \tag{1}
$$
右侧第一项可在全部检测共用一份报告时只计一次。它来自原报告关于纯噪声的似然比曾低于 $e^{-L}$。

### 穿越时的两份条件样本

在 $\tau_F\le t$ 时，均值连续，故均值平方为 $B$。对 $\pi_{\tau_F}^F$ 的两个独立副本，给定报告，重叠均值为 $B$，方差为
$$
       \|C_{\tau_F}^F\|_{\rm HS}^2+
                   2(m_{\tau_F}^F)^{\mathsf T} C_{\tau_F}^F m_{\tau_F}^F .
$$
若满足 (1) 中的矩阵条件，该方差小于 $B^2/16$。于是 $\mathcal R_B$ 的条件概率大于一半。

### 在停止时间作密度变换

令 $\mathbb E^0$ 表对纯噪声路径取期望。固定原图样本 $x$，
$$
        L_s(x)=\exp\left(A(x)\cdot V_s-s|A(x)|^2/2\right),\qquad
        Z_s=\mu L_s .
$$
在真实报告律下 $1/Z_s$ 是均值一的正鞅，故 $Z_s$ 曾低于 $e^{-L}$ 的概率至多 $e^{-L}$。对 $\tau=t\wedge\tau_F$，有
$$
\begin{aligned}
 &\mathbb E\big[
       \mathbf1_{\{Z_\tau\ge e^{-L},\,p_\tau(F)\ge e^{-L}\}}
                            (\pi_\tau^F)^{\otimes2}(\mathcal R_B)\big]\\
 &\qquad\le e^{3L}
      \int_{\mathcal R_B} \mathbb E^0[L_\tau(x)L_\tau(x')]
                                                  \,d\mu(x)d\mu(x')\\
 &\qquad\le e^{3L+2tB}\omega_B .
\end{aligned}
$$
第一步只剩分母 $Z_\tau p_\tau(F)^2$，因为换回纯噪声路径乘 $Z_\tau$。第二步把乘积写成以 $A(x)+A(x')$ 为漂移的指数鞅乘 $\exp(\tau A(x)\cdot A(x'))$。停止时间有界，在 $\mathcal R_B$ 上只付 $e^{2tB}$。结合前一节便得 (1)。因此不要求先验重叠在 $B$ 以上的全部指数尾。

## 报告中临时选择事件

令 $n$ 趋向无穷，$M=n^2$，$K=\lceil n^\xi\rceil$，固定 $\xi>0$。取
$$
           B=n K^{83/100},\qquad
           L=K^{98/100},\qquad
           0<t\le n^{-1}K^{1/100}.
$$
假设候选事件族 $\mathcal E$ 及先验满足
$$
      |\mathcal E|\le (C n)^{C K},\qquad
      \mu(E)\le e^{-L}\quad(E\in\mathcal E),\qquad
                  \omega_B\le \exp(-K^{21/20}).
$$
取
$$
      \mathcal F=\{1\}\cup\{F_E:E\in\mathcal E\},\qquad
      F_E=(\mathbf1_E+e^{-L})/(1+e^{-L}).
$$
假定每个 $F\in\mathcal F$ 的 $|m_0^F|^2\le B$。记
$$
     \mathcal B=\left\{
           \text{存在 }F\in\mathcal F:
             \tau_F\le t,\ p_{\tau_F}(F)\ge e^{-2L},
                           \ \|C_{\tau_F}^F\|_{\rm HS}>B/100\right\}.
$$
则对充分大的 $n$，
$$
\boxed{\quad
     \Pr\left(\sup_{s\le t}\max_{E\in\mathcal E} \pi_s(E)
                      \ge e^{-L/2}\right)
             \le\Pr(\mathcal B)+ C e^{-c L}.
     \quad}                                                        \tag{2}
$$
因此全部检测共同出现一次 $\mathcal B$ 即为所余障碍。

为证，首先排除真实似然曾低于 $e^{-2L}$，只计一次 $e^{-2L}$。对 (1) 的其余部分取门槛 $2L$ 并在 $\mathcal F$ 上求和，和至多 $e^{-c K^{21/20}}$。在余下的历史且 $\mathcal B$ 未发生时，任一均值穿越都必须在 $p_s(F)<e^{-2L}$ 时。考虑全表首次有均值穿越或 $p_s(F)/p_0(F)$ 的对数绝对值达到 $L/3$ 的时间，截到 $t$。由 $p_0(F)\ge e^{-L}/2$，在此以前及停止时所有 $p_s(F)\ge e^{-2L}$，故在上述历史上穿越不能先发生。

对真实报告创新 $\widetilde W$，有
$$
       \log\frac{p_s(F)}{p_0(F)}
        =N_s^F-\tfrac12[N^F]_s,\qquad
          dN_s^F=(m_s^F-m_s^1)\cdot d\widetilde W_s .
$$
未停止时 $[N^F]_s\le4tB\le4 K^{84/100}$，停止时仍然成立。于是任一对数达到阈值的概率至多
$$
          2|\mathcal F|\exp\big(-c L^2/(tB)\big)
                                \le C e^{-c'K^{112/100}}.
$$
这里的鞅估计先对整个停止过程使用，不以此前排除的历史作条件。在剩下的情形 $\pi_s(E)\le(1+e^{-L})p_s(F_E)\le2e^{-2L/3}$，得到 (2)。

### 独立窗口给出先验输入

用[独立窗口重叠](overlap.md)的 $X=(X_i)_{i\in\mathcal I}$ 为此处的 $A$，且取 $\xi<1/200$，省略乘子 $v_i$ 即全部取一。将该页的截幅高度取为至多 $K^{1/200}$。在重叠界中令 $p=\lceil K^{21/20}\rceil$，其 $p$ 阶范数至多
$$
            C n K^{1/100+(3/4)(21/20)}=o(B).
$$
故 $\omega_B$ 满足要求。对任意单位方向 $w$，由[确定方向 (2)](overlap.md#确定方向)，$\|w\cdot A\|_p\le C p$。在 $F$ 上用 Hölder，$0\le F\le1$ 及 $\mu F\ge e^{-L}/2$，取 $p\asymp L$ 即得 $|w\cdot m_0^F|\le C L$。因 $L^2=o(B)$，初始条件成立。这两项也可用相同的二阶密度比较传到开关先验。事件的稀有性可另用[间隔开的窗口 (4)](distant.md#间隔开的窗口)，例如对截幅高度取 $K^{1/400}$，上偏幅度取 $K^{-1/400}$，并要求一轴间隔与窗径之比至少 $K^4$。

### 一种可直接排除的穿越

如果 $C_{\tau_F}^F$ 逐项非负，且 $|A_i|\le L_0$，则
$$
       \|C_{\tau_F}^F\|_{\rm HS}^2
                    \le L_0^2\operatorname{Var}_{\pi_{\tau_F}^F}
                                               \left(\sum_i A_i\right).
$$
因为每个协方差的模至多 $L_0^2$。若右边小于 $B^2/10^4$，这种穿越已经由 (1) 控制。这里的矩阵是乘入 $F$ 后的矩阵。给出聚合高斯报告以及乘入稀有事件都可能影响正关联，尚未从原图的格条件推出这个矩阵判据。若先有别的报告，(1) 需要的独立抽样是相对于那份报告后的初始律，单凭无报告的重叠界也不能直接代替。
