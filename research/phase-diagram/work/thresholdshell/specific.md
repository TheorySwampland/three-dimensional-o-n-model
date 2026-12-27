# 有序相近邻能量相关的六次幂上界

研究推导，待复核。三维最近邻铁磁球面，固定有限 $N\ge2$，$\beta$ 在有序集内的紧区间 $J$。取实际正向格边 $E_v(x)=s_x\cdot s_{x+\mathbf e_v}$，$h=R^{-2}$ 沿纵轴 $T$，$h=0$ 用沿 $T$ 选向的纯态。置
$$
 K_h(x)=\operatorname{Cov}_h(E_v(0),E_w(x)),\qquad
                   S_h(q)=\sum_x e^{\mathrm i q\cdot x}K_h(x).
$$
方向 $v,w$ 任意。以下 $K$ 表示能量交矩。星号允许任给小幂 $R^\epsilon$。

## 结论

任意 $\epsilon>0$，在小场 $h\ge0$ 一致有
$$
 \boxed{\qquad
              |K_h(x)|\le C_\epsilon (1+|x|)^{-6+\epsilon}.
       \qquad}                                                      \tag{1}
$$
特别整个零场能量相关有绝对收敛的二阶空间矩，未假设异向能量的相关符号。还有全频率一致的展开
$$
 \boxed{\quad
        S_h(q)=S_0(q)+h S'_0(q)+O_*(R^{-3}),\qquad
        \partial_h S_h(q)=S'_0(q)+O_*(R^{-1})
         \quad}                                                     \tag{2}
$$
其中 $S'_0$ 是零场右导数。这里用 $h>0$ 的齐次场导数，不能仅用真实温度方向的能量和求导代替。

## 一份能量的纵向附加腿

采用[两份能量](twin.md)的表和有限体归一化。写 $\partial=h\partial_h$。本页无额外的非齐次场微分，只取任意两枚相反动量的能量。分组时若一份表 $\mathcal A$ 含一枚 $U_v(q)$、若干 $X_{n_i}$，并加一枚任意格频率的单腿 $S$，非零时单腿只能是抵消 $q$ 的纵向波。则
$$
 \begin{array}{ll}
   |P_{U_v(q)}|\lesssim_*1,\quad |\partial P_{U_v(q)}|\lesssim_*R^{-1},
                      &\mathcal A\text{ 只有一枚能量},\\
   |P_{\mathcal A}|+|\partial P_{\mathcal A}|
        \lesssim_* R^{-1}+R^{-1/2}\sum_i n_i^{-1/2},
                      &\mathcal A\text{ 还含频带}.
 \end{array}                                                       \tag{3}
