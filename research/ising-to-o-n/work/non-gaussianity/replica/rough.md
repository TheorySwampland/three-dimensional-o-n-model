# 从端点矩阵的增长中分离高频

**研究推导，待复核。** 用[一访矩阵及其最大特征值](perron.md)的盒、坐标和原报告律，取 $R g_R\ge c_0>0$。下面先给不需要 W 的后验估计，再说明最大特征值有大值时必须控制的低频分量。仍允许 $b_R/g_R\to0$。固定任意 $T>0$。

## 任意强度的高通指数矩

记 $G_t=\widehat{zz^*}$，$z=x+\mathrm i w$，只在 $0\le t\le T$ 逐点读 $y_D$。任给有限 $a>0$，可取充分小的固定 $\epsilon>0$，用边长 $\lfloor\epsilon R\rfloor$ 的块覆盖一座包含 $D'$ 的大盒，块平均投影记为 $P$，$Q=I-P$，使
$$
       \boxed{\qquad
        \mathbb E\exp\left(a\sup_{t\le T}
                       \|Q G_t Q\|_{\rm HS}\right)\le C_{a,T}.
             \qquad}                                                \tag{1}
$$
可略掉有限多个小 $R$。$G_t$ 在该大盒上计算，若 $D'$ 不铺满块，则从 $D'$ 来的向量一律作零延拓。

确实，除 $T$ 处的 $y$ 报告外，独立再读强度为 $s$ 的 $Qx$ 报告，$s$ 可任意大。两份信号分别用 $T,s$ 在小写坐标上计精度。高通部分同时用[两次高斯支配 (3)](high.md#删去块均值的报告)，在 $T+s$ 固定后取 $\epsilon\le c/\sqrt{1+T+s}$。这里 $y$ 可先报告整座大盒，未读处最后删去即可。低频只保留 $y$ 报告。两份报告相对纯噪声的联合密度 $L$ 满足
$$
                    \mathbb E_\gamma L^{1+\eta}\le C_{T,s,\epsilon}
$$
且 $\eta=\eta(T)>0$ **不依赖** $s,\epsilon$。这是[低频 Jensen](high.md)的同一证明，低频那一步只用
$\mathbb E\exp(C\eta T\|P y\|^2)$。说明取 $\eta$ 的一致性。对 $P y$ 的任意单位方向取实源，由[全格有号源支配 (2)](../../continuity/ergodic.md#一任何平移不变态的高斯支配)有一致次高斯界，因为尺度除以 $n g_R\gtrsim R^2$，整座大盒上格林核算子范数为 $O(R^2)$。也可对实腿逐项取模后用磁窗矩界。对独立标准高斯向量取线性源积分，在 $\eta T$ 充分小时，上述平方矩母函数至多为 $2^{\operatorname{rank} P}$。维数允许随 $\epsilon$ 增长，但不改变 $\eta$。

给第一份报告后选定一个对称矩阵 $B$，$\|B\|_{\rm HS}\le1$。若第二份报告为 $H$，则 $H^{\mathsf T} B H-\operatorname{tr}B$ 在纯噪声下有一致指数尾，给定第一份以后仍成立。故在真实律下亦有 $C_{T,s,\epsilon} e^{-c(T) u}$ 的尾。其给第一份后的均值为 $s B:(QG_T Q)/2$。取 $B$ 为当前矩阵的单位方向并用 Jensen，得 $s\|QG_T Q\|_{\rm HS}$ 对某个只依赖 $T$ 的正参数有指数矩。最后用矩阵鞅和极大值界，取 $s$ 足够大即得 (1)。

## 特征向量集中时的增长

将 $K_t$ 的非负单位最大特征向量记成 $h_t$。有逐时的
$$
   \boxed{\qquad
      0\le\operatorname{drift}(\lambda_t)/\lambda_t\le
                    C h_t^{\mathsf T}G_t h_t,\qquad
      d[\log\lambda]_t/dt\le C h_t^{\mathsf T}G_t h_t .
           \qquad}                                                  \tag{2}
$$
在[最大特征值微分](perron.md#在最优方向及其附近)中只取 $v=h_t$，故 $P(v)=2v$，这里 $P(v)$ 是端点向量。$G_t$ 允许在整个大盒上计算，$K_t$ 则须同时包含报告点和磁端。用该页 (2) 得
$\sum_l|\partial_l\log A_t(v)|^2\le2 v^{\mathsf T}G_t v$。再用[方向比较 (4)](terminal.md#同号抽取的差)，在 $v$ 处取方向 $2v$，有
$\sum_l\|\partial_l P(v)\|^2\le C v^{\mathsf T}G_t v$。代入特征值公式即得 (2)。

特别地，对任意有限 $p\ge1$，存在固定 $\alpha=\alpha(p,T)>0$，使
$$
                \mathbb E\sup_{u\le T}
          \exp\left(p\int_0^u
             \mathbf1_{\{\|h_t\|_1\le\alpha\sqrt n\}}\,
                                               d\log\lambda_t\right)
                      \le C_{p,T}.                                  \tag{3}
$$
这里的积分是对连续半鞅的随机积分，允许途中多次进出。由半正定性，
$$
     h_t^{\mathsf T}G_t h_t
       \le 2\|QG_t Q\|_{\rm HS}
            +2\|G_t\|_{\rm HS}\,\|P h_t\|^2,\qquad
        \|P h_t\|^2\le C\epsilon^{-3}\|h_t\|_1^2/n .
$$
故在积分所选的时刻，第一项先用 (1) 取任意大的指定指数，第二项在 $\epsilon$ 固定后取 $\alpha$ 充分小，用[整矩阵的一个指数矩](high.md)。由 (2)，所选时刻的累计漂移绝对值和二次变差都有任意预先指定强度的指数矩。对鞅部分用指数鞅及 Cauchy 即得 (3)。例如要控制 $p$ 次指数的时间上确界，可用参数 $4p$ 的非负指数局部鞅的上确界的二分之一次矩，余下只需累计变差的 $4p^2$ 次指数矩。

这给控制大值的一个方向。若要控制 $\lambda_t$ 本身的高阶矩，仍须处理 $\|h_t\|_1>\alpha\sqrt n$ 的时刻。在这一部分，即使正方向有一份弥散质量，其余质量仍可能集中，不宜把 Perron 向量逐项换成常数窗。
