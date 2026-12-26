# 真温度窗口上的柱曲率与逐键响应

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_*=\beta_\chi$，仅假设[临界标准柱曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)
$$
                     \sup_{R\ge1}\mathcal T_R(\beta_*)<\infty .
$$
记 $Y_R=\sum_{x\in Q_R}E_{\beta_*}\cos(2\theta_x-2\theta_0)$，
$$
      n=n(\tau)=\min\{m\ge1:\ \tau^2m^3Y_m\ge1\},\qquad
      \Lambda_R=\sqrt{R^3Y_R},\qquad 0<\tau\ll1.
$$
则对每个固定 $B<\infty$，$|\beta-\beta_*|\le\tau,\ 1\le R\le Bn$，
$$
  \boxed{\qquad
            \mathcal T_R(\beta)\le C_B,\qquad
          0\le \frac{d}{d\beta}\mathcal T_R(\beta)
                                    \le C_B\Lambda_R .
         \qquad}                                                    \tag{1}
$$
特别在 $R=o(n)$，真温度的标准柱曲率与原临界值相差 $O(\tau\Lambda_R)=o(1)$。同样的变动界适用于两端同向时的混合压强。无需全格距极限、二点指数或定序阈值等式。

## 有限段上的输入

柱内记 $D_R=[-R,R]\times[-4R,4R]^2$，端面 $U,V$ 是 $x_1=\pm R$ 两层。先取 $K=2+\sup_r\mathcal T_r(\beta_*)$。假定某个真温度 $\beta$ 落在上述窗口，且
$$
                   \max_{r\le N}\mathcal T_r(\beta)\le K,
                     \qquad N\le c n ,                             \tag{2}
$$
$c>0$ 充分小。取[有限段小接线](finitepin.md)的 $1/2<\alpha<\gamma$，有
$$
     T(Q_s,\partial Q_l)\le C_K (s/l)^\alpha,
            \qquad 1\le s\le l/8,\quad l\le N.                     \tag{3}
