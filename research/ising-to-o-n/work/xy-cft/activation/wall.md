# 高度指数在中心和远点真壁上的读法

**研究推导，待复核。** 仍用[实际高度指数](threshold.md)及[反例列](velocity.md)。固定非磁荷 $\chi$，$D=D_\chi$，半宽 $r$ 以 $e^t$ 为单位。用[原格两端 (2)](../pairball/wall.md#两端)的 $F_r,G_r,\mu_r$。先固定 $r>0$，送原格、缩点及远点，最后才放大 $r$。荷的约定在中心端取 $\chi$。

## 两个极限

用 $\lambda(U)=\log^+ U/L$，$\log^+0=0$。存在 $b_\chi\in[\gamma,a_\chi]$，允许两个端点为无穷，使
$$
    \boxed{\qquad
            (\lambda(F_r),\lambda(G_r))
                        \longrightarrow (a_\chi,b_\chi)
           \qquad\text{在 }\mu_r\text{ 下依概率}.
          \qquad}                                                   \tag{1}
$$
若极限为无穷取超过每个固定阈值的意义。更准确地，
$$
 \begin{aligned}
    a_\chi&=\inf\{a:\ \exists s>0,\
                     \lim\mu_s(\lambda(F_s)\le a)>0\},\\
    b_\chi&=\sup\{b:\ \exists s>0,\
                     \lim\mu_s(\lambda(G_s)\ge b)>0\}.
 \end{aligned}                                                      \tag{2}
$$
取非负有限阈值，内极限均沿原来的迭代超滤。这些式子也能只取充分大整数 $s$。对任意真实整面二阶强代表 $[h']=h\in\mathcal K_\chi$ 和任意有限数 $u<b_\chi$，
$$
       \lim P_\Pi[|h'|^2\mathbf1_{\{|h'|\le d^{-u}\}}]=0 .
                                                                    \tag{3}
$$
所以整面的平方质量以指数计都在 $[b_\chi,a_\chi]$ 内，未断言两个极限总相同。对两种取向可按共轭同时读取，反射在每份原格上都保持真律及幅度。

## 中心端正质量等价于实际制备

若 (2) 第一行在 $s$ 有正质量，将 $F_s$ 乘以相应指标，所得输入的 $m$ 有界，高度指数至多 $a$。其正底系数按[真壁子事件](../pairball/mix.md#在任一子事件上只留同一物理荷)恰为这份正质量，故 $a_\chi\le a$。

反过来，若 $a_\chi<a$，用更小的高度指数在[共同大壁 (3)](threshold.md#在同一张更大壁上取得多枚正底)取得一份 $Y$。记所用壁半宽为 $s$，用 $m_s^*(G_s)\le C$，按新单位共用常数。原格足够深时在 $\{\lambda(F_s)>a\}$ 有 $|Y|\le F_s/2$。故
$$
               \lim\mu_s\{\lambda(F_s)>a\}
                        \le 2C\limsup m_s(F_s-Y)\le2C\epsilon .
$$
选 $\epsilon$ 充分小即得第一行的反向。第二行直接用上确界定义 $b_\chi$，下限 $\gamma$ 由[两端下限 (2)](floor.md#真壁上的小一阶)给出。

## 送到大半径

给定 $s<r$，按[同心两壁的联合律](../pairball/wall.md#移动一个端点) $\Pi_{s,0;r}$ 有
$$
           E_{\Pi_{s,0;r}}[F_r/F_s+G_s/G_r]
                            \le (r/s)^D(\mu_r(1)+\mu_s(1)).
$$
确实联合密度为 $(r/s)^D F_s G_r$，逐项约分，零处按零。
对 $0\le u<v$，若内壁有 $\lambda(F_s)\le u$ 而外壁有 $\lambda(F_r)>v$，第一项至少是 $\exp((v-u)L)$，其质量趋零。在远点端相同地排除 $\lambda(G_s)\ge v$ 与 $\lambda(G_r)<u$ 的交。用[两壁混合 (1)](../pairball/mix.md#结论)，得到
$$
 \begin{aligned}
    \lim\mu_s\{\lambda(F_s)\le u\}\,\lim\mu_r\{\lambda(F_r)>v\}
                                     &\le C(s/r)^\kappa ,\\
    \lim\mu_s\{\lambda(G_s)\ge v\}\,\lim\mu_r\{\lambda(G_r)<u\}
                                     &\le C(s/r)^\kappa .
 \end{aligned}
$$
因此有一处内壁的第一因子为正，就有相差任意正量的外壁相反尾概率趋零。用 (2) 得 (1)，并说明可以限制半径集。没有对非固定倍率使用先取极限的 Markov 界。

最后取 $u<v<b_\chi$，可假设 $u\ge0$。在某一固定 $s$ 用 $Y=F_s\mathbf1_{\{\lambda(G_s)\ge v\}}$，所取质量可要求严格正。于是
$$
            P Y\le e^{-v L}\mu_s(1),\qquad
               \lim P[Y G_s]>0 .
$$
这给出同荷的一根非零热向量，其真实整面强代表的一阶至多 $2 e^{-v L}$。用[低尾投影](floor.md#送到整面)得 (3)。若 $a_\chi<b_\chi$，把 $u$ 取在两者之间，与[高度上盖 (4)](threshold.md#相乘与整面上界)矛盾。
