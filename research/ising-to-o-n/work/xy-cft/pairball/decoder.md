# 从一次角记录估计大球的对数半径

**研究推导，待复核。** 沿用[入口链的路径增长](growth.md)。只要求一份概率 $\mu$、保正保常数的自伴半群 $P_s$，其中 $P_s$ 在二阶正时间紧，常数为单重不动向量。设 $f_t\in L^1(\mu)$ 是整条实轴上的一阶连续概率密度，满足
$$
         P_s f_t=f_{t-s}\quad(s>0),\qquad
              \int(1\wedge f_t)\,d\mu\to0\quad(t\to\infty).
                                                                    \tag{1}
$$
还要求 $\tilde f_t=\int_0^1 f_{t-s}\,ds$ 满足同一逃逸式。对[物理入口](affine.md#结论)取 $f_t=F_{\exp t}$，$d\mu=v^2dq$，$P_s$ 为正底变换。亦可用其[球心旋转平均](../pulse/orbit.md#先作紧旋转平均)，(1) 两式仍成立。再作 $\tilde f$ 的平均时，只须先将 $h$ 换为固定尺度混合，由上述旋转平均的论证有同样结论。

## 结论

对每个 $\epsilon>0$，有一份从记录 $X$ 到整数 $D_*$ 的随机核及常数 $R<\infty$，使
$$
      \boxed{\qquad
         \Pr_{X\sim f_t\mu}(|D_*-t|>R)\le\epsilon
                                                 \quad(t\ge R).
          \qquad}                                                   \tag{2}
$$
核的随机性可用独立的半群轨迹。特别，记 $G_N(\omega)=N^{-1}\int_0^N e^{i\omega t}f_t\,dt$，则
$$
       \boxed{\qquad
          \lim_{\delta\downarrow0}
          \liminf_{N\to\infty}\inf_{|\omega|\le\delta}
                          \|G_N(\omega)\|_{1}=1 .
           \qquad}                                                  \tag{3}
$$
取一段固定的零频邻域即可使下界严格为正。未给调制平均作依赖其自身范数的归一，所以相位可以同未调制的正密度一起读取。

## 以首次进入估计

用 $\tilde f$ 代替 $f$，有 $\|\tilde f_t-\tilde f_{t'}\|_1\le2|t-t'|$。起始时只须用 $P_s$ 先走一份独立的 $0<s<1$ 均匀时间即可得到 $\tilde f_t$。以下再走 $P_1$，经过 $k$ 步后的密度为 $\tilde f_{t-k}$。

选 $[0,1]$ 的有限网 $\Theta$，网距小于 $\epsilon/16$。对每个 $\theta\in\Theta$，用[路径增长 (1)](growth.md#结论)的证明取等比尺度 $\exp(n+\theta)$。只用了 (1) 的两项、自伴保常数与二阶紧性。故在时标 $j+\theta$ 的反向链中，所有 $j\ge n_0$ 同时有
$$
                   \tilde f_{j+\theta}(X_{j+\theta})>e^j
$$
的概率在 $n_0$ 足够大时超过 $1-\epsilon/8$，可对有限网统一选择。置
$$
        C=\left(\bigcup_{\theta\in\Theta}\bigcup_{j\ge n_0}
                        \{\tilde f_{j+\theta}>e^j\}\right)^c .
$$
由各密度积分为一，增大 $n_0$ 可令 $\mu(C)>1-\epsilon/8$。

另一方面 $\tilde f_t\to1$ 于一阶，当 $t\to-\infty$。确实自时刻零出发，用二阶截幅后的一阶收缩和常数以外的谱隙即可。取固定整数 $n_1$ 使 $\int_C \tilde f_{\theta-n_1}\,d\mu>1-\epsilon/4$ 对每个 $\theta$ 成立。令 $D_*$ 为初始短步后，按整数步首次进入 $C$ 的步数，若始终不入则置零。对 $t=n+\theta$、$\theta$ 属于该网，概率至少 $1-3\epsilon/8$ 有
$$
                       n-n_0 < D_*\le n+n_1 .
$$
下界用同时超过所有高阈值，上界只看第 $n+n_1$ 步。一般实 $t$ 先保留整数部分，对小数部分取网点，初始分布的一阶误差至多 $\epsilon/8$，不会被后续随机核放大。取 $R=n_0+n_1+2$ 即得 (2)。

令 $B_\omega(X)$ 为给定 $X$ 后 $e^{-i\omega D_*}$ 的条件均值，模至多一。用 (2) 得
$$
       \|G_N(\omega)\|_1
             \ge\Re\int B_\omega G_N(\omega)\,d\mu
             \ge1-2\epsilon-R|\omega|-2R/N .
$$
先送 $N$，再缩频率段，最后让 $\epsilon\downarrow0$，得 (3)。对每个固定 $\omega$ 用同一积分核直接换元，还得
$$
        \|P_s G_N(\omega)-e^{i\omega s}G_N(\omega)\|_1
                                                 \le2s/N .
$$
这里的一阶近似相位不能直接放在二阶紧半群的谱中，测试密度来自越来越稀有的集合。
