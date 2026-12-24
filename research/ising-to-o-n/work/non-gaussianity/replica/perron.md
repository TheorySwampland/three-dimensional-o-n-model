# 一访矩阵最大特征值的对数变差没有振幅损失

**研究推导，待复核。** 用[端点锥微分](terminal.md)的记号、尺度和选态。下面始终在**未偏置报告律**下取鞅。以 $D'$ 为同时包含 $D$ 和磁窗的定标大盒，仍只读 $D$ 上的 $y$。设
$$
        A_t(v)=\tfrac12\widehat{z_i^2\bar z_v^2},\qquad
        v^{\mathsf T}K_t v=A_t(v)/A_0(f),\qquad
        \lambda_t=\lambda_{\max}(K_t).
$$
矩阵取 $D'$ 全部位置。$K_t$ 是逐项非负的对称矩阵鞅。$K_t$ 至多有一个正特征值，且 $f^{\mathsf T}K_t f>0$，故 $\lambda_t$ 为单特征值，可选非负单位特征向量。令 $G_{jk}=\widehat{z_j\bar z_k}$，$L=\|G\|_{\rm op}$，$\partial_l$ 表当前对 $y_l$ 实源的微分。各式隐含的常数不含 $b/g$ 的负幂。

## 在最优方向及其附近

有
$$
   \boxed{\qquad
       \sum_{l\in D}\|(\partial_l K_t)v\|^2
                          \le C\lambda_t^2 L\|v\|^2
                 \quad\text{对每个实向量 }v .
          \qquad}                                                   \tag{1}
$$
$v$ 可以读完报告后再确定，微分只作用在矩阵上。先证[端点比较 (2)](terminal.md#无噪声参数的有限图不等式)的一项补充。在 $v\ge0$ 且 $A_t(v)>0$ 时，写 $P(v),R(v)$ 如该页，扩展到 $D'$。则
$$
      \boxed{\quad
       |\partial_l\log A_t(v)|^2
                  \le P_l(v)\left[(Gv)_l-R_l(v)\right].
           \quad}                                                   \tag{2}
$$
沿用同一实锥，用 $F_0$ 表未除配分的场生成函数，$F_k=d_{+,i}^k F_0$，$k=1,2$，实基点取负荷方向的参数 $v$。三个值的符号依次为正、负、正，第二个值除以原配分是 $-(Gv)_i$。对任一闭锥方向 $d$，
$$
        d\log|F_k/F_{k-1}|
           =\frac{d\,d_{+,i}\log|F_{k-1}|}
                       {d_{+,i}\log|F_{k-1}|}\ge0 .
$$
分子由实 Rayleigh 非正，分母严格负；$A_t(v)>0$ 已保证 $(Gv)_i>0$，还可先从严格正窗取限。将两步相加，取
$d=d_{+,l}+2u\partial_l+u^2 d_{-,l}$。常数项为 $(Gv)_l-R_l(v)$，二次项为 $P_l(v)$，一次项为 $2\partial_l\log A_t(v)$。取判别式即得 (2)。

固定后验，记 $h$ 为非负单位最大特征向量，$v$ 先取任一非负单位向量。令 $a=h$ 或 $a=h+v$。则
$$
       \lambda_t\le a^{\mathsf T}K_t a\le4\lambda_t,\qquad
       \|P(a)\|\le4.
$$
上界用矩阵逐项非负使算子范数等于 $\lambda_t$。用 (2)，
$$
      \sum_l|\partial_l\log A_t(a)|^2
                         \le P(a)\cdot G a\le 8 L.
$$
又由[方向微分上界 (4)](terminal.md#同号抽取的差)取方向 $P(a)$，配合该页 (2) 得
$$
                \sum_l\|\partial_l P(a)\|^2\le C L .
$$
这里所有位置都可作端点，场导数取报告处即可。对 $2 K_t a=(a^{\mathsf T}K_t a)P(a)$ 微分，先各取 $a=h+v,h$，再相减即得 (1)。实向量拆正负部。

## 整程的某个正幂

由 (1) 有
$$
       0\le \operatorname{drift}(\lambda_t)\le C\lambda_t L,\qquad
                  d[\lambda]_t/dt\le C\lambda_t^2 L .
                                                                    \tag{3}
$$
确实 $K$ 对第 $l$ 个创新的系数是 $\partial_l K$。沿一条对称矩阵方向 $B$，由特征向量方程微分，$\lambda'=h^{\mathsf T}B h$，
$$
         \tfrac12\lambda''=\sum_{a\ge2}
                 \frac{|h_a^{\mathsf T}B h|^2}{\lambda-\lambda_a}
                                  \le\frac{\|B h\|^2}{\lambda}
$$
其中 $h_a$ 补成特征基，用了所有 $\lambda_a\le0$。代入 Itô 公式给 (3)。

首值 $\lambda_0=O(1)$，因[一访矩阵的二阶和](../saturation/newton/moment.md#一只盒上的范数)在 $D'$ 上控制 $A_0$ 的 Hilbert–Schmidt 范数，除以 $A_0(f)$ 后只余常数。$R g_R\ge c>0$ 时，[高通似然](high.md)保证 $\sup_{t\le T}\|G(t)\|_{\rm HS}$ 在原报告律下有一致指数尾。由 (3)，$\log\lambda_t$ 的漂移绝对值和二次变差率均至多 $C L$，故任意固定 $T$ 有某个 $\eta(T)>0$ 使
$$
           \boxed{\qquad
                 \mathbb E\sup_{t\le T}\lambda_t^{\eta(T)}\le C_T .
                  \qquad}                                           \tag{4}
$$
具体地，估计 $\sup\log(\lambda_t/\lambda_0)>u$，先排除 $\int_0^T C L\,dt>u/2$，余下用指数鞅在累计变差 $u/2$ 前越过 $u/2$ 的概率界即可。此处没有得到二阶矩。特别 $f^{\mathsf T}K_t f$ 是一访密度鞅，但 (4) 中的幂可以小于一，不能由此直接换到该偏置的二阶矩。
