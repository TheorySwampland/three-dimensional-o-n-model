# 单向振幅流在临界二阶能量上的消失

**研究推导，待复核。** 本页的测度论部分只用一个单调流的两项估计。应用于[单向流](../skew/flow.md)时，它给出一个比累积增量有所有低于二次的局部能量更强的限制。这里取的是时间积分，未在单一时刻给出相同的结论。

## 抽象形式

令 $I=[0,T]$，$U_t$ 是 $\mathbb R^3$ 上随机分布的连续路径。设 $\Gamma_t$ 为可测的随机正 Radon 测度族，有
$$
      U_t-U_s=\int_s^t\Gamma_u\,du\qquad(s<t).
$$
写 $M_J=\int_J\Gamma_t\,dt,\ M=M_I$。用非负光滑紧支对称核 $\eta$，质量一，在零点的邻域严格正。令 $\eta_l=l^{-3}\eta(\cdot/l)$，$l_j=2^{-j}$，取
$$
     A_n(F;x)=\frac1n\sum_{j=1}^n l_j
                         (\eta_{l_j}*\eta_{l_j}*F)(x).
$$
对任一紧盒 $K$，要求 $\mathbb E M(K)<\infty$，且有
$$
 \begin{aligned}
  \mathbb E\int_I\int_K
         |A_n(U_t;x)-a|\,\Gamma_t(dx)\,dt&\longrightarrow0,\\
  \mathbb E\int_J\int_K (\eta_l*\Gamma_t)^p\,dx\,dt
         &\le C_K |J| l^{1-p}
                     \quad(p=2,3;\ 0<l<1)
 \end{aligned}                                                       \tag{1}
$$
其中 $a$ 是常数，$J$ 是任意子区间。则
$$
 \boxed{\qquad
           \mathbb E\int_K A_n(M;x)\,M(dx)\longrightarrow0 .
       \qquad}                                                       \tag{2}
$$
等价地，在后式中换固定倍数的球半径也可，
$$
  \lim_{n\to\infty}\frac1n\sum_{j=1}^n
        l_j^{-2}\mathbb E\int_K M(B_{l_j}(x))\,M(dx)=0.               \tag{3}
$$
由核的支撑及在零附近的下界，两式只差固定倍率、固定常数和有限个首尾项。后者由 (1) 的二次界有界，也可先把 $K$ 放大。

## 只须计算有限个时间段

对任一区间 $J$，由 Jensen 及 (1)，
$$
    \mathbb E\int_K A_n(M_J;x)\,M_J(dx)\le C_K |J|^2,\qquad
    \mathbb E\int_K A_n(M;x)^2\,M(dx)\le C_{K,T}.
                                                                    \tag{4}
$$
确实第一项的每个尺度由 $l\int_{K^+}(\eta_l*M_J)^2$ 上控，$K^+$ 覆盖核的支撑平移。第二项先对所有尺度和一份卷积取 Jensen，再用 $l^2\int_{K^+}(\eta_l*M)^3$。

对任一随机正测度 $L\le M$，记 $p=dL/dM$。则
$$
           A_n(L;x)=p(x)A_n(M;x)+o_{L^1(\mathbb P\,M|_K)}(1).       \tag{5}
$$
对几乎每份测度，在 $M$ 几乎每点，用球上的测度微分定理，
$$
     \int_{B_{Cl}(x)}|p(y)-p(x)|\,M(dy)
                   =o(1)M(B_{Cl}(x)).
$$
以此式的比值乘 $C' l^{-2}M(B_{Cl}(x))$ 可控单尺度误差。比值在 $\mathbb P\, M|_K$ 下趋零且至多为一，而后一因子有一致二阶界，由 (4) 第二式的单尺度证明，将 $l$ 换为充分大固定倍数即可。于是逐尺度误差趋零，再取平均。所有密度可用球比值的极限取联合可测版本。

将 $I$ 等分为 $k$ 段 $I_j$，令
$$
    p_j=\frac{dM_{I_j}}{dM},\qquad
       r_j=\sum_{i<j}p_i,\qquad H_j=r_j+p_j/2-1/2 .
