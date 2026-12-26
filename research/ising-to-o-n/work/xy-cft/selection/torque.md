# 反角阶梯的转矩控制整根直线尾部

**原格定理，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的共同转角和格胞平均。以下只用[矩形的割线和费用](../modular/mean.md#共同的尺度代价)、[无限轮廓的互补](../modular/complement.md#无限轮廓的互补增量和两端的斜率)、[局部角式](../secant/corner.md#局部式)和[多边形的刚性移动](../modular/trapezoid.md#刚性移动)。不使用异侧薄带比较或任何先验的消角结论。

## 阶梯和尾部估计

令 $0<b\le1/16$，$R\ge1$，$a=R\sin b/2,\ d=R\cos b/2$。取阶梯
$$
        f(x)=
          \begin{cases}
              a & x<-d,\\
              -x\tan b& -d\le x\le d,\\
              -a&x>d .
          \end{cases}
$$
这里 $a,d$ 分别是 $R\sin b$ 与 $R\cos b$ 的一半。图形为 $y<f(x)$，即[两反角的转平图形](straight.md#转平两端)经平移后的版本。沿右水平线从折点量距离 $l$，根增量记为 $-k_{b,R}(l)$，左水平线上为 $k_{b,R}(l)$。两端的反号由互补和半周转动得到。置 $K_b(l)=K(\pi-b,l)$，$m_b(t)=\int_0^{e^t}lK_b(l)\,dl$。图形包含右侧的水平下半面，又包含于右折点的无限凹角，故
$$
               0\le k_{b,R}(l)\le K_b(l).
$$
存在与 $b$ 无关的[可用费用](polygon.md#端点的局部误差) $L$，使
$$
 \boxed{\quad
           \int_0^\infty l k_{b,R}(l)\,dl
                     \le m_b(\log R)+C L(\log R),\qquad
           \int_R^\infty l k_{b,R}(l)\,dl\le C L(\log R).
       \quad}                                                      \tag{1}
$$
半圆盘只能直接控制零阶矩。下面用有号的转矩比较控制一阶矩。

## 两个半矩形

用 $H\to\infty$，取 $H>10R$。在 $H<B<2H$ 上平均框深。将图形截在 $-H<x<H,\ y>-B$ 得 $D$，另取矩形
$$
            D^\pm=(-H,H)\times(-B,\pm a),\qquad
                           D^-\subset D\subset D^+ .
$$
刚性转动的速度取 $v=(a-y,x)$，对每张图形的边界都有
$$
               \int (v\cdot n)h\,dl=0
$$
其中 $n$ 为外法向。此为[多边形变分](polygon.md#顶点转动)中用实际根增量、尚未替换为无限角的等式。转动不改变平均熵。即使变分先按几乎处处参数成立，也可用共同旋转不变性固定到当前图形。

将 $D$ 的左半边界读数减去 $D^+$ 左半边界的读数，右半减去 $D^-$ 的右半，不在 $x=0$ 增加竖边。减掉的两半矩形的总转矩记作 $T_{H,B}$。先看这些差的符号。

* 左水平边上 $h_D-h_{D^+}\ge0$，速度法向分量 $x<0$。右水平边上 $h_D-h_{D^-}\le0$，速度法向分量 $x>0$。两处差的贡献均非正。
* 左壁上的差非负，右壁上的差非正。两壁速度的法向分量分别为 $y-a\le0$ 和 $a-y\ge0$，故这些差也非正。
* 底边上的差贡献非负，但其绝对值只需
    $$
          H\int_{-H}^H [h_{D^-}(x,-B)-h_{D^+}(x,-B)]\,dx
                = H[S_2'(2H,B-a)-S_2'(2H,B+a)] .                  \tag{2}
    $$
    $S_i'$ 为平均矩形熵在第 $i$ 个边长上的偏导。式中两项分别是底边平移积分，且差非负。由[矩形共同费用](../modular/mean.md#换成平均矩形)的固定比例割线及凹性，
    $$
          S_i'(u,v)=s_*+O(H^{\gamma-1})\qquad (u,v\asymp H)
    $$
    其中 $0<\gamma<1$。具体地，导数从下由相应条带率控制，从上用长度固定比例的割线，固定比例矩形的半周长余量共同主项抵消。对 $B$ 平均 (2)，两段长度 $H$ 的积分在内部相消，只剩两端各 $2a$ 长度，故总代价为 $O(aH^{\gamma-1})\to0$。

矩形每半段的顶边和底边转矩按反射相消，壁上的增量关于壁的中点对称。由此
$$
        T_{H,B}
          =-\frac{B+a}{2} S_1'(2H,B+a)
                          +\frac{B+3a}{2} S_1'(2H,B-a).
$$
将两份 $S_1'$ 换为 $s_*$ 后恰为 $a s_*$。对余量先将 $B$ 分别平移成 $B+a$ 与 $B-a$，重叠区只留 $O(a)$ 的系数，端区长度为 $O(a)$ 而系数为 $O(H)$。除以 $H$ 后，平均误差仍为 $O(aH^{\gamma-1})$。这里 $R,b$ 先固定。

## 力臂的抵消

沿中段从左端量弧长 $u$，记无限图形的读数为 $p(u)$。速度法向分量为
$$
          (a-y)\sin b+x\cos b
                = u-R/2+a\sin b .
$$
对中段及替换掉的两小段矩形顶边，按穷竭和单点界取极限，矩形顶边读数趋于零。由互补 $p(R-u)=-p(u)$，常数 $a\sin b$ 的积分消失。两条水平边的差先只保留距折点不超过 $M$ 的部分，其余和两壁的非正项都舍去。由上节的符号及 $D$ 的总转矩为零，先令 $H\to\infty$，再令 $M\to\infty$，得到
$$
        2\int_0^\infty(d+l) k_{b,R}(l)\,dl
              \le a s_*+\int_0^R(u-R/2)p(u)\,du .                  \tag{3}
$$
因各端可先只取固定长度，这里未把两个可能发散的一阶矩直接相减。

设 $c_b=\int_0^\infty K_b(l)\,dl=(s_*/2)\tan(b/2)$。两个折点各有半径 $cR$ 的相合邻域。由[局部角式 (2)](../secant/corner.md#局部式)、中部的直线余量及[可用的半圆盘尾](polygon.md#端点的局部误差)，有
$$
 \begin{aligned}
     \int_0^R(u-R/2)p(u)\,du
         &= 2 m_b(\log R)-R c_b+O(L(\log R)),\\
     \int_0^\infty k_{b,R}(l)\,dl
         &=c_b+O(L(\log R)/R),\\
     \int_0^R l k_{b,R}(l)\,dl
         &=m_b(\log R)+O(L(\log R)).
 \end{aligned}
$$
第一式是在左半段用 $K_b$、右半段用其负的反射，再把线性项的上限从 $R/2$ 移至 $R$，常数项延至无穷。第二、三式以同样的右折点作比较。所有费用与 $b$ 无关。由
$$
                 a s_*=R(1+\cos b)c_b=(R+2d)c_b
$$
代入 (3)，即得 (1)。

## 用一条固定阶梯同时控制所有小角

记 $\ell=\log2$，$\chi=1-\sigma>0$，其中 $\sigma$ 取[实际压强费用](../modular/mean.md#共同的尺度代价)的指数。对所有 $k\ge1$，有
$$
 \boxed{\qquad
       \sum_{j\ge4}m_{2^{-j}}(k\ell)\lesssim P_k,\qquad
       m_b(k\ell)\lesssim\frac{P_k}{1+|\log b|}
                            \quad(0<b\le1/16).
       \qquad}                                                      \tag{4}
$$
只需在 (1) 用一次固定转角。不需要先对趋于零的转角作极限比较。

具体地，固定 $b_0=1/16$，把阶梯的右折点移到原点，取补集后上下反射。由[无限轮廓互补](../modular/complement.md#无限轮廓的互补增量和两端的斜率)，$k_{b_0,R}(l)$ 正是下列图形在 $(l,0)$ 的根增量，
$$
     E_R=\{(x,y):y<-\min(\tan b_0\,[-x]_+,R\sin b_0)\}.
$$
设 $R=e^t$。对正整数 $j$ 取
$$
        d_j=2^jR,\qquad H_j=2^{2j}R,\qquad
              \beta_j=\arctan(2^{-2j-1}\sin b_0).
$$
这里 $H_j$ 仅表示辅助截断半径。令 $W_j=\{y<-\tan\beta_j\,[-x]_+\}$。则
$$
              E_R\cap B(0,H_j)\subset W_j\cap B(0,H_j).
$$
事实上 $[-x]_+\le H_j$ 时弱角斜边的深度既不超过原斜边，又不超过 $R\sin b_0/2$。对 $j\ge j_0$ 及 $d_j\le l\le 2d_j$，给定 $W_j$ 的半径 $H_j$ 内部，盘外取全部点，记作 $W_j^+ = W_j\cup B(0,H_j)^c$。于是 $E_R\subset W_j^+$。由反单调性以及[局部角式 (2)](../secant/corner.md#局部式)对任意外部条件的控制，
$$
 \begin{aligned}
  \int_{d_j}^{2d_j}l K_{\beta_j}(l)\,dl
     &\le \int_{d_j}^{2d_j} l k_{b_0,R}(l)\,dl
                    +\frac{C d_j}{H_j}L(\log H_j).
 \end{aligned}                                                      \tag{5}
$$
确实 $h(E_R)\ge h(W_j^+)$，而 $W_j^+$ 在顶点的 $H_j$ 邻域内恰与弱角一致。这里的 $L$ 与 $j$ 无关。$j_0$ 只须使 $2d_j$ 在局部角式的固定比例内。

对 $j_0\le j<k$，将 (5) 在 $0\le t\le(k-j)\ell$ 上积分再求和。左侧每个 $2^{j+1}\le l\le 2^k$ 都被读了 $\ell$ 长度。右侧第一项对每个固定 $t$ 只用同一条阶梯的不交距离段，故由 (1) 总计至多 $C P_k$。误差的合计至多为
$$
            C\sum_{j_0\le j<k}2^{-j}P_{k+j}
                        \lesssim P_k\sum_{j\ge j_0}2^{-\chi j}.
$$
遗漏的 $l<2^{j+1}$，包括 $j\ge k$ 的情形，由[角总积分](../secant/corner.md#局部式)只付
$$
                m_{\beta_j}((j+1)\ell)\le C 2^j \beta_j\lesssim 2^{-j}.
$$
从而 $\sum_{j\ge j_0}m_{\beta_j}(k\ell)\lesssim P_k$。相邻 $\beta_j$ 的比值有共同正下界，每两档之间只隔固定多个二进角。用单调性及固定大角的半圆盘上盖得到 (4) 第一项，第二项再用一次单调性。

## 直臂、力和有限割线

设 $b_j=2^{-j}$，$J_\infty$ 为直臂角读数，$F_v$ 为实际割线，$U_b(t)$ 在本节表示单肩误差。取 $0<R,r\le2^k$，$R/r\in[1/\Lambda,\Lambda]$。则
$$
 \boxed{\begin{aligned}
  \sum_{j\ge4}\Bigg\{&
    \int_0^{k\ell}\left[
            \int_0^{b_j} J_\infty(e^t,\theta)\,d\theta
                     +Y(t)-F_{b_j}(t)\right]dt\\
      &+(R+r)I_{b_j}(R,r)
       +\int_{-\infty}^0
          [W_{b_j}(Re^s,re^s)+W_{b_j}(re^s,Re^s)]\,ds\Bigg\}
                         \lesssim_\Lambda P_k .
 \end{aligned}}                                                     \tag{6}
$$
下面只取足够小的角度，有限多个首项由[圆盘和直臂](../modular/sweep.md)、[末端力](../modular/pivot.md)及[单臂作功](../secant/work.md#作功的一致公式)上盖。

* 用[圆角的单侧上界 (3)](tip.md#圆角的单侧上界)中尚未套用下降率的两项及 (4)，有
    $$
            \sum_{j\ge4}\sup_{0<u\le 2^k}|E_{b_j}(\log u)|/b_j
                                      \lesssim P_k.
    $$
    由该页的单肩缺额下界给出 (6) 中直臂角积分的结论，利用的是 $X+Y$ 的可用费用及 $2\tan(b/2)-b=O(b^3)$。固定倍数的开角变化仍可和。
* 对 $v=b_j$，在[平滑比较 (4)](tip.md#有限割线)取 $n=2^{\lfloor j/8\rfloor}$，$\eta=v^{1/8}$。直臂积分刚已处理，单肩部分用[单肩各角带的和](../modular/solo.md#误差)，其余误差按 $v^{1/8}$ 求和。每个角带只用固定多次，时间上盖在两端新增的固定长度仍只付 $C P_k$，负时间用单点界。得到割线损失的结论。
* 对力先取 $r=R$。由[作功的一致公式 (4)](../secant/work.md#再换回两弧)，$R I_{b/2}(R,R)$ 至多为常数倍的
    $$
        m_b(\log R)+|E_b(\log R)|/b+L(\log(R\tan(b/2))).
    $$
    只对 $R\tan(b/2)\ge1$ 的角档用该式。相邻档的截断长度之比有共同的严格小于一的上界，故最后一项按局部费用在单位窗的共同上盖求和只付 $C P_k$。其它角档用[锐化力的上界](tip.md#力和作功) $R I_b(R,R)\lesssim R b^2$，和有常数上盖。按两半径单调把一般情形换成较小半径，得到力的结论。最后用[两侧作功的精确原始函数](tip.md#力和作功)，直接按上述圆角和力的上盖求和。

其中单个角带积分、割线损失及末端力还各自有 $C_\Lambda P_k/(1+|\log b|)$ 的上界，只用单调性。对单个作功的积分，可在上面的单臂作功原始函数中用末端力单调及 $|E_b(\log R)|/b\lesssim m_b(\log(2R))+CbP_k$，得到同一对数上界。这里 (6) 没有将末端力本身再按对数时间积分。

## 在已选前缀上的后果

由 (4) 在[普通前缀的共同极限](prefix.md#选择前缀)及[按压强计的版本](prefix.md#当前缀均值发散时)中，均有
$$
             \boxed{\quad \alpha=j_0=p_*=0,\qquad
                            x-f(0+)=x-y=n_* .\quad}                 \tag{7}
$$
确实 $\alpha=\lim_{b\downarrow0}a(b)/b$，而 (4) 给 $a(b)/b\lesssim(1+|\log b|)^{-1}$。其余由[双肩分解 (3)](work.md#前缀上的三项分解)及两份非负性得出。尚未由此排除方环闭口的一次增长率 $n_*$。
