# 两个相反折点拉开后消去近展开角的右导数

**本页 (1) 的原证明暂停，结论已有独立证明。** (7) 使用的[异侧薄带](same.md#直线两侧也能分离)有链式不等式错误。以下 (2) 至 (6) 包括阶梯熵差的下界均不依赖该步。用[阶梯转矩 (4)、(7)](torque.md)可以直接得到 (1)、(1a)。

[两端不等角的独立证明](band.md)已给出异侧长斜翼的平均小量和按二进角档的可和上界，仍未给出原尝试中的角带差与幂次下降。

**原格定理及条件推论，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的[共同转角和格胞平均](../modular/mean.md)。沿用[薄带](same.md)中的记号 $\ell=\log2,\ \chi=1-\sigma>0$，写 $q=\chi^3/64$。对任意 $k\ge1$、$0<b\le1/16$，有
$$
  \boxed{\qquad
        m_b(k\ell)=\int_0^{2^k} l K(\pi-b,l)\,dl
                 \lesssim (1+|\log b|)^{-q} P_k .
     \qquad}                                                       \tag{1}
$$
这里不假设压强前缀均值有界。由此还得到[直臂零角和有限割线的估计](tip.md)。

由[全尺度压强上盖](../cofinal/bound.md)，在[所选前缀](prefix.md#选择前缀)上
$$
          \alpha=j_0=p_*=0,\qquad x-f(0+)=x-y=n_* .                \tag{1a}
$$
确实由 (1) 得 $a(b)/b\lesssim (1+|\log b|)^{-q}$，故 $\alpha=a'_+(0)=0$，其余由[双肩力的分解](work.md#前缀上的三项分解)直接推出。$n_*$ 是[方环闭口](../secant/ring.md#有号的完整前缀)的增长率除以 $2\pi$。$j_0$ 是[直臂角测度](prefix.md#选择前缀)在零角的质量，$p_*$ 是归一化的双肩力末端值。这里没有消去 $n_*$，也没有把前缀取等换成全时间窗的下界。

## 一段折线的双侧截断

用 $L(t)$ 表[可用费用](polygon.md#端点的局部误差)，可在各处以共同上盖增大。对 $H\ge1$ 取
$$
        Q_H=(-H,H)\times(-2H,2H).
$$
设 $y=g(x)$ 在 $|x|<H$ 内为连续有限折线，$|g|\le H/2$，斜率绝对值至多 $1/4$，在 $x<-H/4$ 和 $x>H/4$ 分别为直线。记 $p_-(x),p_+(x)$ 为图形在 $Q_H$ 内下侧、上侧各自的根增量，根在 $(x,g(x))$。则
$$
   p_-+p_+\ge0,\qquad
   H\int_{-H/2}^{H/2}(p_-+p_+)\,dx\lesssim L(\log H).              \tag{2}
$$
因此两份图形只要在 $Q_H$ 内都等于该下侧，给定各自整图后的根增量之差的绝对值，在同一中央段也有 (2) 的上界。事实上两者都在 $-p_+$ 与 $p_-$ 之间，按反单调性和弱单调性即可，无穷图形先取有限穷竭。

证明沿用[孤立圆角的端部处理](../secant/line.md#先在有限方框内读)，把两个方向一起算。平移整条折线等价于平移对面的水平底边，保留深 $H$ 的完整矩形作条件，由[矩形割线](../modular/mean.md#共同的尺度代价)得
$$
                 \int_{-H}^H p_\pm(x)\,dx
                              \le s_*+O(L(\log H)/H).
$$
可先将垂直位移积分，再取位移到零。端截线与根外另一格点相遇只排除零测方向，折线各段和端点按[有限平移](../modular/complement.md#有限截断的小量)处理。对于一端的外段，设直线倾角为 $\theta$，两侧端角为 $\beta,\pi-\beta$，其中 $\sin\beta=\cos\theta$。按[局部角式 (1)、(2)](../secant/corner.md#局部式)，从截点读到横坐标绝对值 $H/2$，两份积分之和为
$$
    \frac{s_*}2\cos\theta\,[\cot(\beta/2)+\tan(\beta/2)]
                         +O(L(\log H)/H)=s_*+O(L(\log H)/H).
$$
两端抵消主项，中段非负，即得 (2)。这条估计在中段折点距离退化时仍有效。

## 共线起步

给 $0<b\le1/16$、$u\ge0$，用两条无限折线
$$
   d_u(x)=\tan b\, (x-u)_+,\qquad
   e_u(x)=\tan b\,\min(x,0)+d_u(x).
$$
记 $p_{e_u}(x)$ 为给定 $e_u$ 的下侧、在 $(x,e_u(x))$ 读出的根增量，$p_{d_u}$ 类似。两图在 $x>u$ 处共用一条射线。令
$$
 \begin{aligned}
 F_b(u)&=\tan b\int_u^\infty[p_{e_u}(x)-p_{d_u}(x)]\,dx,\\
 C_b(u,v)&=\int_u^v F_b(w)\,dw,\qquad v\ge u .
 \end{aligned}
$$
在右射线上以离折点的距离 $l$ 作参数。由[凹角互补与总积分](../secant/corner.md#局部式)，$p_{d_u}=-K_b(l)$，写 $c_b=\int_0^\infty K_b(l)\,dl=(s_*/2)\tan(b/2)$。图形 $e_u$ 的下侧在 $d_u$ 下侧以内，又含有过根的切线半平面，所以
$$
       -K_b(l)\le p_{e_u}\le0,\qquad
                 0\le F_b(u)\le c_b\sin b\lesssim b^2 .
$$

$u=0$ 时 $e_0$ 是一直线，拉到 $u=R$ 时中间出现长 $R$ 的水平段。用[凸角积分](polygon.md#结论) $A_b(t)=\int_0^b m_s(t)\,ds$，有不付末端费用的原格下界
$$
             \boxed{\qquad C_b(0,R)\ge A_b(\log R).\qquad}         \tag{3}
$$

### 转平两端

把 $e_u$ 绕原点顺时针转 $b$，在新坐标 $(X,Y)$ 中成为
$$
 f_{b,u}(X)=
  \begin{cases}
      0 & X<0,\\
     -X\tan b & 0\le X\le u\cos b,\\
     -u\sin b & X>u\cos b .
  \end{cases}
$$
在 $Q_H$ 内取下侧相对于水平下半面的熵差，扣去周长差乘 $s_*/2$，再取负号，记为 $D_H(b,u)$。周长差是 $u(1-\cos b-\sin b)$。令 $H\to\infty$，所得 $D(b,u)$ 在固定一参数后关于另一参数局部绝对连续。写 $p_{\rm m}(x)$ 为原图 $e_u$ 在 $0<x<u$ 处的根增量，$p_{\rm r}(l)$ 为右射线读数，则
$$
 \begin{aligned}
 \partial_u D(b,u)&=\sin b\int_0^\infty p_{\rm r}(l)\,dl+
                                       \tfrac12s_*(1-\cos b)=F_b(u),\\
 \partial_b D(b,u)&=\int_0^u x p_{\rm m}(x)\,dx+
             u\cos b\int_0^\infty p_{\rm r}(l)\,dl+\tfrac12 s_*u\sin b .
 \end{aligned}                                                     \tag{4}
$$

说明截断。有限框按格点进入或离开次序展开，再对格胞平移积分，移动面积权是 $-\partial f\,dX$。在活动的直段，并列只排除零测转角和平移。两段交点的运动不另给面积项。中央段 $-\partial_b f\,dX=X\sec^2 b\,dX=x\,dx$，另一参数的速度为零。右端水平段的速度取负后分别为 $\sin b,u\cos b$。固定参数紧区间上，中央及右段任一固定有限长度按穷竭和单点界取极限。右段的剩余直线中部用半圆盘可积尾。右截点处有直角，在长 $H/2$ 的端段按[局部角式 (2)](../secant/corner.md#局部式)，积分留下 $s_*/2$，误差为 $O(H^{\gamma-1})$，$\gamma<1$。和周长项合并后得 (4)。这些上界在所取参数紧区间上可积，故先沿一条路径从 $b=0$ 或 $u=0$ 积分，得到极限存在，两式均按积分意义成立。亦可参照[双肩转平](../modular/fillet.md#转平两端)。

第一式给 $D(b,R)=C_b(0,R)$。在中央段同样有 $p_{\rm m}(x)\ge -K_b(u-x)$，只须把条件放大到单个 $d_u$ 的下侧。由此和右射线的下界，有
$$
 \begin{aligned}
   \partial_b D(b,u)
       &\ge-\int_0^u x K_b(u-x)\,dx-u c_b\cos b+\tfrac12 s_*u\sin b\\
       &= m_b(\log u)+u\int_u^\infty K_b(l)\,dl .
 \end{aligned}
$$
用 $(1+\cos b)c_b=s_*\sin b/2$。从零积到 $b$ 得 (3)。

## 只留下两个有界的翼

以下取 $R=2^k$。因 $F_b\ge0$，有
$$
           C_b(0,R)\le C b^2+
                    \frac1{\ell}\int_1^R C_b(r,2r)\frac{dr}{r}.     \tag{5}
$$
事实上每个 $2\le w\le R$ 都读了 $\ell$ 长度，前段用 $F_b\lesssim b^2$。

令 $N\ge16$ 为二进数，$K=8N$。对 $1\le r\le R$ 取整面测试区
$$
 \begin{aligned}
 A_r &=\{-K r<x<0,\ x\tan b<y<0\},\\
 B_r &=\{r<x<K r,\ 0<y<(x-r)\tan b\}.
 \end{aligned}
$$
记 $P=\{y<0\}$，$J_b(r)=I(A_r:B_r\mid P\setminus A_r)$。有
$$
 C_b(r,2r)\le J_b(r)+C b\left[
      \frac{L(\log(Kr))}{K}
       +\frac{L(\log(Nr))}{N}\right] .                              \tag{6}
$$
在 $F_b(w)$ 取 $r\le w\le2r$，按横坐标分段。

* 在 $w<x<N r$，两图分别与 $P\setminus A_r$、$P$ 加上 $\{w<x<Kr,\ 0<y<d_w(x)\}$ 后的图形在 $Q_{K r}$ 内相同。各自应用 (2)，将本段换成两张整面图形的读数，积分代价合计至多为 $C b L(\log(Kr))/K$。换后的差仍非负。把横坐标积分放大到 $K r$，再按格点进入次序合并，所得是 $J_b(r)$ 中先给上侧翼在 $w=2r$ 的那部分，再测其余部分的条件信息，至多为 $J_b(r)$。整面条件下仍只加入有限格点，按有限链式公式及穷竭即可。
* 在 $x\ge N r$，根增量差至多为 $K_b((x-w)/\cos b)$。积分至多为 $C\int_{c N r}^\infty B_0(l)\,dl$，乘 $r\tan b$ 给 (6) 中第二项。

## 对数时间的合计

用[双侧薄带 (7)](same.md#直线两侧也能分离)的参数。取 $D=2K$，$h=2K b$ 充分小。由 (3)、(5)、(6)，有
$$
 \frac{A_b(k\ell)}{bP_k}\lesssim
           b+N^{-\chi}
        +K\big[M_0^{-\chi}+\eta+M F^{-\chi}+Q_k(2K b)\big] .        \tag{7}
$$
这里平移后的费用用 $P_{k+j}\lesssim 2^{\sigma j}P_k$，因而除以 $N$ 后留下 $N^{-\chi}$。$Q_k$ 是固定倍数之间的角带差加一个小余项，以下只用它的平均。

取大整数 $n$，$b_j=2^{-j}$，$n\le j<2n$。固定本批几何参数，取 $\delta=1/n$。在任一角度上，区间 $[2\delta K b_j,128 K b_j]$ 的覆盖次数至多为 $C\log n$。用 $m_c$ 对角度的单调性，或直接将正差逐项相消，再用[一阶矩上界](polygon.md#结论)，得到
$$
    \frac1n\sum_{j=n}^{2n-1} Q_k(2K b_j)
         \lesssim \log(F/\eta)\,\frac{\log n}{n}\,F^\sigma .        \tag{8}
$$
确实 $m_{128K b_n}(k\ell+\log F)\lesssim P_{k+\log_2 F}$，$n\delta=1$。另一方面，$m_{2^{-2n}}(k\ell)\le 2 A_{b_j}(k\ell)/b_j$ 对每个 $j$ 都成立。

具体取 $p=\chi^2/64$、$w=4p/\chi$，按下列幂向上取二进数，固定倍数可调，
$$
       N\asymp n^p,\qquad M_0\asymp n^w,\qquad
       M\asymp n^{2w},\qquad F\asymp n^{4w/\chi}=n^{1/4},
       \qquad \eta=n^{-2p}.
$$
几何参数满足所需各比例，且 $2K b_n$ 趋零。此时 (7) 中 $N^{-\chi}\lesssim n^{-q}$，$K M_0^{-\chi}\lesssim n^{-3p}$，$K\eta\lesssim n^{-p}$，$K M F^{-\chi}\lesssim n^{p-2w}$，(8) 再乘 $K$ 至多为 $C n^{p+\sigma/4-1}(\log n)^2$。于是右侧的平均为 $O(n^{-q})$，常数与 $k$ 无关。对 $b$ 用单调性插值即得 (1)。

由 (1) 回到[同侧和异侧的薄带](same.md#直线两侧也能分离)，固定 $D$ 后，两份 $h^{-1}\mathcal L_k$ 均一致于 $k$ 趋于零。确实先使 $M_0,M,F$ 足够大、$\eta$ 足够小，再把 $Q_k(h)$ 上盖成常数乘 $m_{64h}(k\ell+\log F)/P_k$ 即可。这里先用多角的差分得到 (1)，再回去估单个角度。
