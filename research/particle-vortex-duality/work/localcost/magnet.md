# 大磁密度下真实 GG 压强的三半次修正

**研究推导，待复核。** 在[大密度幂次界](growth.md)上确定下一项系数。只用齐次、无荷的原 GG，物理电荷、四次耦合及共同校准固定。实质量平方增量 $t$ 在固定紧段。先逐层送周期体积，再取[连续磁密度代价](../convex/constant.md#结论)，最后送密度趋于无穷。

## 结论

令 $C=e^2/(4\pi^2)$，$Q(B)=|B|^2/(2C)$，$J_t(B)=A(t,B)-Q(B)$，并取[单荷自由标量指数的常数](../determinant/index.md#结论)
$$
       \alpha=\frac{\eta(3/2)}{4\pi},\qquad
       \lambda=\sqrt{4\pi}\,\alpha
                      =\frac{\eta(3/2)}{\sqrt{4\pi}},\qquad
       \eta(p)=\sum_{j\ge1}(-1)^{j-1}j^{-p}.
$$
磁通按一单位 $2\pi$，$b=|B|$。有
$$
  \boxed{\qquad
     J_t(B)=\lambda b^{3/2}
                      +O\!\left(\frac{b^{3/2}}{(\log b)^{3/2}}\right)
                               \qquad(b\to\infty).
        \qquad}                                                     \tag{1}
$$
对全部方向和上述质量段一致。因而对任一非零固定 $q$，$g_q(x)=q x/(4\pi |x|^3)$，
$$
       \lim_{r\downarrow0}\left[
           \int_{r<|x|<1} J_t(g_q(x))\,dx
                      -\alpha |q|^{3/2}\log(1/r)\right]
                       \quad\text{存在且有限}.                      \tag{2}
$$
这里的场能量使用连续磁密度代价。未由 (2) 直接认同真点单极在全部格距及荷量次序下的定标。

## 只收窄中心化曲率

沿用[指定三周期的高层窗口](atom.md)，$a=a_h=d5^{-h}$，$g=e\sqrt a$，$\ell=-\log g$，$N>h$，$s=5^{N-h}$。终点格步边长 $n$，物理边长 $P=na$。对指定 $K=k$ 记
$$
    B_n=k/P^2,\qquad \mu_n=(2\pi/e)a^{3/2}B_n .
$$
先固定 $h$。当 $|\mu_n|\le2\ell^6$ 时，该文 (1) 还允许在终点要求
$$
             \|X-\mu_n\|_\infty\le\ell^5,\qquad
                                \|Z\|_\infty\le\ell^2 .            \tag{3}
$$
具体将该文在各层的加窄指数 $11/2$ 换为 $5$，面惩罚基准改为 $L=\ell_j^{39/8}$，保留 $\Lambda=\ell_j^{15/4}$。在[同层回修 (5)](atom.md#同一事件内的面惩罚)只取
$$
      u=16L\,2^m,\qquad 0\le m\le\lfloor(\log_2\ell_j)/16\rfloor.
$$
最大阈值为 $O(\ell_j^{79/16})$，回到本层及降一层乘 $5^{3/2}$ 后都小于对应的五次幂。多阈值的收益仍是某个 $\ell_j^{-\beta}$，只须把指数取小。试探后未回修的中心化面至多 $C'\ell_j^{5+1/4}$。试探能收益用 $\Lambda^2\gg\ell_j^7$，回修用 $L^2\gg\ell_j^7$，均未改变方向。二进积分的指数尾现在用 $L/\Lambda=\ell_j^{9/8}$，仍可支付格点密度及任意固定格距幂。其余常面和标量检查原样适用。这样给定 $K=k$ 后，全部高处成功及 (3) 的概率仍至少为 $\exp(-C_M P^3 a^M)$。以下固定 $M=1$，另将锐窗取到足以使用[整环面的小角比较](lift.md#结论)。

在终点用有限 $N,n$ 的原无移除折叠作用 $V_h$，以 $I(k)$ 表 (3) 及 $K_h=k$ 上 $e^{-V_h}$ 的积分。$I(0)$ 用零周期及相应的零中心窗。由[成功事件的共同正积分](period.md#共用见证边长)和以上概率，
$$
   \left|-\frac1{P^3}\log\frac{I(k)}{I(0)}
          +\frac1{P^3}\log\frac{\mathbb P(K=k)}{\mathbb P(K=0)}\right|
                      \le C_1 a .                                   \tag{4}
$$
这里两端截断在同一个有限环面。未把极限站项和有限层的作用混用。给定 $B$，取 $k$ 为 $P^2 B$ 的最近整数向量。真实配分比的每体积负对数先送 $n$ 后送 $N$ 恰给 $A(t,B)$，见[周期原子极限](../convex/constant.md#周期原子与大偏差)。

## 恒角平移和标量积分

选择最小的充分高 $h$ 使
$$
       |\mu|=(2\pi/e)a^{3/2}b\le \ell^6 .
$$
随 $b\to\infty$，有 $h\to\infty$，$\ell\asymp\log b$ 及 $c\ell^6\le|\mu|\le\ell^6$，因为相邻格距固定相差五倍。先固定这一 $h$，再按 (4) 作两个内极限。对充分大的 $n$ 有 $|\mu_n|\le2\ell^6$。

取一份主角为常数 $g\ast^{-1}\mu_n$ 的终点圆周联络 $U^0$。其存在性由[谐和平移](../diagonal/winding.md#谐和部分与双副本)和 $g\mu_n=2\pi k/n^2$ 给出。逐键把 $U$ 乘上 $U^0$，恰将 $I(0)$ 的键域保 Haar 体积地双射到 $I(k)$ 的键域。两端的实际面主角都在小角内，中心化面逐面相同。两端标量域也完全相同。

对每一对键表分别用[整环面标量积分 (1)](lift.md#结论)。其 Maxwell 项的差恰为 $n^3|\mu_n|^2/2=P^3 Q(B_n)$。对两份软钉磁核，在[近恒场行列式 (2)](gaussian.md#结论)中分别取
$$
        \theta=a^2 B_n,\quad 0;\qquad
        \delta=C_2 g\ell^5,\qquad
        \rho=C_3 g\ell^6,\qquad \tau=g^2 .
$$
这里第一个参数在两端分别是 $a^2 B_n$ 和零。的确，[极小提升的中心化估计 (2)](lift.md#结论)给出 (1) 所需的逐面上界，三向平均以外的闭面都恰当。故逐对给定键表的标量积分比有同一个每站负对数，误差一致，可先作两面比较再积分全部圆周键。得到
$$
  -\frac1{n^3}\log\frac{I(k)}{I(0)}
      =\frac{|\mu_n|^2}{2}+s^3 d_*(a^2B_n/s^2)
              +O\!\left((g\ell^5)^{3/2}+g^2\ell^{C_4}\right)+o_n(1).
                                                                    \tag{5}
$$
$d_*$ 是[无限格常面回路和](gaussian.md#结论)。其中 $g^2\ell^{C_4}$ 包括全部折叠和原软钉余项，$o_n(1)$ 在固定 $N,h$ 后使用。三半次扰动界来自[闭路对根平均的一次项消去](gaussian.md#对根求和消去扰动的一次项)。若只对两份回路损失作平方根三角不等式，所得相对误差不足以在 (2) 积分。

先令 $n\to\infty$，再令 $N\to\infty$。由 (4)–(5) 与[常场的系数](gaussian.md#常场的系数)，
$$
    \left|J_t(B)-\lambda b^{3/2}\right|
       \le C_5 a + C_5 a^{-3}
                      \left((g\ell^5)^{3/2}+g^2\ell^{C_4}\right).
$$
这里 $a^{-3}|a^2 B|^{3/2}=b^{3/2}$。又 $a^2 b\asymp g\ell^6$，除以 $b^{3/2}$ 后第一份括号项给 $O(\ell^{-3/2})$，其余均比任意负对数幂小。这证明 (1)。真实作用中的质量、四次自相互作用和角涨落都已计入比较，系数的计算只涉及确定常面。

将 (1) 用于 $g_q$，首项的球壳积分为 $\lambda|q|^{3/2}\log(1/r)/\sqrt{4\pi}$。余项在原点按 $dr/(r\log^{3/2}(1/r))$ 绝对可积，即得 (2)。再加任意 $L^2$ 扰动，余项之差仍绝对可积，由[点核内估计 (3)](growth.md#点核内的扰动)。

## 支撑恒源与大源压强

令 $\widehat B=B/|B|$。对所有 $H\in\partial_B A(t,B)$，有
$$
     H=\frac B C+\tfrac32\lambda\sqrt b\,\widehat B
                                    +O\!\left(\sqrt{b/\log b}\right).
                                                                    \tag{6}
$$
事实上对任意单位 $u$，取二次幂 $p\asymp b/\log b$。由[余项斜率的二分](growth.md#余项的斜率)，
$$
   (H-B/C)\cdot u
     \le \frac1{2C}
       +\frac{J_t(B+p u)-J_t(B)}p+O(\sqrt p).
$$
末项是各尺度上 $2^{-j}J_t(2^ju)$ 的和，由[幂次界 (1)](growth.md#结论)控制。代入 (1)，商中的误差至多 $O(b^{3/2}/(p\log^{3/2} b))$，而首项的 Taylor 余量至多 $O(p/\sqrt b)$。合起来不超过 (6) 的误差，对全部单位 $u$ 取上确界即可。这里没有对未知光滑性的余项直接求导。

反过来给定 $H$，记 $r=|H|$。任意 $B\in\partial_H G(t,H)$ 满足 (6) 的支撑关系。$r$ 趋于无穷时 $b$ 也趋于无穷，因为有界球上的 $A$ 有一致斜率界。由 (6) 先得 $B=CH+O(\sqrt r)$，再代回可得
$$
 \begin{aligned}
      B&=CH-\tfrac32\lambda C^{3/2}\sqrt r\,\widehat H
                                    +O\!\left(\sqrt{r/\log r}\right),\\
   G(t,H)&=\tfrac C2 r^2-\lambda C^{3/2}r^{3/2}
                          +O\!\left(r^{3/2}/(\log r)^{3/2}\right).
 \end{aligned}
$$
最后一式直接用 $G(t,H)=Cr^2/2-J_t(B)-|B-CH|^2/(2C)$。支撑向量可能不唯一，以上两式对其全体一致。