$$
对每个位置有 $\sum_j p_j H_j=0$。在 (1) 第一式中乘以 $H_j(x)$ 于 $t\in I_j$，去掉绝对值仍趋零。常数 $a$ 和整份 $A_n(U_0;x)$ 在每条路径上相加时精确消去，只留下 $A_n(M_{[0,t]};x)$。将 $[0,t]$ 改成 $I_j$ 以前的全部区间，误差至多为
$$
    \sum_j \mathbb E\int_K A_n(M_{I_j};x)M_{I_j}(dx)\le C_{K,T}/k,
$$
因为核及增量均非负。固定 $k$ 用 (5)，得到
$$
 \limsup_n\left|\mathbb E\int_K A_n(M;x)
                        \sum_j p_j H_j r_j\, M(dx)\right|
                                  \le C_{K,T}/k .                   \tag{6}
$$
在 $[0,1]$ 上按各 $p_j$ 分段计算 $(u-1/2)^2$ 的积分，有
$$
 \sum_j p_j H_j^2=\frac{1-\sum_j p_j^3}{12},\qquad
 \sum_j p_j H_j r_j
       =\sum_j p_j H_j^2-\tfrac12\sum_j p_j^2 H_j
                   \ge 1/12-\sum_j p_j^2 .
$$
由 (5)、(4)，
$$
 \limsup_n \mathbb E\int_K A_n(M;x)\sum_j p_j^2\,M(dx)
 \le\sum_j\limsup_n\mathbb E\int_K A_n(M_{I_j};x)M_{I_j}(dx)
 \le C_{K,T}/k .
$$
代回 (6)，再送 $k\to\infty$，即得 (2)。

## 磁 Wick 平方只需二次界

若 $U_t$ 在每一固定时间的律，关于三维牛顿场的
$$
             P=\tfrac12\sum_{i=1}^d{:X_i^2:}
$$
的律有某个严格大于一次的密度矩，其中 $X_i$ 相互独立、核均为 $|x|^{-1}$，则 (1) 只保留 $p=2$ 那条上界就可得 (2)。甚至只需
$$
    \mathbb E\int_K A_n(M_J;x)\, M_J(dx)
                   \le C_K |J|^2                                  \tag{7}
$$
对各 $n$ 和每个时间子段成立。不要求在 $\Gamma_t$ 下预先求出取点律。也可将 $U_t$ 换成乘正常数或加不随时间变化的分布以后满足所述边缘条件的过程，针对递减的 Wick 平方则先反转时间。

