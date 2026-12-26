# 四点亏损强迫末端二荷振幅

**研究推导，待复核。** 取三维最近邻零场自由 XY，$\beta_\chi$。记 $G(x)=\langle z_0\bar z_x\rangle$、$K(x)=\langle z_0^2\bar z_x^2\rangle$、$g_R=G(Re_1)$、$b_R=\sqrt{K(Re_1)}$。固定 $3/2<\rho<3$，置
$$
   X_R=\sum_{Q_R}G,\quad Y_R=\sum_{Q_R}K,\quad a_R=X_R/R^3,\qquad
   (A_R,B_R)=
       \left(\max_{r\le R}(r/R)^\rho a_r,\quad
             \max_{r\le R}(r/R)^\rho b_r\right).
$$
两个最大值均只取正整数，也可取二进数，至多相差固定倍数。$a_R$ 是点积的盒平均。本页只用[真实访问的 Wick 误差](../kelvin/tree.md#两路的相遇)及一访与平滑荷比。

## 所有尺度

设 $\mathcal W_k,\mathcal M_k$ 分别为正负各 $k$ 枚磁腿的异号 Wick 配对和、真实矩。每腿乘 $a_R^{-1/2}$，在 $Q_{LR}$ 内允许逐点权重模至多 $R^{-3}$ 的稠密窗或单点，点腿两两相距至少 $\delta R$。则有
$$
     \boxed{\quad
      |\mathcal W_k-\mathcal M_k|
            \le k!\binom k2 C_{\rho,L,\delta}^k R^3 B_R^2 .
      \quad}                                                         \tag{1}
$$
这里没有历史条件，$\delta$ 只约束单点腿，稠密窗完全可以重叠。

记 $H_{uv}(x)=\langle z_u z_v\bar z_x^2\rangle$，$P(y)$ 为普通无限臂从零出发到访 $y$ 的概率。由[三点交换 (2)](../drift/cone.md#小锥和两端)和[平滑一访 (1)](../../embedding/association/residence-power.md#结论)，有
$$
  H_{uv}(x)\le P(x-u)G(x-v)+G(x-u)P(x-v),\qquad
          P(y)\lesssim B_{1\vee |y|_\infty}.                         \tag{2}
$$
有界距离下将常数加大即可。特别
$$
         \sum_{Q_{CR}}P\lesssim_C R^3 B_R,\qquad
         \sum_{Q_{CR}}G\lesssim_C R^3a_R .                            \tag{3}
$$
第一式用内壳 $B_l\le (R/l)^\rho B_R$ 和 $\rho<3$。另外，对 $s\ge R$，
$$
           B_s\lesssim (R/s) B_R,\qquad a_s\lesssim (R/s) a_R .       \tag{4}
$$
后一式由滑动红外，故 $A_s\lesssim(R/s)A_R$，先将最大值分成 $r\le R$ 和 $R<r\le s$。由[平滑荷比的单向界 (2)](../drift/ratio.md#任意前两尺度的单向界)有 $B_s/A_s\lesssim B_R/A_R$，给前式。这里保留 $P$ 乘**实际** $G$ 的分解，若将 (2) 中的 $G$ 一律换成盒平均会在增长停滞段多损失壳数。

对[两次一访的乘积 (3)](../kelvin/tree.md#两路的相遇)逐项应用 (2)。在 $|x|_\infty\le(2L+2)R$，每枚稠密腿或距 $x$ 至少 $\delta R/3$ 的点腿，带 $P$ 付 $C B_R$，带 $G$ 付 $C a_R$。这是 (3) 和位置比较。至多一枚点腿例外，把 $x$ 在最后求和按 (3) 收取同一费用再乘 $R^3$。故四腿相遇部分在乘入场单位前至多为 $C R^3 a_R^2 B_R^2$。外侧二进壳 $|x|_\infty\asymp s$ 用 (4) 各腿多省 $R/s$，与体积比相乘后可和。其它普通边各付 $C a_R$。除去所有腿的单位便得 (1)。

## 真二荷及面窗

若在某个 $R$ 有 $X_l/X_R\le C_0(l/R)^{1+\eta}$ 于全部 $l\le R$，$0<\eta\le1/2$，取 $\rho>3-\eta$。由[两向纪录传递 (1)](../winding/record.md#两方向的纪录传递)知 $B_R\lesssim b_R$，于是
$$
         \left|1-\frac{\mathbb E|\sum_{Q_R}z_x|^4}
                         {2(\mathbb E|\sum_{Q_R}z_x|^2)^2}\right|
                         \le C R^3 b_R^2 .                            \tag{5}
$$
考虑将 (1) 用于任意有限张平面上的窗，每腿用 $R^{-2}$ 计数、密度有界。这时不能将 $P$ 在每一张面上分别积分后要求统一上界。可直接用[两路相遇](../kelvin/tree.md#两路的相遇)的平均式。对面窗 $f$，记
$$
    U_f(x)=R^{-2}\sum_{i\in Q_{LR}\cap\Pi} |f_i|P(x-i).
$$
对任意格点取整的固定平面，这里按面窗采样且每个半径 $l\ge1$ 小球的权重总量至多 $C(l/R)^2$。设 $t$ 是 $x$ 到该面的垂直距离，则
$$
           U_f(x)\lesssim B_R
                    \left(\frac R{1+t}\right)^{\rho-2}
                       \quad(0\le t\le C R,\ \rho>2).
$$
因此 $(1/R^3)\sum_{Q_{C R}}U_f(x)^2\lesssim B_R^2$ 在 $\rho<5/2$ 时成立。普通 $G$ 有 $2-\eta$ 的面内可积上界。故在可取 $2<\rho<5/2$ 使 $B_R\lesssim b_R$ 的更强二荷历史下，对全由面窗与体窗组成的 Wick 误差，(1) 仍可用 $b_R$ 代替 $B_R$。只有上述普通历史时，(5) 及全体积版本不受此限制。

只有普通历史时，面窗与体窗仍有某个 $\zeta>0$ 的界 $C_k(R^3 b_R^2)^\zeta$。确实令 $\iota=R^3 b_R^2$，只考虑 $\iota<1$。在各腿位置两两相距至少 $\delta R$ 的部分，先按 (1) 的证明只保留相遇的四腿间距，普通边全部按行和积分。相遇四腿中至多一枚点腿近于 $\delta R/3$，其余三枚点腿每枚费用至多多出 $\delta^{-3}$，所以可付 $C_k\delta^{-9}\iota$。在余下部分，一对碰撞若直接配对用核的面内可积性，行和至多 $C(\delta+R^{-1})^\eta$。若非直接配对，先积各自伙伴，用行和一致界后付两枚位置靠近的体积。由 Wick 支配，此处合计至多 $C_k(\delta+R^{-1})^\eta$。取 $\delta=\iota^{1/12}$ 即可，因为 $b_R\gtrsim R^{-\rho}$，故 $\delta\gtrsim R^{-1}$。

## 对数密度

由[非高斯且一直回看的纪录 (1)](record.md)，有固定 $c,\epsilon>0$ 及一组下密度至少 $c$ 的二进指标 $j$，使 $R=2^j$ 有
$$
               R^3 K(Re_1)\ge\epsilon,\qquad
                     B_R\lesssim b_R .                              \tag{6}
$$
取 $\rho$ 充分接近三即可。特别 $Y_R\gtrsim\log R$ 对所有大 $R$ 成立，因为每个这样的二进壳在 $R/2\le |x|_1\le R$ 上至少贡献固定量。还可不用 (5) 而由全尺度 (1) 及[普通非高斯频率](../../non-gaussianity/selection/density.md)求和，利用
$$
       \sum_{j=0}^n 2^{3j}B_{2^j}^2\lesssim_\rho
       \sum_{j=0}^n 2^{3j}b_{2^j}^2\lesssim Y_{2^n}.
$$
第一步把最大值放大为和，因 $2\rho>3$ 为几何卷积。(6) 另给出真实末尺度、非高斯性和面内可积性的同时保证。
