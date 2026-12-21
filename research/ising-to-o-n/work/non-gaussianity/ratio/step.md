# 一段磁化率平台能否造成单臂的幂次下降

**研究稿，待复核。** 三维最近邻临界自由 XY。令 $p_r=P(re_1)$，$t_r=p_r/g_r$，$a_r=X_r/r^3$，二进半径的对数均取底二。考虑 $S<D$，$S\to\infty$，$d=\log(D/S)\to\infty$。假设端点及总量满足
$$
        g_S\gtrsim a_S,\quad g_D\gtrsim a_D,\quad X_D\lesssim X_S.   \tag{1}
$$
在每个固定 $0<\theta<1/2$ 的中段 $S2^{\theta d}\le R\le D2^{-\theta d}$ 假设
$$
 \begin{aligned}
        g_{\lfloor vR\rfloor}/g_R&\longrightarrow1/v,\\
     \frac{R^8}{g_R}\max_{cR\le |z|_\infty\le CR}
                           |\Delta_{\rm lat}^4 G_{\rm lat}(z)|
                &\lesssim_{\theta,c,C}(R/D)^8                       \tag{2}
 \end{aligned}
$$
对所有固定 $v>0,\ 0<c<C<\infty$ 成立。这里只查分离位置的磁二点。无需 W。

## 必须先有历史损失

对 $0<\delta<3/2$ 记
$$
     H_S(\delta)=\max_{r\le S}\left(\frac rS\right)^{3-\delta}
                                    \frac{p_r}{p_S},
$$
只取二进。对于每个 $0<\zeta<1$，存在 $\kappa=\kappa(\zeta)>0$，使每个固定 $0<\delta\le\kappa$ 下，充分大时有
$$
       \boxed{\quad \log(t_S/t_D)\ge \zeta d
                    \ \Longrightarrow\ H_S(\delta)>2^{\kappa d} .\quad}   \tag{3}
$$
也即，如果单臂在进入平台前对某个足够小的正幂仍有 $r^3p_r\lesssim(r/S)^\delta S^3p_S$ 的向内控制，它就不能在该平台上有固定幂的相对下降。

### 历史量与平台上的荷二

用 $\rho=3-\delta$。任给 $S\le R\le D$ 及固定 $v>0$，有
$$
              b_{\lfloor vR\rfloor}
                 \lesssim_v (S/R)^\rho H_S(\delta)p_S.              \tag{4}
$$
只须考虑 $v\le1$。向下取最近二进 $R'$，选二进 $u\le R'$ 最大化 $u^\rho b_u$。由[合格壳 (3)](../../embedding/association/residence-power.md#结论)，
$$
          b_u\lesssim p_u,\qquad X_r/X_u\lesssim(r/u)^\delta
                                   \quad(1\le r\le u).
$$
若 $u\le S$，代入 $H_S$ 即可。若 $u>S$，由 (1) 得 $u\lesssim S$，且 $p_u\le p_S$。两种均得 (4)。不需要 $b_R\lesssim p_R$。

### 位置选择

取 $0<\eta<\zeta/20$，$\kappa=\eta/8$。反设 (3) 失败。写 $r_i=2^i S,\ u_i=t_{r_i}$。用[两端行列式比较 (3)](arm.md#两种端点)，对任意 $0\le i<j\le d$ 有
$$
                u_j\gtrsim 2^{i-j} p_{r_i}/a_{r_i}.                \tag{5}
$$
这里采用[末端非纪录版本](cliff.md#在大振幅的长缺口中再分段)，只使用行列式比较及轴向凸性，不用 W 的短步改进。明确近壳的选取以免在列和中要求远端的倍增。写 $u=r_i,\ v=r_j,\ x=ve_1,\ y=-ve_1$，在所引二访证明中从一开始只取 $u/6\le z_1\le u/5,\ |z_2|,|z_3|\le u/100$ 的正向小锥。于是 $G(y-z)\le G(y)$，$D_{zw}\le G(z-w)+G(w)$，列和至多 $CX_u$。同时 $|x-z|_1\le v-u/8$，故远端差分下界在整个小锥成立。起点 $u$ 有界时可固定一个较大的 $u_0$，传到 $v>u_0$ 的差别只改变绝对常数，更小的 $v$ 用正性即可。特别 $u_0/u_i\lesssim2^i$。另一方面，由[逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)，
$$
                    g_{r_i}\gtrsim(D/r_i)g_D,\qquad
                 a_{r_i}/g_{r_i}\lesssim (D/r_i)^2 .
$$
代入 (5) 得 $u_i/u_d\lesssim2^{3(d-i)}$。所以对 $l=\lfloor(1-\eta)d\rfloor$，
$$
                     \log(u_0/u_l)\ge(\zeta-3\eta)d-O(1).          \tag{6}
$$

令 $B_i=\log(p_{r_i}/p_{r_{i+1}})\ge0$。由 (5) 与 $g_S/g_D\lesssim2^{3d}$，其和至多 $4d+O(1)$。和[下降步的选择](cliff.md#只在同一半径比较)相同，在 $\eta d/2\le k\le3\eta d/4$ 取 $B_{k-h}\le C_\eta h^2$ 对 $1\le h\le\eta d/4$ 成立的 $k$。这是对均匀的 $k$ 作一次求和 Markov 界。由 (6) 存在首个 $k\le j<l$ 使
$$
                             u_{j+1}\le 2^{-\kappa} u_j .
$$
从 $k$ 至 $j$ 前各步有 $B_i\le\kappa+\log(g_{r_i}/g_{r_{i+1}})\lesssim1$，用了 (2)。因而 $R=r_j$ 满足
$$
            p_{\lfloor vR\rfloor}\lesssim_v p_R,\qquad
                          t_S/t_R\lesssim 2^{(\eta+\kappa)d}.       \tag{7}
$$
第一式是对每个固定 $v>0$，不用控制 $B_j$ 本身。

### 双调和误差

由 $g_S/g_R\lesssim(R/S)(D/S)^2$，(4) 和 (7)，
$$
 \begin{aligned}
 \frac{b_{\lfloor vR\rfloor}}{p_R}(R/D)^4
    &\lesssim_v H_S(\delta)\,2^{(\eta+\kappa)d}
                           (R/S)^{3-\rho}(R/D)^2\\
    &\lesssim_v 2^{(\delta+2\kappa-\eta)d}\longrightarrow0.
 \end{aligned}
$$
于是 (2)、(7) 触发[双调和判据 (1)](biharmonic.md)，与所选下降步矛盾。这证明 (3)。若用一次调和的误差，只能付 $(R/D)^2$，上式恰好少了最后的衰减量。

(2) 第二行可以改为同阶的[光滑磁源测试](biharmonic.md#在一条腿上独立取立方平均)上界。也可容许右侧多一个 $2^{o(d)}$ 因子，不改变最后的严格指数余量。
