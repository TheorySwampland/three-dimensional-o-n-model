# 移动两段噪声带后的全壳振幅界

研究推导，待复核。用[隐去一张平面](annulus.md)的模型和记号。本页让真实读到的两面之间各处都能用远处的振幅估计。另给出可以怎样按距离优化的误差。尚未把逐点上界转为带权总和所需的量级。

## 观测

固定 $D\in[2,R/4]$ 的整数值和 $0<\varepsilon\le1$。选实数 $k\in[2R,3R]$、$b\in[5R,6R]$。仍写 $d_i=|i|_\infty$，令
$$
   S=\{i:k<d_i<b\},\quad
   \tau_i=\varepsilon\left(1-\frac{\min(d_i-k,b-d_i)}{D}\right)_+
                             \quad(i\in S).
$$
$B=\{i\in S:\tau_i>0\}$ 是两段噪声带，$C=S\setminus B$ 是完整读数区。在 $S$ 读
$$
       U_i=V_i+\sqrt{\tau_i}\,W_i ,
$$
其中 $V_i$ 是 $N-2$ 个可见坐标，$W$ 为独立标准高斯噪声。令 $H=\mathbb E[X_f\mid U]$，$M=\mathbb E H^2$，$X$ 为第一根可见轴。对 $j\in C$ 置 $a_j=|V_j|^2$。预测可写成 $H(v,a)$，其中
$$
     v_i=U_i/\tau_i+\beta\sum_{j\in C:j\sim i}V_j\qquad(i\in B).
$$
在这个写法中才取 $A_j=\partial_{a_j}H$。令
$$
     \mathcal R_C=2\sum_{j\in C}\mathbb E[Z_f Z_j X_j A_j],
$$
$Z$ 是未读平面里的一根轴。以 $\operatorname{Av}$ 表示按 $k,b$ 的 Lebesgue 均匀平均。

## 结论

有
$$
 \boxed{\begin{aligned}
         c u^{-2}\le M&\le C_0,\\
     \operatorname{Av}|M-\mathcal R_C|
             &\le C_0 R^{-1/6}u^{1/3}D/\sqrt\varepsilon ,\\
     \mathbb E|A_j|
             &\le C_0\sqrt{\log(2+R)}
                \left[g(\lfloor D/8\rfloor)
                    +\sqrt{\varepsilon\log(2+R)}
                                \sum_{l=0}^D (1+l)^2g(l)^2\right]
                                  \quad (j\in C).
 \end{aligned}}                                                     \tag{1}
$$
因 $g(l)\lesssim 1/(1+l)$，取 $D=\lfloor R^\delta\rfloor$，$\varepsilon=D^{-4}$，则每点的末项至多 $C\log(2+R)/D$。若 $X_R\le R^{1+\eta}$ 且 $3\delta+7\eta/3<1/6$，则
$$
          \operatorname{Av}|1-\mathcal R_C/M|\longrightarrow0 .
