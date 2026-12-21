# 从触面点往未动一侧移出一段，再计旧点

**研究推导，待复核。** 采用[先删外区](supply.md)和[按层号求和](depth.md)的三维临界自由 XY 记号。以下把一层中的受测位置移到所有旧点的前方。这样不再需要用 $T_v\le1$ 去除最近的来源。若每层相对读数的门槛是 $b$，则[原先的用量下界](cost.md#多层的用量)中的 $b^{-4/3+o(1)}$ 可提高到 $b^{-2+o(1)}$，还可保留触面点远端读数的一个负幂。

## 向前传递一个小的绝对读数

令 $x$ 为某一层初次到达点，$p=p^{[x]}$。$p_y=1$ 于 $y_1\ge x_1$。存在固定 $C_0$，使每个 $d\ge1$ 和任意非负窗 $h$ 都可在
$$
         E_d(x)=\{w:d\le w_1-x_1\le 2d,\ |w-x|\le C_0 d\}
$$
找到一点 $w$，使
$$
          \boxed{\quad F^p_{w,h}\lesssim (X_d/d) F^p_{x,h} .\quad}   \tag{1}
$$
位置可依赖 $h$。在固定格点数据下取自由盒极限即可。事实上由[严格端段 (3)](../passage/peak.md#用首达得到线性总质量)，
$$
                       \sum_{w\in E_d(x)}F^p_{xw}\gtrsim d .
$$
所用端段除 $x$ 以外都在严格正侧，故指定步列在 $p$ 图中的权不降。若 $m=\min_{E_d(x)}F^p_{w,h}$ 为零，(1) 显然。否则在 $pJp$ 图上取[双副本开迹 (1)](../../switch/background.md#定理)，从 $x$ 到按 $p_y h_y$ 求和的终点 $y$，总质量 $F^p_{x,h}$。令
$$
           Y=\sum_{w\in E_d(x)}
                          \mathbf1_{\{w\text{ 被访问}\}}/F^p_{w,h}.
$$
因 $p_w=p_x=1$，有
$$
    \int Y=\sum_{w\in E_d(x)}F^p_{xw},\qquad
    \int Y^2\le4\sum_{w,z\in E_d(x)}
                         F^p_{xw}F^p_{wz}/F^p_{w,h}
                \lesssim (X_d/m)\int Y .
$$
用 Cauchy–Schwarz 即得 (1)。无需证明正侧每个点的上界。以[内盒反向均值](../interior/trial.md#一条相反方向的平均值不等式)同一方法，在这个最小点附近还能得到一座边长与 $d$ 成正比的盒上的平均小量，但下面只使用一个点。

## 多层下界

取整数 $s$，$N$ 个不同层号 $k$，$x_k$ 为第 $k$ 层首触点，$a_k=L_*(p^{[x_k]},x_k)$。设 $a_v$ 仍在各点自己的初访时取。假定
$$
         l_{x_k}(s)\le b a_k,\qquad
          l_v((L+1)s)\le b a_v\quad
           (v\in V_R\cap Q_{Ls}(x_k)),
                                                                    \tag{2}
$$
$L$ 是[内图比较 (1)](supply.md#一个初访点必须从哪些旧点得到下降)的常数，允许增大。所有 $a_v$ 取值至多固定常数。令 $U=\bigcup_k Q_{Ls}(x_k)$。在 $b>0$ 充分小、$s$ 充分大时，对任意 $0<\theta<1$，
$$
 \boxed{\qquad
          \sum_k a_k^{-\theta}
                   \lesssim_\theta b^{1+\theta}
                                 \sum_{v\in V_R\cap U} T_v a_v .
       \qquad}                                                      \tag{3}
$$
常数不依赖 $R,b,s$。下式不需要让 $b$ 与某个格点幂相联系。

取小的 $\eta>0$ 满足 $(1/2-\eta)/(1/2+\eta)>\theta$，由[远端传递 (2)](../../large-charge/outerleg.md)
$$
                     X_d/d\lesssim_\eta d^{1/2+\eta},
                  \qquad g_d\lesssim_\eta d^{-3/2+\eta}.
$$
将层号按 $a_k\in(A/2,A]$ 分成二进档。在该档取
$$
              d=\left\lfloor c_\eta (b A)^{-1/(1/2+\eta)}\right\rfloor .
$$
固定 $c_\eta$ 充分小，$d\ge1$ 由 $b$ 足够小保证。又 $C_0d\le s/4$，因为[正侧严格端段](../passage/profile.md#直接的格点下界还有什么损失)给 $b A\gtrsim s/X_s\gtrsim_\eta s^{-1/2-\eta}$。现在用 (1)，$h=\mathbf1_{Q_s(x_k)}/X_s$。对每个 $k$ 在 $E_d(x_k)$ 找到 $w_k$，并有
$$
        X_{\lfloor s/2\rfloor}^{-1}\!
              \sum_{z\in Q_{\lfloor s/2\rfloor}(w_k)}
                                  F^{p^{[x_k]}}_{w_k,z}
                     \lesssim_\eta d^{1/2+\eta} b A .
$$
固定倍率的 $X$ 比有界。减小 $c_\eta$ 后此量低于内图比较所需门槛。

在 $w_k$ 使用[先删外区 (1)](supply.md#一个初访点必须从哪些旧点得到下降)，内半径换为 $\lfloor s/2\rfloor$，前缀仍截止于 $x_k$。该证明只用 $w_k$ 尚未被走过，故不要求这条路以后实际走到 $w_k$。所需的旧点都在 $Q_{Ls}(x_k)$ 内，且用于导数上界的近场盒均可在 (2) 的盒内放大。因此
$$
         1\lesssim b\!\!\sum_{v\in V_R\cap Q_{Ls}(x_k),\ v\prec x_k}
                          T_v\,a_v g_{|w_k-v|}.
$$
$v\prec x_k$ 指初访更早。对固定的 $v$，必有 $k>M_v$，并且
$|w_k-v|\ge d+k-v_1$，所以对本档的 $k$ 求和给出
$$
      N_A\lesssim_\eta b\sum_{v\in V_R\cap U}
                       T_v a_v (d+1+M_v-v_1)^{-1/2+\eta}
           \lesssim_\eta b (b A)^{(1/2-\eta)/(1/2+\eta)}
                             \sum_{v\in V_R\cap U}T_v a_v .          \tag{4}
$$
$N_A$ 是此档所取层数。尽管各 $w_k$ 的第一坐标不一定各不相同，这里仍只对互异的原来层号求和。乘 $A^{-\theta}$ 后在所有档求和，几何级数有界即证 (3)。

由[多数窄层](position.md#同时留出多个小带)取 $b=C2^{-\gamma j}$，能在同一条路径上对各个所列 $j$ 保留 (3)。对每个 $\zeta<2$，选 $\gamma,\theta$ 足够接近一，则在 $j=n$ 有
$$
         R_n 2^{\zeta n}\lesssim_\zeta
                        \sum_{|v_1|\le 3R_n/4} T_v a_v .
$$
这里 $V_R$ 和 $T_v$ 只计到最后一次指定首触为止，仍与原始步列一致。这个估计没有把 $n$ 增大到 $\log R_n$ 的固定比例。
