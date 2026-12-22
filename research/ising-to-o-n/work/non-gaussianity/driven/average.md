# 逐切口允许任意选择的多尺度一次时间替换

**研究推导，待复核。** 用[近对二阶逼近](short.md)的条件，$N\ge3$、W、可积纪录，零场固定非负光滑紧支普通窗 $f,g$。$w$ 为固定非负光滑紧支测试。测度
$$
           dQ_R=d\mu_{fg}(\gamma)\,w(I_s)ds,\qquad 0<s<T
$$
用真正的时间切口。记 $q=\lim_R\|Q_R\|=\alpha\int w(G*f)(G*g)$。取 $J_r=\int_{|x|_\infty\le r}G(x)\,dx$，定义
$$
     U_r^+(s)=J_r^{-1}\int_s^T
                       \mathbf1_{\{|I_t-I_s|_\infty\le r\}}\,dt ,
     \qquad
     U_r^-(s)=J_r^{-1}\int_0^s
                       \mathbf1_{\{|I_t-I_s|_\infty\le r\}}\,dt .
$$
取任意有限组互异的[合格小尺度](triad.md#可用的小尺度) $0<r_J<\cdots<r_1\le1$，同一合格常数，均为二进长度。则
$$
    \boxed{\qquad
       \limsup_R\int
          \left|\frac1J\sum_{j=1}^J U_{r_j}^\pm(s)-\alpha\right|^2dQ_R
                        \le C\left(\frac1J+r_1\right) .
       \qquad}                                                       \tag{1}
$$
牛顿平台时所有二进长度均可用。这里将两个方向分别处理。取限时先在固定长度表上送格距，常数与长度表无关。

故在 (1) 的上极限后送 $J\to\infty$ 和 $r_1\downarrow0$，对模不超过一的切口读数 $A_R(\gamma,s)$，有
$$
       \boxed{\quad
       \int A_R\,dQ_R
           \ \simeq\ \frac1{\alpha J}\sum_{j=1}^J
                              \int A_R U_{r_j}^+(s)\,dQ_R .
       \quad}                                                       \tag{2}
$$
误差对 $A_R$ 一致，允许读取以 $s$ 为止的任意硬势、前缀资料，甚至整条桥与切口。前后可换。$A_R$ 也可依赖整张长度表，但各个 $j$ 上用同一份 $A_R$。有统一二阶矩也足够。这与[单尺度整桥替换 (4)](short.md#只向后取一对)的区别在于把选择放进了第一次时间积分。

## 两个尺度的交叉项

只证 $+$ 号。先把非负积分中的首末端放大到同一个公共大窗 $h$，因 (1) 的平方没有用到端窗。以下 $q$ 用这份 $h$，$p=G*h$。由一次和两次有序时间，$p$ 在紧集上光滑有界，
$$
        \lim_R\|Q_R\|=q,\qquad
        \lim_R\int U_r^+\,dQ_R=\alpha q+O(r).
$$
对 $0<r\le l$ 为两枚合格长度，断言
$$
       \limsup_R\left|\int U_r^+ U_l^+\,dQ_R-\alpha^2 q\right|
                                \lesssim l+r/l .                    \tag{3}
$$
记三个位置为 $x,x+a,x+b$，$|a|_\infty\le r$，$|b|_\infty\le l$，$x$ 为切点。分成 $x+a$ 先到和 $x+b$ 先到两类。$N\ge4$ 用[交替色的三次访问](../tensor/palette.md#更多交替颜色)。$N=3$ 时，[三色误差](../tensor/color.md#保留访问次序)对每个次序的绝对值上界与[近对 (2)](short.md#与一次时间相乘)的证明相同，至多
$$
                  C\left(G(b)^2+G(b-a)^2\right).
$$
事实上三种中间点的误差相同，上界用较远的配对，下界用中间点 $x+b$ 时该次序本身非负。该界在两类次序上都可用。由合格条件及 $\sigma<3/2$，
$$
       \int_{|b|_\infty\le 2l}G(b)^2\,db
                                 \lesssim l^3G(le_1)^2 .
$$
所以这份误差积分除以 $J_r J_l$ 至多
$$
       C\frac{r^3 l^3G(le_1)^2}{J_r J_l}
                    \lesssim \frac{G(le_1)}{G(re_1)}
                    \le r/l .
$$
末步由正 Yukawa 混合。$x+b$ 先到时的参考项有中间因子 $G(b)G(b-a)$，同样上控。

$x+a$ 先到时，参考项为
$$
     \frac{\alpha^3}{J_r J_l}
         \int w(x)p(x)\,G(a)G(b-a)\,p(x+b)\,dx\,da\,db
$$
且 $a,b$ 有所述限制。用 $p(x)$ 代替 $p(x+b)$ 付 $O(l)$。对 $r\le l/2$，$b$ 积分为 $J_l(1+O(r/l))$，因为平移造成的差落在边长相差 $O(r)$ 的两层胞之间，并且 $l^3G((l/2)e_1)\lesssim J_l$。对 $r>l/2$ 用同一积分的 $O(J_l)$ 界即可。再积 $a$，得 (3)。所有位置的近对极限都按[分格的高矩界](../offdiagonal/separate.md#用途和近对)先去格点对角，特别包括两枚后时刻处在同一停留的情形。

将 (3) 及一阶式放进 (1) 左侧。二进长度互异使
$$
          \sum_{i,j}\frac{\min(r_i,r_j)}{\max(r_i,r_j)}\le3J .
$$
即得 (1)。取 $r=l$ 的 (3) 本身也给每级的二阶上界。

## 牛顿平台上同时保留中间实走

在 $U_r^+$ 内只积满足
$$
                  \sup_{s\le u\le t}|I_u-I_s|_\infty\le \Lambda r
$$
的时刻，记作 $U_{r,\Lambda}^+$。牛顿平台时 (2) 可以换成此版本，对任意模不超过一的 $A_R$ 仍一致，最后再令 $\Lambda\to\infty$。因为 $J_r=J_1 r^2$，[晚回访 (1)](back.md#零场下离开大邻域后的晚回访)恰给
$$
       \lim_{\Lambda\to\infty}\lim_{r_*\downarrow0}
          \sup_{0<r\le r_*}\limsup_R
              \int (U_r^+-U_{r,\Lambda}^+)\,dQ_R=0 .
$$
这里只主张对删去远返以后的差有一阶界。还能在每枚切口上只读到首次超过 $\Lambda r$ 的到达步为止，首次离开以后的时间不再需要。由于可把 $A_R$ 取作误差的符号，上述平均在 $L^1(dQ_R)$ 下趋于 $\alpha$。此处既未要求整条实走曲线已在零场连续收敛，也未把尺度间的时间当作独立。
