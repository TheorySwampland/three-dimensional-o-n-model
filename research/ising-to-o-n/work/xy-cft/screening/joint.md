# 两枚弱端的命中换成同图同号两腿

**原格推导，待复核。** 三维临界最近邻铁磁 XY 取 $\beta_\chi$ 的零场自由态。这里不假设磁场全格距极限、柱曲率上界或二荷磁化率在每一段都有下增长。利用[无穷小场的内点比较](linear.md)，把两枚弱端的乘积换成一份**同图**的带号四点。再在二荷增长纪录上调用[同号两腿到一访](../column/record.md#单个纪录内的两弱端时间)，给出[普通桥命中常数](layer.md#条件和结论)的单尺度上界。

## 结论

以 $G_\infty,C_\infty$ 表全格复点积与整数荷矩。记
$$
  X_s=\sum_{i\in Q_s}G_\infty(0,i),\quad u_s=X_s/s^3,\qquad
  Y_s=\sum_{i\in Q_s} C_\infty(2\cdot0-2i),\quad
  \Gamma_s=s^3\sqrt{C_\infty(2\cdot0-2s e_1)}.
$$
固定 $0<\sigma<1$，用[单根的历史误差](../twoleg/density.md#结论)
$$
    D_n^\sigma=\max_{0\le j\le n}
          \left[\sigma(n-j)+\log_2 Y_{2^j}-\log_2 Y_{2^n}\right].
$$
$\mathcal R_\sigma$ 表 $\log_2Y_{2^n}-\sigma n$ 刷新严格历史最大值的指标。

取任意有限自由删弱原格图，在 $Q_{10s}$ 完整，两枚根 $x,y$ 在该盒以外。根可以重合。$G,C$ 指当前图上的零场复点积与荷矩。用 $\mu_{xy}$ 表总质量 $G(x,y)$ 的零场普通桥，$T_D$ 为在 $D$ 中的实际停留时间。$F=\operatorname{unif}Q_{3s}$，同一窗每次用作腿都独立取样。对 $2^n\le s<2^{n+1}$ 及任意 $\epsilon>0$，有
$$
 \boxed{\qquad
      \mu_{xy}\{\gamma\cap Q_s\ne\varnothing\}
        \ \le\ C_{\sigma,\epsilon}\,2^{\epsilon D_n^\sigma}
                          \frac{C(x+y-2F)}{u_s}.
       \qquad}                                                       \tag{1}
$$
特别是所有尺度的损失至多为 $C_\epsilon s^\epsilon$。若 $n\in\mathcal R_\sigma$，并且完整盒与根的距离要求加强到 $Q_{L_\sigma s}$、$L_\sigma$ 充分大固定，则
$$
 \boxed{\qquad
        \mu_{xy}\{\gamma\cap Q_s\ne\varnothing\}
             \ \le\ \frac{C_\sigma}{\Gamma_s}
                            \int T_{Q_{3s}}\,d\mu_{xy}.
       \qquad}                                                       \tag{2}
$$
两式都允许 $s$ 在 $2^n$ 的任意预定正倍数区间中，相应改变常数和 (2) 的完整倍数。由[二荷正幂下界](../endpoint/power.md)及[纪录计数](../winding/prefix.md)，取 $\sigma$ 充分小能在正下密度的二进指标上无损使用两式。

## 一个小窗的两种后段

以 $Q_t(z)$ 为小盒，$V=\operatorname{unif} Q_{3t}(z)$。若图在 $Q_{10t}(z)$ 完整，$a,b$ 在其外，则由[内点与乘积式 (1)](linear.md#一般倍率)及[单根上界 (2)](../twoleg/density.md#结论)，有
$$
     P_t^{a,b}:=\mu_{ab}\{\gamma\cap Q_t(z)\ne\varnothing\}
                  \le C_{\sigma,\xi}\,2^{\xi D_k^\sigma}
                          G(a,V)G(b,V)/u_t
                   \quad(2^k\le t<2^{k+1})                         \tag{3}
$$
对任意 $\xi>0$。确实在内点比较中用 $\lfloor t/1000\rfloor$ 和 $L=10$，单根的两份小幂各取 $\xi/2$，固定倍率的 $X$ 比由[滑动红外](../../infrared/scale.md)上盖。$t$ 有界时直接对单点命中求和。与该处相同，起点和终点的读数振幅可以一并保留。

写 $g=G(a,b)$，$W=G(a,V)G(b,V)$，$H=C(a+b-2V)$。由[两副本乘积下界和复 Wick (5)](../recurrent/stopping.md#剩余响应与后半路)，
$$
               W^2\le H[\,gG(V,V)+W\,],\qquad G(V,V)\le C u_t .
$$
末项用全格行和及固定倍率比较。若 $W\le g u_t$，便有 $W/u_t\le C\sqrt{g H/u_t}$。若 $W>g u_t$，则 $H\ge cW$，故 $g\le C\sqrt{g H/u_t}$。同时用 $P_t^{a,b}\le g$，两种情形合成
$$
             P_t^{a,b}\le C_{\sigma,\xi} 2^{\xi D_k^\sigma}
                                    \sqrt{g H/u_t}.                 \tag{4}
$$
特别 (4) 中的 $H$ 不需要给两个弱端分别另取一张图。

回到原图，假设 $Q_{11t}(z)\subset Q_{2s}$。从 $x$ 读到首次进入 $Q_{11t}(z)$，入口为 $a$，不读该次停留。以 $d\alpha$ 表不含后段的前缀权，$p$ 为余振幅。在 $Q_{10t}(z)$ 内仍完整，$a,y$ 均在外，故可对后段使用 (4)。有
$$
 \begin{aligned}
       \int G^p(a,y)\,d\alpha
          &=\mu_{xy}\{\gamma\cap Q_{11t}(z)\ne\varnothing\},\\
       \int C^p(a+y-2V)\,d\alpha&= C(x+y-2V).
 \end{aligned}                                                       \tag{5}
$$
第一式是普通桥重拼。第二式把 $x,y$ 两条腿与两个带编号的 $V$ 腿作[真实配偶](../../large-charge/rejoining.md#只披露首链)，两种指派都保留。只读从 $x$ 出发的一条，它不论配到哪一枚 $V$，都必有该首入。给定前缀后，余路与从 $y$ 出发的另一条合用同一张余图。具体地，先按[指定步列的展开 (3)](../../large-charge/twotrail.md#一条和两条开迹的权)给出全部路径，再以[绝对时间](../../os/vector/suffix.md#时间密度)在首入处切开。已用停留在每点只扣一次，余下的真空配分由前缀分子和后段分母消去。$y$ 若已被前缀触及，也使用剩余的读数振幅。两个 $V$ 腿仅在最后独立平均，既未放宽同图配偶，也不多乘一个排列数。

在 (4) 右侧对 $d\alpha$ 用 Cauchy，结合 (5)，便能把小盒命中上盖为一次放大盒命中与一项原图同号矩之积的平方根，系数仍为 $C_{\sigma,\xi}2^{\xi D_k^\sigma}$，磁矩用 $u_t$ 除。

## 薄壳递推

先设 $s$ 充分大。取 $k_0=n-6$，$t_j=2^{k_0-j}$，$0\le j\le k_0$。令
$$
    r_0=s,\qquad r_{j+1}=r_j+12t_j,\qquad
    P_j=\mu_{xy}\{\gamma\cap Q_{r_j}\ne\varnothing\},\qquad
                 B=C(x+y-2F)/u_s .
$$
所有 $r_j$ 都小于 $2s$。用步长 $t_j$ 的网格选 $O((s/t_j)^3)$ 座 $Q_{t_j}(z)$ 盖住 $Q_{r_j}$，使十一倍盒在 $Q_{r_{j+1}}$ 内。每个小窗 $V$ 都支在 $Q_{3s}$，密度相对 $F$ 至多 $C(s/t_j)^3$，$u_s/u_{t_j}\le C$。故对每个小窗有
$$
                    C(x+y-2V)/u_{t_j}\le C(s/t_j)^6 B .
$$
由 $Y$ 在固定倍率的上界，$D_{k_0-j}^\sigma\le D_n^\sigma+C(j+1)$。结合 (4)、(5) 对所有小盒求和得
$$
               P_j\le C_{\sigma,\xi}
                  2^{\xi D_n^\sigma+C_\xi(j+1)}
                                     \sqrt{P_{j+1}B}.              \tag{6}
$$
只需让最后的常数按 $j$ 的指数增长。取 $\xi=\epsilon/2$。

终端可直接按[单点命中](../../large-charge/twotrail.md#一条和两条开迹的权)求和，得
$$
           P_{k_0+1}\le C\sum_{i\in Q_{2s}} C(x+y-2i)
                              \le C s^6 u_s B .                     \tag{7}
$$
具体地，把带标号的普通开迹在 $i$ 拆点，若访问 $i$，两条外腿在其余顶点配对后都到达 $i$。把通往 $y$ 的部分反向，再把两条负外腿放在 $i$，所有被拆开的配对按均匀配对求和，给 $C(x+y-2i)$，见[单访切开](../../switch/visit/ordinary.md)。第二步只取同号窗的两个标签同在 $i$ 的项。$B=0$ 时 (7) 足够。否则用 (6) 对 $P_j/B$ 递推，所有系数的对数以 $2^{-j}$ 加权。因 $\sum_j 2^{-j}=2$、$\sum_j (j+1)2^{-j}<\infty$，终端另付 $O(2^{-k_0}\log(2+s))$，得到 (1)。有界 $s$ 同样用 (7)。对固定倍率变动的 $s$ 只须在 $D_n^\sigma$ 上付固定加数。

## 纪录处的实际时间

取 $n\in\mathcal R_\sigma$。此时 $D_n^\sigma=0$，$u_s\asymp_\sigma g_s$，$g_s=G_\infty(0,se_1)$，由[同列的两个性质](../winding/record.md#同一列的两个性质)和固定倍率比较。对 $Q_{3s}$ 的普通窗，[单个二荷纪录 (5)](../column/record.md#单个纪录内的两弱端时间)给
$$
         C(x+y-2F)/g_s
              \lesssim_\sigma \Gamma_s^{-1}
                              \int T_{Q_{3s}}\,d\mu_{xy}.
$$
这里盒边长为 $6s+1$，与 $2^n$ 有界倍率，所引论证的合格性及各个尺度单位均可作该固定倍率变动，完整邻域按此放大即可。于是得到 (2)。只换到同号两腿的 (1) 不用在中间半径验证任何二荷合格性。
