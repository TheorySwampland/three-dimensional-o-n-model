# 齐次正壁前负号开臂的近体积幂

**伸缩不动实现列上的推导，待复核。** 在[整片负号开路 (1)–(2)](front.md#前沿的一整个邻域)的任一几何下，三维临界最近邻铁磁 XY。以 $R$ 格为物理单位，沿自由磁场的伸缩不动实现列令 $R\to\infty$，先取定物理尺度 $s/R\to\epsilon>0$。软层时要求 $r\le s$，$r$ 充分大。$Q_s$ 的中心固定在前沿。对每个 $\eta>0$ 有
$$
            \boxed{\qquad
            \limsup_R \Pr\!\left(Q_s
                     \mathrel{\stackrel{X-}{\longleftrightarrow}}\partial Q_R
                                 \right)
                      \le C_\eta\,\epsilon^{\,3-\eta} .
                            \qquad}                                \tag{1}
$$
这次只要求第一色负号。从壁前一只小盒到远端，比[指定混合曲率的近面积幂 (1)](area.md#结论)多出近一次。允许中心在前沿的固定倍 $s$ 邻域。硬壁情形若只考虑正半侧，仍只要一侧完整。其余全图允许任意附加正场及远处删弱。未用纵向协方差逐背景的单调性。

## 同一终图上若干候选位置

作切向平移 $v=(0,x,z)$，$x,z$ 各取 $4s$ 的整数倍且绝对值不超过 $R/32$。取 $\epsilon$ 充分小，这样的位置构成集合 $\mathcal V$，基数至少 $c\epsilon^{-2}$。固定一张参考图 $\Lambda=Q_{3R}$，在其中 $t\le0$ 全加 $\lambda H_s$ 纵场，其余不加场。$\lambda>0$ 为足够小的固定常数。用 $P$ 表这份律。软层中 $H_r\ge\lambda H_s$ 由[原格双尺度比较](../aperture/kernel.md)给出。硬壁中先只读一侧，补成下侧全硬的图。

令 $V=Q_{5R/4}\setminus Q_{3R/4}$，$N_v$ 表在参考图中同时碰 $V,Q_s(v)$ 的负号整簇数。对每个 $v$ 有
$$
       \Pr\!\left(Q_s\mathrel{\stackrel{X-}{\longleftrightarrow}}
                           \partial Q_R\right)
                              \le C E_P N_v .                      \tag{2}
$$
确实先将原图平移 $v$，在 $\Lambda$ 外切，按[公共图比较 (3)](front.md#平移所用的一张公共图)相同的逐角上盖及指定整簇单调性。硬壁时两侧分别应用。以下令
$$
                  M=\sum_{v\in\mathcal V}\mathbf1_{\{N_v>0\}} .
$$
记 $F$ 为[公共图中的负号截断簇数](front.md#在一批嵌套场上相加)，即在 $V$ 至 $\partial Q_{2R/3}$ 之间取外部截断。于是
$$
                  \sum_{v\in\mathcal V}N_v\le FM,\qquad
                       E_P F^k\le C_k\quad(k\ge1).                  \tag{3}
$$
用[整片前沿 (2)](front.md#前沿的一整个邻域)于固定小比例缩放的局部盒，得
$$
                 \limsup_R P(M>0)
                               \le C\epsilon\log(2/\epsilon).        \tag{4}
$$
例如取 $R'=\lfloor R/2\rfloor$，所有小盒都在新前沿的 $D_s$ 内。到 $V$ 的路必先离开 $Q_{R'}$。该文软层中 $H_s$ 乘固定正数 $\lambda$ 仅改变壳抑制的常数，见[保留两枚弱端的相对下降 (1)](../screening/wall.md#保留两枚弱端的相对下降)。

## 同一张参考图的高矩

对每个固定 $k\ge1$ 和 $\alpha>0$，有
$$
               \limsup_R E_P M^k\le C_{k,\alpha}\epsilon^{-\alpha} .
                                                                    \tag{5}
$$
这是[厚层的浅格计数 (3)](layer.md#接近一张平面的各层)的单尺度情形。具体而言，对 $j\le k$ 个不同的中心 $v_i$，按边权 $|v_i-v_{i'}|_\infty$ 取最小生成树，边长为 $g_e$。对任意 $0<\sigma<1$，
$$
          \limsup_R P\!\left(\bigcap_i\{N_{v_i}>0\}\right)
             \le C_\sigma^j
               \left(\frac{s^j}{R\prod_e g_e}\right)^{2-\sigma}
$$
右侧按物理长度极限取。每个中心都是在齐次正半盒的底面定位，必经各带可用[单带上界 (2)](layer.md#一道带上的负号穿越)，因为自然长度是 $s$，内半径不少于 $s$，场为 $\lambda H_s$。同一比例的 $V$ 足以保证这些带的外半径小于远端距离。对每个根求和及对每个子点相对父点求和，分别付 $C_\sigma\epsilon^{-\sigma}$，后者只用平面覆盖数。选择 $\sigma<\alpha/k$ 得 (5)，包括中心重复时的低阶项。

用 $p>2$ 的两个相同 Hölder 指数给 $F,M$，剩余指数给 $\mathbf1_{\{M>0\}}$。按 (3)–(5)，有
$$
        \limsup_R \sum_v E_P N_v
            \le C_{p,\alpha}
                  \epsilon^{-\alpha/p}
                    \big(\epsilon\log(2/\epsilon)\big)^{1-2/p}.
$$
取 $p$ 足够大，$\alpha=1$，右边至多 $C_\eta\epsilon^{1-\eta}$。在 (2) 中对位置平均即得 (1)。不同时移动前沿和每个切向中心，此处先用同一参考律的高矩，再用前沿平移给这份律中的一次命中率。
