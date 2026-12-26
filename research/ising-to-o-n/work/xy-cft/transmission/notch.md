# 预先知道穿带真角时的固定精度分隔

**条件原格定理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$。设有[非零磁场全格距极限 W](../normalization.md)和[有限自由环的固定剂量正场检验](../winding/replace.md)。由[一次正场比较](../surface/warm.md)已有标准柱曲率界 H。下面加强[逐层降低精度](../tilt/iterate.md)，允许有一批已给定的真角穿过所有隔带，也允许已有一张覆盖全域的较弱白表。没有假定给定更多资料使条件互信息下降。

## 结论

用最大范数格盒 $Q_u$，$R\ge1$。固定 $k_0$。令
$$
 P=s_{Q_{aR}},\qquad Q=s_{Q_{bR}^c},\qquad
               1\le a<b\le4,\qquad 0<g=b-a\le1 .
$$
$J$ 是至多 $k_0$ 个轴向格长方体的并，任意位置和尺寸，包括穿过内外两端的情形。先给 $s_J$ 和任意有限位置的逐点白表 $B$，各点强度至多 $M/\chi_R$，$M\ge1$，即[条件信息引理](cost.md)的观测。令
$$
    D= Q_{(a+5g/8)R}\setminus Q_{(a+3g/8)R}.
$$

有常数 $\omega,\nu,\sigma>0$ 和 $m>0$。取 $r$ 为二幂，$N=R/r$ 充分大、$r\ge N^{2\sigma}$、$M+1/g\le N^\omega$。在 $D$ 内给一张与 $B$ 噪声独立的整表
$$
             Y_i(t)=\sqrt{tN^m/\chi_R}\,f_i s_i+W_i .
$$
其中 $1/2\le f_i\le2$ 为任何预定振幅，$W_i$ 为独立标准二维高斯。则
$$
 \boxed{\qquad
      \int_1^2 I(P:Q\mid s_J,B,Y(t))\,dt\le C N^{-\nu}.
       \qquad}                                                     \tag{1}
$$
每个 $t$ 都按相应真实律计算。$m$ 可取充分接近 $D_2-2\Delta$ 的右侧数。另有
$$
       \boxed{\qquad I(P:Q\mid s_J,B)\le C(M+1/g)^C .\qquad}          \tag{2}
$$
(2) 对全部 $R$ 成立，尤其不以原格截面点数计费。

$D$ 到 $P,Q$ 仍有正隙，新增精度有一次参数平均。下文先把 $D$ 在 $J$ 附近挖去一层，得到的屏蔽足以证明 (2)。再用 (2) 恢复整张表。

## 先不在真角旁加读

