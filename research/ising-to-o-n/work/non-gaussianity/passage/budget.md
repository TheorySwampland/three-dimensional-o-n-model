# 先出界再回到近端的逐尺度估计

**研究推导，待复核。** 用[中段出界公式](insert.md)的全空间桥、$D$ 和真实出界核 $V$。让 $K\Subset D$ 为紧集，$r_0>0$ 充分小，置
$$
       r_j=2^{-j}r_0,\qquad \tau_j=\Phi(r_j),\qquad
                         w_j=\frac{\tau_j^2}{r_j^3}\qquad(j\ge0).
$$
下文距离为欧氏距离。在 $x,y\in K$ 上写
$$
 \begin{aligned}
      B_j&=\{r_j/2<|y-x|\le r_j\},\\
      B_j^*&=\{|y-x|\le r_j\},\\
      V_\delta(B)&=\int_{B,\ 0<l\le\delta}V(dx\,dy\,dl).
 \end{aligned}
$$

## 结论

存在非负可和数列 $(a_j)_{j\ge0}$，在同一个聚点上有
$$
 \boxed{\begin{aligned}
         w_j\,\delta^{-2} V_\delta(B_j)&\le a_j
                                        &&(0<\delta\le\tau_j),\\
         w_j\,\tau_j^{-2} V_{\tau_j}(B_j^*)&\le a_j .
       \end{aligned}}                                               \tag{1}
$$
而且 $\sum_j a_j\lesssim_K 1$，常数允许依赖 $D$、$r_0$ 及所引尺度界。这里先取格距极限，$\delta$ 是自然时间。第一行限制的是短到任意程度的原格点出界。仍允许时间很短的可见跳跃连接不同点。

## 热核

由[径向尺度 (3)](whole.md#径向尺度)，令 $r=r_j,\ \tau=\Phi(r)$。有
$$
  p_s(z)\lesssim r^{-3},\qquad
  p_s(z)\gtrsim r^{-3}\quad (|z|\le 4r),\qquad \tau\le s\le2\tau ,
       \qquad
  \Pr(|Z_l|\ge r/2)\lesssim l/\tau\quad(l>0).                        \tag{2}
$$
第一式把 Fourier 积分分在 $|p|=1/r$ 两侧；外侧指数的正量满足 $s\psi(|p|^2)\gtrsim(r|p|)^\rho$。后两式使用[随机时间 $C_s$](whole.md#时间律)。有 $\mathbb E e^{-C_s/r^2}\le e^{-1}$，故 $C_s\ge c r^2$ 的概率有正下界。另一方面
$$
        \Pr(C_s\ge M r^2)\le C s/\Phi(\sqrt{M}r)\lesssim M^{-\rho/2}
$$
对 $M\ge1$ 成立。故取足够大固定 $M$ 后，可在两界间用三维高斯密度得到热核下界。对任意 $l>0$，给定 $C_l$ 后高斯尾至多 $C\min(1,C_l/r^2)$，其均值又至多 $C(1-e^{-l/\tau})$。

## 只在外部两段读取可见增量

在 $D$ 内取紧邻域 $K'$，内含 $K$ 的 $4r_0$ 邻域，$r_0$ 取够小。给全桥两端加权
$$
  \varepsilon^{-3}\mathbf1_{\{a,b\in K',\,|a-b|\le\varepsilon\}}
       \qquad(0<\varepsilon\le r).
$$
所得未归一测度记为 $\mathcal M_\varepsilon$，已乘 $\alpha$。这里和下文的两端权可用[中段公式 (2)](insert.md#中段核)中的测度版。按[六面估计](../mirror/window.md#穿过窗口与绕开窗口)，有
$$
                 \mathcal M_\varepsilon(H)\le C_{K',D}.              \tag{3}
$$
确实两端距离充分小时，出界必离开以起点为心、半径固定且闭包仍在 $D$ 的小盒，格点上未归一质量至多 $C g_R$。定标后的联合端点密度于是局部被常数支配，固定 $\varepsilon$ 积分后上界与它无关。这里不用未筛选二点在对角上的有界性。

对 $0<\delta\le\tau$ 和 $B=B_j$，在整条路径上计
$$
  N=\frac1{\delta^2}
     \int_{0<s<t<T}
       \mathbf1_{\{\tau\le s\le2\tau,\ \tau\le T-t\le2\tau,\ 0<t-s\le\delta\}}
       \mathbf1_{H_{s,t}}
       \mathbf1_{\{(X_s,X_t)\in B\}}\,ds\,dt .
$$
第一个指示中 $s$ 和 $T-t$ 都在 $[\tau,2\tau]$。$\delta=\tau$ 时也允许 $B=B_j^*$。中段出界公式及 (2) 给出
$$
      \mathcal M_\varepsilon(N)\asymp
                      \delta^{-2}\tau^2 r^{-3} V_\delta(B).          \tag{4}
$$
事实上固定 $s,u=T-t$ 和 $x,y$，两个外段热核与归一化近对角窗的积分至多 $Cr^{-3}$，一个用上界，一个全空间积分为一。下界取 $a\in B_{r/4}(x)$、$|b-a|\le\varepsilon/2$，两个热核都可用 (2) 的下界。两段各有长度 $\tau$ 的时间积分，给出 (4)。

关键是还存在统一的
$$
                         \mathcal M_\varepsilon(N^2)
                                  \le C\mathcal M_\varepsilon(N).   \tag{5}
$$
若 $\delta=\tau$，由 $N\le1$ 即得。一般把两组标记 $s,t$ 和 $s',t'$ 按起始时刻排序，乘二后只须处理 $s'\ge s$。重叠的区间中，$s'$ 和 $t'-s'$ 的可选长度都不超过 $\delta$，直接去掉第二次筛选即可。

若 $s'\ge t$，只去掉第二次的**实际出界**和位置在 $K$ 内的条件，仍要求 $|X_{s'}-X_{t'}|\ge r/2$。这样只剩一次物理出界。由[中段公式的外部标记](insert.md#中段核)，最右转移密度在对 $X_{s'},X_{t'}$ 积分后至多为
$$
 \int p_{s'-t}(z-y)
        \mathbf1_{\{|w-z|\ge r/2\}}p_{t'-s'}(w-z)
             p_{T-t'}(b-w)\,dz\,dw
       \ \lesssim\ r^{-3}\delta/\tau .
$$
这里用 $T-t'\in[\tau,2\tau]$ 和 (2)。按 $s'$ 及 $t'-s'$ 积分再除以 $\delta^2$，代价至多 $C\tau/\delta$。于是恢复 (4) 所用的点态热核上界 $Cr^{-3}$。按相同方式对外部两端积分并用 (4) 下界即得 (5)。整个证明不需要在两段的实际出界之间假设独立性。

## 向同一批短返回收费

$N>0$ 时有 $H$ 且 $2\tau\le T\le5\tau$。由 (4)、(5) 和 Cauchy，
$$
           w_j \delta^{-2} V_\delta(B)
              \le C\mathcal M_\varepsilon(H,\ 2\tau_j\le T\le5\tau_j).
                                                                    \tag{6}
$$
右端用于相同 $j$ 的所有 $\delta$ 和允许的 $B$。取其在 $0<\varepsilon\le r_j$ 的下确界作 $a_j$。对任意有限组 $j$，上界求和时可用同一个足够小的 $\varepsilon$。这些时间区间的重叠有界，因为 $\tau_{j+k}/\tau_j\lesssim2^{-\rho k}$。故由 (3) 得所需可和性。把两端先固定到同一格点再取极限并不是这里使用的对角估计。
