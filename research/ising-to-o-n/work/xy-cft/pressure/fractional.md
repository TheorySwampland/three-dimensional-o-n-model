# 任意目标上的分数阶占据与标记后的自然时间下尾

**研究推导，待复核。** 对[一枚标点后的磁核损失](marked.md)，另一方向只需外场的整体旋转和一次配对，即可在每一个位置上取得上界。两者合并，得到硬端贯穿在中段面窗、体窗上的分数阶占据估计。在二荷维数小于 $3/2$ 时仍以真实二荷单位计。

## 一对位置的损失

取任意有限铁磁 XY 图，全部外场 $h$ 同向。写 $G_{ij}=\langle z_i\bar z_j\rangle_h$，$M_{ij}=\langle z_i z_j\rangle_h$，$K_{ij}=\langle Y_iY_j\rangle_h$。在实色路 $\mu=\mu_{hh,h}$ 后读余图 $G^q$，$q=1-T$ 为余平方振幅。则
$$
 \boxed{\quad
    0\le\int(G_{ij}-G^q_{ij})\,d\mu
         =2M_{ij}-\operatorname{Cov}_h(X_h,s_i\cdot s_j)
         \le2M_{ij}.
 \quad}                                                            \tag{1}
$$
第一项的非负性逐路径成立。这里没有把 $K$ 本身对内边视为单调。最后一项用 Ginibre，因 $X_h$ 是各个到共同场端的点积之和。

确实整体转动给
$$
       \langle Y_h^2(s_i\cdot s_j)\rangle_h
                         =\langle X_h(s_i\cdot s_j)\rangle_h,\qquad
       \mu(1)=\langle Y_h^2\rangle_h=\langle X_h\rangle_h .
$$
第一等式在 $Y_h(s_i\cdot s_j)$ 上作角分部积分即可。在左侧按[指定配对](../arm/pairing.md#一次有号的横场检验)展开，两枚 $h$ 腿互配的贡献为 $\int G^q_{ij}\,d\mu$。其余仅在 $Y_iY_j$ 项有两种指派，每种为 $M_{ij}$，因为给 $z_i,z_j$ 同号时两腿恰好都必须接到场端。于是得 (1)。另见[双层的带场损失](../arm/hard.md)。

## 按目标的覆盖数计费

取[标点估计](marked.md)的三维自由 XY、非零全格距极限及 $W,g_s,b_s,d_s$ 的单位。假设 $Q_{2s}(o)\subset Q_{\lfloor N/40\rfloor}$，$W\le\epsilon_0 a_s$，$s\le N/1000$。取非空目标 $P\subset Q_{\lfloor s/4\rfloor}(o)$，$n=|P|$。只要求有一个 $y=o+s e_1$ 到所有目标位置的二点下界
$$
                      G_{wy}\ge c_*g_s\qquad(w\in P).
$$
若 $P$ 附近保留充分大固定倍的完整盒，这由撤场及[留盒比较](../arm/transfer.md#保留软端占据)得到。$1\le r\le s$ 时，设 $P$ 能用至多 $C_P(s/r)^k$ 个直径 $r$ 的集合覆盖，其中 $k>0$。记
$$
        U=W^2 d_s,\qquad D=\sum_{x\in P}T_x,\qquad
            N_P=\#\{x\in P:T_x>0\},\qquad
            \Lambda=n b_s .
$$
那么对 $0<\alpha<D_2-2\Delta$、$\kappa=\alpha/(k+\alpha)$、$0<t\le1$，
$$
 \boxed{\begin{aligned}
    \int D\,\mathbf1_{\{D\le t\Lambda\}}\,d\mu
                  &\le C n U(t^\kappa+s^{-\alpha}),\\
    \int N_P\,\mathbf1_{\{N_P\le t\Lambda\}}\,d\mu
                  &\le C n U t^\kappa .
 \end{aligned}}                                                      \tag{2}
$$
对 $D$ 的第一行也可去掉 $s^{-\alpha}$，见下。特别，对 $k/(k+\alpha)<p\le1$ 有
$$
  \boxed{\quad
       \int D^p\,d\mu
         \le\int N_P^p\,d\mu
         \le C_p \frac{W^2}{g_s}\,(n b_s)^p .
  \quad}                                                            \tag{3}
$$
所有上界可将 $\mu$ 换成任意两组标签间的子测度。取面窗 $k=2$ 时单位为 $s^2 b_s$，体窗 $k=3$ 时为 $s^3 b_s$。不要求目标的均匀测度具有有限的二点平方能量。

对给定 $r\le s/20$ 将覆盖改成分区，每一非空部分选一枚代表 $w$。称该部分低响应，若 $G^q_{wy}<c_* g_s/2$。由 (1) 及 $M_{wy}\le W^2$，至少一处低响应的路径质量至多为
$$
                  C(s/r)^k W^2/g_s .
$$
在这些路上 $D\le t\Lambda$ 的贡献至多是 $C t (s/r)^k n U$。其余路径上，对每个 $x\in P$ 用其分区代表 $w$ 及[标点上界 (1)](marked.md)，有
$$
      \int T_x \mathbf1_{\{G^q_{wy}\ge c_* g_s/2\}}\,d\mu
                  \le C U(r/s)^\alpha .
$$
相加得 $C n U[t(s/r)^k+(r/s)^\alpha]$。取 $r=\lceil s t^{1/(k+\alpha)}\rceil$ 即得第一行，$r>s/20$ 时可用总量 $\int D\,d\mu\le C n U$。

给定步列时，每枚已访问的目标点有 $\mathbb E[T_x\mid\text{步列}]\ge c$，因为相应的 Beta 密度只再按有界总邻强下的余图配分改权，见[实际命中](../../large-charge/defect.md#三个精确读数)。故 $N_P\le t\Lambda$ 一项的积分至多为第一式左边的常数倍，$N_P=0$ 没有贡献。当 $t\Lambda\ge1$ 时，$n\le C_P' s^k$ 及 $b_s\le1$ 保证 $s^{-\alpha}\lesssim t^\kappa$。于是 (2) 第二行成立。

对 $N_P\ge\Lambda$，用 $\int N_P\,d\mu\lesssim n U$。其余按 $2^{-j-1}<N_P/\Lambda\le2^{-j}$ 分档，用 (2) 第二行。由 $1-p<\kappa$ 可求和得到 (3)。同一分档还给
$$
                  \mu\{N_P>t\Lambda\}
                  \le C(W^2/g_s)t^{\kappa-1}
                               \qquad(0<t\le1).
$$
因此在 $D\le t\Lambda$ 下先限制 $N_P\le t\Lambda$ 用 (2) 第二行，余下直接用 $t\Lambda$ 乘最后的尾界，即可删掉第一行中的 $s^{-\alpha}$。

## 对称中面

若 $P$ 位于交换两组标签 $u,v$ 的点态不动面，$h=u+v$，且 $\sum_{x\in P}M_{xx}\ge c n U$，由[端点分配 (6)](../arm/pairing.md#两端分配)有
$$
       \int D\,d\mu_{uv,h}\ge c nU/2 .
$$
于是按 $D$ 标记以后，$D/(n b_s)$ 有统一的幂次下尾。这里只用了总和下界，未对单个位置作假设。没有该下界时仍有 (2) 的绝对估计。在没有任何标记时，(3) 不能直接给到达目标的概率，因 $p$ 仍有正下限。
