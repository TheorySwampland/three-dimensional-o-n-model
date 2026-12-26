# 特殊共形累积量变分的正阶光滑增益

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的伸缩协变磁场，二点无接触、$\delta_{ab}|x-y|^{-2\Delta}$、$1/2<\Delta<3/2$。不用柱曲率。以
$$
      s=3/2-\Delta,\qquad
      \mathcal H_\sigma=\dot H^{-\sigma}(\mathbb R^3;\mathbb R^2),
      \qquad\mathcal H=\mathcal H_s
$$
记有号窗空间，$\mathcal H$ 带真实协方差常数。记 $B_n=\mathcal D_{K_e}U_n$，即[特殊共形速度](covariant.md)下联合累积量的一次变分，$|e|=1$。对每个固定 $n$，有 $\eta_n>0$ 使任意半径 $R$ 的同一球内的光滑紧支窗都满足
$$
          \boxed{\quad
               |B_n(f_1,\ldots,f_n)|
               \le C_n R^{1-n\eta_n}
                      \prod_i\|f_i\|_{\mathcal H_{s+\eta_n}} .
                \quad}                                              \tag{1}
$$
特别地，[真实二点单位球上的共同弱紧性](compact.md)对固定阶 $B_n$ 不再需要柱曲率或分离区域的联合密度。这里没有控制 $\eta_n$ 和 $C_n$ 随 $n$ 的变化。

## 分开的两枚窗

由[同轴变形 (2)](word.md#特殊共形速度)，真协方差范数下已有局部上界 $C_n R\prod_i\|f_i\|_{\mathcal H}$。只须处理 $n\ge2$。先取球心为零，所有窗支在半径不超过固定常数的球中，且 $\|f_i\|_{\mathcal H}\le1$。取 $0<\tau<\min(s,1-s)$，
$$
                          \epsilon=\|f_1\|_{\mathcal H_{s+\tau}} .
$$
若有两枚窗相距至少 $0<d\le1$，则存在 $\alpha>0$ 只依赖 $n,\Delta,\tau$，使
$$
         |B_n(f_1,\ldots,f_n)|\le C_n (\epsilon d^{-\tau})^\alpha .  \tag{2}
$$

先证把 $B_n$ 换成 $U_n$ 的版本。用[分离区域余项 (1)](distance.md)，频层半径小于 $\lambda d$ 的贡献合计至多 $C\lambda^{a_n}$。其余部分，第一槽的频层真协方差范数二阶和开根至多 $C(\lambda d)^{-\tau}\epsilon$，用[绝对求和 (5)](gap.md#选频率差)即得同一上界。优化 $\lambda\le1$ 得所需小量。这里第一槽不必是有间距的两枚窗之一。

沿[单轴分解](covariant.md#减去相似速度)中的每一变形，实小参数下的推前同时在 $\mathcal H$ 和 $\mathcal H_{s+\tau}$ 上一致有界，正间距仍有原间距的固定倍数。故上述小量在实小区间仍成立。由[同轴磁矩 (1)](word.md)，二阶导数一致有界，取一阶差商，所求零点导数至多支付把小量开平方。场权项逐槽乘固定光滑函数，在两个空间上都连续且不扩大支撑。缩小 $\alpha$ 得到 (2)。

## 任意支撑位置

取步长 $0<h<1/10$ 的光滑紧支单位分割 $\psi_\beta$，各片为固定形状的缩放和格平移。对每一槽有
$$
                      \sum_\beta\|\psi_\beta f_i\|_{\mathcal H}^2
                                                   \le C.          \tag{3}
$$
事实上在对偶的 $\dot H^s$ 中，每对点至多有固定个非零的分片差，故由[差分平方积分和局部乘法界](covariant.md#实变形的二点范数)有
$$
          \left\|\sum_\beta \psi_\beta v_\beta\right\|_{\dot H^s}^2
                  \le C\sum_\beta\|\psi_\beta v_\beta\|_{\dot H^s}^2
                  \le C'\sum_\beta\|v_\beta\|_{\dot H^s}^2 .
$$
对偶即证 (3)，常数与 $h$ 无关。

若所有分片中心两两相距至多 $C_0 h$，则全部支撑在半径 $C h$ 的球内，故该项按真二点范数的局部上界额外给一个因子 $h$。固定每个中心相对于首中心的网格偏移，按首中心求和，对两个槽用 (3) 和 Cauchy，其余用上确界。这样的偏移选择数一致有界，合计为 $O_n(h)$。

取 $C_0$ 足够大，其余项都含相距至少 $h$ 的两枚窗。第一槽的 $\mathcal H_{s+\tau}$ 范数在乘上该片后仍至多 $C\epsilon$，各槽真二点范数仍有界。用 (2) 第一行，至多对 $C h^{-3n}$ 项求和。故对 $\epsilon\le1$ 有
$$
          |B_n(f_1,\ldots,f_n)|
                   \le C_n\big[h+h^{-3n}(\epsilon h^{-\tau})^\alpha
                                      \big].
$$
令 $h$ 为 $\epsilon$ 的充分小固定正次幂，即有 $|B_n|\le C_n\epsilon^\delta$，其中 $0<\delta<1$。

## 推广到较弱的 Sobolev 范数

对非单位范数的输入，所得一槽改进写为
$$
     |B_n(f_1,\ldots,f_n)|
               \le C_n
              \|f_1\|_{\mathcal H}^{1-\delta}
              \|f_1\|_{\mathcal H_{s+\tau}}^\delta
                       \prod_{i>1}\|f_i\|_{\mathcal H}.              \tag{4}
$$
第一槽可换成任意一槽。取固定光滑紧支 $\chi$ 在整个单位球上为一，逐槽按 $\chi P_j f_i$ 展开。置 $0<\eta<\delta\tau/n$。由两个齐次空间的乘子界，
$$
 \begin{aligned}
       \|\chi P_j f_i\|_{\mathcal H}
                           &\le C 2^{\eta j}\|P_j f_i\|_{\mathcal H_{s+\eta}},\\
       \|\chi P_j f_i\|_{\mathcal H_{s+\tau}}
                           &\le C 2^{(\eta-\tau)j}\|P_j f_i\|_{\mathcal H_{s+\eta}} .
 \end{aligned}
$$
对最高的正频率编号 $j_*=\max(0,j_1,\dots,j_n)$ 用 (4)，若无正编号直接用普通上界。得到各槽 $\mathcal H_{s+\eta}$ 范数之积乘
$$
             C_n\,2^{\eta\sum_i j_i-\delta\tau j_*}.
$$
该系数在全部编号上可和，逐槽的负编号给几何级数，正编号总和至多 $n j_*$。故有单位球上 (1)。缩放窗密度为 $R^{\Delta-3}f(\cdot/R)$ 时，$\mathcal H_{s+\eta}$ 范数乘 $R^\eta$，共形变分因子为 $R$。平移附加的相似速度变分为零，由此得到一般的 (1)。

在固定支撑上，$\mathcal H$ 有界的弱收敛列在 $\mathcal H_{s+\eta}$ 强收敛。高频直接有尾部增益，低频及中频按[固定环带及小频率](distance.md#固定正距的紧性)控制。故有共同弱连续性。特别对任意强收敛到恒等的有限秩正交投影，按[有限维逼近](compact.md)的子列论证，变分可在真协方差单位球上一致逼近。还未推出该变分为零。
