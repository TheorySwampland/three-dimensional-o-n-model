# 线荷的点阵与对数 Maxwell 费用

**条件推导，待复核。** 给出[一般点阵未归一比较](array.md#结论)中纯点乘子不足的一类实际表。沿一维曲线的密集单位荷，在 XY 端有有限三半次费用，在 GG 端还需减去可显式计算的一维自能。允许格距与点数任意联动，包括不能在一列格点上放下所有单位荷的情形。

## 曲线和荷量

取有限条互离的 $C^2$ 嵌入弧 $\gamma_i:[0,b_i]\to\mathbb R^3$，$b_i>0$，速度处处非零。取 $\varepsilon_i=\pm1$，$\sum_i\varepsilon_i b_i=0$，设
$$
     \rho=\sum_i\varepsilon_i(\gamma_i)_*(du),\qquad
            H_\rho=\sum_i\int_0^{b_i}\frac{du}{|\gamma_i'(u)|}.
$$
若以弧长 $l$ 写荷密度 $\sigma_i(l)$，则 $H_\rho=\sum_i\int |\sigma_i(l)|^2dl$。各条弧均有双 Lipschitz 界，由紧性及非零速度可得。

取 $k=L^2\to\infty$，$T\ge1$，格距 $\epsilon=d5^{-N}\to0$，记宏观网格宽及截止长度为
$$
            h=\frac{\epsilon}{TL},\qquad
            \delta=\max(k^{-1},\sqrt{k}\,h^{3/2}).
                                                                    \tag{1}
$$
按 $m_i=kb_i+O(1)$ 取整并使 $\sum_i\varepsilon_i m_i=0$。每条弧取参数 $u_{i,j}=(j+1/2)b_i/m_i$，$0\le j<m_i$，每个理想位置 $\gamma_i(u_{i,j})$ 放一枚符号 $\varepsilon_i$ 的单位标签。以下给出选点方法，在实际对偶格中各移不超过 $K\delta$ 到互异点 $z_{i,j}=x(p_{i,j})/(TL)$，使每个半径 $r$ 球的点数至多 $K(1+kr)$，最小点距至少 $c/k$，且[跨点 Maxwell 项 (2)](array.md#两套乘子)满足
$$
         \boxed{\quad
             \Gamma=\frac{H_\rho}{4\pi C T}\log(1/\delta)
                                               +O(1/T).
              \quad}                                                \tag{2}
$$
这里 $C=e^2/(4\pi^2)$，余项常数与 $k,N,T$ 无关。

## 格点的放置

若 $kh<c_0$，取最近格点，$c_0>0$ 足够小使所有间距仍至少是原间距之半。此时 $\delta=k^{-1}$。若 $kh\ge c_0$，取大常数 $D$，令
$$
                      M=\lceil D k\delta\rceil .
$$
对每条弧按参数顺序分成各含 $M$ 至 $2M$ 个标签的连续段，最后一小段合并至前段。因为 $\delta\to0$，充分大 $k$ 时可行。在各段参数中点的像附近取半径 $c M/k$ 的球，$c$ 小到不同球不交且相隔至少 $c M/k$。这用到了同弧双 Lipschitz 及异弧分离。球中格点数至少为 $c'(M/(kh))^3$，取 $D$ 充分大可使其超过 $2M$，由 $M^2\ge D^2 k^3 h^3$。在各球中任取所需的互异点。实际位移至多 $K\delta$，因 $D$ 事先固定。

对 $r\ge\delta$，落在球内的标签的原位置均在同心的固定倍球内，故按参数间距和双 Lipschitz 得 $O(1+kr)$。对 $r<\delta$，第一种放置直接成立，第二种至多 $K[1+(r/h)^3]$，而 $\delta^2\le K_{c_0} k h^3$。于是仍有同一计数，最小间距由第一种放置或 $h\ge c_0/k$ 保证。故两模型都可直接用同一实际位置，并满足[正维阵列条件](fractal.md#条件及结论)，$\alpha=1$。有号测度在任意联动次序下均趋于 $\rho$，因为 $\delta\to0$。

## 格能的壳和

略去标签的双指标，用 $\alpha,\beta$ 编号，写
$$
        K_h(\alpha,\beta)=4\pi h^{-1} G_{\mathbb Z^3}(p_\alpha-p_\beta).
$$
于是 $\Gamma=(8\pi C T k^2)^{-1}\sum_{\alpha\ne\beta}
\varepsilon_\alpha\varepsilon_\beta K_h(\alpha,\beta)$。异弧贡献是 $O(1/T)$，由原位分离。固定一条弧，取参数差 $\Delta u=|u_j-u_l|$。在 $\Delta u\ge K_0\delta$ 时，$K_0$ 足够大，实际间距下界可比 $\Delta u$。由[格 Green 核渐近](../step/atom.md#真实配分的逐点乘子)、位移界及弧的二阶光滑性，
$$
       K_h(j,l)=\frac1{|\gamma'(u_j)|\,\Delta u}
                               +O(1)+O\!\left(\frac{\delta}{\Delta u^2}\right).
$$
这里 $h\le K\delta$。对每个 $j$，参数间距可比 $1/k$，故两个余项的和均为 $O(k)$。当 $\Delta u<K_0\delta$ 时，第一种放置只有 $O(1)$ 个邻居，各项至多 $K k$。第二种放置有 $O(M)$ 个邻居，在整个格中取最近的同数格点作上界，
$$
          \sum K_h(j,l)\le K h^{-1}M^{2/3}\le K' k ,
$$
最后用 $kh\ge c_0$。这一段只花 $O(1/T)$，不要求球内所选格点趋于某一横向剖面。

最后对参数差倒数求和。令 $m=m_i$，$b=b_i$，$n=\lceil K_0\delta m/b\rceil$，则
$$
     \sum_{l:\,|j-l|\ge n}\frac1{|u_j-u_l|}
        =\frac m b\left(\sum_{d=n}^{j}\frac1d
                       +\sum_{d=n}^{m-1-j}\frac1d\right).
$$
括号中减去 $2\log(1/\delta)$ 后，各 $j$ 的绝对误差总和为 $O(m)$。确实各端误差可分别用 $K+|\log((j+1)/m)|$ 及其反向值控制。乘平滑有界的 $|\gamma'(u_j)|^{-1}$ 后求和，$k^{-2}$ 倍正是
$$
              2\log(1/\delta)\int_0^b|\gamma'(u)|^{-1}du+O(1),
$$
因 $\log(1/\delta)\le\log k$，Riemann 误差有界。弧内符号乘积均为一，代回即得 (2)。

## 真实读数

在[两套模型的共同输入](array.md#结论)下，按每个固定 $T$ 先送 $N,L$ 再送 $T$。用上述实际位置，XY 在每份表仍先送格距。XY 真二点单位的未归一律与 GG 的
$$
         \exp\left\{\frac{L^3 H_\rho}{4\pi C T}\log(1/\delta)\right\}
                                                   \Xi^{\rm pt}
$$
有完全相同的速度 $L^3$ 实压强、强缓增分布费用 $\mathcal J_\rho$ 和实倾斜极限。这由 (2) 余项在最后送 $T$ 时消失得到。两边的带荷概率律比较无需这份因子。相反，若在 GG 未归一律中只用单点定标，固定 $T$ 的零源对数除以 $L^3$ 就趋于负无穷，因为 $\log(1/\delta)\to\infty$ 且 $H_\rho>0$，而含完整 Maxwell 交叉补偿的内层费用 (5) 在 $v=V_\rho$ 处有限。仅在全体临界输入下才作两侧共同费用的结论，格上 (2) 本身无小源假设。