$$
第一行是[单腿公式 (5)、(6)](symbol.md#沿固定频率变场)。第二行先看未取 $\partial$ 的量。用[不限频率的频带 (3)](unrestricted.md#一枚小频带的费用)在 $\sigma=1/2$ 时增加一枚纵腿，相应 $C$ 的一阶场微分除以 $h\sqrt V$ 即给所需幂次。还要算显式均值微分中删去一枚 $X_n$ 的费用。此时 $a$ 的导数恰为 $h Q_T(q)$ 乘纵向单腿，故除以 $h\sqrt V$ 后乘子至多
$C_* R^{-1/2}n^{-1/2}$，用[全频率纵向界](symbol.md#沿固定频率变场)。缩短的表仍有一份能量，按频带数归纳即得上界。

说明 $\partial$ 保留第二行的原因。在同一格频率、各频带标号固定下，使 $h$ 在 $[h/2,h]$ 内变化。上界仍成立，$n_i\le R$ 在所需方向保持。对参数 $h'/h$ 的任意固定阶导数都有 $R^{C}$ 的粗界，$C$ 可与该微分阶数无关。确实有限盒 $P$ 及其中的显式均值在以 $h'$ 为中心、半径固定小倍 $h$ 的复圆盘上只须控制固定张表的矩，按[实轴插值与体量规则](../thermal/motion.md#体量与插值规则)有多项式界。用单侧高阶插值即可。表 (3) 首行从体量传回有限盒的误差同样任意小。归一化中的 $V$ 在求 $\partial$ 时始终固定。

## 大块的额外增益

给两枚能量的表 $\mathcal I$ 加 $H_l^\circ$，$l\asymp R^{1-\gamma}$，$\gamma$ 充分小。考虑[大块分组](../thermal/velocity.md#取出一份大块)后对整个式子取一次 $\partial$，也就是一枚零动量纵波。$X_n$ 的显式中心在齐次场上由 $A_n(0)=0$ 自动消掉。$H_l^\circ$ 的两枚单腿在同组时，$Q_{\mathcal I}$ 的这一阶场微分至多 $O_*(R^{-1})$，由[双能量表 (1)、(2)](twin.md#提升指数)取 $b_0$ 任意接近二。两枚单腿分开、两能量在同组时，同样由两份 $P$ 的 $R^{-3/2}$ 和 $R^{1/2}$ 给 $O_*(R^{-1})$。这里增加的腿的频率至多 $2/l$，预先使 $\gamma$ 落在该页允许的范围。

若每组各有一枚能量，对乘积用 (3)。两组都无频带时，恰有一份被微分，故能用第一行较小的界。只要一组有频带，无论导数落在哪组都可使用第二行。于是对 $d=|\mathcal I|$，
$$
  \left|\partial\left[V^{-(d+1)/2}
          \kappa(\mathcal I,H_l^\circ)\right]\right|
       \lesssim_* R^{3/2}l^{-3}
                     \left(R^{-1}+R^{-1/2}\sum_{i\in\mathcal I} n_i^{-1/2}\right).
                                                                    \tag{4}
$$
下标和只取频带。将大块乘子换为 $D_l$ 同样成立，$l\ge R^{1-\gamma}/2$、$l\le R$ 均可。特别表内已有一个大频带时，取出该枚，(4) 除以 $\sqrt l$ 给
$$
       R^{-d_r}|\partial F_{\mathcal I}|
          \lesssim_* R^{-3+4\gamma}
                  \left(1+\sum_i\sqrt{R/n_i}\right)
                          \quad(\max n_i\ge R^{1-\gamma}).            \tag{5}
$$

## 纵波传回较小标号

对两枚能量的表取 $(\mathcal V F_{\mathcal I})_1$，场腿是零动量纵波。均值方向微分的显式频带导数以及它的一阶常场变化全部为零。于是由 (4) 和[场微分递推 (6)](../thermal/velocity.md#场微分与下一阶)
$$
 \begin{aligned}
 R^{-d_r}|(\mathcal V F_{\mathcal I})_1|
    \lesssim_*{}& R^{-3+4\gamma}\left(1+\sum_i\sqrt{R/n_i}\right)\\
       &+ R^{-1/2}\sum_{n<l}\sqrt n\,
                   R^{-d_{r+1}}|\partial F_{\mathcal I,X_n}|.
 \end{aligned}                                                       \tag{6}
$$
此处 $1$ 代表场微分作用在 $\mathcal V F$ 的全部显式场依赖上。$h$ 作为 $\mathcal V$ 的外系数保持固定，场腿微分在 $F_{\mathcal I}$ 上的值正是 $\partial F_{\mathcal I}$。因此左边除以 $M$ 后是对 $R^{-d_r}\partial F_{\mathcal I}$ 施加
$$
                  \partial-d_r/2-1+h Q_T(0)/M
$$
后取模。

对 $r\ge3$，传播因子至多 $C(s/R)^{d_r+2}$，指数至少为 $7/2$。由 (5)、(6) 得
$$
       R^{-d_r}|\partial F_{\mathcal I}|
          \lesssim_* R^{-3}+R^{-5/2}\sum_i n_i^{-1/2},
                                      \qquad r\ge3.                  \tag{7}
$$
详细地，首项先从[双能量 (1)](twin.md#结论)给的 $R^{-2}$ 开始，第二项固定为 $R^{-5/2}\sum_i n_i^{-1/2}$，允许另有任意小幂。新标号的 $n^{-1/2}$ 在 (6) 合计只付 $R^{-3}(1+\log R)$，原有各项都乘 $O(R^{-\gamma/2})$。故首项指数每次可增 $\gamma/3$ 至 $3-5\gamma$，传回时分别积分两项即可。起点由 (5) 给出，$\gamma$ 在给定损失后取充分小。代入 $r=2$ 的 (6)，此时不含已有频带，得到
$$
             |(\partial-1)\partial S_h(q)|\lesssim_* R^{-3}.
                                                                    \tag{8}
$$
这里还用到 $h Q_T(0)/M=O(R^{-1})$ 和 $\partial S_h=O_*(R^{-2})$。两枚能量的顺序可按 Fourier 符号交换。式 (8) 除以 $h$ 后对 $\log h$ 一致可积，给出 (2)，零场值由[能量谱的撤场](../thermal/kernel.md#结论)识别。

## 由两次场值消去一次项

定义 $J_R(q)=2S_{h/2}(q)-S_h(q)$。由 (2)，$\|J_R-S_0\|_\infty\lesssim_* R^{-3}$。在固定起点倍增 $R$，两级 $J$ 之差因此有 $R^{-3+\epsilon}$ 的一致界。对任意固定阶 $a$，其频率导数至多 $C_{a,\epsilon} R^{a-3+\epsilon}$。确实在缩放频率上有[体量插值](../thermal/motion.md#体量与插值规则)所需的粗界，同一稍大紧区间中用足够高阶即可。逐层相加得 $S_0$ 有 $C^{2,1-\epsilon}$ 正则性。具体地，比较相距 $t$ 的两个二阶导数，在 $R\le1/t$ 用三阶导数乘 $t$，其余用二阶导数自身。

同一论证对 $h^{-1}(S_h-S_{h/2})$ 给 $S'_0$ 的 $C^{0,1-\epsilon}$ 界，故由 (2) 及 $J_R$ 的级差，
$$
 \left\|\nabla_q^3 S_h\right\|_\infty\lesssim_*1 .
$$
为明确最后一步，$J_R$ 本身的三阶导数在有限倍增和内至多 $O_*(1)$；$h^{-1}(S_h-S_{h/2})$ 在有限倍增和内三阶导数至多 $O_*(R^2)$。用 $S_h=J_R+2(S_h-S_{h/2})$，任意 $R$ 均可将起点取在固定紧范围。取 $r=1+|x|$。若 $r\ge R$，该三阶界在去高阶平均的 Fourier 积分中给 $r^{-6+\epsilon}$。若 $r<R$，为免损失依赖 $R$ 的小幂，直接在 (2) 中取 $S_0$ 的二次 Taylor 多项式及 $hS'_0$ 的常数，频率余量由
$$
        C_\epsilon\big(|q|^{3-\epsilon}
                   + R^{-2}|q|^{1-\epsilon}+R^{-3+\epsilon}\big)
$$
控制。零场只用首项。

具体在距原点 $r$ 的位置沿三个格轴作[高阶反射平均](absolute.md#两端的绝对估计)，宽度为 $s=\lfloor r^{1-\theta}\rfloor$。差分所需的间隙用分开两处的一根格轴及切向谱锥。给低次多项式加等于一的原点光滑频率截断后，其逆变换给任意幂尾。平滑后的余量积分在 $r<R$ 至多 $C_\epsilon s^{-6+\epsilon}$，在 $r\ge R$ 至多 $C_\epsilon R^\epsilon s^{-6}$。去平均代价由固定充分高阶差分做到 $O(r^{-8})$。预先缩小损失即得 (1)。后一个论证对所有 $r\ge R$ 均成立。
