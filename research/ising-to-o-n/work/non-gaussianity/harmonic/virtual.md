# 未接场多桥的极点剖面和额外径向变量

**研究推导，待复核。** 在[实场的极点尺度](profile.md)保持真实的 $N$ 个颜色，另插入 $k$ 条指定配对的未接场桥。下面计算典型未归一配分，包括其自然归一化、发散阈值和阈值前的一次平均。证明只用真实球面图和正积分。关键是开完一批桥、再给原来的 $N$ 个颜色加真实磁场后，每一根实轴的余信号仍能单独放回初图。这也解释额外的 $2k$ 维从何而来。

## 结论

三维最近邻零场单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的周期热力学极限。假设 W，取[磁根剖面](profile.md#结论)的可积二荷纪录和共同子列。沿用该处的 $\mathcal L,r_*,\eta,\tau=\eta^2,K,v,P,Y_i=w_i s_i,M,T,c$。固定 $x\in\mathbb R$ 和 $Q=\operatorname{diag}(q_j)\succeq0$，
$$
  \gamma=1+x\tau,\qquad q_0=c\bar q,\qquad
      \bar q=\sum_j q_j/N,\qquad A_j=q_0+(1-c)q_j .
$$
给标准高斯实表 $\xi$，使用[前页的真实配分](profile.md#结论) $Z_{x,Q}$，含常数 $-\tau T\operatorname{tr} Q/2$。在这张图上用新增全色正边 $\gamma |M|^2/2$ 和已给定的实场。取 $k\ge1$ 条端窗均为 $F_i=w_i v_i$ 的[未接场普通桥](../skew/riccati.md#有限图上的一次微分)，用单位自旋一根实轴的单位，记归一总质量为 $U_k$。包括新增自步。

把径向函数 $\mathcal L$ 按同一径向公式用于其它维数。则
$$
 \boxed{\begin{aligned}
    \eta^N\tau^k Z_{x,Q}U_k
       &\longrightarrow I_k(x,Q),\\
    I_k(x,Q)&=\int_{\mathbb R^N\times\mathbb R^{2k}}
        \mathcal L((z,y))
          \exp\left\{\tfrac12\sum_j(x-A_j)z_j^2+
                          \tfrac12(x-q_0)|y|^2\right\}
                     \frac{dz\,dy}{(2\pi)^{N/2+k}} .
 \end{aligned}}                                                     \tag{1}
$$
收敛按纯噪声概率，容许右边无穷。右边有限恰当 $x<r_*+q_0$，此时收敛还在 $L^1$ 成立。对 $k=0$ 置 $U_0=1$，去掉 $y$，在 $x<r_*+\min A_j$ 同样有 $L^1$ 收敛，补足[典型配分](profile.md#结论)的平均结论。

当 $I_0$ 有限，$\tau^k U_k$ 依概率趋于 $I_k/I_0$。若有一根轴没有实场，$q_0$ 等于最小真实质量，(1) 也能由该轴的 $2k$ 阶矩得到。若各色均有场，则 $q_0<\min A_j$；只要 $r_*<\infty$，就有一段真实配分有限而未接场桥发散的区间。这里说有限和发散都按 (1) 的定标。公式本身没有排除 W。

## 单轴放回

以 $\Pi_l$ 表**增边以前**的 $l$ 条指定配对桥共同测度，未归一。用 $\rho$ 表扣完以后各点剩余的平方半径，在余图只用原来的边，以 $\langle\cdot\rangle_\rho$ 读按实际半径的 $Y^\rho,M^\rho$。$\Pi_0$ 表无桥。对 $b\ge0,\ h\in\mathbb R^N$ 取正测度
$$
 \sum_{l\ge0}\frac{b^l}{l!}\,d\Pi_l\,
                   e^{h\cdot M^\rho}\,d\pi_\rho ,
                         \qquad d\pi_\rho\text{ 对应 }\langle\cdot\rangle_\rho .
$$
其总质量是 $L(b+|h|^2/2)$，其中 $L(a)=\langle e^{\sqrt{2a}M_1}\rangle_0$。记归一律为 $\mathbb P_{b,h}$。对每根单位实轴 $j$ 选单位向量 $n_j\perp h,j$，这只用 $N\ge3$。则有整列的同律
$$
 \boxed{\qquad (Y^\rho)^j\ \text{在 }\mathbb P_{b,h}\text{ 下}
       \quad\overset{\rm law}=\quad
             Y^j\ \text{在初图实场 }h+\sqrt{2b}\,n_j\text{ 下}.
       \qquad}                                                       \tag{2}
$$
确实在初图上展开 $n_j$ 方向的指数。任何只读 $Y^j$ 的多项式和 $h$ 场都与该方向垂直，因此每个 $2l$ 次项中新增腿只许互接，配对数 $(2l-1)!!$ 与指数系数相乘得 $b^l/l!$。先读出这些桥，在余图上保留其它全部因子即得上式。固定图上有界读数的延拓用紧支矩确定性。每次只恢复一根轴，可以为另一根轴另选 $n_j$。

## 全部增边切口

记 $Z_{x,Q}^\rho$ 为在余图取的配分，仍扣**原图常数**。$\gamma>0$ 在充分大的格距编号成立。按[切开所有新增边](unseen.md#保留所有新增边切口)，这次不舍去余图中的任何作用，故
$$
       Z_{x,Q} U_k
         =\sum_{l\ge k}\binom{l-1}{k-1}\gamma^{l-k}
                                  \int Z_{x,Q}^\rho\,d\Pi_l .
$$
$k$ 条有向桥依序切开为 $l$ 段，$l-k$ 个切口均可在同一点进出。置
$$
      d_k(l)=\mathbf1_{\{l\ge k\}}
             \binom{l-1}{k-1}\bigg/\binom{l+k-1}{k-1},
$$
在 $l<k$ 直接取零。对 $z\in\mathbb R^N,a>0$ 写
$$
  b=a/\tau,\quad h=z/\eta,\quad W=|z|^2+2a,\quad
  H=W/(2\tau),\qquad
  J_\xi=\exp\{\eta\sum_j\sqrt{q_j}\,\xi_j^\top P(Y^\rho)^j
                                     -\tfrac12\tau T\operatorname{tr}Q\}.
$$
对余图磁平方作高斯积分，并用
$$
  \int_0^\infty e^{-a/(\tau\gamma)}\frac{a^{k-1}}{\Gamma(k)}
                    \frac{(a/\tau)^l}{l!}\,da
                  =\tau^k\gamma^{l+k}\binom{l+k-1}{k-1}.
$$
得左侧待取限量恰为
$$
  \gamma^{-N/2-2k}\int e^{-H/\gamma}L(H)
       \mathbb E_{b,h}[d_k(l)J_\xi]\,
               \frac{dz}{(2\pi)^{N/2}}\frac{a^{k-1}da}{\Gamma(k)} .
                                                                    \tag{3}
$$
$k=0$ 时省去 $a$ 积分，取 $a=l=0,d_0(0)=1$。以下同时处理。固定 $a>0,z$ 时 $l\to\infty$ 依 $\mathbb P_{b,h}$ 概率，因 $0<r<1$ 时 $\mathbb E_{b,h}r^l=L(H-(1-r)b)/L(H)\to0$，用有界的缩放场上的[根乘积](profile.md#有限宽度的端点)。故 $d_k(l)\to1$。

## 固定辅助变量

将 $J_\xi$ 写成一份匹配报告似然乘 $e^B$，其中报告信号为 $(\eta\sqrt{q_j}\,P(Y^\rho)^j)_j$，而
$$
       B=\tfrac{\tau}{2}\sum_j q_j
           \left[\|(Y^\rho)^j\|^2-T-(M_j^\rho)^2\right].
$$
由 (2) 和[初图极点尺度的两种读数 (3)](profile.md#先放整份正增边)，固定 $a,z$ 时
$$
       \eta M^\rho\longrightarrow z,\qquad
       \tau(\|(Y^\rho)^j\|^2-T)
                    \longrightarrow c(z_j^2-W/N).
$$
特别 $B\to B_*=-\sum_j A_j z_j^2/2-q_0 a$。下节证明对固定 $a,z$ 有 $\sup_R\mathbb E_{b,h}e^{2B}<\infty$，所以 $d_k(l)e^B\to e^{B_*}$ 在一次平均成立。在匹配报告里乘此差再取输入均值，对纯噪声的平均绝对误差仍趋零，因为每份似然积分为一。

未乘权时，报告密度趋一于纯噪声二阶。确实平方积分按两份独立输入化成
$$
       \mathbb E_{b,h}^{\otimes2}\exp\left\{
            \tau\sum_j q_j\langle P(Y^\rho)^j,P(Y^{\rho'})^j\rangle\right\}.
$$
对各色用 Hölder 后，单色用 (2) 及[中心重叠 (4)](profile.md#先放整份正增边)，中心部分的指数平均趋一，且均值在 $\eta P$ 后趋零。一个中心一个均值的项可用[中心单腿](half.md#由同点-wick-消去到-1)，或先于场方向的正交基中拆开。下界一来自报告归一。故
$\mathbb E_{b,h}[d_k(l)J_\xi]\to e^{B_*}$ 在纯噪声一次平均成立。

## 对全部场强的尾界

令 $H>0$，
$$
       \epsilon=1-(\log L)(H)/H,\qquad \mu=(\log L)'(H),\qquad
       c_H=\frac{\langle\|Y^1\|^2-\|Y^2\|^2\rangle_{\sqrt{2H}e_1}}{2H},
       \qquad c_{0,R}=\lim_{H\downarrow0}c_H .
$$
有
$$
              0\le1-\mu\le2\epsilon,\qquad
       0\le c_{0,R}-c_H\le C\sqrt\epsilon,\qquad c_{0,R}\to c .        \tag{4}
$$
首式用[逐根比较](refill.md#任意实场下横向平方谱和)。第二式用[一访损失](../continuation/space/pole.md#一访的损失)，保留[桥亲和度 (2)](../plateau/affinity.md#两个实场)中的 $1-\mu$。具体地在一条主窗桥上读 $S=\tfrac12\sum w_i^2 T_i$，则 $c_H=\int S R_{\sqrt{2H}}\,d\Pi_1$，零场 $\int S^2d\Pi_1$ 有界，故只估计 $(1-R)_+$ 即得。这里的 $T_i$ 是实际时间，二阶界也可直接用[普通核的双访界 (8)](../continuation/space/pole.md#普通平方和控制整桥的指数尾)。最后用[初值](quench.md#零场初值)。

由 (2) 可得精确均值
$$
       \mathbb E_{b,h}\eta M_j^\rho=\mu z_j,\qquad
       \mathbb E_{b,h}\tau(\|(Y^\rho)^j\|^2-T)
                             =c_H(z_j^2-W/N).
$$
对 $\exp B$ 用 $-(\eta M_j^\rho)^2\le z_j^2-2z_j\eta M_j^\rho$。按色及线性、二次读数使用 Hölder，每一项单独用 (2)，再用[全实场的中心涨落 (3)](half.md#任意主磁场)和同处的中心单腿。得到
$$
 \begin{aligned}
  \log \mathbb E_{b,h}e^B
    &\le\tfrac12\sum_j q_j
        [c_H(z_j^2-W/N)+(1-2\mu)z_j^2]+C_Q(\tau^2+\tau W)\\
    &\le B_*+ C_Q[(\sqrt\epsilon+|c_{0,R}-c|+\tau)W+\tau^2].
 \end{aligned}                                                      \tag{5}
$$
对 $2B$ 用 $2Q$，亦得所需的固定参数二阶界。

同时 $e^{-H/\gamma}L(H)=\exp(xW/(2\gamma)-H\epsilon)$。取任意 $0<\delta<1$，把 (5) 的 $C_Q\sqrt\epsilon\, W$ 吸入 $\delta H\epsilon+C_{Q,\delta}\tau W$。对于任意固定 $r<r_*$ 有
$$
                        H\epsilon\ge r W/2-C_r
$$
在所有充分大的格距编号对 $W\ge0$ 成立。确实左边是 $W$ 的凸函数，在固定 $W$ 上趋于 $-\log\mathcal L(\sqrt W)$，后者在无穷取到的极限斜率为 $r_*/2$，可在固定两点取一条严格够用的弦。于是 $I_k$ 有限时可选 $\delta,r$ 使 (3) 的被积量在纯噪声一次平均下由 $C e^{-c_1 W}$ 支配。取限后 $a=|y|^2/2$ 的径向积分即给 (1)。

若 $I_k=\infty$，在每个固定紧集先取限，利用非负性将紧集放大，便得依概率发散。积分的有限范围由[磁根的有限宽度](profile.md#有限宽度的端点)直接读出。这里把 $y$ 只作为正积分变量使用；格点图的圈迹及单点球面分母始终按 $N$ 个分量。
