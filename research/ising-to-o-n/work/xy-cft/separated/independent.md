# 多条指定连接可分别衰减并保留其余路径的全部筛选

**研究推导，待复核。** 沿用[多路末图](batch.md)的 $\Gamma_m,n,X,g,V_0,\Delta_j$。有限图列满足统一行和界 $\|g\|_{\infty\to\infty}\le B$，$\Delta_2\to0$，并设
$$
             \lim_{L\to\infty}\limsup
                    \frac1n\sum_{\{i,x:\, n g_{ix}>L\}}
                                             g_{ix}=0 .            \tag{1}
$$
[无接触的四点 Wick 子列](stability.md#三维无接触的-wick-子列)在每个固定有界 Jordan 域上满足这些条件。$\Delta_j\to0$ 对每个固定 $j$ 由[高阶累积量](multi.md#结论)得出。

## 一条新路

取 $D$ 上任意确定 $|f|,|h|\le1$，$0\le v\le B$，写
$$
          V=\operatorname{diag}v,\qquad b=(I+g V/2)^{-1}g.
$$
取 $(m+1)$ 条指定连接，记最后一条从 $a$ 至 $c$，占据为 $T_i$。对于 $|A|\le1$ 的任意读数，只允许读取前 $m$ 条的步列、所有端点、绝对份额和这些边上的辅助方向，不读末图或最后一条路。则
$$
 \boxed{\quad
    \int A\,f_a h_c\exp\!\left(-X^{-1}\sum_i v_i T_i\right)
                        d\Gamma_{m+1}
          = \frac{f^\mathsf T b h}{n}\int A\,d\Gamma_m +o(1).
     \quad}                                                        \tag{2}
$$
误差对上述全部测试和筛选一致，$m$ 和 $B$ 固定。这里是未按筛选概率除去的绝对误差。允许路径彼此交叉，也允许读取此前路径的任意局部时间标记。

对 $m$ 条路径分别给出 $f_l,h_l,v_l$，迭代 (2) 得
$$
  \int \prod_{l=1}^m
      \left[f_{l,a_l}h_{l,b_l}
                 e^{-X^{-1}\sum_i v_{l,i} T_i^{(l)}}\right]
                                                   d\Gamma_m
       = \prod_{l=1}^m\frac1n f_l^\mathsf T
                      (I+g V_l/2)^{-1} g h_l+o(1).                 \tag{3}
$$
这是按各条连接分别取得的 Wick 权，不需对连接型求和。尤其在三维无接触极限上，若 $V_0$ 的极限非零，以各自总质量归一后，端点与各条开迹的占据测度联合收敛为独立同分布的 $m$ 份单路极限。每条只读 $D$ 内的定标占据，测度总量的一阶紧性由单路[份额一访](erasure.md#有向二点核的微分)及 (2) 的 Laplace 变换得到。没有断言完整有序轨迹相互独立。

## 留下可控的行列

按次序先读前 $m$ 条路，记 $k_0=K'/X$ 为随机末图的有向核，$P$ 为此时的荷。下文所有 $E$ 包括按 $\Gamma_m$ 的有限测度积分。取
$$
     S=\{i\in D:(k_0\mathbf1)_i\le 2B,\
                                (k_0^\mathsf T\mathbf1)_i\le2B\},
              \qquad A_*=D\setminus S .
$$
由[行平方界 (3)](batch.md#波动和余下缺损)，
$$
       \frac1n E \sum_{i\in A_*}
       \left[1+(k_0\mathbf1)_i^2+
                        (k_0^\mathsf T\mathbf1)_i^2\right]=o(1).  \tag{4}
$$
确实 $A_*$ 上至少一项行误差超过 $B$。只将最后一条路的速率改成 $v_i\mathbf1_S(i)/X$，(2) 左边的变化绝对值至多
$$
          \frac B{2n} E\sum_{i\in A_*}
                   (k_0^\mathsf T\mathbf1)_i (k_0\mathbf1)_i=o(1)
$$
由末图上的份额一访。这一步只删速率，末图的路径仍可访问 $A_*$。


## 末图上的删圈

条件于末图，从 $(p',P)$ 开始按改后的速率删圈至时刻一，记 $k_s$ 为过程中 $K(s)/X$。由[时间衰减](erasure.md#删圈与改变初始荷)，只须证明
$$
                  \frac1n E|f^\mathsf T(k_1-b)h|=o(1).            \tag{5}
$$
下文对 $k_s$ 的全部估计都针对前 $m$ 条路**不筛选**的联合测度。反向所有路径并反号辅助方向，再在删圈中反号 $\eta$，使 $k_s$ 换成转置且 $S$ 不变。条件于末图的有向核不必对称。

记 $W_{ix}(a;s)=X^{-2}\sum_{j,l} a_j a_l\mathcal W_{ix;jl}(s)$，其中 $\mathcal W$ 为[真实缺损](erasure.md#同一个缺损的生存律)。对全程有
$$
 \begin{aligned}
       E(k_s)_{ix}^2&\le E(k_0)_{ix}^2
                        \le C_{B,m}(g_{ix}^2+g_{ix}/n),\\
       n^{-2}\sum_{i,x} E W_{ix}(\mathbf1;s)
                   &\le n^{-2}\sum_{i,x} E W_{ix}(\mathbf1;0)
                    \le 2\Delta_{m+2}=o(1).
 \end{aligned}                                                       \tag{6}
$$
分别由末图条件下的二阶控制和缺损生存律，再接[末图 (4)–(5)](batch.md#波动和余下缺损)。特别
$$
 \frac1n\sum_{i,x}
       E\left[(k_s)_{ix}\min\{1,W_{ix}(\mathbf1;s)\}\right]=o(1)
                                                                    \tag{7}
$$
一致于 $s$。在 $ng_{ix}\le L$ 用 Cauchy 及 (6)，先固定 $L$。余下位置上 $E(k_s)_{ix}\le C_{B,m}g_{ix}$，使用 (1)。


## 在好行中跟随测试

取确定 $\mathbf1\le d\le 2\mathbf1$，置 $C=gd$，
$$
    d_s=d+\tfrac s2 V\mathbf1_S C,\quad
              M=k_s d_s,\qquad N=M-C .
$$
$\mathbf1_S$ 在矩阵乘积中作对角算子。另记 $\widetilde M,\widetilde N$ 为转置核的相应量。有 $1\le(d_s)_i\le 2+B^2$。对 $i\in S$，$N_i^2$ 的漂移上界仍为
$$
        \sum_{x\in S} v_x (k_s)_{ix}
                \big[\tfrac12 W_{ix}(d_s;s)-N_i N_x\big].
$$
因为 $\dot d_s=V\mathbf1_S C/2$，抵消漂移只用 $i,x\in S$ 的误差，不用 $A_*$ 上的误差。在 $M_i,M_x$ 至少一个大于 $4B$ 的位置，以 $W_{ix}/2\le M_iM_x$ 消掉乘积。按[行列求和](stability.md#分行和求和)，这部分及其余位置的 $-N_iN_x$ 共至多
$$
                C_{B}\sum_{i\in S}(N_i^2+\widetilde N_i^2).
$$
这里用到 $(k_s\mathbf1)_i\le M_i$ 及其转置式，允许右边的行列各自仍对整个 $D$ 求和。在两行 $M$ 都不大于 $4B$ 处，
$W_{ix}(d_s;s)\le C_B\min(1,W_{ix}(\mathbf1;s))$，故缺损项按 (7) 至多 $o(n)$。初始行误差由 (3) 的[末图估计](batch.md#波动和余下缺损)给出 $o(n)$。转置同律及 Gronwall 得
$$
                 n^{-1} E \sum_{i\in S} |N_i(1)|^2=o(1).
$$
停时局部化可同时在初态和过程内截断最小半径和最大背景荷，保持转置不变，用 (6) 控制正项后以 Fatou 放开。


## 撤掉随机选择

条件于末图，由逐项二阶界，对任何末图可测向量 $r$ 有
$$
          E\big[\|k_1 r\|_2^2\mid\text{末图}\big]
                                       \le\|k_0 |r|\|_2^2 .
$$
同一界也可限于任意一组末图可测的行。故对所有有一致上界的 $r$，$A_*$ 上的行只付 $o(n)$ 均方费，见 (4)。若 $r$ 只在 $A_*$ 非零，$S$ 上还可用
$$
      \sum_{i\in S}(k_0\mathbf1_{A_*})_i^2
                \le 2B\sum_{j\in A_*}(k_0^\mathsf T\mathbf1)_j .
$$
因此 $d_1$ 可换为 $(I+Vg/2)d$，并将行恢复到全 $D$，得到
$$
          n^{-1} E\|(k_1-b)(I+Vg/2)d\|_2^2=o(1).
$$
线性组合后允许任意一致有界的确定 $d$。

对任意确定 $r$，用 (6) 及
$\max_i\sum_x\sqrt{g_{ix}/n}\le\sqrt B$
与相同的列和界，得 $E\|k_1 r\|_2^2\le C_{B,m}\|r\|_2^2$。故可用[有界行和的多项式逼近](stability.md#撤去测试的变化)先固定次数再令次数趋于无穷，用任意确定 $|h|\le1$ 代替 $(I+Vg/2)d$。这证明 (5)，从而 (2)–(3) 都成立。
