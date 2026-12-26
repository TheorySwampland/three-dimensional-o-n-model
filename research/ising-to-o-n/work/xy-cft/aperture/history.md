# 全尺度二荷增长下的齐次场

**条件推导，待复核。** 三维最近邻铁磁 XY 在磁化率端点 $\beta_\chi$。零场全格自由态记
$$
 g_r=a_r^2=\langle z_0\bar z_{re_1}\rangle_0,\qquad
 b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle_0,\qquad
 d_r=b_r/g_r,\qquad
 Y_r=\sum_{x\in Q_r}\langle z_0^2\bar z_x^2\rangle_0.
$$
设有 $\epsilon>0$ 使
$$
                    Y_t/Y_s\lesssim(t/s)^\epsilon
                        \qquad(1\le t\le s).                         \tag{1}
$$
令 $h_s=(s^3a_s)^{-1}$，全格齐次正场下写 $M(h)=\langle\cos\theta_0\rangle_h$，$U(h)=\langle\cos2\theta_0\rangle_h$。则
$$
       \boxed{\qquad M(h_s)\asymp a_s,\qquad U(h_s)\asymp b_s.\qquad} \tag{2}
$$
还可由同一假设得到[整层定标](../arm/calibrate.md)的全正边界式。这些结论均不要求格距极限存在。

## 只用两核的比值

缩小 $\epsilon$ 使 $0<\epsilon<1$，取 $p=(3-\epsilon)/2$。由[两方向的纪录传递 (2)–(4)](../winding/record.md)，
$Y_s\asymp s^3b_s^2$，$X_s=\sum_{x\in Q_s}\langle z_0\bar z_x\rangle_0\asymp s^3g_s$ 且 $X_t/X_s\lesssim(t/s)^{3-p}$。每个半径的方差归一磁四阶差有正下界，由普通 Wick 的矩上界，所有弱聚点都非高斯。用[普通增长历史 (2) 及严格上幂判据](../pole/history.md)，得某个 $\gamma>0$ 满足
$$
 \frac{b_t}{b_s}\lesssim(s/t)^p,\quad
 \frac{s}{t}\lesssim\frac{g_t}{g_s}\lesssim(s/t)^p,\qquad
 c\,t/s\le\frac{d_s}{d_t}\lesssim(t/s)^\gamma
                         \qquad(1\le t\le s).                       \tag{3}
$$
普通核的左界只需[单点预测 (6)](../../continuity/prediction.md)。以下反复用到
$$
   \sum_{j\ge0:\,2^j\le s} (2^j)^3\big(g_{2^j}^2/g_s^2+
                         b_{2^j}^2/b_s^2\big)\lesssim s^3,         \tag{4}
$$
由 $2p<3$。所有固定倍率的比较允许常数依赖倍率。

对小磁化 $m$ 取 $s=s(m)=\max\{l:m\le\epsilon_0a_l\}$，$\epsilon_0$ 充分小且固定。由 (3)，$m\asymp a_s$，$s(m')/s(m)\lesssim(m/m')^2$ 于 $0<m'\le m$。此时
$$
                     U(h)\asymp m^2d_s\asymp b_s
                          \qquad(m=M(h)).                           \tag{5}
$$
说明[整层定标](../arm/calibrate.md)中如何替代全格距输入。

* 每个二进尺度都是[分离三点下界](../../embedding/association/harmonic-bridge.md)的合格壳，由 $p<3/2$。平面的普通行和至多 $Cr^2g_r$，因 $p<2$。两项正是[局部裂腿](../amplitude/split.md)及整层定标下界的尺度输入。在定标中让两个点距离为 $As$，用 $g_{As}/g_s\lesssim A^{-1}$ 选定大 $A$。
* [弱磁化层](../amplitude/layer.md)和[一枚真实场腿](../amplitude/planar.md)中取 $p<\rho<2$，再取足够大的偶数 $k$ 使 $k(2-\rho)>2$。分格误差按 $L^{2-k(2-\rho)}$ 吸收。短偶极下界用 (3) 中普通核的一致下降。三维版可用完全相同的 $\rho$，再增大 $k$。这给 (5) 的上界，六面取和、撤场及固定倍率换位也都保留，故同一证明适用于全正边界。
* [整层净荷 (1)](../pressure/net.md)的局部输入由上述界及 (3) 满足，每枚额外净荷保留 $d_s/d_t$。在[奇数切口](../pressure/visit.md)和[单端局部矩](../antibubble/tensor.md)中相同的细分给出时间单位 $\Gamma_t=t^3 b_t$。无需调用关于时间下尾的结论。

