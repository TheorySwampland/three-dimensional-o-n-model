# 不能分成两枚更低荷时，完整共同环的熵率等于底能

**研究推导，待复核。** 固定三维临界自由 XY 的任一磁聚点。按[荷群有限](../sixshell/allcharge.md#结论)用有限加法群 $\Gamma$，单位元为 $0$，$d_0=0$。取 $\chi\ne0$，$d=d_\chi$。沿用[完整环的相对熵率 (1)、(8)](rate.md#方片版本和单点质量)的物理长度参数 $a n=n|\log\rho|$。在方环上，记 $c$ 为共同磁角，$t$ 是[本侧的实施相位表](biased.md)，$\mu_c$ 为给定环的真空相位分布。表的写法为加法，平移一枚荷表示逐个实施者乘上对应特征标值。$t-\chi$ 即转移的另一侧相位。两侧在真空下都给同一份变量。

[最低非零层的两侧分类](../oddgain/classify.md#结论)已在该层证明下列结论。[同能区分](class.md)及[偏差上盖](biased.md)也可分别用[旧区分 (1)](../oddgain/identify.md#结论)和[旧分类的联合检验](../oddgain/classify.md#由联合读数检验一枚指定荷)。这里的拓展是从全群最低非零层改为 (1)，因而可分别取对某个指定群元非平凡的最小底能。

## 结论

假设
$$
               \chi\notin L+L,\qquad
                      L=\{\eta\in\Gamma:d_\eta<d\}.
                                                                    \tag{1}
$$
则有
$$
 \boxed{\quad
        h_A(\chi)=h_C(\chi)=d,\qquad
         \lim_{n\to\infty}
            -\frac{1}{an}\log q(S_\chi)=d .
         \quad}                                                     \tag{2}
$$
其中 $q(S_\chi)$ 为同心方片两端真空条件积落入该荷的概率。特别 (1) 对底能最小的非零荷成立，也适用于按底能依次生成子群时每一批尚未生成的荷。

在正侧平稳试验 $\nu_\chi^A$ 下，还存在固定 $c_0>0$ 使
$$
  \boxed{\quad
      1-\mu_c(t)-\mu_c(t-\chi)\le e^{-c_0 n},
          \qquad \min(\mu_c(t),\mu_c(t-\chi))\ge e^{-o(n)}
      \quad}                                                        \tag{3}
$$
以趋一概率成立。第二个不等式指负对数除以 $n$ 依概率趋零，未断言这两个概率有固定正下界。

## 对本侧相位追加一份独立抽样

先不要求 (1)。对任一非零 $\eta\ne\chi$ 且 $d_\eta\ge d$，在 $\nu_\chi^A$ 下有某个固定 $b>0$ 使
$$
             \Pr\{\mu_c(t-\eta)>e^{-bn}\}\longrightarrow0 .
                                                                    \tag{4}
$$
若 $d_\eta>d$，取本侧事件 $B_n$ 为全体。若 $d_\eta=d$，由[同能区分 (1)](class.md#结论)找一个有界实读数 $B$ 使 $m_\chi\ne m_\eta$。取[重复的环均值](biased.md#结论)，令 $B_n$ 表其与 $m_\chi$ 的差小于 $|m_\chi-m_\eta|/3$。它在 $\nu_\chi^A$ 下以趋一概率成立，由[平稳转移的混合](word.md#带荷的平稳概率)即可。这批重复环中的每份相位在给定 $c$ 后都由 $t$ 决定，故 $B_n$ 是 $(c,t)$ 事件。

在真空下，给定 $c$ 后再独立抽一次同律相位。第一种情况用[高荷支撑权 (1)](../pulse/weight.md#结论)取幂充分接近一，第二种用[错误环均值 (1)](biased.md#结论)，均得
$$
 \begin{aligned}
       \int_{B_n}\mu_c(t-\eta)\,dp^{c,t}
          &=\mathbb Q_n\{(c,t)\in B_n,\ t-t'=\eta\}\\
          &\le C\exp(-an d-\kappa n)
 \end{aligned}                                                       \tag{5}
$$
某个 $\kappa>0$。另一方面，按[真空对数似然率 (8)](rate.md#方片版本和单点质量)及 $h_A(\chi)\le d$，除去 $\nu_\chi^A$ 下 $o(1)$ 的事件，有
$$
                      \frac{d\nu_\chi^{c,t}}{dp^{c,t}}
                            \le\exp(an d+\kappa n/3) .
$$
故在这块和 $B_n$ 内，(4) 所问概率至多 $C e^{-(2\kappa/3-b)n}$，取 $b=\kappa/3$ 即可。余下 $o(1)$，得 (4)。同样证明还说明若 $\eta\ne 0$ 且 $d_\eta>h_A(\chi)$，则 (4) 也对它成立，即使 $\eta=\chi$。

## 两侧只剩两个候选

在 $\nu_\chi^A$ 下，$(c,t-\chi)$ 的分布是 $\nu_{-\chi}^A$，由[实际两侧的交换](rate.md#概率律和两侧的相容性)给出。对两边同时用 (4)。若第三个原子 $s$ 不是 $t,t-\chi$，且仍有超过 $e^{-bn}$ 的概率，则须有
$$
                      d_{t-s}<d,\qquad d_{t-\chi-s}<d.
$$
这里 $b$ 取有限表共同的较小值，两份底能相同。两式给 $\chi=(t-s)+(s-t+\chi)\in L+L$，与 (1) 矛盾。因此除概率趋零的情形外，其余原子合计至多 $|\Gamma|e^{-bn}$。这证明 (3) 的首式。

所留两原子至少一枚的质量不小于 $1/3$。按[两侧相同的负对数率 (8)](rate.md#方片版本和单点质量)，两者的共同率为 $h_A-h_C$。因此 $h_A=h_C$，得到 (3) 余式。最后，[支撑权上盖](../pulse/weight.md#结论)和[用两份典型质量得到的下盖 (9)](rate.md#方片版本和单点质量)给
$$
           d\le \liminf\frac{-\log q(S_\chi)}{an}
            \le \limsup\frac{-\log q(S_\chi)}{an}
            \le 2h_A-h_C=h_A\le d .
$$
这就确定了 (2)。
