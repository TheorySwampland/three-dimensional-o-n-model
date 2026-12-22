# 三维近点对与很薄的切向带

**研究推导，待复核。** 在[一段面的绝对和](variation.md)的假设下，要求 $|I|\asymp R^3$，$c b\le h_i\le C b$ 于 $I$，且磁窗支撑与第一张面有宽度 $c_0 R$ 的坐标空带。用该文的 $b=b_R,\ Y=R^3 b^2,\ \rho=101/100$。这些条件可由[同侧两枚磁端](../front.md#把两枚磁端留在同一侧)的盒窗满足，上界用[单点预测](../../../large-charge/tensorhardy.md#结论)及磁端的二次矩。给磁窗和格盒留出固定比例空带只须在该文 (2) 所用 $c$ 与 $I$ 的边长比例之间再留固定余量。

用下述**同一份**自适应报告，每点的精度尺度为 $\tau/Y$，$0<\tau\le1$。对于正在读的第 $k$ 面中的 $j$ 和尚未读完的 $i$，令 $l$ 是 $\max(1,i_1-k)$ 的二进下取整，写
$$
       t=l/R,\qquad r_l=R t^{7/8},\qquad
          i'=(i_2,i_3),\qquad j'=(j_2,j_3).
$$
称 $|i'-j'|_\infty\le r_l$ 为近对。设当前面是 $J_s$，$e_i$ 为第 $i_1$ 面读完的时刻。则对 $P=F,G$ 都有
$$
 \boxed{\quad
     \mathbb E\sum_{i\in I}\int_0^{e_i}
       \sum_{\substack{j\in J_s\\(i,j)\ {\rm 近}}}
              \lambda_j(s)|\kappa_{ij}^P(s)|^2\,ds
                             \ \le\ C\tau^{9/10}Y .
     \quad}                                                          \tag{1}
$$
常数不要求 $R b_R$ 有正下界。在最大相关上界和逆速率费用保持的同时，这一结论把可能的障碍限制在横向距离 $r$ 的点对中，第一坐标间距小于 $2R(r/R)^{8/7}$。末节会进一步排除第一坐标的宏观距离。

## 速率

在每个单位时段读一张面，面外速率为零。对当前面 $k$，用 $B_l(k)$ 表包含 $k$ 的对齐二进块，长 $l$。记
$$
     A_{jl}=\sum_{P=F,G}
            \sum_{\substack{v\in\mathbb Z^3,\ l/2\le v_1-k\le3l\\
                              |v'-j'|_\infty\le 3r_l}}
                                    |\kappa_{vj}^P| .
$$
$l=1$ 时另包括 $v_1=k$。中间的 $v$ 无需属于 $I$，仍是原图读数。则
$$
        \mathbb E\int_0^R\sum_{j\in J_s} A_{jl}\,ds
                                  \ \le\ C R^3 Y\, t^{17/10}.       \tag{2}
$$
确实所有涉及的 $v$ 都有 $h_v\lesssim b$，由前述空带。固定 $v$，当 $l\ge8$ 时所涉时段可用有界个长 $l/8$ 的对齐块覆盖，末面与 $v$ 至少相距 $l/8$。用[绝对和 (2)](variation.md#结论)，每个 $v$ 至多付
$$
     C b t^{-1/10}\sqrt{l r_l^2 Y (r_l/R)^{3-2\rho}}
                =C Y t^{(1+(7/8)(5-2\rho))/2-1/10}
                 \le C Y t^{17/10}.
$$
$l<8$ 则用 $|\kappa_{vj}^P|\le c_v^P$ 和 $\mathbb E c_v^P\le h_v$，见[单点拆分](../../symmetric/rank.md#先删去短距对)。得到 $C b R^{1/4}\le C Y R^{-17/10}$，末步由 $b\gtrsim R^{-\rho}$。对 $O(R^3)$ 个 $v$ 相加得 (2)。

具体在当前面取
$$
   \frac{\tau}{\lambda_j}
         =Y+\frac{Y}{b}(c_j^F+c_j^G)
          +\sum_{l}\left[
                  t^{-24/25}\sum_{u\in B_l(k)} C_{ju}
                        +t^{1/100-17/10} A_{jl}\right] .            \tag{3}
$$
各尺度求和从一至 $R$。公式直接保证[时段行和 (1)](variation.md)所需的上界，故 (2) 在该规则下有效。每个固定尺度是有界信号的有限维后验，分母有正下界，绝对值组合局部 Lipschitz，按[报告构造](../../symmetric/adaptive.md#振幅和旋转)即可。$\mathbb E C_{ju}\le C_{ju}(0)$，给定厚度 $l$ 的先验行和至多 $CY t^{3-2\rho}$，而 $3-2\rho>24/25$。所以
$$
           \mathbb E\int_0^R\sum_{j\in J_s}\frac1{\lambda_j}\,ds
                       \le C R^3 Y/\tau .                           \tag{4}
$$
同时[全程最大相关平方](clock.md#伴随估计)至多 $\tau$，取 $l=R$ 即可。

## 按未来位置平均

先固定一档 $l$ 及 $i$。相关的时间段再分成长 $l/8$ 的对齐块，$l<8$ 时直接不用平均。取 $\delta=t^{1/100}$。对 $l\ge8$，在 $i$ 周围半径 $\delta l/8$ 内，取[三个方向的消矩平均](../../../large-charge/pointprediction.md#一个消矩平均) $\Omega_i(v)$，阶数参数为充分大的固定整数 $d$。有
$$
  \sum_v|\Omega_i(v)|\le C_d,\quad
  \max_v|\Omega_i(v)|\le C_d(\delta l)^{-3},\quad
  \Omega_i(v)=\Omega_0(v-i).
$$
由该文各方向平均的构造，每个节点的系数至多为 $C_d$ 除以平均半径。可把半径先缩小固定倍数保证三个方向合用后仍在上述范围内。若 $\delta l$ 太小，直接用点质量，以上上界调整 $C_d$ 即可。

在一个相关时间块的末面，令 $Q$ 为 $q_i-\sum_v\Omega_i(v)q_v$ 给定该面及真实过去的预测。由[反射消矩 (7)](../../../large-charge/pointprediction.md#用面对角反射控制误差)及二荷纪录，
$$
                   \|Q\|_2\le C_d\delta^d b t^{-\rho},
             \qquad \|Q\|_{128}\le C_d b t^{-\rho} .
$$
后一式直接对每一个在未来的点用[张量单点预测](../../../large-charge/tensorhardy.md#结论)，再用绝对系数和。取 $d\ge25000$ 并插值，得 $\|Q\|_{64}\le C_d b t^2$。本块内 $\kappa_{ij}^P-\sum_v\Omega_i(v)\kappa_{vj}^P$ 恰为 $\kappa_j^{P,Q}$，因该块报告及此前的全部报告只用了这份过去。因此由[确定读数 (3)](variation.md#确定读数的积分)，每个 $i$ 的平方误差按 $\lambda$ 积分取均值，至多付 $C\tau^{9/10} b^2 t^4$。$l<8$ 取点质量，误差为零。

## 近对的平方和

对于当前的 $j$ 及指定 $P$，在本档所有近对 $i$ 上，平均后的量
$L_{ij}=\sum_v\Omega_i(v)\kappa_{vj}^P$
同时满足
$$
           \sum_i |L_{ij}|\le C A_{jl},\qquad
           \max_i |L_{ij}|\le C(\delta l)^{-3} A_{jl}.
$$
因为所有涉及的 $v$ 都在 $A_{jl}$ 的范围内，且平均核是同一份的平移。用 (2)、(3)，
$$
 \begin{aligned}
   \mathbb E\int\sum_{j\in J_s}\lambda_j\sum_i |L_{ij}|^2\,ds
     &\le C(\delta l)^{-3}\tau t^{17/10-1/100}
                               \mathbb E\int\sum_{j\in J_s} A_{jl}\,ds\\
     &\le C \tau Y t^{36/100}.
 \end{aligned}
$$
再加上平均误差，按二进档求和即得 (1)。

## 必须在切向带中积累的量

写
$$
   B_i(\epsilon)=\sum_{P=F,G}\int_0^{e_i}
       \sum_{\substack{j\in J_s:\,|i'-j'|_\infty>r_l\\
                          0\le i_1-j_1<\epsilon R}}
                              \lambda_j|\kappa_{ij}^P|^2\,ds .
$$
对于每个固定 $\epsilon>0$，若 $D/\tau\to0$、$\tau\to0$，那么对任意 $a>0$ 有
$$
 \boxed{\qquad
      \limsup \mathbb E\frac{|\{i\in I:B_i(\epsilon)\le a b^2\}|}{|I|}
                         \le C a .
           \qquad}                                                   \tag{5}
$$
事实上间距至少 $\epsilon R$ 的全部点对，逐个 $i$ 取到 $\lfloor i_1-\epsilon R\rfloor$ 为止的真实过去。将 $q_i$ 换成其预测，$64$ 阶范数至多 $C_\epsilon b$。按[确定读数 (3)](variation.md#确定读数的积分)，对每个 $i$ 这一段的创新平方积分均值至多 $C_\epsilon\tau^{9/10} b^2$。

对每个 $i$ 独立均匀选取自己面内的一个读数时刻。在这些时刻 $c_i^F,c_i^G$ 同时至少为 $c b/2$ 的格点平均概率至多 $C\sqrt{D/\tau}$，由
$\mathbb E\int\sum_j\lambda_j c_j^F c_j^G\le D$
及 (4) 用 Cauchy 即得。另一方面每个 $c_i^P$ 在读到自己的面以前及面内的漂移绝对积分期望至多
$$
     \frac{\tau b}{Y}\sum_{j\in I} C_{ij}(0)\le C\tau b ,
$$
由 (3) 的第二项。将鞅部分分成近对、远法向间距和剩余带三部分，前两部分由 (1) 及上段的估计用 Doob 控制。剩余部分在 $B_i(\epsilon)$ 的相应累计量达到 $2a b^2$ 时停止，故在 $B_i(\epsilon)\le a b^2$ 且剩余鞅幅度超过 $c b/8$ 的事件上，概率至多 $C a$。合并即得 (5)。由此，在 W 的快纪录上要排除这套实验只需控制带内的剩余量。本文尚未证明对该带的上界。