## 横向行和

写 $\lambda=hm$，$q=\lambda s^3$，$U=U(h)$，
$$
 K_{xy}=\langle\sin\theta_x\sin\theta_y\rangle_h,\qquad
 P_{xy}=\langle\sin2\theta_x\sin\theta_y\rangle_h,\qquad
 L_{xy}=\langle\sin2\theta_x\sin2\theta_y\rangle_h .
$$
当 $q\le1$ 时仍有
$$
                  \lambda\sum_y L_{0y}\lesssim U^2 .              \tag{6}
$$
沿用[横向行和](../pulse/bound.md)的有限偶周期盒证明，先固定 $h,s$ 送体积。这里列出各步用 (3)–(5) 代入的参数，特别区分 $d$ 的相对下降与 $g,b$ 各自的上幂。

* [实路总时间的分数阶矩 (8)](../conductance/duration.md)中，$d_s/d_l\lesssim(l/s)^\gamma$，$b_l/U\lesssim(s/l)^p$，故可取 $0<\zeta<\gamma/p$ 和 $\zeta/\gamma<\omega<1/p$。局部矩用上一节，磁化及二点损失是有限图估计。
* [单端交换 (2)–(3)](../pulse/exchange.md)中的一远端界满足[单向比较 (1)](../../large-charge/onefar.md)，另两项用弱磁化层及一枚真实场腿。对距离大于 $s$ 的普通远腿，[横向远端 (1)](../antibubble/remote.md)只用固定倍率比较、普通核下降及六面反射，故
$$
      L_{0y}\lesssim U^2 s/l,\qquad
      P_{0y}\lesssim U m s/l
                      \qquad(l=|y|_\infty\ge s).                    \tag{7}
$$
  两根指定普通腿还可先按配偶撤场，见[单层的 (2)](../pulse/vertical.md)。[普通匹配](../amplitude/match.md)交换二荷时用 $d_R\lesssim d_r$ 于 $R\ge r$。于是两种交换中的 $b_t/U,g_t/g_s$ 均可用 $C(s/t)^2$，固定表的周期极限和分团按单端交换原证。
* [全场路总时矩](../pulse/path.md)的坏点体积 (6) 用 $d_s/d_{\lfloor\rho s\rfloor}\lesssim\rho^\gamma$ 选小 $\rho$。(8) 只需 $g_s/g_t\lesssim t/s$，稀疏时间求和用 $\Gamma_l/\Gamma_s\lesssim(l/s)^{3-p}\le l/s$。因此在按条数取样的实路上，总时间在 $U/\lambda$ 单位有任意固定阶矩。
* 在[稀疏时间 (5)–(8)](../pulse/sparse.md)中取
$$
                 p<\rho<3/2,\qquad p/3<\sigma<\alpha<1-\rho/3 .
$$
  高磁点子集的普通行均值上界用 $3\sigma>p$，单端时间的求和用 $\rho+3\alpha<3$，于是仍有严格余量。低磁点只用[两端交换](../pulse/pair.md)的固定次幂损失。
* 在距离 $\le s$ 上 $K_{0y}\lesssim g_{1\vee l}$，$P_{0y}\lesssim m b_{1\vee l}$。以外用 $K_{0y}\lesssim m^2$、(7) 及两个 Ward 行和 $\sum K_{0y}=m/h$、$\sum P_{0y}=2U/h$。由 (4) 和 $q\le1$ 得
$$
           \sum_y K_{0y}^2\lesssim m^2(m/h),\qquad
           \sum_y P_{0y}^2\lesssim U^2(m/h).