$$
亦可取任意 $J_e\in[0,\beta]$ 的删弱图。固定比例几何由 (2) 及[分片](../../lee/series.md#串联与分片)控制。

另一方面 $\beta$ 全格自由态在任意半径 $d\le N$ 的盒内有
$$
            E_{\beta}\left(\sum_{x\in Q_d}\cos2\theta_x\right)^2
                                     \le C d^3 Y_d .                \tag{4}
$$
由[整盒稳定长度](coherence.md#完整角表)和[局部偶窗 (4)](specific.md#磁窗和局部偶窗)取二荷模板即可。按零场的整体转角不变，左边是二荷双和的一半。各项非负且随边增强而增大，故任意 $J_e\le\beta$ 的自由图及盒内任意子集也满足。给定任意固定倍数 $B'$，可在 (3)、(4) 中将半径上限放大到 $B'N$，常数另依赖 $B'$。前者见[串联](finitepin.md#串联)，后者将大盒分成有界多个半径不超过 $N$ 的片，用三角不等式及 $Y_N\le Y_d$。

## 任意削弱柱体

先证 $R\le N$ 时 (1) 的导数上界。取柱内任意 $0\le J_e\le\beta$，端面上任意 $0\le u_i,v_j\le\beta$，记 $h=u+v$。考虑两种量
$$
         T=u^\mathsf T K_h v,\qquad
         D=\log\frac{Z(h) Z(0)}{Z(u)Z(v)} ,
$$
$Z$ 为同一图的正纵场配分，$K_h(i,j)=E_h[Y_iY_j]$，此处 $Y_i=\sin\theta_i$ 按点标记，与按半径的二荷和分开。对 $L=T,D$ 都有
$$
  \boxed{\qquad
       \sum_e J_e |\partial_{J_e} L|
           +\sum_{i\in U}|\partial_{u_i}L|
           +\sum_{j\in V}|\partial_{v_j}L|
                             \le C_K \Lambda_R .
         \qquad}                                                    \tag{5}
$$
这里 $U,V$ 指整个几何端面，可以含零权点。

先处理 $T$。对 $e=xy$，
$$
       0\le J_e\partial_{J_e} T
                 \le C E_h[\sin(2\theta_x)Y_v],\qquad
                      Y_v=\sum v_jY_j,                             \tag{6}
$$
也可对调 $u,v$。这由[单枚二荷角导数 (1)](bend.md)得到，说明小 $J_e$ 处的一致性。用双副本角 $\alpha,\delta$，点积差的一半为 $\pm\sin(\alpha_x-\alpha_y)\sin(\delta_x-\delta_y)$。每个展开项在 $y$ 恰好每层一个符号。局部移位只需在边 $e$ 切换一次，内部振幅限制后费用至多 $C/J_e$，其余费用不依赖 $J_e$。$J_e=0$ 时左边为零。

每条键任选一个端点 $x$，将近端面记为 $U$，远端面记为 $V$。按
$$
                   d\le 1+\operatorname{dist}(x,U)<2d
$$
取二进层。远端面距 $x$ 至少 $R$。若 $d$ 在固定常数内，由[单点界 (1)、(4)](bend.md)及 (3)，
$$
       E_h[\sin(2\theta_x)Y_v]
                 \le 2 K_h(x,v)\le 2 E_v X_x
                 \le C_K R^{-\alpha}.
$$
末步将远端增到硬钉，单点磁化即两端接线点积，由[点积曲率比较](../../lee/phase/angle.md#反向控制与等价判据)得到。同一界也控制 $U$ 面各 $\partial_{u_i}T$，另一端同理。这些项合计至多 $C_K R^{2-\alpha}$。

其余各层可用 $O((R/d)^2)$ 个半径 $\asymp d/200$ 的小盒覆盖。取 $P$ 为其中一片中心，$A$ 为其同心放宽四倍的盒与图的交。$A$ 距近端至少 $c_0d$、距远端至少 $c_0R$。$F$ 为 $A$ 内沿，则 $T(A,U),T(P,F)\le C_K$，$T(A,V)\le C_K(d/R)^\alpha$，均由 (3) 及固定比例比较。对 (6) 求和，由每点键数有界及[单轴开边的角响应 (3)](pivotal.md#两个自由图读数)配合 (4)，一片上的总代价至多
$$
                  C_K (d/R)^\alpha \sqrt{d^3Y_d}.
$$
故所求总量至多
$$
     C_K R^{2-\alpha}
        +C_K\Lambda_R \sum_{d\le R+1\ \mathrm{dyadic}}
                     (d/R)^{\alpha-1/2}\sqrt{Y_d/Y_R}
                         \le C_K'\Lambda_R .                       \tag{7}
$$
这里 $Y_{R+1}\lesssim Y_R$ 由固定倍数比较，且 $Y_R\ge1$。严格超过 $1/2$ 的小接线幂正好令层和无对数。

对 $D$，记 $E_e=s_x\cdot s_y$，用
$$
     \partial_{J_e}D
       =(E_{u+v}-E_u)E_e-(E_v-E_{\rm free})E_e .
$$
每一差都在近端已有固定纵场或无背景时增补**远端**。由[局部半周商总效应 (3)、(4)](positive.md#一片区域的远场总效应)得同样的贴片上界。小 $J_e$ 的常数仍按上述单次切换乘 $J_e$ 消去。端面导数以[磁化次可加](../../lee/response.md#正场与分离源)估计，
$$
                   0\le\partial_{u_i}D
                 =(E_{u+v}-E_u) X_i\le E_v X_i .
$$
另一面同理，故 (7) 仍适用，证明 (5)。

## 从临界上盖出发

取 $N=\lfloor c n\rfloor$，$c$ 先满足上述要求。对每个 $R\le N$ 的标准柱，所有内边及两面纵场均等于 $\beta$。于是 (2) 成立时，按 (5) 有
$$
                   0\le\mathcal T_R'(\beta)\le C_K \Lambda_R .
$$
若从 $\beta_*$ 到 $\beta_*+\tau$ 间首次有某个 $R\le N$ 达到 $K$，则在此之前及该点上都可用这一估计，故
$$
                2\le C_K \tau\Lambda_N
                         \le C_K' c^{3/2}.
$$
末步用 $\tau^2 n^3Y_n\asymp1$ 及 $Y_N\le Y_n$。前面的 $C_K'$ 不依赖 $c$，故将 $c$ 预先取小排除此事。逆温度下降时由 Rayleigh 已有 (2)。于是对整个温度窗口都成立。

最后固定任意 $B$，取固定 $B'$ 使 $Bn\le B'N$。相距 $2R$ 的两端，在 $R\le Bn$ 时可以分成有界多片，只用半径 $\le N$ 的柱及 (2)，故硬钉曲率不超过 $C_B$。(3)、(4) 对放大后的半径已成立，重复 (5)–(7) 得到任意削弱柱在 $R\le Bn$ 上的 (5)，仅将常数改为 $C_B$。标准柱及其混合压强结论随即得到。
