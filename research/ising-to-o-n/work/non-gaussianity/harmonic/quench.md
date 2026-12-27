# 去主模实场在各色方差下的精确磁极点

**研究推导，待复核。** 对[同总方差比较](anisotropy.md)中的实场加入任意固定的色方差，以下求典型配分开始发散的准确阈值。三维最近邻零场单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)使用该温度的周期热力学极限，假设 W，取[无余张量](../blocktilt/vanish.md)的可积二荷纪录和共同子列。可以先在每个格距取充分大的有限偶周期体积。没有假设普通磁核为牛顿核。

## 结论

采用[盒内主窗](strong.md#主磁窗及一条新桥)和[去主模试验](unseen.md#设定)。具体地令 $\lambda_1$ 为盒内一根实轴 $\sqrt2 s^1$ 的零场二点矩阵的最大特征值，
$$
 Y_i=\sqrt{2/\lambda_1}\,s_i,\qquad
 K=\langle Y^1(Y^1)^\top\rangle_0,\qquad
 Kv=v>0,\qquad \|v\|=1,\qquad P=I-vv^\top .
$$
$Y^j$ 指第 $j$ 色在全盒的列，盒外不读。已有 $\|K\|_{\rm HS}=O(1)$。置
$$
 M_j=v^\top Y^j,\qquad T=\operatorname{tr} K,\qquad
 D_j=\|Y^j\|^2-T,\qquad
 c=\lim_R\alpha b_R/g_R\in[0,N/(N+2)] .
$$
这里 $\sum D_j=0$，$c$ 也等于[同点响应 (2)](anisotropy.md#结论)的极限，由下文的初值即可看出。

在色特征基里取 $Q=\operatorname{diag}(q_j)\succeq0$，$u=\min q_j$，$\bar q=\operatorname{tr} Q/N$。本页已把精度乘进 $Q$。取独立标准高斯列 $\xi_j$，实数 $\gamma$，定义
$$
 \begin{aligned}
 Z(\xi)&=\left\langle
  \exp\left(\sum_j\sqrt{q_j}\,\xi_j^\top P Y^j
             +\tfrac\gamma2 |M|^2-\tfrac12 T\operatorname{tr}Q\right)
                                                         \right\rangle_0,\\
 A_j&=(1-c)q_j+c\bar q,\qquad
                    \gamma_* = 1+(1-c)u+c\bar q .
 \end{aligned}
$$
用 $\pi_\xi$ 表相应的真实归一律。$\gamma\ge0$ 时只有全色的正秩一增边、实场和常数项。即使 $Q$ 正定也允许。下列参数均先固定，再作格距极限。

* $\gamma<\gamma_*$ 时设
$$
 B_j=I+A_j K-\gamma vv^\top,\qquad
 C_j=K B_j^{-1},\qquad m_j=\sqrt{q_j}\, C_jP\xi_j .
$$
每个 $B_j$ 都有一致正底。以当前格距的矩阵计算，有
$$
 \boxed{\quad
  \log Z(\xi)= -\tfrac12\sum_j\log\det B_j
             +\tfrac12\sum_j q_j (P\xi_j)^\top C_j P\xi_j
                                      +o_{\Pr}(1).
       \quad}                                                        \tag{1}
$$
右侧紧。给定 $\xi$，另取各色独立的高斯列 $X^j\sim\mathcal N(m_j,C_j)$，记
$$
       D_j^\circ=c\left(\|X^j\|^2-\frac1N\sum_l\|X^l\|^2\right) .
$$
对任意固定多项式 $p$ 和整数 $k\ge0$，
$$
 \boxed{\qquad
   \left\|\pi_\xi[p(D)Y^{\otimes k}]
     -\mathbb E[p(D^\circ)X^{\otimes k}\mid\xi]\right\|_{\rm HS}
                                    \ \longrightarrow\ 0
                             \quad\text{依概率}.
       \qquad}                                                       \tag{2}
$$
张量按所有位置和颜色计数。特别主磁向量的条件矩趋于各色独立、均值零、方差 $(1+A_j-\gamma)^{-1}$ 的高斯矩。
* $\gamma\ge\gamma_*$ 时 $Z(\xi)\to\infty$ 依概率成立。

因此若在[固定小精度](refill.md)的真实压强试验中使用准确的 $c$，取 $Q$ 为该页的 $\delta Q$、$\gamma=1+(t-1)\delta$，则其中 $t-1-u-c(\bar q-u)$ 的零点恰是典型配分发散阈值。这里的 $u,\bar q$ 在该表达式按未乘 $\delta$ 的色阵取。严格超过阈值时，该页还给出了增长速率。单靠替换固定色方差和一份全色秩一作用，不能把这个下界移入 (1) 的有界区。

## 保留下一份报告

先给出一个递进用的量。给任意输入律 $\pi$、实信号 $Y$、附加实向量 $D$ 和精度 $b\ge0$，定义张量值测度
$$
  \mathcal T^\pi_{b,k,p}(do)
       =\mathbb E_\pi\big[p(D)Y^{\otimes k}\,;\,
                         \sqrt b\,Y+\zeta\in do\big] ,
$$
其中 $\zeta$ 为独立标准高斯。取总变差时用张量 Hilbert–Schmidt 范数，即将密度的这个范数积分。比较两侧时，真实输入用 $Y,D$，参考输入用 $X,D^\circ$。称它们在 $b$ 处匹配，指对每个固定 $k,p$ 两份测度之差的总变差趋零。已有随机记录时，指该总变差依记录概率趋零。去掉报告立即给通常的张量匹配。

这里有两条便于加入新作用的规则。

1. 若两边匹配，可将报告改为任意确定线性报告加标准噪声，只需报告矩阵 $L$ 满足 $L^\top L\preceq bI$。可同时输出多组报告。确实乘 $L/\sqrt b$ 再补独立高斯噪声就是一份共同随机核，压缩总变差。$b=0$ 时直接补噪声。
2. 若 $W$ 是输入的标量函数，把报告测度的权换成 $W Y^{\otimes k}$，所得总变差至多
$$
                  \|W\|_{L^2(\pi)}
                    \|\mathcal T^\pi_{b,2k,1}\|_{\rm TV}^{1/2}.       \tag{3}
$$
确实对随报告变化的任意单位张量 $H(o)$，用 Cauchy 配 $W$ 和 $H(o):Y^{\otimes k}$，后者的平方均值由 $H(o)^{\otimes2}$ 测试 $2k$ 阶测度得到。因而在右边第二因子紧的前提下，任一权只须在输入上作二阶近似。这个步骤避免使用原信号欧氏长度的高矩。

对于本页的参考律，在各 $C_j$ 的 Hilbert–Schmidt 范数、$\|m_j\|$ 和 $|\operatorname{tr}(C_j-K)|$ 有界时，任意固定 $b,k,p$ 的测度范数均有界。事实上 $D^\circ$ 的各阶矩有界，因居中高斯平方和只付平方谱和。给定未来报告后，高斯协方差只减小，条件均值的随机部分的平方范数期望至多 $b\sum_j\operatorname{tr}C_j^2$，各固定高矩也有界。用 Wick 公式先对 $p=1$ 得界，再用 (3)。

## 零场初值

原图和 $X^j\sim\mathcal N(0,K)$ 在任一固定 $b$ 处匹配。先看 $p=1$。[整盒高斯报告 (1)–(2)](../replica/noise.md#结论)给两份报告律总变差趋零，在真实报告下两份条件矩张量的差在平均范数趋零。此处磁单位的变换系数一致有界。若以高斯条件矩张量乘两份报告律之差，先将张量范数截断再撤去。所需的二阶矩在两份律下都有统一界，高斯条件均值是报告的线性像，在噪声下各固定矩有界，在真实报告下也适用所引页的[移测度估计](../replica/noise.md#多取一份独立报告)。

由[无余张量 (1)](../blocktilt/vanish.md#全部有限分量在可积二荷纪录上没有余张量)，$D_j$ 与任意有限组光滑磁窗的联合矩收敛到该磁场和相应的无迹 Wick 平方。系数由
$$
  D_j=\frac2{\lambda_1}\sum_i((s_i^j)^2-1/N),\qquad
                     \frac{\lambda_1}{R^3 g_R}\asymp1
$$
及该页的 $\alpha/2$ 得到，正是 $D_j^\circ$ 的系数 $c$。盒边界可由光滑窗在 $L^2$ 逼近，用[二荷线性矩](../slow/axisbound.md#结论)。在参考侧，格胞嵌入后普通核在 Hilbert–Schmidt 范数收敛，由[主窗的幂包络](strong.md#主磁窗及一条新桥)和离对角收敛。因而 $D_j^\circ$ 在任一固定阶平均范数下可用有限个平滑磁读数的二次多项式逼近。具体地将空间投到有限个光滑正交列，投影外居中平方和的二阶费用由该处压缩核的 Hilbert–Schmidt 范数控制，迹按色消去，高阶用高斯矩。取同一份多项式用于真实 $D_j$，在格距上极限的误差由上述联合矩相同。于是每个 $p(D)$ 也可作二阶近似。对近似项用较高阶的 $p=1$ 结论和有限个有界列收缩，余项用 (3)。这就得到初值，亦可收缩到 $v$ 以计算 $c_*$。

## 一根没有场的轴

在已有全色非负秩一增边和任意实场的图上，假设有一根轴 $e$ 处处没有场。令 $m^j=\pi Y^j$，
$$
          G_{il}=\pi[Y_i^e Y_l^e],\qquad
               r_i^j=G_{ii}-\operatorname{Var}_\pi(Y_i^j).
$$
有 $m^e=0$，$G$ 逐项非负，$r_i^j\ge0$，并且
$$
          \sum_i r_i^j=\pi(D_e-D_j)+\|m^j\|^2 .
$$
前两项用翻轴及条件 Ising 符号，第三项用[直接路的协方差比较](../../continuity/real-wick.md#被标记的一条路)。因此只要
$$
            \|G\|_{\rm HS}+\sum_j(\|m^j\|+|\pi D_j|)\le L ,
$$
就有只依赖 $L,N$ 的 $\epsilon>0$、$C<\infty$ 使
$$
       \boxed{\qquad
          \pi\exp\{\epsilon(|M|^2+\textstyle\sum_j|D_j|)\}\le C .
         \qquad}                                                     \tag{4}
$$

说明二次项。对 $j\ne e$ 取 $Z_i=Y_i^j-m_i^j+\mathrm i Y_i^e$，每根标签可独立取 $Z_i$ 或 $-\bar Z_i$。[实锥](../../continuity/cone-source.md#实铁磁图)以 $e$ 为时间方向，对各标签同时反号后作一次截取并居中，给出多仿射实稳定矩，见[中心化单腿](../largefield/center.md#中心化单腿)。原来的横向实场只是实平移。任意两根标签的配对系数绝对值至多 $2G_{il}$，同一位置的两枚同号标签的配对系数绝对值恰为 $r_i^j$。

用所引页的最高次项估计及[重叠的行和求和](../largefield/center.md#同一图或两份独立图上的重叠)，得
$$
       \left\|\sum_i Z_i^2\right\|_p
              \le C_0 p(\|G\|_{\rm HS}+\textstyle\sum_i r_i^j).
$$
具体地将偶次绝对矩展开，每份平方或共轭平方给一双标签。同行双标签用同一行权 $w_i>0$，取 $Gw\le(\|G\|_{\rm HS}+\kappa)w$。两份行和的平方根乘积至多为
$r_i^j+4\sum_{\ell\ne a}G_{i,i_\ell}w_i/w_{i_\ell}$，其中 $a$ 是本双标签的编号。展开映射、删叶及求圈和时，自圈只付 $\sum_i r_i^j$，其余用 $G$ 的平方谱和，最后送 $\kappa\downarrow0$。同一单腿论证给 $\|\sum_i l_i Z_i\|_p\le C_L\sqrt p\|l\|_2$。实部加回均值即控制 $D_j-D_e$，再用 $\sum_j D_j=0$。单腿也给 $M$ 的界，故有 (4)。

## 真实小步

先设 $u=0$，取一根 $q_e=0$ 的轴，$0\le\gamma<1+c\bar q$。将 $Q,\gamma$ 同乘 $s$，从 $s=0$ 走到 $1$。以独立标准布朗列 $W_j(s)$ 作累计噪声，线性场是 $\sqrt{q_j}\,P W_j(s)$。此时参考侧将 $B_j$ 换成
$$
                B_j(s)=I+s A_j K-s\gamma vv^\top ,
$$
取 $C_j(s)=K B_j(s)^{-1}$，$m_j(s)=\sqrt{q_j}\,C_j(s)P W_j(s)$。参考配分按 (1) 的主项用 $B_j(s),C_j(s),W_j(s)$ 计算。全部 $B_j(s)$ 有一致正底。

走长度 $\Delta$ 的一步，先以指数权
$$
      \exp(\Delta H),\qquad
        H=\tfrac12\left(\gamma|M|^2+
                  \sum_j q_j(D_j-M_j^2)\right)
                                                                    \tag{5}
$$
乘当前输入；然后作一份匹配的真实高斯报告，信号为 $(\sqrt{\Delta q_j}\,P Y^j)_j$。相对标准噪声的似然中，平方扣项消去 (5) 中 $D_j-M_j^2$ 的随机部分，剩下 $-\Delta T\operatorname{tr} Q/2$。取本步报告值为 $\Delta W/\sqrt\Delta$，就恢复所需真实权重。参考侧将 $Y,D$ 换成 $X,D^\circ$，合并后的新增二次项恰为
$$
        \tfrac\Delta2
                \left(\gamma|v^\top X|^2-\sum_j A_j\|X^j\|^2\right).
$$
高斯配方给上述参考配分及输入律。

在每个时刻保留一份尚未读取的全色报告，其精度 $b(s)=b_*+(1-s)\max_j q_j$，其中 $b_*\ge0$ 可任取。设当前在 $b(s)$ 处匹配。则 $m^j$、$G$ 及 $\pi D_j$ 分别接近参考值，所以在参考参数有固定上界的事件上可用 (4)，损失概率趋零。在参考侧，(4) 对 $v^\top X,D^\circ$ 同样成立。确实 $\|C_j(s)\|_{\rm HS}$、$|\operatorname{tr}(C_j(s)-K)|$ 有统一界，后者由 $B_j(s)-I$ 乘 $K$ 后的迹范数有界。再限制 $\|m_j(s)\|$，对居中平方和逐特征值用高斯积分即得。

因此 $\Delta$ 充分小时，两侧均可将 $e^{\Delta H}p(D)$ 在二阶平均下以固定次数多项式逼近，误差随次数增加一致趋零。用 (3) 和当前匹配，乘此权后的张量测度仍匹配，先不归一。对多项式只需收缩原测度有限个 $v$，截断误差由 (3) 支付。按第一条规则同时输出本步报告和剩余 $b(s+\Delta)$ 报告，联合张量测度仍匹配。

将联合密度按本步报告值分行。本步取标准噪声值，故分行以后剩余测度的总变差误差依概率趋零，即使已经给出全部过往报告也成立。具体地对任意固定阈值，用先前联合误差除以阈值并与一取小，再对过往记录积分。取 $k=0,p=1$ 得本步配分比的误差。参考配分比及其倒数紧，因为任一固定时刻的参考对数配分紧。后二次式的居中部分只付 $\|C_j(s)\|_{\rm HS}$ 和常数，均值的发散部分为 $sT\operatorname{tr} Q/2$，与对数行列式的一次迹抵消。余项有界由 $\sum A_j=\operatorname{tr}Q$ 和 $\|K\|_{\rm HS}=O(1)$ 即得。因此可逐行对两侧除以本步配分比。参考剩余测度的总变差紧，故归一以后仍匹配。真实图在新时刻仍有同一根没有场的轴及非负的全色秩一增边。

这里不必预定概率一的均值上界。先限在
$$
               \sup_{0\le s\le1}\sum_j\|K P W_j(s)\|\le L_0 .
$$
补集概率随 $L_0\to\infty$ 一致趋零，由向量鞅的二阶极大不等式。该限制截至当前时刻即控制全部当前参考均值。取步长只依赖这份上界和固定参数，前述递进逐步限制到截至相应时刻的好事件即可。每个 $L_0$ 只走有限步。末次的总误差概率先取格距极限，再送 $L_0\to\infty$。至此证明了有空轴时的 (1)–(2)，且保留任意固定精度 $b_*$ 的未来报告匹配。

## 最后加入共同方差

一般 $u\ge0$，先用
$$
            Q'=Q-uI,\qquad
                        \gamma'=(\gamma-u)_+ .
$$
由 $\gamma<\gamma_*$ 可知 $\gamma'<1+c(\bar q-u)$，故上一步可用。再乘
$\exp[-(u-\gamma)_+|M|^2/2]$。这在任意固定未来报告处仍保留匹配，可以分成有限个小负步用 (3) 及 (4)。所有中间律相对于这一步起点的密度上界只需 $\exp[(u-\gamma)_+\pi |M|^2/2]$，由 Jensen 得到，$\pi$ 是起点律，故同一次上界截断够用。参考侧相同。

最后从未来报告里输出信号 $(\sqrt u\, P Y^j)_j$ 的匹配报告，原先取 $b_*\ge u$ 即可。因 $\sum_j D_j=0$，这一步单独就有二次扣项
$$
              -NuT/2+u |M|^2/2 .
$$
故最终的全色增边系数是 $\gamma$。在参考侧这一步加入 $-u\sum\|X^j\|^2/2+u|v^\top X|^2/2$，亦恰好给 (1) 所用的 $A_j,\gamma$。两批噪声的线性组合按各色归并成一张标准表即可。用上述分行相除，得到 (1)–(2)，还可再保留任一固定精度的未来报告。最后这次无须给真实图留一根空轴。

## 达到阈值

在参考对数配分里，$P$ 消去了随机部分的主模式，$\gamma$ 只留在
$$
                     -\tfrac12\sum_j\log(1+A_j-\gamma).
$$
其余部分与 $\gamma$ 无关且紧。故先固定 $\gamma'<\gamma_*$ 用 (1)，再令 $\gamma'\uparrow\gamma_*$，参考值依概率趋于无穷。真实配分关于 $\gamma$ 不减，得到阈值及其右侧的发散。这个论证用的是纯噪声下的典型值；没有把 $Z$ 在纯噪声下的一次平均也换成 (1) 的参考平均。
