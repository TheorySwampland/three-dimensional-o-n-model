# 在看过报告以后再比较两个振幅场

**研究推导，待复核。** 取[一份开关时钟](switch.md#一份时钟)的 $N=3,4$ 和偶周期磁化率端点 $\beta_*$。本页直接限制每个目标所必需的响应，免去[稀疏累加](count.md)的高阶矩条件。排除的是测到该点以前最后一个幂次宽度的时段，仍留下较远的时段。

## 结论

记 $\kappa=2/125$，$0<a<\kappa$ 固定。取 $\eta>0$ 充分小，沿 $1+\eta$ 的二荷纪录，用[开关时钟 (2)](switch.md#一份时钟)，幂取八。对每个目标 $j$ 定义
$$
       U_j(a)=\int_0^{e_j}\sum_{k\in J_s:\ 0\le j_1-k_1\le R^a}
              \lambda_k \sum_{T=P,Q}|K_{Tq_j k}|^2\,ds .
$$
这里 $P,Q$ 为两枚开关，$K$ 为其与两枚振幅的后验三阶累积量。存在 $c>0$ 使每个固定 $0<z\le1$ 都有
$$
      \boxed{\qquad
         \mathbb E_\nu\frac{\#\{j\in I:U_j(a)>z b^2\}}{|I|}
                                     \lesssim z^{-1}R^{-c}.
        \qquad}                                                       \tag{1}
$$
不要求 W，只需 $\tau\le1$。特别[开关检验 (3)](switch.md#一份时钟)中可另外要求
$$
                                 j_1-k_1>R^a .
$$
由 (1) 先去掉这一项大于 $u_0 b^2$ 的目标，再将该页的 $u_0$ 换为 $2u_0$ 即得。因而法向距离不能一直降到格距处。

## 两份倾斜的后验均值

先在原零场律 $\mu$ 下运行和开关实验完全相同的报告规则，精度仍是按开关先验设计的历史函数。给定当前历史，记 $\pi_s$ 为 $\mu$ 的后验。对 $h>0$，令 $\pi_s^\pm$ 为 $\pi_s$ 再乘 $\exp(\pm h\sum_{j\in I} q_j)$ 归一化。记
$$
        m_j^\pm(s)=\pi_s^\pm q_j,\qquad
               \Delta_j(s)=m_j^+(s)-m_j^-(s).
$$
则在 $\mu$ 下 $\Delta_j$ 是非负超鞅。确实 $\pi_s^- q_k\le\pi_s q_k\le\pi_s^+ q_k$，由逐点倾斜保持振幅 FKG。每份新后验都可从实验开始前加同一倾斜，再沿实际历史更新得到。按[创新公式](../symmetric/adaptive.md#振幅和旋转)，在 $\mu$ 的创新下 $m_j^\pm$ 的漂移率为
$$
              \sum_k \lambda_k
                  \operatorname{Cov}_{\pi_s^\pm}(q_j,q_k)
                              (\pi_s q_k-\pi_s^\pm q_k).
$$
因此上份非正、下份非负。固定 $R$ 时倾斜用到的点数有限，三个报告律互相绝对连续。

由[齐次场的比较](field.md#齐次响应)和[正场幂界](power.md#由状态方程控制一点振幅)，初值 $\Delta_j(0)\le C h^\kappa$，$0<h\le1$。故任取 $0<r<1$，
$$
       \Pr_\mu(\sup_s\Delta_j(s)>r)\le C h^\kappa/r,\qquad
       \Pr_\nu(\sup_s\Delta_j(s)>r)\le C(h^\kappa/r)^{1/2}.             \tag{2}
$$
第二式只用[开关先验](switch.md#两个相反方向的开关)的自旋边缘相对于 $\mu$ 有一致二阶密度。这里的 $h$ 是附加的测试参数，可以远小于报告自身的单点场。

## 在一份历史上限制所有大三次量

固定活动点 $k$、一枚开关 $T$，记 $c_k=c_{Tk}(s)$。开关先验的自旋边缘密度写成 $L=(1+A)(1+B)/Z$，$L\ge c_0>0$，$\mu L^p\le C_p$。置 $B_s=1+c_0^{-2}\pi_s L^2$，在 $\nu$ 的报告律下 $\sup_s B_s$ 有一致固定高矩，因 $\mu$ 下可用 Doob，再变测度。对任意只含 $\Delta_j(s)\le r$ 的目标集 $J$，有
$$
     \boxed{\qquad
       \sum_{j\in J}|K_{Tq_j k}|
              \lesssim c_k\left(r|J|+
                                h^{-1}\log(C B_s/c_k)\right).
        \qquad}                                                       \tag{3}
$$
$c_k=0$ 时右侧为零。目标集可依赖当前整张后验。

为证此，取 $U=\sum_{j\in J}\epsilon_j q_j$，$\epsilon_j$ 为对应三次量的符号。对 $|t|\le h$，用 $e^{tU}$ 再倾斜 $\pi_s$，每个振幅均值都在 $m_j^-$ 和 $m_j^+$ 之间，因为两端与当前密度的比逐坐标有相应单调性。故
$$
          \log\pi_s\exp(t(U-\pi_s U))\le h r |J|.
$$
对于两份独立的 $\nu$ 后验，使用[无序对交换](switch.md#两个相反方向的开关)的非负密度
$$
              Z_{Tk}=\tfrac12\mathbb E_s[
                   (T-T^*)(q_k-q_k^*)\mid\mathcal U],\qquad
              0\le Z_{Tk}\le1,\qquad \mathbb E_s Z_{Tk}=c_k .
$$
若 $c_k>0$，按 $Z_{Tk}/c_k$ 倾斜这两份后验。所得自旋对相对于 $\pi_s^{\otimes2}$ 的密度二阶范数至多 $B_s/c_k$，因为不倾斜的单份自旋密度为 $L/\pi_s L$。相对熵因此至多 $2\log(B_s/c_k)$。在上述指数界的两份乘积上用熵不等式，得到
$$
   \frac1{c_k}\mathbb E_s[ Z_{Tk}(U+U^*-2\pi_s U)]
                        \le 2r |J|+2h^{-1}\log(B_s/c_k).
$$
将 $\pi_s U$ 换成 $\nu$ 的后验均值，再对单份密度应用同一指数界的负向即可，费用至多 $2r|J|+2h^{-1}\log B_s$。由三次量的无序对公式，得到 (3)。$c_k=0$ 时 $Z_{Tk}$ 消失，三次量亦为零。

## 兼顾一次和二次估计

记 $t_R=(1+\lfloor R^a\rfloor)/R$，$J(k)$ 取 (1) 中几何范围内、满足 $\Delta_j(s)\le r$ 的全部目标。在其中另取 $J'$，要求 $|K_{Tq_j k}|>C_1 c_k r$，$C_1$ 充分大固定。只对 $J'$ 用 (3)，吸收首项，得到
$$
                  \sum_{j\in J'}|K_{Tq_j k}|
                               \lesssim c_k h^{-1}\log(C B_s/c_k).
$$
在 $J'$ 上有 $|K_{Tq_j k}|\le2c_k$，在其余点上用 $|K_{Tq_j k}|\le 2C_{jk}$ 支付另一个因子，后者由交换 $T,q_j$ 得到。合并有
$$
        \sum_{j\in J(k)} |K_{Tq_j k}|^2
           \lesssim c_k r \sum_{j\in J(k)} C_{jk}
                              + c_k^2 h^{-1}\log(C B_s/c_k).          \tag{4}
$$
用 $\lambda_k c_k\le\tau b/Y$、$\mathbb E_\nu c_k\le C b$ 与
$$
       \mathbb E_\nu[c_k\log(C B_s/c_k)]\lesssim b\log(2R).
$$
最后一式用 $-x\log x$ 凹性，$b\gtrsim R^{-1-\eta}$，以及在 $B_s\le R$ 与其补集分别用对数和高矩。$\sum_j C_{jk}$ 限于该薄层的均值至多 $C Y t_R^{1-2\eta}$，由初始行和及非负超鞅性。按活跃时间积分，各点各用一个单位时段，$|I|\asymp n$，$n b^2=Y$。因此对两枚开关合计，
$$
  \frac1Y \mathbb E_\nu\sum_j
       \mathbf1_{\{\sup_s\Delta_j(s)\le r\}} U_j(a)
      \lesssim \tau\left[
                      \frac r b t_R^{1-2\eta}+
                                \frac{\log(2R)}{hY}\right].          \tag{5}
$$

取 $a<d<\kappa$，再取 $0<\zeta<1$ 使 $d<(1-\zeta)\kappa$，置 $r=R^{-d},\ h=R^{-1+\zeta}$。可要求 $2\eta<\zeta$ 且 $3\eta<d-a$。此时 (2) 和 (5) 的右侧均为 $O(R^{-c})$。余下只用 Markov 和 $|I|\asymp n$，证明 (1)。
