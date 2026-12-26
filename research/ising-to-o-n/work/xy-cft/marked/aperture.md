# 单个弱端到实正场只付严格次一次的普通桥命中常数

**原格推导，待复核。** 三维最近邻自由 XY 取 $\beta_\chi$，假设[全格距磁场极限 W](../normalization.md)及[标准柱曲率界 H](../../os/vector/twist.md)。用[普通桥命中常数 (1)](../wire/hard.md#普通桥的命中常数反控硬端响应)的 $\Lambda_L(r)\ge1$ 及其上包络 $\Lambda_{\le s}$，$L$ 是固定充分大的常数。$Q_s$ 表最大模半径 $s$ 的盒。设
$$
        a_s^2=g_s=G_\infty(0,s e_1),\qquad q=2\Delta\in(1,3/2).
$$
取[小接线严格幂](../smoothing/pin.md)的 $\gamma>1/2$，可减小到 $2\gamma<3-q$。$G$ 是当前图的零场复二点。非负纵场 $h$ 下记 $m_h(x)=\langle\Re z_x\rangle_h$，$C_h(P)=\langle z^P\rangle_h$。振幅进边、外场及每个读数。

## 结论

有限原格子图在 $Q_{4s}$ 内完整，外面可以任意削弱格边和振幅。$h$ 支在 $Q_s$，$F$ 是 $Q_{3s}$ 上均匀概率，$x\notin Q_{3s}$。对任意
$$
             2-q<A<2\gamma,\qquad
             0<\delta<A-(2-q),\qquad E>A
$$
有 $K_0,s_0,C$，当 $K_0\le K\le s/s_0$ 时，$r=\lfloor s/K\rfloor$，
$$
 \boxed{\qquad
            m_h(x)\le C\,[K^E+K^{-\delta}\Lambda_L(r)]\,
                                           \frac{G(x,F)}{a_s} .
 \qquad}                                                            \tag{1}
$$
因此任意 $1>\rho>(2-q)/(2\gamma)$、任意固定 $\theta>0$ 下，
$$
 \boxed{\qquad
            m_h(x)\le C_{\rho,\theta}\,
                           \Lambda_{\le\theta s}^{\,\rho}\,
                                           \frac{G(x,F)}{a_s}.
 \qquad}                                                            \tag{2}
$$
两式对 $Q_s$ 全硬钉正也成立。这改进了[一荷换端 (2)](../wire/hard.md#结论)中的幂。常数对远处的削弱和 $h$ 的强度一致。

先证明有限强度的 (1)。$x$ 的外腿可以另乘非负权后相加。$\mu$ 表从 $x$ 到场 $h$ 的实色横向路，首尾的 $h$ 权已计入，$\mu(1)=m_h(x)$，见[实际抽路](../arm/vacuum.md#记号与抽路)。下面的附加磁腿全部接到**同一个实际场**。按[同向插入](packet.md)的做法控制误入，并让每个较大的格块共用一组附加腿。

## 由弱端选择窗

先定一个充分小的 $\eta>0$，$d=\lfloor s K^{-\eta}\rfloor$。用边长 $d$ 的格块 $D$ 在 $3s/2\le |z|_\infty\le2s$ 这条带上覆盖，取标准格网中接触该带者。每座 $D$ 用中心在步长 $r$ 网格上、半径 $r$ 的盒 $J$ 覆盖，取所有接触 $D$ 的盒。记 $f_J$ 为 $10J$ 上的均匀概率。$10J$ 的总重数有常数上界，$L'J$ 均在 $Q_{3s}\setminus Q_s$，$L'$ 为足够大的固定数，取在 $K_0$ 以前。每一条从 $x$ 到场的路至少触及 $c K$ 枚不同的 $J$。同一座小盒若被使用两次，可以分开计数。

置 $w_i=G(x,i)$。在每座 $D$ 中定义
$$
        S_D=\sum_{J\text{ 属于 }D}G(x,f_J),\qquad
        U_D=\frac1{S_D}\sum_{J\text{ 属于 }D}G(x,f_J)\,f_J .
                                                                    \tag{3}
$$
若 $x$ 不通完整内区则 (1) 平凡。以下 $S_D>0$。记 $D^+$ 为同心放大四倍的格块，$W_D$ 为 $w$ 在 $D^+$ 上的均值。对 $2<p<3/q$ 有
$$
 \left(\operatorname{Av}_{D^+} w_i^p\right)^{1/p}
             \lesssim_p W_D,\qquad
 \left(\operatorname{Av}_{D^+}(d^3 U_D(i))^p\right)^{1/p}
             \lesssim_p 1 .                                        \tag{4}
$$

给出证明。取非空 $E_0\subset D^+$，$l=\lceil |E_0|^{1/3}\rceil$。向外取一座与 $D^+$ 距离、边长都与 $d$ 可比的完整格块，$i$ 是其中一点。由[完整邻域二点及弱端逐点下界](../arm/transfer.md#真实外端)，可使 $G(i,j)\asymp g_d$ 对 $j\in D^+$ 成立，且 $w_j\gtrsim W_D$ 于 $D^+$。这些比较也适用于包含两座格块的一个固定倍大盒，故 $i$ 可选到 $w_i\lesssim W_D$。

在 $x$ 至 $i$ 的[双副本开迹](../../switch/background.md#定理)上按 $E_0$ 的被访点数作 Cauchy。有
$$
        \left(g_d\sum_{j\in E_0}w_j\right)^2
         \lesssim W_D g_d\sum_{j\in E_0} w_j
                                      \sum_{b\in E_0}G(j,b)
         \lesssim W_D g_d\, l^3 g_l\sum_{j\in E_0}w_j .
$$
最后用全格位置比较，半径 $l$ 内整行求和，外面逐点付 $C g_l$。故 $\operatorname{Av}_{E_0} w\lesssim W_D g_l/g_d$。由正规变化，在上水平集使用该式得到任意 $p'<3/q$ 的弱 $p'$ 阶界，取 $p'>p$ 即得 (4) 第一式。$S_D\gtrsim(d/r)^3 W_D$。在 (3) 的局部平均用 Jensen，因 $10J\subset D^+$ 且重数有界，就有第二式。

取 $p$ 充分接近 $3/q$，使 $\sigma=3(1-1/p)>\max(q,2\gamma)$。于是
$$
 \begin{gathered}
      U_D(Q_l(v))\lesssim (l/d)^\sigma\quad(1\le l\le d),\qquad
      G_\infty(U_D,U_D)\lesssim g_d,\qquad G(x,U_D)\lesssim W_D,\\
      \sum_D W_D\lesssim K^{3\eta}G(x,F),\qquad
      \sum_D S_D\lesssim K^3 G(x,F).                                \tag{5}
 \end{gathered}
$$
第一行依次用 Hölder、全格二点的二进壳求和、(4) 的 Cauchy。末行只用有界重数。

## 取阶及其实际配对

固定一座 $D$，下记 $U=U_D$。设
$$
               F_j=C_h(jU),\qquad f_j=F_j/a_d^j,\qquad F_0=f_0=1 .
$$
$U$ 出现几次就独立求和几次。对任一固定 $j\ge1$ 及[硬接线指数](../smoothing/ladder.md)的 $0<\lambda<\lambda_j$，
$$
                           f_j\le C_{j,\lambda} K^{-\eta\lambda}.
                                                                    \tag{6}
$$

先给 $D$ 外、距离小固定倍 $s$ 的整张盒界，在内侧用[共同转角 (2)](../wire.md#两张角表的共同转角)。荷 $j$ 预测多得 $C_{j,\lambda}(d/s)^\lambda$，只余 $|\sum_i U(i)z_i|^j$ 的真场矩。加一枚共同自由点接全部场，在增广图用复 Wick。所需二点在 $D^+$ 中至多为 $G_\infty(i,v)+C g_s$，由[撤场及全正一臂](../pressure/ghost.md#增广图内的输入)。故 (5) 给出 $2j$ 次矩至多 $C_j g_d^j$，证得 (6)。

由 $\lambda_j/j\to\infty$，可选固定 $m$，使 $K^{Am} f_m<1$。在 $0\le j\le m$ 中取 $K^{Aj} f_j$ 的最大位置 $k$，得
$$
       k<m,\qquad F_k>0,\qquad
       F_{k+1}\le a_d K^{-A} F_k,\qquad
       F_{k-1}\le a_d^{-1}K^A F_k \quad(k\ge1).                     \tag{7}
$$
允许 $k=0$。记 $\widehat F_k$ 为读完 $x$ 到场的实际路后同一读数。有
$$
   0\le \int (F_k-\widehat F_k)\,d\mu
          =m_h(x) F_k-C_h(x+kU)
          \le k G(x,U)F_{k-1}.                                    \tag{8}
$$
$k=0$ 时末项记零。为核对，按[场中的复腿](../crown.md#正场中的实际配对)，同号明腿全与场相连，指定 $x$ 一腿先读即得等式。余图的 $F_k$ 只减不增。另一方面由 Ginibre，
$$
           2m_h(x) F_k\le C_h(x-kU)+C_h(x+kU).
$$
其中 $C_h(x-kU)$ 里 $x$ 接场的部分恰为 $C_h(x+kU)$。直接配到 $U$ 的任一腿则先付两倍真实横向核，撤场至多付 $G(x,U)$，其余腿按 $F_{k-1}$ 上盖。故 (8) 成立。

令 $\mathcal A_D=\{\widehat F_k\ge F_k/2\}$。由 (5)、(7)、(8)，
$$
        \mu\left(\bigcup_D\mathcal A_D^c\right)
                  \lesssim K^{A+3\eta} G(x,F)/a_d .                 \tag{9}
$$
这里每座 $D$ 可以选自己的 $k$。剔除的事件无需包含对 $J$ 的任何限制。

## 保留完整小盒

取一座属于 $D$ 的 $J$。给出 $x$ 到场的路后，展开余图中的 $\widehat F_k$。其中有附加路碰到 $L'J$ 的质量至多
$$
                    C k F_{k-1} a_d (r/d)^{2\gamma}.               \tag{10}
$$
其中 $L'$ 足以在余图使用[真实场路命中比较 (4)](../wire/hard.md#一条路必经完整分隔层)和[实际一访 (7)](../wire/field.md#任意弱腿到实际全场)。这两项分别只要求指定完整盒及对 $L'J$ 的一致有界曲率，后一要求由场的分离及 H 满足。

证明 (10) 时先给指定的一条附加路。按[在共同自由点停下](../pressure/ghost.md#在共同自由点停下)，从 $u$ 到场的路碰 $L'J$ 的质量至多为增广图从 $u$ 至共同点 $\star$ 的普通桥碰 $L'J$ 的质量。设 $l=|u-\xi_J|_\infty\ge c_0 r$，$c_0$ 为充分大固定数。此质量至多
$$
                        C a_l (r/l)^\gamma (r/s)^\gamma.
$$
确实先用[实际触及](../winding/replace.md#实际触及)，再用[同汇点次乘性](../../switch/visit/bridge.md#软二矩)，得到 $L'J$ 分别到 $u,\star$ 的两枚接线响应的乘积。两项分别传到半径 $l/4$ 及 $s/8$ 处，按[小接线](../smoothing/pin.md)付 $C(r/l)^\gamma$ 和 $C(r/s)^\gamma$。$u$ 在自己半径 $l/4$ 的盒中另付[全正一荷](../crown.md)的 $C a_l$。增广边全在距离至少固定倍 $s$ 以外，故可使用这些原格上界。

若 $l<c_0 r$ 只用 $m_h(u)\lesssim a_s$。由 $\sigma>\max(q,2\gamma)\ge\Delta+\gamma$，结合 (5) 按 $l$ 的二进壳求和，所得至多 $C a_d(r/d)^{2\gamma}$。其余附加路在进一步削弱的图上合计至多 $F_{k-1}$，得 (10)。此证明对任意先给的 $x$ 到场的路一致。令 $\eta$ 足够小使 $A<2\gamma(1-\eta)$，则由 (7) 可将 (10) 压到 $F_k/4$。

令 $\nu$ 为先给 $k$ 条从 $U$ 到场的附加路、且全部避开 $L'J$ 的未归一测度。记 $p$ 为其余振幅，$\mu^p$ 为相应图上的 $x$ 至场横向路。由实际配对换序，与[同向插入 (5)](packet.md#改换先后次序)相同，
$$
  \mu\{\mathcal A_D,\ \text{路碰 }J\}
       \le \frac4{F_k}\int \mu^p\{\text{路碰 }J\}\,d\nu .
$$
$k=0$ 时不必改图。在每份新图上依次用前引命中比较、实际一访 (7)，以 $K_{p,h}$ 表真实横向核，
$$
  \mu^p\{\text{路碰 }J\}
       \lesssim \Lambda_L(r)\,
                    m^p_h(f_J)\,K_{p,h}(x,f_J)/g_r .
$$
撤场并放大回初始图，$K_{p,h}(x,f_J)\le G(x,f_J)/2$。只对另一因子放开附加路避开 $L'J$ 的限制，即有
$$
              \int m^p_h(f_J)\,d\nu \le C_h(kU+f_J).
$$
这时不必另换定点。用 (3) 直接求和，
$$
 \sum_{J\text{ 属于 }D}\mu\{\mathcal A_D,\ \text{路碰 }J\}
       \lesssim \frac{\Lambda_L(r)}{g_r} S_D\,\frac{F_{k+1}}{F_k}
       \le \frac{\Lambda_L(r)a_d}{g_r K^A} S_D .                    \tag{11}
$$

## 合计

除去 (9) 后，每条路在 (11) 对 $D$ 的总和中至少算 $c K$ 次。代入 (5)，
$$
 m_h(x)\lesssim
  \left[K^{A+3\eta}\frac{a_s}{a_d}
         + K^{2-A}\frac{a_s a_d}{g_r}\Lambda_L(r)\right]\frac{G(x,F)}{a_s}.
$$
对任意 $\epsilon>0$，$a_s/a_d\lesssim1$ 且 $a_s a_d/g_r\lesssim_\epsilon K^{-q+\eta\Delta+\epsilon}$。故将固定 $\eta$ 及 $\epsilon$ 取足够小，便有 (1)。所有取档只用了正规变化的双向幂比较，可以让 $K$ 随 $s$ 增长。

最后取 $A$ 靠近 $2\gamma$，$\delta$ 靠近 $A-(2-q)$，$E$ 靠近 $A$，使 $E/(E+\delta)<\rho$。令 $K$ 为 $\Lambda_{\le\theta s}^{1/(E+\delta)}$ 向上取整与固定 $\max(K_0,\lceil1/\theta\rceil)$ 之较大者。由[普通桥接触的对数幂界](../fractal/series.md#小盒接触及两阶接线)，充分大 $s$ 上有 $K\le s/s_0$。由 (1) 即得 (2)，有界 $s$ 可直接用[原一荷换端](../wire/hard.md#结论)。全程一致于场强，送到硬钉即可。

(2) 只把全正一荷的费用压到严格低于一次。原来的普通桥命中常数有两枚任意弱端，尚不能从 (2) 单独推出它有界。
