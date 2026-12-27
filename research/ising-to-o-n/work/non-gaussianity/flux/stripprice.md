# 逐列按全部未来点付费

**研究推导，待复核。** 用[向量值绝对和](stripvector.md)的三维最近邻 $N=3,4$ 及原图零场实验。以下只用一份自适应历史。对当前一列按所有将来响应的平方和减速，先让绝大部分目标在读到自己时仍有共同响应。若磁四阶亏损很小，则几乎每个活跃坐标都必须发生强减速。再用向量估计表明，某一档的段末方向必须违反按行平均的高于二阶的矩界。这里的二阶界无需假设，额外矩仍未得到。

## 设置与判据

写 $n=R^3,\ Y=n b^2$，$I$ 为[同侧磁窗](../discovery/slab.md#设置和结论)的测量盒，$\# I\asymp n$。磁窗在其坐标过去。真实物理读数取 $P\in\{F,G\}$，$h_i=\operatorname{Cov}(P,q_i)\asymp b$，$D=\operatorname{Cov}(F,G)$。取
$$
       1<\rho<9/8,\quad \beta=3-2\rho,\qquad
       \rho-\beta/2<\gamma<\beta .
$$
用 $D/\tau\to0,\ \tau\to0$ 作为反设。$\rho<9/8$ 保证能选 $\gamma$。固定小量 $\delta>0$，下文可任意缩小。所有二进档 $1\le l\le R$ 用 $t=l/R$。当第 $k$ 面活跃时，记
$$
 \begin{aligned}
       E_l(k)&=\{i\in I:l\le i_1-k<2l\},\\
       T_{jl}^2&=\sum_{P}\sum_{i\in E_l(k)}
                                     |\kappa_{ij}^P|^2 .
 \end{aligned}
$$
在 $l=1$ 另纳入 $i_1=k$。定义[逐面实验](../discovery/plane.md#同时控制当前面的线性读数)的速率
$$
  \boxed{\quad
     \frac{\tau}{\lambda_j}=
       Y+\frac Yb\sum_P c_j^P
       +\sum_l t^{-\gamma}\sum_{v:\ v_1\in B_l(k)} C_{jv}
       +\frac{n\sqrt\tau}{Y}\sum_l t^{-\delta} T_{jl}^2 ,
      \qquad j\in J_s .
          \quad}                                                    \tag{1}
$$
$B_l(k)$ 为包含当前面的长 $l$ 对齐二进块，$v\in I$。这满足[块时钟 (2)](stripvector.md#一段上的读数)。有限尺度各量有界，分母有正下界，速率对有限个后验参数局部 Lipschitz，可按[自适应报告](../symmetric/adaptive.md#振幅和旋转)构造。特别不用未来的实际报告。

为定义待估计的方向，固定 $l$。若 $l\ge2$，按长 $l/2$ 的对齐时间块 $B$ 切分，$l=1$ 则每面一块。每块取所有可能的行 $(P,i)$，$i\in\bigcup_{k\in B}E_l(k)$。行数至多 $C n_t$，$n_t=nt$。每面令
$$
       v_{P i,j}(s)=\mathbf1_{\{i\in E_l(k)\}}\kappa_{ij}^P/T_{jl}
$$
零分母时取零。对每一列，所有行的平方和至多一。该方向只作检验，未代入 (1)。记 $W_{P i}$ 为本块终点的真实读数 $\int_B\sum_{j\in J_s}v_{P i,j}(s)q_j\,ds$，$W_{P i}^\circ$ 表给定块末历史后中心化。令
$$
     w_{P i}=W_{P i}^\circ/\sqrt{Y t^\beta},\qquad
       \mathcal E_t f=\frac1n\sum_B\sum_{P,i}\mathbb E f_{B,P,i} .
$$
$\mathcal E_t$ 含对报告及当前后验的平均，质量至多固定常数。由[向量时段界 (3)](stripvector.md#一段上的读数)，一致有 $\mathcal E_t |w|^2\le C$。

取 $p>2\rho/\beta$，$0<\delta<\min\{\beta/2-\rho/p,\beta/2+\gamma-\rho\}$，并取足够小的 $\epsilon>0$。则在反设下，每个充分大 $R$ 有某一档 $t$ 满足
$$
     \boxed{\qquad
          (\mathcal E_t |w|^p)^{1/p}
              \gtrsim_{p,\epsilon,\delta}
                 \tau^{-1/4}\, t^{-\beta/2+\rho/p+\delta+\epsilon} .
         \qquad}                                                     \tag{2}
$$
可使右端 $t$ 的指数严格为负。任取 $p>2$，只要 $\rho$ 足够接近一就可使用。若在 $\tau\downarrow0$ 的一列固定时长上，(1) 的这些方向满足一致的 $\mathcal E_t |w|^p\le C$，先对 $R$ 取上极限，便排除 $D\to0$。这里不是把确定精度实验换序。所有块的期望均在同一份 (1) 的联合律上。

## 在读到自己以前保住响应

写 $e_i$ 为第 $i_1$ 面读完的时刻。由 (1) 逐列有
$$
         \lambda_j\sum_l t^{-\delta} T_{jl}^2
                                    \le \sqrt\tau\,Y/n .
$$
时空活跃位置的积分总数为 $\# I$。按[响应方程 (5)](../discovery/plane.md#同时控制当前面的线性读数)，$c_i^P-h_i=M_i-A_i$，$M_i$ 是鞅，$A_i$ 非负递增。到 $e_i$ 停下，各鞅的极大值二次矩合计至多 $C\sqrt\tau Y$。又 $\lambda_j c_j^P\le\tau b/Y$，且 $C_{ij}$ 为非负超鞅。原图行和至多 $C Y$，故 $\mathbb E A_i(e_i)\le C\tau b$。因 $A_i(e_i)\le h_i+|M_i(e_i)|$，乘以 $A_i(e_i)$ 并吸收得
$$
         \sum_{P,i}\mathbb E
             \sup_{s\le e_i}|c_i^P(s)-h_i|^2\le C\sqrt\tau Y .     \tag{3}
$$

以 $\mathbb P_*$ 表均匀取一枚活跃位置及其单位时段内的均匀时刻，再取报告。按 (3)，此时两份 $c_j^P$ 都至少 $c b$ 的概率趋一。因为
$$
            D\ge \mathbb E\int\sum_{j\in J_s}
                               \lambda_j c_j^F c_j^G\,ds ,
$$
故 $\tau/(Y\lambda_j)$ 在 $\mathbb P_*$ 下依概率趋无穷。另一方面，(1) 除以 $Y$ 后的前三项均值有界。对第三项用[薄层预测前的行和](../discovery/slab.md#预定方向的费用) $C Y t^\beta$、后验漂移及 $\gamma<\beta$。于是
$$
       \sqrt\tau \sum_l t^{-\delta} n T_{jl}^2/Y^2
                            \longrightarrow\infty\quad(\mathbb P_*).
                                                                    \tag{4}
$$
和[逐列减速](../discovery/column.md)一样，此处并不要求逆速率仍有可用预算。

## 终点矩

定义
$$
        B_t^*=\frac1{\sqrt n\,Y}\mathbb E\int\sum_{j\in J_s}T_{jl}\,ds .
$$
由 (4) 取平方根再取期望，得到
$\tau^{1/4}\sum_l t^{-\delta/2}B_t^*\to\infty$。尤其可选某一档
$$
                B_t^*\ge \tau^{-1/4}t^\delta .                      \tag{5}
$$
将[终点式 (5)](stripvector.md#只在终点取一对副本)用于每一块的两份 $P$，行向量取上文的 $v$，令 $z_{P i}=Z_i^P/b$。两个终点副本有同一边缘，互换两份副本时 $Z_i^P$ 不变。得到
$$
   \left|B_t^*-2 t^{\beta/2}\,\mathcal E_t(zw)\right|
                      \le C\tau t^{\beta/2+\gamma-\rho},
   \quad \mathcal E_t z\le C,\qquad
               (\mathcal E_t z^r)^{1/r}\le C_r t^{-\rho}
                      \quad(2\le r<\infty).                         \tag{6}
$$
确实各块的 $n_t$ 之和至多 $2n$，且 $n b\sqrt Y=\sqrt n Y$。对 $z$ 在一次与足够高的固定次之间插值，得 $p/(p-1)$ 阶范数至多 $C_{p,\epsilon} t^{-\rho/p-\epsilon}$。将其与 (5)、(6) 合用即得 (2)。同样推导可将 (5) 的系数一换成某个随格距发散的量。因 $\mathcal E_t |w|^2\le C$，(5) 的档必有 $t\to0$，直接在 (6) 对 $z,w$ 用二阶即可。
