# 多读一段较短的压强前缀可换得可和的角度误差

**原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，采用[实际压强](../modular/mean.md)及[两相反折点](straight.md)的记号。令 $\ell=\log 2$，对 $k\ge1$、$0<b\le1/16$ 写
$$
 \begin{aligned}
  L_b&=1+|\log b|,\qquad
  B_k(b)=e^{-c L_b^{1/3}} P_{k+\lceil C L_b^{2/3}\rceil}.
 \end{aligned}
$$
存在固定 $c>0,C<\infty$，使
$$
 \boxed{\begin{aligned}
   m_b(k\ell)+b^{-1} C_b(0,2^k)
      +\int_0^{k\ell}\!\left[
            \int_0^b J_\infty(e^t,\theta)\,d\theta+Y(t)-F_b(t)
                        \right]dt &\lesssim B_k(b),\\
   (R+r) I_b(R,r)
     +\int_{-\infty}^0[W_b(Re^s,re^s)+W_b(re^s,Re^s)]\,ds
              &\lesssim_\Lambda B_k(b),
 \end{aligned}}                                                     \tag{1}
$$
后式中 $0<R,r\le2^k$，$R/r\in[1/\Lambda,\Lambda]$。$C_b(0,2^k)$ 是[折线水平力的积分](straight.md#共线起步)，$F_b(t)$ 是[有限割线](../modular/secant.md#割线)。与[原前缀上的结论](tip.md)相比，这里多读的二进级数为 $O(L_b^{2/3})$。若将压强只用 $P_{k+j}\lesssim 2^{\sigma j}P_k$ 粗估，会失去下降率。

## 先分开左翼的近端和远端

沿用[有界两翼的比较](straight.md#只留下两个有界的翼)中 $N\ge16$、$K=8N$ 和[薄带比较 (10)](same.md#允许一端斜着延伸)的参数，取 $D=8K$，$h=8b$ 充分小。可将[原来的合计 (7)](straight.md#对数时间的合计)加强为
$$
 \frac{C_b(0,2^k)}{b}
 \lesssim\left[b+N^{-\chi}+K M_0^{-\chi}
                     +\eta+M F^{-\chi}+Q_k(8b)\right]P_k ,
 \qquad\chi=1-\sigma.                                               \tag{2}
$$
这里角带差前没有 $K$。证明的要点是把两翼分开，在两次试验中交换较薄的一边。

仍在 $1\le r\le2^k$、$r\le w\le 2r$ 考察
$$
  d_w(x)=\tan b\,(x-w)_+,\qquad
  e_w(x)=\tan b\,\min(x,0)+d_w(x).
$$
加一条折线 $g_w$，在 $x\ge-r$ 等于 $e_w$，在 $x\le-2r$ 等于 $d_w$，中间线性插值。有 $e_w\le g_w\le d_w$。在 $w<x<N r$ 将原来根增量的差分为 $p_{g_w}-p_{d_w}$ 和 $p_{e_w}-p_{g_w}$，均非负。在 $Q_{K r}$ 中三条折线都满足[两侧截断 (2)](straight.md#一段折线的双侧截断)。因此在以下两组比较中，每份图形都可独立改换框外条件，每次在 $dx\,dw$ 下乘 $\tan b$ 后只付 $C b L(\log(Kr))/K$。

* 对第一份差，从给定下半面 $\{y<0\}$ 中扣掉 $x<0$、$g_w(x)<y<0$ 的左翼作为下侧测试。它宽至多 $2r$、高至多 $r\tan b$。右侧添入 $w<x<K r$、$0<y<d_w(x)$，两张图同时添入。把横坐标积分延至 $K r$，再按格点进入次序合并，得到上界为下侧测试同 $w=r$ 时整个右翼的条件信息，条件扣掉下侧测试。两组相距至少 $r$，上侧翼有斜率 $\tan b$，可用 (10)。
* 对第二份差，使用倾斜半平面 $P=\{y<x\tan b\}$。在 $x<0$ 将 $x\tan b<y<g_w(x)$、$-K r<x<-r$ 的区域记作上侧测试 $V$。在 $0<x<K r$，将 $d_w(x)<y<x\tan b$ 的区域记作 $U_w$。两张图分别取 $P\setminus U_w$ 及 $(P\setminus U_w)\cup V$，确实在 $Q_{K r}$ 中与原来两图一致。沿 $x>w$ 放大积分区间至 $K r$，按进入次序合并，得
    $$
       I(V:U_{2r}\setminus U_r\mid P\setminus U_{2r})
                     \le I(V:U_{2r}\mid P\setminus U_{2r}).
    $$
    在坐标 $X=x\cos b+y\sin b,\ Y=-x\sin b+y\cos b$ 中，下侧测试 $U_{2r}$ 落在 $X>0,\ -2r\sin b<Y<0$，上侧测试 $V$ 落在 $X<-r\cos b,\ 0<Y<-X\tan b$。可用尺度 $r/2$ 的 (10)，两组总跨度在 $4K r$ 内，倾斜参考线由共同转角平均吸收。把 $r$ 换成 $r/2$ 时，积分的上端有所缩短，新增的负时间半档可直接保留在 (10) 的证明内。具体地，(6) 的距离上端不变大，远端各次用的直线带仍在正时间，角的局部式在尺度小于一时用单点界补足。

两次上侧测试在相对坐标中都满足高度 $h(1+s)$，其中 $s$ 是从靠近下侧测试的一端起量的相对横距。对 $x\ge N r$ 用[原来的尾积分](straight.md#只留下两个有界的翼)。再按 $dr/r$ 积分，用该页 (5)，即得 (2)。

## 角度批次的迭代

写 $M(j,k)=m_{2^{-j}}(k\ell)$。存在常数 $A,H_0$，对任意整数 $H\ge H_0$ 和 $j\ge 2A H^2$ 有
$$
 M(j,k)\le C_1 2^{-H}P_k+\tfrac12 M(j-\lceil A H^2\rceil,k+\lceil A H\rceil).
                                                                    \tag{3}
$$
为证此式，令 $\eta=\delta=2^{-H}$。按顺序取二进数 $N,M_0,M,F$，使
$$
       N^{-\chi},\quad K M_0^{-\chi},\quad M F^{-\chi}
                     \le 2^{-H}.
$$
每步取同时满足几何条件的最小值，各数的对数均为 $O(H)$，只依赖 $\chi$ 和固定的比较常数。取 $j-\lfloor A H^2/2\rfloor\le i<j$，在 (2) 中令 $b=2^{-i}$。由[阶梯下界 (3)](straight.md#共线起步)及角度单调性，
$$
       M(j,k)\le 2 A_b(k\ell)/b\le 2 C_b(0,2^k)/b .
$$
对本批 $i$ 平均。$Q_k(8b)$ 中 $\log(F/\eta)\lesssim H$，每个角被 $[8\delta b,512b]$ 覆盖至多 $C H$ 次。按[角带差的求和](straight.md#对数时间的合计)，所有差项及多出的 $\delta m_{512b}$ 项平均后，乘 $P_k$ 至多为
$$
 C_2\left(A^{-1}+H2^{-H}\right)
            M(j-\lceil A H^2\rceil,k+\lceil A H\rceil).
$$
先取 $A$ 足够大，使其也覆盖 $\log_2 F$ 的常数，再取 $H_0$ 足够大，得 (3)。

对充分大 $j$ 取 $H=\lfloor (j/(4A))^{1/3}\rfloor$，连续迭代 $H$ 次。剩余角度指标仍至少为 $j/2$，压强指标共增加 $O(H^2)$。由末项的[半圆盘上界](polygon.md#结论)，得
$$
               M(j,k)\lesssim 2^{-H}P_{k+O(H^2)} .
$$
按单调性插值，得到 (1) 中 $m_b$ 的结论。再用 (2)，仍以当前 $H$ 选择几何参数，把 $P_k Q_k(8b)$ 直接上盖为 $C H m_{512b}(k\ell+\log F)$。稍减小 $c$、放大 $C$ 后，得到 $C_b(0,2^k)$ 的结论。

## 直臂和割线

[孤立圆角的单侧上界 (3)](tip.md#圆角的单侧上界)只用到 $m_b$ 的上盖，额外项是 $C b^2P_k$。故
$$
  \sup_{0<R\le2^k}|E_b(\log R)|/b
       +\int_0^{k\ell}\!\!\int_0^b J_\infty(e^t,\theta)\,d\theta\,dt
                         \lesssim B_k(b).
$$
对割线用[全前缀平滑比较 (4)](tip.md#有限割线)，令其中 $v=b$，只取一个 $n\asymp b^{-1/8}$，$\phi=\pi/(2n)$。在该式对 $U_{4\phi}$ 的积分上用[有号原始函数 (1)](../modular/variation.md#单个开角)。具体地，$\lambda=4\phi$，$C_\lambda'$ 分部积分后付 $C\lambda^{2/3}P_k$，$N_\lambda$ 及 $V_*$ 项付 $C\lambda^{1/12}P_k$。远端权为 $(\lambda/\theta)\mathbf1_{\theta\ge\lambda/128}$，乘 $J_\infty$ 后积分，$\theta\le\sqrt{\lambda}$ 的部分用上面的角带结论，其余至多付 $C\sqrt{\lambda}P_k$。平滑函数多读的两端固定长度区间仍可用相同上盖，负时间用单点界。所有固定倍数、固定正幂的角度替换只调整 $c,C$。于是得到 $Y-F_b$ 的结论。

## 用两次有方向的圆角替换控制力

对同半径双肩，用[两处圆角的原格图形](../secant/cap.md#相切时的混合项)，令 $D=R\tan(b/2)$。在整张尖角图形上，先削左侧的凸角，再补右侧的凹角。与弧形相比，两处尖角相距 $2D$ 的图形在[转平方向](straight.md#转平两端)正是一段长 $2D$ 的斜坡，作平移使两端高度相反即可。左右两端的局部替换各自满足下界。

* 左端删一块。实际尖角形在左端孤立尖角形之外还给出了右翼，故删除同一块产生的熵差更大。
* 右端添一块。远处左翼先下折又被削圆，所以待补的实际图形包含于右端孤立凹角形内。给定更少，添同一块产生的熵差更大。

这些比较可在同一个大方框内逐次用强次可加。两块仅在切点处相遇，边界不计。周长变化与孤立角各自相同。让方框趋于整面，每一项的扣周长熵差均至少为 $E_b(\log R)$，凹角用[互补公式](../secant/cap.md#孤立的圆角)。平端有界平移不改变极限的扣周长差，这可在[转平积分](straight.md#转平两端)中逐点使用平移不变性，截线端只留下同一份直角常数。由[圆弧的实际差值](../secant/work.md#再换回两弧)得
$$
            2R\int_0^b I_v(R,R)\,dv
                  \le C_b(0,2D)-2E_b(\log R).                     \tag{4}
$$
因此对 $R\le2^k$，$R I_{b/2}(R,R)$ 由 $C_b(0,2^k)/b$ 和 $C b^2P_k$ 上盖。由半径单调及[两侧作功的精确式](tip.md#力和作功)，得到 (1) 的第二行。

## 在好前缀上求和

取[长前缀](prefix.md#选择前缀)的 $T_i\le k_i\ell-\sqrt{k_i}$，$P_{k_i}\lesssim k_i$。令 $k=\lceil T_i/\ell\rceil$。每个固定 $b$ 都有
$$
             \limsup_i B_k(b)/T_i
                   \lesssim e^{-c(1+|\log b|)^{1/3}} .
$$
故在送过格距极限后的经验表上，(1) 中各个非负积分项的期望以 $b=2^{-j}$ 读取时可再乘任意固定次幂的 $1+j$ 求和。具体地先对固定有限张表及有限的角度档次用非负连续截断，时间窗求和时每点只以固定次数出现，再用单调收敛。对零角可先取连续上盖，支在两倍角度内。这里对每个固定角度最终都有足够的右端余量，不把这个论证当成有限格距上一切角度的共同可和上界。