$$
  这两项常数界足以用于[停时损失](../pulse/damage.md)和[普通桥的二阶矩](../pulse/bound.md)，不必使用重复配偶的消失。根圈出盒前的 (5) 用同点两端的二荷界 $C b_{1\vee l}^2$ 及 (4)。其余近终点费用是 $C g_t/g_s\lesssim (s/t)^2$，可与 $(t/s)^4$ 求和。故原文 (7) 的小幂吸收仍给 (6)。

## 在一段场上积分

实际可得
$$
      0\le h\,\partial_h\log U(h)\lesssim q^{1/8}
                   \qquad(q\le1).                                  \tag{8}
$$
在[局部二荷斜率 (1)](../surplus/local.md)取全场 $f=1$、点权一、近对距离至多 $s$。沿用该文 $Q,D,\mathcal A$，体积 $V$，则 $\mathcal A/V\to\lambda$。将 $Q+D$ 乘 $\lambda/(V U^4)$，上极限至多 $C\sqrt q$。核对如下。

* $Q$ 的近对部分由[一盒相遇质量 (4)](../conductance/square.md)至多付 $Cq$。该处分格用 (3) 取 $\rho\in(p,3/2)$ 和整数 $k$ 使 $k(3-2\rho)>3$，分离位置矩用第一节的弱层及净荷。$D$ 的近对用 (4) 和 $2L_{0y}\le\langle z_0^2\bar z_y^2\rangle_h$，对角另付 $O(\lambda/U^2)=O(q)$。
* 在 $s<l\le As$，$Q$ 的每项为 $L_{0y}^2$，$D$ 的每项至多 $2U L_{0y}P_{0y}/m$。由 (7) 均至多 $C U^4(s/l)^2$，合计付 $O(qA)$。再远用 (7) 压一个因子，另一因子按 (6) 求和，合计付 $O(A^{-1})$。取 $A=q^{-1/2}$ 即得所需估计。

正场周期极限及导数传递见[物理量的极限](../surplus/response.md)。因此局部二荷斜率的不等式给 $(h\partial_h\log U)^2\lesssim q^{1/4}$。下界用 Ginibre。

固定小 $\delta>0$，取 $0<h'<h$ 满足 $M(h')=\delta M(h)$，用正场连续性及[零场磁化消失](../../large-charge/pinnedcharge.md)。由 (3)、(5)，$U(h')/U(h)\le C\delta^2$，可先使其小于 $1/2$。对 $h'\le v\le h$，$s(M(v))\lesssim\delta^{-2}s$，故
$$
      q(v)=v M(v) s(M(v))^3\le C\delta^{-6}(v/h)q(h).
$$
若 $q(h)$ 任意小，则整段适用 (8)，从而
$$
 \log2\le\log\frac{U(h)}{U(h')}
       \lesssim_\delta q(h)^{1/8}
                    \int_{h'}^h (v/h)^{1/8}\frac{dv}v
       \lesssim_\delta q(h)^{1/8}.
$$
矛盾。这样只需一次按磁化截段，场强比可以任意大。

最后在 $Q_r$ 施加 $h_r$，取 $F=\sum_{x\in Q_r}\cos\theta_x$。因 $E_0 F^2\asymp r^6a_r^2$，
$$
   c\le\log(1+h_r^2 E_0 F^2/2)\le\log E_0e^{h_rF}
          \le h_r |Q_r| M(h_r)
$$
由对称性和增场。故 $M(h_r)\gtrsim a_r$。把 $\epsilon_0$ 取在此下界常数以下，即有 $h<h_s$，所以 $q(h)\lesssim1$。合并得到 $q(h)\asymp1$。当 $h=h_r$ 时，$h_s\asymp h_r$，由 (3) 得 $s\asymp r$，代入 (5) 证明 (2)。

这里 (1) 要求在每一对尺度成立。单凭 $Y_s\gtrsim s^\epsilon$ 还不能用于 (4) 和一盒相遇质量的细分。
