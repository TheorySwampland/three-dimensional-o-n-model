# 在真实观测律上检验逐点停读后的穿带路径

**研究推导，待复核。** 用[带外窗](outside.md)与[预定窗的三阶检验](filter.md)。每点同时报告全部分量，随观测历史关闭三阶响应过大的位置。若有多种质量，则以固定正概率，薄带内必有一条穿越路仅含很少的未提前关闭点。所用概率是原自旋的**真实观测概率**。可让全由提前关闭点组成的连通段直径至少为格距尺度的一个正幂。

## 自适应报告的分隔作用

在有限零场最近邻铁磁图上用 $\mathbf X_i=\sqrt2 s_i$，$X_i$ 表第一分量，固定有限整数 $N\ge3$。在顶点集 $S$ 报告
$$
     dY_i(s)=\sqrt{\lambda_i(s)}\,\mathbf X_i ds+dB_i(s),
               \qquad 0\le s\le t .
$$
$B_i$ 是独立标准向量布朗运动，$0\le\lambda_i\le1$ 可预测，同一点各分量速率相同。只用有限次改变速率的有界方案，允许按连续历史停时改变。终时置
$$
       w_i=\int_0^t\lambda_i(s)\,ds,\qquad
       h_i=\int_0^t\sqrt{\lambda_i(s)}\,dY_i(s)
$$
并在 $S$ 以外置零。$\mathbb E_s$ 表条件于报告至 $s$ 的后验。令 $f,g$ 为任意实窗。对任一由**无参数步列**决定的路族 $\mathcal C$ 及 $L>0$，用 $\mathcal G$ 表满足下列两项的报告事件，亦可取其可测子事件。

* 每个 $|h_i|\le1$，并且 $t\le1$。
* 每条属于 $\mathcal C$、连接两支撑的步列 $\gamma$ 都有 $\sum_{i\in\operatorname{Tr}\gamma}w_i\ge L$，每点只计一次。

则有常数 $c>0$ 使
$$
 \boxed{\begin{aligned}
  \mathbb E\!\left[\mathbf1_{\mathcal G}
       |\operatorname{Cov}_t(X(f),X(g))|\right]
    &\le e^{-cL}V(|f|,|g|)
                      +\mu_{|f|,|g|}(\mathcal C^c).
 \end{aligned}}                                                     \tag{1}
$$
$V$ 与 $\mu$ 分别是零场磁核和普通桥，按一根 $X$ 实轴的规范。$c$ 只依赖模型参数。这里 $w_i$ 可在见到长段历史后才确定，不能把它当确定的势先对原桥积分。

事实上，取全部 $Y$ 在参考律下为独立布朗运动。真实信号下给定自旋的密度为
$$
        \exp\left(\sum_i h_i\cdot\mathbf X_i-\sum_i w_i\right).
