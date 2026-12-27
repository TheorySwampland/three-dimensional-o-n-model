# 大似然可留在两端各自的概率中求一次差

**研究推导，待复核。** 取[两时刻的输入 (1)](polar.md#两个实际时刻共用一端正驻定律的次数运算)。固定有限联合记录 $\Lambda$，由半宽 $n$ 的细表共同产生，$\mathcal D$ 是其中的任一子资料。记
$$
       l_i=\log(q^i_\Lambda/p_\Lambda),\qquad z_i=E_p[e^{l_i}\mid\mathcal D].
$$
令 $f$ 为联合记录上的模一测试。用 $E_i^{\log}$ 和 $E_i^f$ 分别表示
$$
        \log z_i,\qquad z_i^{-1}E_p[f e^{l_i}\mid\mathcal D]
$$
减去按 $t l_i$ 替换后从 $t=0$ 展至 $K$ 次、再取 $t=1$ 的多项式值。固定整数 $K\ge\rho$。则在 $1<s<\rho$ 下有
$$
 \boxed{\qquad
       \|\Delta E^{\log}\|_{s,p}+\|\Delta E^f\|_{s,p}
                   \le C (1+n)^C\delta d^{\rho/s-1-\epsilon}.
       \qquad}                                                     \tag{1}
$$
单一端在任意 $s>1$ 有[原估计 (2)](feedback.md#有限表的真实展开)。幂 $C$ 可依赖指定目标。

## 两份分母都过关时

令 $B$ 为两份 $e^{l_i}$ 中至少一份越出 $[1/2,2]$，$G$ 为两份 $z_i$ 都在此区间。$B$ 及 $G^c$ 的 $p+q^1+q^2$ 质量至多 $C(1+n)^C d^{\rho-\epsilon}$。置
$$
             W=(q_\Lambda^1+q_\Lambda^2)/p_\Lambda,\qquad
                  g=(q_\Lambda^1-q_\Lambda^2)/(q_\Lambda^1+q_\Lambda^2).
$$
最需小心的是在 $B$ 上取指数的差。由 $E_p[W\mid\mathcal D]\le4$ 于 $G$，
$$
 \begin{aligned}
   \|\mathbf1_G E_p[\mathbf1_B W|g|\mid\mathcal D]\|_{s,p}^s
       &\le 4^{s-1} E_{q^1+q^2}[\mathbf1_B|g|^s]\\
       &\le C (1+n)^C\delta^s d^{\rho-s-\epsilon}.
 \end{aligned}                                                       \tag{2}
$$
左边控制 $\mathbf1_G E_p[\mathbf1_B f(e^{l_1}-e^{l_2})\mid\mathcal D]$ 的相应范数，也允许 $f=1$。最后的 Hölder 在 $q^1+q^2$ 下作。$W$ 本身不必有高矩。在 $B$ 上任一固定多项式的差由 $C(1+n)^C|\Delta l|$ 控制，按[对数的互距界](polar.md#势只用一侧的保护)和坏集质量同样得 (1)。这里的并集 $B$ 两份共用，不对硬截断的指示求差。

在 $B^c$，指数 Taylor 余项之差由
$$
                    C_K|\Delta l|(|l_1|^K+|l_2|^K)
$$
控制，按[互距次数](polar.md#只对一份输入付互距)分配各槽即达 (1)。故指数先在分子、分母分别取至 $K$ 次时，截断误差的差在 $G$ 上满足 (1)。每份误差本身亦有 $\mathcal O_\infty$ 的无权上盖，参见原估计。

在 $G$ 上 $z_i-1$ 为单份一次，其差为互距一次。对区间 $[1/2,2]$ 作倒数、对数展开，Taylor 余项差由相同的导数界控制。将分子分母已知的多项式代入，对两份表达式按一次只改一项作差。若一份单独的指数截断误差乘另一份变化，则前者有 $\mathcal O_\infty$，后者有 $\mathcal D_1(\delta)$ 或更高，故相乘达到 (1)。所丢弃的总次数超过 $K$ 的其余项至少有 $K+1$ 个对数因子，其中一个放入 $\Delta l$。全部按同一预算收费。分子的零次 $E_p[f\mid\mathcal D]$ 不随端点而变。形式截断复合准确给出定义中的多项式。

## 有一份分母未过关时

在 $G^c$ 上，真实对数差与预测差均在 $\rho$ 阶至多 $C(1+n)^C\delta d^{-\epsilon}$，用[真实读取 (5)](polar.md#势只用一侧的保护)及其前一式即可。形式多项式的差也有此界，因为 $l_i$ 的模只付半宽多项式，差在 $\rho$ 阶可用同一上盖。以 $G^c$ 的 $p$ 质量从 $\rho$ 降到 $s$ 即得 (1)。这是在坏分母整批上直接比较两侧的真实后验，未分别以模一支付后再相减。
