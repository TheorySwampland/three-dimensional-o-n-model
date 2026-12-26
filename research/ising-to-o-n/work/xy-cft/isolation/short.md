# 固定场只用短表的 Hellinger 距离

**条件定理，研究推导待复核。** 以下给[等式场可数性](countable.md)的另一组真实报告前提。两份报告只比较**实际短条件核**，无需不同份场之间的对数密度矩或高阶最优运输。格点上两条平方根距离估计仍未证明。

## 输入

取[单位球余弦误差](../exit/uniform.md)的 $d=D(Q)$，基场 $P$ 共形，$1/2<\Delta<1$，每个有界径向谱带有限维。用[有噪格胞](../exit/noisy.md)的记号和[远区多取有限投影](../exit/far.md)的选择，特别是
$$
      3<K<4,\quad \epsilon=d^{1/K},\quad k=4,\quad
      L=\epsilon^{-\gamma},\quad M=\lceil\epsilon^{-\kappa}\rceil .
$$
取 $\eta$ 小于[局部响应](../exit/cosine.md#近区的逐壳计算)的余量指数及所需谱隙。取正常数 $\gamma,\kappa$、非负数 $\sigma,\beta$ 满足
$$
  3+3\gamma+2\sigma<K,\qquad
  \sigma+(3+\eta)\kappa<\eta,\qquad
  \beta<3\gamma/K .
                                                                    \tag{1}
$$
还可直接取 $3+3\gamma+\eta/2<K,\ \kappa<\eta/16,\ \sigma<\eta/4$。用 $\gamma(b-3)>4$ 选固定有限能量截止 $b$。两份场读数都先用基场的磁单位。在整张表上按给定的顺序逐格读取，$p_i,q_i$ 是两份真实短前史 $J_i$ 下的当前条件密度。记 $H,E_P^h,E_Q^h,B_h$ 如[平方根展开 (1)](hellinger.md#记号和结论)。要求
$$
       \boxed{\quad
       \mathbb E_{O,u}\left[\frac{B_h}{n}\right]
                          \le C d^2\epsilon^{-2\sigma},\qquad
       \mathbb E_{O,u}[E_P^h+E_Q^h]\le C d^{2-\beta}.
             \quad}                                                \tag{2}
$$
$n\asymp\epsilon^{-3-3\gamma}$ 是总点数。历史误差仍分两份各自真实律，而 $B_h$ 的历史只用第一份真实律。第二项可用条件互信息和给出。各位置若有 $O(M^{-A})$ 的平方距离尾，$\kappa A>2K+3$ 就可按[体积平均](average.md)选到所需的 $\beta$。

则[整函数的一阶近似](../exit/entire.md#一阶展开)及固定阶磁矩的余量均为 $O(d^{1+\alpha})$，某个 $\alpha>0$。若只在 $P$ 和其它实际等式场之间给出 (2)，便得到[两场消元所需的式 (3)](countable.md#物理误差给出的双尺度余量)。以下给三个要点。

## 短盒联合律足够

对每个短表，条件平方根差满足
$$
 \left(\mathbb E_P H^2(p_i,q_i)\right)^{1/2}
     \le H(P_{J_i\cup\{i\}},Q_{J_i\cup\{i\}})+H(P_{J_i},Q_{J_i}).
$$
确实在两份密度的平方根之间插入 $\sqrt{P_{J_i}}\sqrt{q_i}$ 即得。两项均不超过同一个完整短盒的联合 Hellinger 距离。因此仅要求一只边长 $2M+1$ 的有噪盒联合距离为 $O(d\epsilon^{-\sigma})$，就有 (2) 的第一项。对任意信号耦合，先保留耦合再丢去信号，得有噪盒的
$$
       H^2(P_{\rm box},Q_{\rm box})
          \le \mathbb E\left[2-2e^{-|X-X'|^2/8}\right]
          \le \tfrac14\mathbb E|X-X'|^2 .
$$
所以普通 $W_2$ 在同一尺度也足够。若联合距离只给 $O(d M^{A_0})$，可取 $\sigma=\kappa A_0$ 并检查 (1)。

## 局部信号只需任意略高于二阶的范数

在[近区余项](../exit/cosine.md#近区的逐壳计算)中，局部读数 $H$ 可以只假定属于 $L^p$，**任意** $p>2$ 即可。代价是将外面乘的指数窗及线性磁窗取足够高的固定矩。说明[带外测的谱余项](band.md#外测存在时仍可截断谱)中此处的用法。

归一 $\|H\|_p\le1$。对 $S(t)[H]$ 扣除能量至多 $L_0$ 的部分，记作 $R_t$，其中 $S(t)=t^{D_{\rm rad}}$。对每个扣掉的 $t^\lambda V_\lambda$ 用[任意精度的准备](band.md#带任意精度的准备)，$S(t)[H]$ 本身直接用 $\mathscr D_t H$。于是 $h=t$ 时
$$
       \|R_{t,t}\|_p\le C,\qquad
       \|[R_{t,t}]\|_{\rm rad}\le C t^{L_0}.
$$
对球外读数 $G$ 取足够大的固定 $r$ 使 $1/p+2/r\le1/2$。在反射平方中，只将第一份 $R_{t,t}$ 用小球径向范数，其余的 $\Theta R_{t,t}$、$G$、$\Theta G$ 的乘积用普通二阶范数。故
$$
               \|[R_{t,t}G]\|_{\rm rad}^2
                              \le C t^{L_0}\|G\|_r^2 .
$$
从 $h$ 到 $h/2$ 的差中普通的 $H$ 完全抵消。选低能态逼近精度为 $h^{K'}$，同一估计给差的反射平方 $O(h^{K'-L_0}\|G\|_r^2)$。取 $K'>2L_0$ 再对二幂 $h\le t$ 求和。故 $\|[R_t G]\|_{\rm rad}\lesssim t^{L_0/2}\|G\|_r$。这已足以按[带外测的谱传播 (7)](band.md#外测存在时仍可截断谱)逐一补回需要的有限能项。在最内球直接用 $\|H G\|_2\le\|H\|_p\|G\|_r$。$r$ 可依赖 $p$，不随尺度走。特别地，原近区的幂 $\eta$ 不因 $p\downarrow2$ 而改变。

## 平均短条件的使用

将[格胞的一阶和](../exit/noisy.md#再生与噪声)中的对数短表差换成
$$
              c_i=2(q_i-p_i)/(q_i+p_i),\qquad |c_i|\le2 .
$$
由[平方根展开 (2)](hellinger.md#记号和结论)及[空间平均](average.md#平移被低谱消去的读数)，整表的一阶余量为 $O(d^{1+\alpha_0})$。具体地，$\mathbb E_{O,u} u_h^2=O(d^{1+\theta})$ 对某 $\theta>0$ 成立，其中 $u_h^2=E_P^h+E_Q^h+B_h$，用到 (1) 的第一、三式。于是 $n^{1/s}u_h^{2-2/s}$ 的平均在 $s$ 充分大时有严格幂增益。另一项最多为 $C L^{-3/2}d^{1-\beta/2}$。平移测试时选整格的物理位移，间隔超过测试直径，格号可随 $O$ 旋转但不随格移 $u$ 改动。所有平移留在半径 $L/3$ 内。扩大后的余项在整个 $[0,b]$ 无投影，平移前先在各自的测试中心使用即可。

对 $\sigma'>\sigma$ 充分接近 $\sigma$，(1) 的前两式仍成立。因真实短条件即 $p_i$，
$$
       \mathbb E_P|c_i|^p\le 2^{p+1}\mathbb E_P H^2(p_i,q_i)
                                \qquad (p>2).
$$
选 $p>2$ 充分接近二，使 $2(K-\sigma)/p>K-\sigma'$。由 (2)，
$$
       \left(\mathbb E_{O,u}\frac1n\sum_i
                             \mathbb E_P|c_i|^p\right)^{1/p}
                            \le C_p d\,\epsilon^{-\sigma'} .         \tag{3}
$$
完整短前史的点占数目固定正比例以上。场的平移及旋转不变性使这类点的短表联合律相同，故 (3) 也逐点给它们的上界。余下边缘点只在[大盒外的修正](../exit/far.md#远区的估计)出现，用总和的 Hölder 界和 (3) 即可。它们距任一测试均至少 $L/2$。因此只需 (2) 中的平均，无须逐位置取最坏短历史。

随后[撤去局部噪声](../exit/noisy.md#先撤去局部噪声)只用这些矩及短核的局部可测性。将原有的 $\eta/4$ 损失换成 $\sigma'$，主要余项除以 $d$ 后为
$$
   O\left(
       \epsilon^{\eta-\sigma'}M^{3+\eta}
       +\epsilon^{3-2\Delta-\sigma'}M^3
       +\epsilon^{1-3\gamma-\sigma'}
       +\epsilon^{\gamma(b-3)-3-\sigma'}
   \right).
$$
四项都有严格正幂，第一项用 (1)，第二项用 $\eta<3-2\Delta$，第三项用 $K<4$ 和 (1)，末项用 $\gamma(b-3)>4$。四阶再生直接误差另付 $\epsilon^{4-K}$。精确消去的项仍由同一 $W^+$ 的有限插值消去。最后按[复测试取系数](../exit/entire.md#一阶展开)即可。这里对数差的替代只改变量 $c_i$ 和整表误差，未把测试或似然放在错配样本上。