事实上，[平方的局部提取 (3)–(5)](../thickness/recovery.md#对所有中心的共同控制)给出如下性质。对任一子列都可取共同的进一步子列，在固定有限个时刻和任意两时刻 $s<t$ 上几乎处处有
$$
 \begin{gathered}
   \sup_n\|A_n(U_s)\|_{L^\infty(K)}<\infty,\\
   \int_K H(x)\,[A_n(U_s;x)+A_n(U_t;x)-2C_\eta]\,M_{[s,t]}(dx)
                           \longrightarrow 0,\qquad
           C_\eta=\int |x|^{-1}(\eta*\eta)(x)\,dx ,
 \end{gathered}                                                     \tag{8}
$$
对所有有界 Borel 测试 $H$ 成立。这里 $A_n$ 比所引页的量多了因子 $2C_\eta$。可以从任意子列起步，因为所引页的局部平方提取本来就在二阶均方中收敛。对可数稠密测试取几乎处处的进一步子列，再在每条路径上用第一行作逼近。第一行的上确界还有一切固定阶矩。确实对所引页 (3) 的网格用其指数尾界，所有 $n$ 上的并集在充分大的阈值 $b$ 以上概率至多 $C\sum_n\exp(-cnb)$。网格到全部点的误差用同页梯度的 $p$ 次矩，乘网距 $2^{-2n}$ 的 $p$ 次幂再求和即可，最后用密度矩换律。

固定上述等分，端点为 $t_j$。在每条满足 (8) 的路径上，按 $L^\infty(M|_K)$ 的弱星拓扑取 $A_n(U_{t_j})$ 的共同聚点 $a_j$，必要时在略大盒也取 (8)。增量非负，故 $a_j\ge a_{j-1}$。由 (8)，
$$
                 a_{j-1}+a_j=2C_\eta
                             \qquad\text{于 }\{p_j>0\}.
$$
若 $j<l$ 且 $p_j,p_l$ 同时正，则 $a_j\ge C_\eta$ 且 $a_{l-1}\le C_\eta$，再由单调性可知这两项及 $a_{j-1},a_l$ 全等于 $C_\eta$。若 $p_j=0$，则 $a_j-a_{j-1}=0$ 也成立。确实 (5) 的测度微分证明在每条路径上可用，因为各尺度的 $l^{-2}M(B_{C l})$ 的算术平均由 $A_n(M)$ 的上界控制，固定放大尺度只移有限项。逐尺度的微分误差比趋零，故带此权的平均仍趋零。由此任意两个不同时间段有
$$
                  \int_K A_n(M_{I_j};x)\,M_{I_l}(dx)\longrightarrow0 .
$$
每个聚点都给零，故沿满足 (8) 的子列收敛。积分受 $M(K)$ 乘 $A_n(U_T),A_n(U_0)$ 的一致上界控制。$M(K)$ 可用覆盖 $K$ 的光滑正窗读两端之差，有任意固定高矩。故可取期望，且任一初始子列都能取这样的进一步子列。最后仅余同一时间段的项，按 (7) 它们的和至多 $C_K T^2/k$。送 $k\to\infty$，得到 (2)。

特别地，[两组平方的单向流 (1)–(2)](../skew/flow.md#极限路径)取 $U=P_A$、$\Gamma$ 除以 $\alpha$ 后满足此形式。对任意固定有限 $N\ge3$ 的两根实际坐标及两套开边，也只须在[单向跳跃](../reconnect/rotation.md#结论)的极限上验证同样的边缘和 (7)。整个结论允许工作在任意固定有限时间段内。

## 带号速度的全变差

还可去掉增量同号的要求。保留上一节的 Wick 平方边缘假设，改设 $\Gamma_t$ 带号，要求 (1) 第二行的 $p=2,3$ 对 $|\Gamma_t|$ 成立，$\mathbb E L(K)<\infty$，其中
$$
         L=\int_I|\Gamma_t|\,dt,\qquad M_J=\int_J\Gamma_t\,dt .
$$
则 (2)–(3) 对 **$L$** 成立，因而对每个 $|M_J|$ 也成立。

在 $\mathbb P\,L|_K$ 上工作，(4) 第二式给出 $A_n(L)$ 的二阶界。从任一初始子列取共同弱极限 $A_n(L)\rightharpoonup c$、$A_n(U_t)\rightharpoonup a_t$，后者取所有二进等分端点并用 (8) 的上界。于是 $c\ge0$。按 (5) 对正负部分分别用测度微分，令 $p_{s,t}=dM_{[s,t]}/dL$，得到
$$
              a_t-a_s=c\,p_{s,t}.
$$
该式先由有界测试成立，足以确定弱极限。平方差式 (8) 对带号的 $M_{[s,t]}$ 仍适用，其 Borel 测试按全变差逼近。取子列使该式在上述可数端点对上几乎处处成立，可先作这一步再取弱极限。于是
$$
          (a_t+a_s-2C_\eta)p_{s,t}=0.
$$
这里也能取依赖样本的有界 Borel 测试，因前述一致高矩界及 $\mathbb E L(K)^2<\infty$ 可积，后者由 (1) 第二行取一个固定尺度得到。对几乎每份带点样本，$(a_t-C_\eta)^2$ 在全部等分端点上取同一值。因此在 $\{c>0\}$，任两个端点间非零的 $p_{s,t}$ 都有同一个绝对值。

由正测度的 (4) 第一式，对 $M_J$ 取符号密度测试有
$$
      \mathbb E\int_K c\,p_J^2\,dL
          =\lim_n\mathbb E\int_K A_n(M_J)\,dM_J
          \le C_K |J|^2 .
$$
固定任一二进段 $J$，将其等分为 $2^k$ 段 $J_l$。在 $\{c>0\}$ 中，若 $p_J\ne0$，至少一份 $p_{J_l}$ 非零且绝对值等于 $|p_J|$。所以上式左侧改用细段界后至多 $C_K |J|^2 2^{-k}$。让 $k$ 增大知所有二进段的 $p_J$ 在 $\{c>0\}$ 消失。可是 $L$ 就是 $dt\,\Gamma_t$ 的全变差的空间边缘。对每份样本限制到这个集合后，带号测度在所有二进段乘 Borel 空间集上都为零，只能整份为零，故 $L\{c>0\}=0$。每个弱聚点都给 $c=0$，即得结论。
