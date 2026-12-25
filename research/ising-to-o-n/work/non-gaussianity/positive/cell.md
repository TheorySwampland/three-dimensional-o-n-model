# 只按真面预测落入的格子筛选

**研究推导，待复核。** [递减保留权](companion.md#保留过程)用到给定整张原图以后的条件概率。为使实际筛选条件在未读取的区域中只看少数真面，可以改用下面的办法。它还允许每一枚格子在各自的停时取得条件矩，再把这些条件矩相加。

## 一段试验

给定[固定在段末的真面](prune.md#固定在时段末的真面) $\Pi$，段为 $[a,b]$，第 $j$ 阶需要的粗坐标为 $U$，记
$$
          m=\mathbb E[U\mid\Pi],
          \qquad u_s=E_s U,\qquad E_s=E^\nu[\cdot\mid\mathcal Y_s].
$$
$U$ 只读真面及前方，$\Pi$ 包含整个分隔面。第一式使用区域马尔可夫性，等于再给出 $\Pi$ 及后方和截至 $b$ 的全部资料以后的条件均值，因此只依赖 $\Pi$。$U$ 允许有 $j^{C_0}$ 个坐标，$\|\,|U|\,\|_{L^p}\le C p j^{C_0}$。凡试验另需平移固定数目的标号或格胞表，都可分别进行。每个次数总试验数仍限制为 $j$ 的固定幂。

设 $\zeta$ 为[段末检查](prune.md#固定在时段末的真面)的原有通过指示。对一份固定常数 $C_1$，所需输入为
$$
 \begin{gathered}
       \Pr(\zeta=0)\le e^{-j^\beta},\\
        \left(E_b^{\otimes2}
             \zeta\zeta'|\langle m-u_a,m'-u_a\rangle|^{2r}
                       \right)^{1/(2r)}
                      \le L_r
                          \qquad(1\le r\le C_1j).
 \end{gathered}                                                     \tag{1}
$$
撇表示给定 $\mathcal Y_b$ 的独立第二份。可以取 $L_r=j^{0.53}$；对固定低阶则可取 $j^\epsilon$，$\epsilon>0$ 任意预给，只须同步调整[粗格参数](prune.md#适用的粗格)。确实在该页证明中直接取 $t=b$，以 $u_a$ 作中心，使用该页 (4) 前的段首中心计算即可。所有实际历史不合格的端点可以直接令 $\zeta=0$，因此第二条可要求确定成立。放宽固定常数及略减 $\beta$ 不影响上界。

取 $D=C_0+4$，可在 $\zeta$ 中一并要求 $|m|,|u_a|\le j^D$，因为两者的 $p$ 阶范数均至多 $C p j^{C_0}$。把 $|m|\le j^D$ 的区域预先分成 Borel 格子 $c$，每格的欧氏直径至多 $j^{-D-3}$，格中选一点 $m_c$。格数至多 $\exp(j^{C_2})$，其中 $C_2$ 固定。格子边界有固定的归属规则。未进这些格子的点在 $a$ 时即删除。

### 只用实际观察的停时

记 $\mathbf1_c=\mathbf1_{\{m\in c\}}$。对每份格子分别看 $\mathcal Y_s$ 下连续的两个鞅
$$
              p_c(s)=E_s\mathbf1_c,\qquad
              l_c(s)=E_s[\mathbf1_c\zeta].
$$
从 $a$ 开始，首次有 $l_c(s)\le p_c(s)/2$ 时就删除整份格子，记此时为 $\tau_c$，若至 $b$ 未发生则置 $\tau_c=\infty$。定义
$$
   g_s^{[a,b]}=
       \begin{cases}
              1,&s<a,\\
              \displaystyle\sum_c\mathbf1_c\mathbf1_{\{\tau_c>s\}},
                                                   &a\le s\le b,\\
              g_b^{[a,b]},&s>b .
       \end{cases}
$$
这是非增指示，对整份原图与观察的滤过适应。预先固定原图的格子后，所有判定只用实际观察。对于 $\tau_c\le b$，有 $p_c(\tau_c)\le2(p_c(\tau_c)-l_c(\tau_c))$，故
$$
    \Pr(g_b^{[a,b]}=0)
      \le \Pr(|m|>j^D)+2\sum_c\mathbb E[\mathbf1_c(1-\zeta)]
                      \le 3e^{-j^\beta}.
$$
没有乘格子数。在 $\sigma_c=\min(b,\tau_c)$ 上，因连续性有
$$
               \mathbf1_{\{\tau_c>a\}}\,p_c(\sigma_c)
                                 \le 2 l_c(\sigma_c).                \tag{2}
$$
当 $\tau_c=a$ 时允许不经等号即删除，因此 (2) 左端略去该格。若 $a=b$ 也可按同一公式使用。

## 将各格在各自停时的预测相加

设每份 $\sigma_c$ 还可以改为与某个 $\mathcal Y$ 停时取最小，仍不早于 $a$，则 (2) 继续成立。定义随机正测度
$$
          \widehat E F=\sum_c \mathbf1_{\{\tau_c>a\}}\,
                                      E_{\sigma_c}[\mathbf1_c F] .
$$
这里 $\widehat E1$ 不必等于一。对任意 $p>1$ 及非负读数 $F$，
$$
                 \|\widehat E F\|_{L^p}
                             \le C_p\|F\|_{L^p}.                    \tag{3}
$$
确实与非负 $L^{p/(p-1)}$ 单位球中的 $X$ 配对时，可把每个 $\sigma_c$ 处的 $E_{\sigma_c} X$ 用 $\sup_{s\le b}E_s X$ 支配，再对 $\mathbf1_c$ 求和，最后用 Doob 及 Hölder。若 $F$ 不是到 $b$ 时可见的，先作 $E_b(\mathbf1_c F)$，可得到更强的上界 $C_p\|E_b F\|_{L^p}$。

给定 $p\ge2$ 还具有
$$
 \boxed{\qquad
 \left\|\,\left(\widehat E^{\otimes2}
              |\langle m-u_a,m'-u_a\rangle|^{2r}
             \right)^{1/2}\right\|_{L^p}
                \le C_p\big(C(1+L_r)\big)^r
                         \qquad(1\le r\le C_1j).
           \qquad}                                                 \tag{4}
$$
此处是同一随机测度的张量平方。格子数仍不进入常数。

令 $M_c=m_c-u_a$。若 $|u_a|>j^D$，所有格均在 $a$ 删除。其余情形下，将两端的 $m-u_a$ 换成对应的 $M_c$，内积的绝对误差至多一。取 $2r$ 阶范数时可先用这个逐点误差，再乘方，不需要先估计张量坐标的误差。

对 $M_c$ 使用半正定矩阵
$$
           X_c=E_b[\mathbf1_c\zeta]\,
                       M_c^{\otimes r}(M_c^{\otimes r})^* .
$$
由 (1) 和刚才的误差估计，$\|\sum_c X_c\|_2\le (1+L_r)^r$，下标二为 Hilbert–Schmidt 范数。按 (2)，
$$
        \sum_c\mathbf1_{\{\tau_c>a\}}p_c(\sigma_c)
                         M_c^{\otimes r}(M_c^{\otimes r})^*
                         \preccurlyeq 2\sum_c E_{\sigma_c} X_c.
$$
对右端应用[正增量的条件投影](../slow/cap.md#正增量的条件投影)，在此只需 Schatten 指数二。具体把各停时按先后次序排列，必要时用预定格子编号破除并列，排序后的对应格子在其停时可测。写 $Y_t$ 为按此顺序累计的 $E_{\sigma_c}X_c$，$Y$ 为终值。则

$$
       \mathbb E\|Y\|_2^p
          \le p\,\mathbb E\sum_c
            \|Y_{\sigma_c}\|_2^{p-2}
                          \operatorname{tr}(Y_{\sigma_c}X_c)
          \le p\,\mathbb E
               \left[\|Y\|_2^{p-1}\left\|\sum_c X_c\right\|_2\right].
$$
第一步由凸性，及其余因子在对应停时已知；第二步由 $p\ge2$ 和 $0\preccurlyeq Y_{\sigma_c}\preccurlyeq Y$。故 $\|\|Y\|_2\|_{L^p}\le p(1+L_r)^r$。这就给出了用 $M_c$ 计算的 (4)。换回 $m-u_a$，用 (3) 对 $F=1$ 处理误差，即得原式。

特别，若 $L_r\le j^{0.53}$，则对任意固定 $\epsilon>0$ 和 $P>0$，除 $O_P(j^{-P})$ 的概率外，
$$
        \left(\widehat E^{\otimes2}
              |\langle m-u_a,m'-u_a\rangle|^{2r}\right)^{1/(2r)}
                    \le j^{0.53+\epsilon}
                                       \qquad (1\le r\le C_1 j).
$$
只须先取充分高的固定 $p$，再按 $r$ 对几何级数求和。对低阶可将 $0.53$ 换成 (1) 中相应的较小幂。若只需 $\widehat E1\le j^\epsilon$，也直接由 (3) 得到。

### 适应子段

若只考察停时子段 $[a',b']\subseteq[a,b]$，用
$$
    \widehat E_{a',b'}F
        =\sum_c \mathbf1_{\{\tau_c>a'\}}
                   E_{\min(b',\tau_c)}[\mathbf1_c F] .
$$
实际只用 $\tau_c>a'$ 的时刻，故可把全部条件期望的停时先与 $a'$ 取最大，保证都不早于 $a'$。(2) 在这些格子上仍成立。由于 $\{\tau_c>a'\}$ 在相应停时可见，上面的各项推导原样适用，保留中心 $u_a$。这时 $\widehat E_{a',b'}$ 恰是未在 $a'$ 删除的格子，在各自删除时或子段末的条件预测之和。已经删除的格子对本子段 $(a',b']$ 没有贡献。

若在多项式个试验上使用此构造，取各 $g_s^{[a,b]}$ 的乘积。每份试验只用按格子划分的真面预测及实际资料。不同试验可以使用不同真面及不同分割。这一乘积仍是适应于全部原图及实时观察的非增指示，故[保留过程的微分 (2)](companion.md#正泛函的微分)继续成立。对当前单试验，只有 (2) 中的格子比较，不要求给出整张原图后还有同样的条件概率下界。