按[稀释的参数](../fractal/gain.md#条件信息预算)取 $d>D_2,\delta>0$，$m=d-q+\delta$，$q=2\Delta$。用该文 (1)、(4) 中较小的下降幂 $\eta$。按[穿带的已知真角](plate.md#几何)，先取 $\beta$ 充分小，再取 $\omega$ 充分小，特别有 $\rho=3\beta$，$\omega<\beta/2$。在 $D$ 中按该文取一批真盒 $\mathcal A$，其并记为 $A$，计划一并公开。
所有可能的候选位置及各档试读窗都在
$$
        U=\{x\in D:\operatorname{dist}(x,J\cup D^c)>w\},
                  \qquad w=\lceil R N^{-\rho}\rceil .
$$
用 $Y_U(t)$ 表只在 $U$ 给出的新增报告。若 $U$ 为空，一切补读费用取零。

令 $S=(s_J,B_{U^c})$，在 $U$ 内保留 $B_U$。将[条件信息 (1)](cost.md#结论)用于终端 $P$ 和真表 $s_U$，取 $h=N^{-\rho}$，只用 $B_{U^c}$ 作该式的旧白表。得到
$$
 \|i(P:s_U\mid S)_+\|_{1+c}\le C N^{C\rho}.
$$
所以[掩膜信息估计 (4)](../fractal/gain.md#一张任意掩膜的-fisher-费用)可用。取 $C\rho<\eta/2$ 并令 $\omega<m$，有
$$
     \int_1^2 I(P:\mathcal A\mid s_J,B,Y_U(t))\,dt
                                 \le C N^{-\eta/2}.                 \tag{3}
$$
$U$、原有精度及 $f_i$ 均在计划以前确定。变振幅只使所引 Fisher 求和带 $f_i^2$ 权，去权至多损失四，点精度上界也至多改四倍。固定剂量检验用于[穿带估计](plate.md)和[真壁稀释的两阶接线](../fractal/block.md#检查长度比的限制)。
在后一处以[固定剂量的长度比核查](../marked/slab.md#局部一致接触的条件推论)去掉对 $\log R$ 的限制。[预置白表](../fractal/white.md)与[补回壁边](../fractal/fill.md)仍保留 $r\ge N^{2\sigma}$。

## 只把辅助报告放在两端

在 $[a,a+g/8]$、$[b-g/8,b]$ 两个子区间各选一张辅助白表 $Y_-,Y_+$，位置和精度确定，支在相应的间隙内，精度乘 $\chi_R$ 各至多 $N^{C_1}$，$C_1$ 固定。各用独立新噪声。记 $Q_-=s_{Q_{(a+g/8)R}^c}$，$P_+=s_{Q_{(b-g/8)R}}$，令
$$
    e_-=I(P:Q_-\mid s_J,B,Y_-),\qquad
    e_+=I(P_+:Q\mid s_J,B,Y_+).
$$
以下 $Y'$ 可取 $Y_U(t)$ 或 $Y(t)$。写 $\mathcal D=(s_J,B,Y',\mathcal A)$。由[贴着真角的白表比较](../separated/raw-touch.md#记录与结论)及[相对回避 (1)](plate.md#几何)，对任意 $K>0$，
$$
                          I(Y_-:Y_+\mid\mathcal D)\le C_K N^{-K}.
$$
确实 $J\cup A$ 为至多 $k_0+CN^d$ 个格盒的并。即使在极薄长方体的面旁，距一张面小于 $uR$ 的盒外格点在 $Q_{5R}$ 中也只有 $C uR^3$ 个，$1/R\le u\le1$。故该文所用的距离倒数 $s$ 次矩在 $s<1$ 时至多为 $C_s(1+k_0+N^d)$。所有精度合计只付 $N$ 的固定幂，辅助位置的两两端距在 $[gR/2,10R]$ 内，(1) 的回避幂可预选得充分大。

以 $s_J,B$ 为共同条件，$Y',\mathcal A,Y_+,Q$ 只用 $Q_-$ 和新的随机数。另一侧同样。由[两端补读 (6)](../tilt/gaussian.md#从两端已有的磁屏蔽接到全真端)的链式证明，
$$
 \begin{aligned}
 I(P:Q\mid\mathcal D)
    &\le I(P:Q\mid\mathcal D,Y_-)
       +I(Y_-:Q\mid\mathcal D,Y_+)+ I(Y_-:Y_+\mid\mathcal D)\\
    &\le e_-+e_++ C_K N^{-K}.
 \end{aligned}                                                       \tag{4}
$$
只给出 $s_J,B,Y'$ 时，右侧再加 $I(P:\mathcal A\mid s_J,B,Y')$ 即可。取 $Y'=Y_U(t)$ 并用 (3)，得到
$$
     \int_1^2 I(P:Q\mid s_J,B,Y_U(t))\,dt
                         \le e_-+e_++C N^{-\eta/2}.                 \tag{5}
$$

## 回推及真端信息上界

从 $N_0=N$ 开始，递推时每个子区间的宽度比 $g_j=g/8^j$，底表 $B$ 和 $s_J$ 始终不变。若
$$
                  N_j^2\le R^{1/(2(1+2\sigma))},
$$
取 $N_{j+1}\in[N_j^2,2N_j^2)$ 使 $R/N_{j+1}$ 是二幂。故 $R/N_{j+1}\ge N_{j+1}^{2\sigma}$。又 $M+1/g_j\le N_j^\omega$。以该子问题用 (5) 取得的某张表作父问题的辅助表，取使费用不超过平均的参数，计划只在估计中使用，无须把真盒交给父问题。

第一次不能这样选时，$R<N_j^{4(1+2\sigma)}$。在其两侧子区间各用一整层真分隔面的位置，读精度 $u=N_j^{C_1}/\chi_R$ 的白表，取 $C_1>40(1+2\sigma)+4m+10$。所需的两张表精度始终满足上面的限制。此时 $g_jR$ 仍充分大。
按[最薄层估计](../tilt/iterate.md#从最薄的间隙逐层回推)，两项各至多
$$
               C R^2 u^{-1/2}\le C N_j^{-2}.
$$
确实给定 $s_J,B$ 后，外侧 Gibbs 核仍只通过分隔面上的角依赖内侧。对未钉点取新增白表估得的单位方向替换界面值，已钉点保留原角。比较时固定外侧的同一份 $B$ 和钉扎值，只有穿面边的作用量改变，故仍付估计弦长之和的常数倍。取平均时用无条件噪声一阶矩即可。上述比较可先在自由穷竭中作，给定有限位置上的角及逐点噪声后，有限边缘相对其乘积基准的密度由有限能量和高斯核控制。也可直接用全格条件核，给定分隔面后内侧有限体积与外侧独立，改变面值时外侧边缘按相邻边作有界似然重加权。

由此沿 (5) 回推，取 $\eta<1$，得到
$$
  \int_1^2 I(P:Q\mid s_J,B,Y_U(t))\,dt
           \le C\sum_{j\ge0} 2^j N^{-\eta 2^j/2}\le C' N^{-\eta/2}. \tag{6}
$$

先只为证明 (2)，取充分大的 $N\asymp (M+1/g)^{1/\omega}$ 满足 $M+1/g\le N^\omega$。若 $R$ 足够大，能同时满足二幂及 $r\ge N^{2\sigma}$ 要求。将 $Y_U(t)$ 加给外端，用 (6) 和
$$
           I(P:Y_U(t)\mid s_J,B)
                \le I(P:s_U\mid s_J,B)
                \le C(M+N^\rho)^C
$$
即得 (2)。这里第二步仍用[条件信息 (1)](cost.md#结论)。若 $R$ 不够大，则 $R\le C(M+1/g)^C$，直接在 $Q_{aR}$ 边缘删去至多 $C R^2$ 条边。对每份 $s_J,B$，删边后的两侧为乘积，原律相对它的对数密度至多 $C R^2$，故 (2) 仍成立。也可对全格先按穿面边反向重加权，使有限内侧与外侧及其资料独立。

## 把挖去的白表同时放回

回到给定的 $N$。在 $U$ 外用
$$
       S_t=(s_J,B_{U^c},Y_{D\setminus U}(t)).
$$
对 $P,s_U,S_t$，由[条件信息 (1)](cost.md#结论)仍满足[条件信息预算 (A)](../fractal/gain.md#条件信息预算)，此时允许较大的任意固定多项式。对预算中的均值另算。给定 $s_J,B_{U^c}$ 后，新增的白表只用 $s_D$，故由 (2) 缩到间距 $g/4$，
$$
 \begin{aligned}
 J_t&=I(P:s_U\mid S_t)
       \le I(P:s_D\mid s_J,B_{U^c})
       \le C(M+1/g)^{C_2},\\
 J_*&=I(P:s_D\mid s_J,B)
       \le C(M+1/g)^{C_2}.
 \end{aligned}                                                       \tag{7}
$$
用 (2) 时先固定所证的常数，再缩小 (1) 的 $\omega$，使 $C_2\omega<\eta/3$。于是对每个 $t$ 用[磁窗替换 (1)](../fractal/gain.md#条件信息预算)，其中旧逐点白表取 $B_U,Y_U(t)$，
$$
 I(P:\mathcal A\mid s_J,B,Y(t))
          \le I(P:\mathcal B\mid s_J,B,Y(t))
                        + C N^{-\eta}J_t+C_K N^{-K}.
$$
这里 $\mathcal B$ 是最终留下的两位磁窗表。

因 $S_t$ 含同时变化的那一部分，Fisher 积分直接在 $D$ 上做。补回所有候选磁窗并随机排序，取 $V$ 为 $s_J,B$ 及已读磁窗前缀，含独立计划中已用的部分。这些窗和它们的噪声都不随 $t$ 改变。写 $e_z(t)=E|E[s_z\mid P,V,Y(t)]-E[s_z\mid V,Y(t)]|^2$。高斯信息等距给
$$
          \int_1^2 \sum_{z\in D} f_z^2 e_z(t)\,dt
                \le 2\chi_R N^{-m} I(P:s_D\mid V)
                \le 2\chi_R N^{-m} J_*.
$$
第二步用磁窗均可由 $s_D$ 私有生成。按[逐大块均摊](../fractal/fisher.md#按剩余大块均摊)，去掉权重并只取各档试读所需位置，得到
$$
   \int_1^2 I(P:\mathcal B\mid s_J,B,Y(t))\,dt
                 \le C N^{-\eta}J_*+C_K N^{-K}.
$$
因此 (3) 对整张 $Y(t)$ 也成立。最后在 (4) 取 $Y'=Y(t)$，两张辅助表仍用由 (6) 得到的挖空子区间表，便得 (1)，可取 $\nu=\eta/2$。辅助表从未作为额外条件留在结论中。