$$
这时即使对核心区最靠近两侧的一个点，给定记录后的振幅导数也有严格幂次的一次矩上界。对距 $C^c$ 更远的点可直接使用[厚环带估计 (1)、(2)](annulus.md#结论)，取盒子包含在 $C$ 内即可。

## 移动噪声带

预测下界用固定的 $13R/4<d_i<19R/4$ 上可见第一轴的线性测试，同[原双面预测](projection.md#壳和体积极限)。给定任意 $k,b$，在带内写
$$
    h_i=\partial_{U_i^X}H=\tau_i^{-1}\operatorname{Cov}(X_f,X_i\mid U).
$$
固定 $b$ 将 $k$ 从 $2R$ 移到 $3R$ 时只会减少信息。在未跨整数位置处，对内带的方差均以 $\varepsilon/D$ 的速率增加。因改变精度 $1/\tau_i$ 的微分是后验协方差平方，把精度换成方差后得到
$$
    -\partial_k M=\frac{\varepsilon}{D}
                  \sum_{i\in B\,\text{内带}}
                            \mathbb E|\nabla_{U_i} H|^2 .
$$
越过整层时的一次性丢弃只会减小 $M$，故即使不计跳量，积分上界仍为 $C_0$。外带对 $b$ 同理。于是
$$
          \operatorname{Av}\sum_{i\in B}\mathbb E h_i^2
                        \le C_0 D/(R\varepsilon).
$$
共同旋转 $XZ$ 得精确式
$$
      M-\mathcal R_C
         =\sum_{i\in B}\mathbb E\left[
             Z_f\left(Z_i+\beta\tau_i\sum_{j\in C:j\sim i} Z_j\right)
                                                  h_i\right].
$$
未读平面二点的一、四次矩仍按[原投影 (4)](projection.md#未读平面的矩)计算。带内和一层邻点至多 $C_0 R^2D$ 个，在给定记录后用 Cauchy 即得前两项。这里在每个固定的非整数位置先求条件导数；一层带精度趋于无穷时的总误差由上面的积分控制。

## 由同一记录取两份振幅

固定 $j\in C$，小 $D$ 单独调整常数。令 $Q=j+Q_{\lfloor D/2\rfloor}\subset S$。仍以 $q_i=1-|V_i|^2$ 记未读平面半径平方。对 $l\sim j$，在 $Q$ 上取自由角图的带半径二点，记
$$
                F_{jl}(q)=G_{\sqrt q}^{Q}(j,l)/q_j .
$$
把后验振幅导数中的全角图星能换到 $Q$，差按[短桥出盒 (10)](annulus.md#一次矩与预测)与 $X_f-H$ 的截断处理。因此
$$
    \mathbb E|A_j|
       \le C_0 \sqrt{\log(2+R)}\,g(\lfloor D/8\rfloor)
          +C_0\sum_{l\sim j}\mathbb E
                    |\operatorname{Cov}(X_f,F_{jl}(q)\mid U)|.       \tag{2}
$$
给定 $U$ 另抽一份 $V'$，$q'_i=1-|V'_i|^2$，与原自旋在给定记录后独立。于是协方差可算成给定记录下
$(X_f-H)(F_{jl}(q)-F_{jl}(q'))$ 的均值。两张表在 $C$ 一致。各张表分别与未观测原律相同，毋须比较两份全格振幅的密度。

## 改动带内一个点的代价

设 $q^*=q\wedge q'$，沿从 $q^*$ 到 $q$ 的线段计算。对 $i\in Q$，写 $e=(j,l)$。存在非负 $L_{ei}(q)$ 使
$$
   \begin{aligned}
     |F_{jl}(q)-F_{jl}(q^*)|&\le
            \sum_{i\in Q\cap B} |q_i-q_i'| L_{ei}(q),\\
     L_{ei}(q)&\le C_0,\qquad
     \mathbb E L_{ei}(q)\le C_0 g((|i-j|_\infty-2)_+)^2 .
   \end{aligned}                                                     \tag{3}
$$
对 $q'$ 也用同一个规则。以下角图只在 $Q$ 内，角荷不带半径。

若 $|i-j|_\infty\ge3$，对当前表 $p$ 求 $\partial_{p_i}F_{jl}$。逐个邻点 $w$ 的项为
$$
      \frac{\beta\sqrt{p_l p_w}}{2\sqrt{p_j p_i}}
         \operatorname{Cov}_{\sqrt p}^{Q}
               (\cos(\theta_j-\theta_l),\cos(\theta_i-\theta_w)).
$$
由给定振幅的零场圆周图上的[能量协方差界 (1)](../../../ising-to-o-n/work/embedding/energy.md#精确比较)，此处的协方差非负且至多为角荷 $j+l-i-w$ 的期望的一半。所用的是两枚正荷都在 $j,l$ 的那种分配。

对 $p\le q$，角荷 $j+l-i-w$ 的未归一分子含 $\sqrt{p_j p_i}$，所余为各半径的非负系数级数。故除去该因子后，可把四个位置的半径都改成一，只损失定数倍，再用 Ginibre 把其余半径升到 $\sqrt q$。将这样所得的角荷期望按 $w$ 相加乘常数作 $L_{ei}(q)$。按[固定几处半径 (8)](annulus.md#一根长度很短的边如何支付远处的多次标记)可在期望上恢复半径。再由 Ginibre 先把盒内的角图扩到全图，最后按真空抽对，得到 (3)。这里也可直接以全图角荷取 $L_{ei}$ 再按 (8) 处理。

若 $|i-j|_\infty\le2$，取 $L_{ei}=C_0$ 即可。确实固定所有邻点处的角度，只对邻接给定有限点集的边保留指数，将其余边归入基准律。涉及 $i,j,l$ 的半径同时复化到固定大圆盘，未归一分子的模在剩余角积分后有统一上界，实半径在 $[0,1]$ 时分母有正下界。分子中两枚端腿均带半径，故关于所有这些半径都是偶函数且含 $p_j$，可直接约去 $p_j$ 后用 Cauchy 导数界。分母同样是偶函数。该说明也给出所有 $F_{jl}$ 的一致界。

## 完成振幅估计

在无条件律下 $|V_i-V_i'|$ 有高斯尺度 $C\sqrt\varepsilon$ 的尾界，因两者都可同 $U_i$ 比较。$X_f-H$ 有与 $R$ 无关的次高斯尾。若 $0\le L\le C_0$，截断这两个量给
$$
   \mathbb E[|X_f-H|\,|q_i-q_i'| L]
       \le C_0\sqrt\varepsilon\log(2+R)
               \left(\mathbb E L+R^{-10}\right).
$$
将 (3) 的两份误差放入 (2) 并按以 $j$ 为心的壳求和，得到 (1)。和式中将半径平移两格只损失固定倍数。各步可先在充分大偶周期图上计算，固定 $R,D,\varepsilon,k,b$ 再取极限。噪声带的精度为正且有限时，局部条件量的传递同[双面预测](projection.md#壳和体积极限)。对位置的积分用非负量的 Fatou 即可。
