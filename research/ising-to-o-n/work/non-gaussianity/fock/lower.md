# 四分量真实二次势的高磁阶至少为参考预解式

**研究推导，待复核。** 用[逐桥换权 (5)](carry.md#正剂量下的高磁阶下界)的四分量三维零场最近邻模型，在偶周期磁化率端点先取原温度周期热力学极限。假设 W，取 $3/2<\rho<2$ 二荷纪录的共同子列，不要求排除纯接触子列。以下把逐桥一次标记改成任意有界正权，代价是末图的真空对数误差从常数增至严格次线性。

## 结论

取 $f,v\ge0$ 光滑紧支，$G(f,f)=1$，$X(f)$ 与 $tV$ 如[三阶响应](cubic.md)。在[无色配分](pressure.md)的小剂量区间内取固定 $t>0$，再要求 $\alpha t\|\sqrt vG\sqrt v\|<1$。则
$$
 \boxed{\begin{aligned}
  \liminf_R\langle X(f)^2\rangle_t
   &\ge\liminf_{k\to\infty}\liminf_R
       \left(\frac{\langle X(f)^{2k}\rangle_t}{(2k-1)!!}\right)^{1/k}\\
   &\ge \langle f,G(I-\alpha t vG)^{-1} f\rangle .
 \end{aligned}}                                                     \tag{1}
$$
第一行用[磁根乘积](quartic.md#为什么四阶误差必须为零)逐系数比较。这里只给下界。

## 局部大圈

写 $d=3-\rho$。在零场 $k$ 条同窗普通桥 $\Pi_k$ 上乘 $\prod_{i=1}^k h(L_i(v))$ 再归一，$h$ 连续且 $1\le h\le M$。记 $\mathbb E_*$ 包含在桥后平方半径表 $q_k$ 按零势再抽真空圈。用 $\ell_\gamma(Q)$ 表该圈在定标盒 $Q$ 中的时间除以 $R^3 b_R$，不乘窗。对边长 $0<r\le1$ 的盒 $Q$，
$$
      \limsup_R\mathbb E_*
           \sum_{\ell_\gamma(Q)>s}\ell_\gamma(Q)^4
                  \le C_M^k r^{4d} e^{-c s/r^d}\quad(s>0).          \tag{2}
$$
确实先付 $M^k$ 去掉桥权，归一常数下极限至少一。在末图将真空圈公平分到两平面，只保留第一平面的一圈求和再乘二。按[振幅边缘](cubic.md#末图中心量)，这等于在原图给第一平面真空读数乘第二平面的条件磁矩权。此权的二阶矩上极限至多 $(4k-1)!!/((2k-1)!!)^2\le C^k$，用 Jensen 及 W。原图四次和的四阶范数上极限至多 $C r^{4d}$，由[高次和 (1)](../nullcone/wide.md#高次和)。原图任一圈在该盒中达到 $s$ 的概率上极限至多 $C e^{-c s/r^d}$，由[局部指数尾 (8)](../nullcone/wide.md#不加两窗的高次尾)，该处 $\Phi(r)\lesssim r^d$。具体可先用支在固定倍盒内的光滑上包络及共同编号收敛，再在极限律用指数尾。三项 Hölder 即得 (2)。这里对每个 $k,r,s$ 先取格距极限。

## 先付远对再缩小盒子

记 $\ell_\gamma=L_\gamma(v)$，$D_r$ 是 $\sum_\gamma\ell_\gamma^2$ 中只保留两位置距离至少 $r$ 的部分。则
$$
        \limsup_R\mathbb E_* D_r\lesssim r^{2d-3},\qquad
        \lim_R\mathbb E_*[S_2-A(1)]=0 .                             \tag{3}
$$
两式分别用[追加公式 (1)](carry.md#可用的末图读数)的分离二点和 $\Delta$，以及[无权乘积律](../saturation/zero.md#宽纪录)。有界连续桥权可先在紧化坐标 $e^{-L_i(v)}$ 上用多项式逼近，远尾用时间矩和该文 (3) 的 $p>1$ 界。距离截断可用互离窗积按非负包络，第一式只需上界，原图按 $K(x-y)\lesssim |x-y|^{-2\rho}$ 二进求和。常数均与 $k$ 无关。

取 $r_0\asymp k^{-1/d}$，令 $\mathcal R(u)=u^2/2-\log\cosh u$。有
$$
       \limsup_R\mathbb E_* \sum_\gamma\mathcal R(t\ell_\gamma)
                            \lesssim_{M,t} k^{(3-2d)/d}=o(k).       \tag{4}
$$
对每枚圈按四个独立的位置计量 $\ell_\gamma^4$，乘 $\mathcal R(t\ell_\gamma)/\ell_\gamma^4\lesssim_t \min(1,\ell_\gamma^{-2})$，零量略去。直径至少 $r_0$ 时留一对远点，另两点的量与分母抵消，费用为 $C_t D_{r_0}$。其余按直径 $[r,2r)$ 分档，$r$ 逐次减半。每档用 $O(r^{-3})$ 个固定倍 $r$ 盒覆盖，重叠有界。若该圈在该盒的量不超过 $C_1 k r^d$，则留直径两点，另两点付 $C k^2 r^{2d}$，故这一档合计至多 $C k^2 r^{2d}D_r$。若超过，在每盒用 (2)，$C_1$ 取足以吸收 $C_M^k$。由 (3) 每档总费用上极限至多 $C k^2 r^{4d-3}$。可先只计有限档，再送最小直径到零。确实对其余直径小于 $\epsilon$ 的四点，直接用 $O(\epsilon^{-3})$ 个盒的四次和，按 (2) 证明中不带尾事件的界为 $C_M^k\epsilon^{4d-3}$，固定 $k$ 时趋零，包括重合。于是合计费用为
$r_0^{2d-3}+k^2 r_0^{4d-3}\lesssim k^{(3-2d)/d}$，严格次线性正用 $d>1$。

## 取到最优权

按[桥后的真空配分](cubic.md#两次吸收正部)，直接对每份末图作对数 Jensen，得
$$
        \mathbb E_* \log R_t
         \ge \tfrac12 t^2\mathbb E_*[S_2-A(1)]
                    -\mathbb E_*\sum_\gamma\mathcal R(t\ell_\gamma)-Ct^4 .
$$
由 (3)、(4)，除以 $k$ 后先送格距再送 $k$ 的下极限非负。按[逐桥换权](carry.md#正剂量下的高磁阶下界)的最后一步再对开桥作对数 Jensen，(1) 中间项至少为
$$
               \nu(h)\exp\{\nu(h[tL(v)-\log h])/\nu(h)\},
$$
$\nu$ 为参考单桥概率。取 $h(u)=\min(M,e^{tu})$，指数非负，送 $M\to\infty$ 即得 $\nu(e^{tL(v)})$。由[参考时间矩](../saturation/zero.md#宽纪录)及非负级数，它恰为 (1) 的右端。

## 两色磁矩和任意固定阶

设 $Y(f)$ 为第二平面的一根磁轴，规范同 $X(f)$。取非负整数 $i,j$，$k=i+j\to\infty$，$i/k\to\lambda$，记 $m_\pm=\nu(e^{\pm t L(v)})$。则
$$
 \liminf_{k\to\infty}\liminf_R
    \left(\frac{\langle X(f)^{2i}Y(f)^{2j}\rangle_t}
                        {(2i-1)!!(2j-1)!!}\right)^{1/k}
                  \ge m_+^\lambda m_-^{1-\lambda}.
$$
零次双阶乘因子取一。确实两个颜色的腿各自配对，桥权前 $i$ 条取上节的正向截断，后 $j$ 条取 $h_-(u)=\max(1,M e^{-tu})$。(2) 只用两种权的共同上界，(3) 允许各条不同，故两次 Jensen 保留。负向的指数校正里，去掉确定的 $\log M$ 后，剩余误差的绝对值至多
$\nu[tL(v)\mathbf1_{t L(v)>\log M}]/\nu(e^{-tL(v)})$，趋零。

另外，(1) 左端可换成任意固定 $i\ge1$ 的
$\liminf_R(\langle X(f)^{2i}\rangle_t/(2i-1)!!)^{1/i}$。确实[磁根乘积](quartic.md#为什么四阶误差必须为零)的每一有限截断都由 Newton 不等式给出阶乘乘系数的对数凹性，放开截断仍成立。常数项一，故其 $i$ 次根随 $i$ 不增。此步只对优待的第一平面使用。

因此在优待平面磁窗的任何极限律中，令 $s$ 为磁源平方的一半，磁配分可写成
$$
                 e^{a s}\prod_j(1+\lambda_j s),
       \qquad a\ge m_+,\quad \lambda_j\ge0,\quad \sum_j\lambda_j<\infty .
$$
确实[短表](../frame/sector.md#短表)给二阶矩上界。将有限图的根参数降序排列，取各参数和总和的共同极限。尾段对数在紧集上只差线性项至多常数乘尾段最大参数与总和之积，得所写分解及紧集收敛。由每阶下界，正实轴上配分至少为 $e^{m_+s}$。各 $\log(1+\lambda_js)/s$ 受 $\lambda_j$ 支配，送 $s\to+\infty$ 即得 $a\ge m_+$。此结论没有将剩余乘积单独解释为概率配分。
