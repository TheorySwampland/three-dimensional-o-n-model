# 反射空间中真实出界前的衰减

用[真实出界公式](crossing.md)中的假设。令有界 $D$ 的闭包在 $\{x_1\le0\}$，$f$ 光滑非负且紧支在 $D$ 内，$\theta$ 为关于 $x_1=0$ 的反射。此处只需 $D$ 为开长方体，右端面允许与反射面重合。对支在同一侧的实测试，用
$$
                     [f,h]=\langle f,G\theta h\rangle
$$
表示连续磁场的反射内积，先商去零范数。紧支二次可积函数亦可用，因有界区域上行和有限。

在 $f$ 至 $\theta f$ 的原格点路径上，$S_-$ 计从 $f$ 端出 $D$ 前的定标实际时间，$S_+$ 计从反端出 $\theta D$ 前的定标实际时间。仍写 $T$ 为全程。沿[前页](crossing.md)及这些资料的共同聚点，令
$$
                       m_\lambda=f-\alpha\lambda k_\lambda .
$$
则对任何 $\lambda\ge0$，
$$
 \boxed{\quad
   [m_\lambda,m_\lambda]
       \ \le\ \mathbb M_{f,\theta f}
                         e^{-\lambda(S_-+S_+)}
       \ \le\ [m_\lambda,f] .
    \quad}                                                          \tag{1}
$$
更一般地，令多组 $(f_i,D_i,\lambda_i)$ 仍各自满足同一侧条件。把首式中两侧分别改用第 $i,j$ 组资料，则实际双端读数减去 $[m_i,m_j]$ 所成矩阵半正定。它测量初始段的权在普通磁反射空间之外留下的部分。

## 为什么能取真实原格点的停止

先取关于格面反射的对称有限自由盒。令 $U_{i,R}$ 为半图上从 $f_i$ 插入的正一荷，箭头展开中给从该端到首次出 $RD_i$ 的段乘以 $e^{-\lambda_i S_-}$，保留镜面角。更具体地，对固定半图箭头重数给镜面以外各点抽取均匀配对和接合份额。每个 $RD_i$ 在严格半空间，故能追踪到首次出界，包括最后一条边，不使用到达以后的任何配对。若不能出界，该项置零；具有一枚内部源且其余内点平衡时，有限步列一定走到边界。对内部辅助随机性取平均即可。采用[半图局部读数的内积](../../large-charge/rootread.md#移动一枚远端时的全变差)，面内边各分一半。反侧的方向取共轭。在合并的有源图中两个初始段的配对及份额位于不同半图，给定重数后可独立抽取。所以两向量的反射内积恰好是两端读数的乘积按同一条完整桥积分。这里不能把其中一个读数换成在该侧的全程总时间，因为面外的配对可能决定它是否还会回来。

令 $Z_{h,R}$ 为没有段权的普通实系数磁测试，终点取 $\theta h$。对正侧的任意这样的终点，必出 $D_i$。因此
$$
       \lim_R[U_{i,R},Z_{h,R}]
                    =\langle G(f_i-\alpha\lambda_i k_{\lambda_i}),
                         \theta h\rangle=[m_i,h],
$$
由[出界以前的响应 (2)](crossing.md#任意两种强度)，$\theta h$ 在 $D_i$ 中为零。未加权的磁内积也按 $G$ 收敛。于是在半图上先扣去任意光滑磁测试，再取极限并用负侧光滑测试在相应有界区域逼近 $m_i$，即得所说的矩阵正性。有限读数的自由穷竭可先按总箭头数截断再放开，与[初始步列的反射](../clock/start.md#端点的连续移动)相同。(1) 第二步直接去掉一端的衰减。还可把 $(f_i,D_i)$ 固定而将权换成 $1-e^{-\lambda_i S_-}$，此时对应磁向量是 $\alpha\lambda_i k_{\lambda_i}$。

## 两端分别取短时间

取负侧的非负光滑 $h$，支撑紧含在负侧开长方体 $D'$ 中，$S_+$ 按第二组的 $\theta D'$ 从 $\theta h$ 端读取。则
$$
 \boxed{\quad
  \liminf_{\mu\to\infty}\liminf_{\lambda\to\infty}
     \lambda\mu\,
     \mathbb M_{f,\theta h} e^{-\lambda S_- -\mu S_+}
         \ \ge\ -\langle\theta h,\mathcal L f\rangle/\alpha .
   \quad}                                                          \tag{2}
$$
更具体地，设 $k^{+}_\mu$ 是以 $\theta h$ 为起点、留在 $\theta D'$ 的不出界核。因两个初始段没有交叠，$S_-\le T-S_+$，所以固定 $\mu\ge0$ 时
$$
    \liminf_{\lambda\to\infty}\lambda\,
         \mathbb M_{f,\theta h}e^{-\lambda S_- -\mu S_+}
        \ge\lim_{\lambda\to\infty}\lambda\,
         \mathbb M_{\theta h,f}e^{-\mu S_+ -\lambda(T-S_+)}
        =-\langle k^{+}_\mu,\mathcal L f\rangle .
$$
这里使用反向桥在[出界以后立即结束 (3)](crossing.md#出界以后立即结束的系数)中的 Laplace 变换。非单质量时这个下界对每个有限 $\mu$ 严格正。再乘 $\mu$ 送它趋于无穷即得 (2)。直接取 $\mu=0$ 还给出 $\liminf_\lambda\lambda[m_\lambda,h]>0$。这里只是下界，尚未确定 (1) 中正余量的阶。