$$
速率可按历史重算，因有界可预测，指数鞅仍有均值一。固定报告后的自旋律只多一份实向量场。由[实场协方差上界](../../continuity/real-wick.md#被标记的一条路)及[逐路削弱](../../continuity/noisy-path.md#一条带削弱参数的路)，平均时真实报告密度消去分母。对初图普通桥 $\gamma$，以 $T_i^\gamma$ 表实际时间，$\xi_i=1-T_i^\gamma$。所得上界是
$$
  \int d\mu_{|f|,|g|}(\gamma)\,
       \mathbb E_{\rm ref}\!
            \left[\mathbf1_{\mathcal G} L^\gamma(Y)
                            e^{-\sum_i w_i T_i^\gamma}\right],\quad
  L^\gamma(Y)=
       \left\langle \exp\left(\sum_i h_i\cdot\mathbf X_i^\xi
                                     -\sum_i w_i \xi_i\right)\right\rangle_\xi .
                                                                    \tag{2}
$$
$\langle\cdot\rangle_\xi$ 是余半径上的零场律，$\mathbf X_i^\xi$ 含实际半径 $\sqrt{\xi_i}$。对每条给定桥，$L^\gamma$ 恰为同一方案作用在这张余图上的密度，其参考均值为一，故 $\mathcal C^c$ 可按原质量计。

对 $\mathcal C$ 先固定报告和步列，再按 $L^\gamma\,d\mu$ 归一化读路径参数。给定其它参数时，每个访问点 $i$ 的最后一次削弱参数 $u$ 的条件密度仍与 $u^a$ 双边可比，其中 $a=N-1$ 或 $N$。确实在[逐点最后一次参数](../../continuity/noisy-path.md#每个走过的点)的证明中，余配分现多出固定报告的实场与 $e^{-\sum w_j\xi_j}$。改变 $u$ 只改动一颗星、一份强度至多一的实场以及 $w_i\xi_i\le1$，故代价仍有统一界。特别 $T_i^\gamma\ge 3/4$ 的条件概率有统一正下界。按不同点依次积分，(2) 中的衰减因子在这样的条件平均下至多为
$$
                \exp\left(-c\sum_{i\in\operatorname{Tr}\gamma}w_i\right)
                           \le e^{-cL}.
$$
这里先固定**完整报告**再估计路径参数，故无需已选路径和停止资料独立。最后积分 $L^\gamma$ 及报告即得 (1)。固定有限 $S$ 和支撑时同样可在偶周期热力学极限使用。为此在有限图上按极限态给定的报告规则重放，作为固定的外部函数，不要求该规则在有限图上仍是最优或由该图后验算出。参考律下后验矩是固定有限维自旋边缘的连续积分之比，正分母及指数鞅的统一可积性允许取极限。需要时只将 $\mathcal C^c$ 的质量取热力学上极限。

## 逐点关闭

取[带外窗](outside.md)的三维最近邻、偶周期磁化率端点的周期极限态、W 及 $3/2<\rho<2$ 宽纪录。若磁谱有至少 $r+1$ 个支撑点，用该文 (2) 的两侧窗 $U_R^\pm$，取有限截断，置 $U=(U_R^++U_R^-)/2$。只使用三阶检验时，允许
$$
     \frac1{4r}<\eta<1,\quad 0<\alpha<\min(4r\eta-1,1-\eta),\quad
     d=\lfloor R^{1-\eta}\rfloor,\quad t=R^\alpha/d.
$$
本页 $\alpha$ 是报告的幂次。固定充分大的 $M$，取
$$
    S=Q_{\lfloor MR\rfloor}\cap\{|i_1|\le d\},\qquad
    q=(\mathbf X_i)_{i\in S}.
$$
从全部位置用速率一开始，记 $I$ 为尚在活动的点集。给一小常数 $\delta>0$，在每个活动点 $i$ 检验
$$
      \boxed{\qquad
        \sum_{j\in I}\sum_{a,b=1}^N
          |\kappa_s(U,X_i^a,X_j^b)|^2
                    \ \ge\ \frac{\delta}{t^2 |S|} .
          \qquad}                                                  \tag{3}
$$
到第一次有点达到门槛，将此时达到的全部位置永久关闭，再在剩下的点继续。同一时刻按移去前的 $I$ 计。初值由反号对称为零。固定活动集时，后验由有限维正似然计算，连续至下一停时；删点使其余各行平方和不增。故方案适应报告，至多改变 $|S|$ 次。以 $\tau_i$ 表实际关闭时刻，未关闭取 $t$，于是 $w_i=\tau_i$。

存在固定充分小的 $\delta>0$ 和固定 $L<\infty$，使
$$
 \boxed{\qquad
   \liminf_R\Pr\!\left\{
     \min_{\pi}\sum_{i\in\pi}\tau_i\le L\right\}>0 .
      \qquad}                                                       \tag{4}
$$
这里 $\pi$ 取 $S$ 内连接高度 $-d$ 和 $d$ 的简单最近邻路径。特别，在 (4) 的同一事件上，可在一条穿带路径上去掉至多 $2L/t$ 个位置，其余每处都在 $t/2$ 以前或当时满足过 (3)，所用时刻可逐点不同。在余下的路径段中至少有一段的法向跨度不小于 $c R^\alpha$。确实被去掉的位置至多消去 $4L/t$ 条边，其余不超过 $1+2L/t$ 个段的净法向位移之和至少 $2d-4L/t$。也可改用 $t R^{-\alpha/2}$ 为截止，把跨度下界换成 $c R^{\alpha/2}$。

### 关闭时的能量

记 $g_s=\operatorname{Cov}_s(q,U)$，$C_s=\operatorname{Cov}_s(q,q)$，$H_s=\kappa_s(U,q,q)$，$\Lambda_s$ 为活动坐标的位置投影。由[三阶漂移 (2)](filter.md#三阶漂移中的抵消)，在两个关闭时刻之间
$$
       dg=H\Lambda\,dW-C\Lambda g\,ds,\qquad
       d\mathbb E_s U=g^\top\Lambda\,dW
$$
其中 $W$ 是创新。因 $C\succeq0$，$\|\Lambda g\|^2$ 的漂移至多为 $\|\Lambda H\Lambda\|_{\rm HS}^2$。关闭时该平方范数只会向下跳。因此
$$
    \begin{aligned}
       \mathbb E|\mathbb E_t U|^2
         &\le t\|g_0\|^2+
                  \int_0^t(t-s)\mathbb E\|\Lambda_s H_s\Lambda_s\|_{\rm HS}^2 ds\\
         &\le o(1)+\delta/2 .
    \end{aligned}                                                   \tag{5}
$$
初值用[带外窗 (3)](outside.md#消掉法向导数)，有 $t\|g_0\|^2\lesssim R^{\alpha+1-4r\eta}=o(1)$。这也说明只用三阶时法向消矩数所需的条件为何放宽。

### 必须有低剂量的穿越路

由[带外窗 (5)](outside.md#真预测的方差)，$\mathbb E U_R^+ U_R^-\to c_*>0$，两端各有统一四阶矩。由 $xy\le(x+y)^2/4$ 和 (5)，取 $\delta<c_*/2$ 后，
$$
    \liminf_R\mathbb E\operatorname{Cov}_t(U_R^+,U_R^-)
                          \ge c_*-\delta/2 .
$$
另一方面在 (1) 令 $\mathcal C$ 是两端都在 $Q_{\lfloor MR/4\rfloor}$ 且路径留在 $Q_{\lfloor MR\rfloor}$ 的事件。两窗系数取绝对值后的桥总质量一致有界，$\mathcal C^c$ 的质量在先格距后 $M\to\infty$ 时趋零。事实上外端尾用[带外窗](outside.md#真预测的方差)同一分盒估计，内端的出盒质量用[六面反射上界](../fock/clock.md#用固定权控制所有非负权)。内端在同一张远面的一侧，反射后相距 $\gtrsim MR$，所以还可直接用轴值比 $g_{\lfloor c MR\rfloor}/g_R\lesssim1/M$ 和两窗的总权。

留盒路内必有一条穿带简单路，可先截取带内一段再擦去折返。若 (4) 的事件不发生，(1) 所用的剂量条件便对每条留盒路成立。真实报告下 $\Pr(\max_i |h_i|>1)\le C|S|e^{-c/t}=o(1)$，由漂移上界 $\sqrt2 t$ 和噪声的指数鞅即可。条件协方差有统一二阶矩，因两窗有统一四阶矩。先取 $M$ 和 $L$ 足够大，在其余报告上用 (1)，在例外事件上用 Cauchy，便得 (4)。

这给出一条直接用空间几何的充分条件。若对按 (3) 逐点停读的试验能以趋一概率排除上述跨度的连通段，即排除该多质量分支。这里未将不同点的提前关闭当成独立事件。
