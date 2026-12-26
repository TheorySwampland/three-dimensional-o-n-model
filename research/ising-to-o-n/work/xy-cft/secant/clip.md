# 同一条斜切线上的截平角与无限角

**原格定理，研究推导待复核。** 在三维自由 XY 的 $\beta_\chi$ 作[共同转角、格胞平移](../modular/mean.md)。取 $P_k,\ell=\log2,\chi=1-\sigma$ 如[同侧两翼](../selection/same.md)，$K_c(l)=K(\pi-c,l)$，$k_{c,R}(l)$ 为[阶梯的右平台](../selection/torque.md#阶梯和尾部估计)上的负根增量。这里证明在任一固定倍数的距离内，右平台与无限角的差在一段角度上由**同侧**两翼控制。不使用一般异侧薄带的比较、消角结论或其下降率。

## 结论

固定 $D\ge1$，取二幂 $M\ge64 D$，$0<\rho\le2^{-10}$，$u=M b/\rho$ 充分小，$J\ge2$ 为整数，$0<\delta<1/2$。用 $m_c[i]=\int_0^{2^i}lK_c(l)\,dl$，记
$$
 \begin{aligned}
 \mathcal E_k(u;J,\delta)
   =\sum_{j\ge0}2^{-j}\Big[&
     (1+\delta)m_{512u}[k+j+J]-m_{\delta 2^{-j}u}[k+j+J]\\
       &+\sum_{s\ge J-1}2^{-s}m_{512u}[k+j+s+1]\Big].
 \end{aligned}
$$
则对 $k\ge1$，$R=e^t$，
$$
 \boxed{\begin{aligned}
  &\frac1{bP_k}\int_{b/2}^{b}dc\int_0^{k\ell}dt
           \int_R^{DR}l[K_c(l)-k_{c,R}(l)]\,dl\\
  &\hspace{13mm}
      \lesssim D M^{-\chi}+ M\rho+
             \frac{M^2}{\rho}\frac{\mathcal E_k(u;J,\delta)}{P_k}.
 \end{aligned}}                                                     \tag{1}
$$
常数与全部几何参数无关。将 $b$ 沿连续的二进角度分档平均后，$\mathcal E_k/P_k$ 可以取得任意小，见末节。于是对任何固定 $D$，检测右平台在 $[R,DR]$ 的角矩时，可用无限角恢复零角处可能遗留的质量。另由[转矩上盖 (1)](../selection/torque.md#阶梯和尾部估计)，整段右平台只付与 $D$ 无关的费用。

## 只用同侧的输入

用[一根薄带对一根斜翼 (2)](../selection/power.md#一根薄带对一根斜翼)的 $\Phi$。在同一水平半面外的两组有界测试，若第一组在 $x<0$、第二组在 $x>r$，且距直线均不超过 $hr$，则
$$
                     I(A:B\mid H)\le\Phi(h,r) .
$$
这里 $H$ 为给定的整个水平半面，$h\le1/64$。两组的子系统可移入条件。按[同侧差在间距上的积分](../selection/power.md#在间距上先求和)，
$$
             \int_0^{2^k}\Phi(48u,x/6)\frac{dx}x
                       \lesssim u\mathcal E_k(u;J,\delta).          \tag{2}
$$
具体地，$\Phi$ 的第 $j$ 项取两折点间距 $q=2^{j-2}x/6$ 与 $3q$。固定左角 $v\le192u\,2^{-j}$，右角为 $192u$。读数之差按 $dq/q$ 积分后至多为
$(\log 3)[K_{512u}(l)-K_v(l)]$，这是[支线平移 (2)](../selection/same.md#两条折线的比较)及换元相消。$l\le 2^{k+j+J}$ 时按 $v=\delta 2^{-j}u$ 分段。更远的 $l$ 用沿左支线平移 $2q$ 的下界，乘 $l$ 积分后上盖为 $Cq\int_{2^{k+j+J-1}}^\infty K_{512u}(l)\,dl$，再按 $dq/q$ 积分并分档即得 (2)。这里只用了 $\Phi$ 本身的估计，没有使用任何异侧量到 $\Phi$ 的归约。

另一项输入为[有限框内折线两侧的估计 (2)](../selection/straight.md#一段折线的双侧截断)。在 $Q_H=(-H,H)\times(-2H,2H)$ 内，两张给定图形都与同一折线的下侧相同。若折线满足该处斜率、端部和高度限制，则在 $|x|\le H/2$ 上，沿横坐标积分的根增量绝对差至多为 $C L(\log H)/H$，$L$ 为可用费用。它来自上下平移、两个端角及根增量的弱单调性。特别地，比较时允许框外的两组条件完全不同。$H$ 为 $R$ 的固定小倍数时，对 $H<1$ 的有界小尺度可用单点界补上。

## 截住对侧，保留一条完整的切线

把阶梯逆转回[共线起步](../selection/straight.md#共线起步)的方位。用斜率 $s=\tan c$ 作参数，置
$$
 d_s(x)=s(x-R)_+,\qquad
 e_s(x)=s\min(x,0)+d_s(x) .
$$
在 $x>R$ 的共同右射线上，沿支线量 $l=(x-R)/\cos c$，两图下侧的根增量之差为
$$
              p_{e_s}(x)-p_{d_s}(x)=K_c(l)-k_{c,R}(l)\ge0 .
$$
且 $l\,dl\,dc=(x-R)\,dx\,ds$。所求积分的空间部分只须放大到 $R<x<R+DR$。

将 $[\tan(b/2),\tan b]$ 分成至多 $C M$ 段，每段 $[s_0,s_1]$ 长度 $\Delta=s_1-s_0\le s_0/(4M)$，可用等长剖分。定义
$$
 \begin{aligned}
 P&=\{y<0\},\qquad H_0=\{y<s_0(x-R)\},\\
 A&=\{-2MR<x<0,\ s_1x<y<0\},\\
 T&=\big(P\cap\{x>-2MR\}\big)\setminus(H_0\cup A),\qquad
                   L_0=H_0\cup T .
 \end{aligned}
$$
$A$ 完全在旧切线 $H_0$ 之外。事实上 $|x|\Delta\le s_0R/2$。这是只让角度增加一小段的用处。在 $x>R$，$L_0$ 恰为 $H_0$。在 $[-MR,R]$，它一侧保留斜率 $s_1$ 的左翼，另一侧保持中段水平。

令 $z=x-R$，
$$
         f(z)=\min\{z_+,(2MR-z)_+\}.
$$
从 $s_0$ 到 $s$ 的变化只在 $z>0$ 添加
$$
          B_s=\{z>0,\ s_0 z<y<s_0 z+(s-s_0) f(z)\}.
$$
这份增量连续收尾，$0<z<MR$ 上恰是所需斜翼。对 $R<x<R+DR$ 的根，将 $e_s$ 的左翼斜率先增至 $s_1$，这只缩小条件，故给根增量上界。改后这张图与 $L_0 B_s$ 在 $Q_{MR}$ 相同。图 $d_s$ 与 $L_0 A B_s$ 也在该框中相同，折点都在中央四分之一区内。由上述折线估计，把两份增量换到这两张图，每个 $s$ 的未加权积分损失至多为 $C L(\log(MR))/(MR)$。于是
$$
 \begin{aligned}
 &\int_{s_0}^{s_1}ds\int_R^{R+DR}(x-R)
                                  [p_{e_s}(x)-p_{d_s}(x)]\,dx\\
 &\hspace{9mm}\le I(A:B_{s_1}\mid L_0)
                         +C\Delta (D/M)L(\log(MR)).                 \tag{3}
 \end{aligned}
$$
确实替换后的差仍非负，乘以 $f(z)$ 再扩大到整张 $B_{s_1}$ 的扫掠区域。沿 $s$ 的进入次序展开就是右侧的条件互信息。两点并列只排除零测放置。无界条件 $L_0$ 的含义同[同侧薄带](../selection/same.md)，移动部分始终有界。这里不从一个给定异侧的条件互信息中直接挖去任何额外条件。

## 将新增斜翼的起点右移

记
$$
       g(z)=\min\{(z-\rho R)_+,(2MR-z)_+\},\qquad 0\le f-g\le\rho R .
$$
把 $B_{s_1}$ 中斜率增量所乘的 $f$ 换成 $g$，所得记为 $F$，剩余部分记为 $G$。链式公式给
$$
        I(A:B_{s_1}\mid L_0)= I(A:F\mid L_0)+I(A:G\mid L_0 F).
$$
将第一项里的 $T$ 并给 $A$ 只会增加上界。按旧切线方向取正交坐标，以 $(R,0)$ 为原点，第一坐标为
$$
                         X=\frac{x-R+s_0 y}{\sqrt{1+s_0^2}} .
$$
则 $A T$ 在 $X\le0$，$F$ 在 $X\ge \rho R/2$，两者都在 $H_0$ 的上方且离边界不超过 $12 M b R$。同一转角和平移平均保持不变，故由同侧输入，
$$
                 I(A:F\mid L_0)\le\Phi(48u,\rho R/2).
                                                                    \tag{4}
$$
右端两组测试均有界。由于进一步缩短了测试起点附近的增量，左边所多的全部条件与新测试之间有真正的平直空隙。

对第二项有
$$
                  I(A:G\mid L_0 F)
                          \lesssim \Delta \rho M\, L_1(\log R)       \tag{5}
$$
其中 $L_1$ 可用，常数及所取费用与 $M,\rho$ 无关。事实上以参数 $0\le v\le1$ 把右边界的增量写成 $\Delta[(1-v)g+v f]$，竖直速度至多为 $\Delta\rho R$。要比较的两图只差左端 $A$，支在 $x<0$。$z\in[0,2MR]$ 的每个小段上都可用半宽 $H=R/8$ 的方框，把中心平移到图上。具体在 $z=0,M R,2M R$ 三处各用一框，$\rho R$ 和 $M R+\rho R/2$ 的折点分别也在相应框的中央四分之一区。先在这三框内保留距框心不超过 $H/2$ 的段。对其余段用半宽 $R/128$ 的框覆盖，每处新框可以避开全部折点。总共至多 $C M$ 框，各框都避开 $A$，斜率绝对值小于 $1/4$。以上折线估计逐框支付 $C L_1(\log R)/R$ 的未加权积分，乘竖直速度，再积 $v$，即得 (5)。

各角段求和并积 $0\le t\le k\ell$。在 (3) 的末项用 $P_{k+\log_2 M}\lesssim M^\sigma P_k$。在 (4) 用 (2)，只须取 $x=3\rho R$，上端至多 $2^k$。段数为 $O(M)$，故这一项合计至多 $C M u\mathcal E_k(u;J,\delta)$。其余项用 $\sum\Delta\lesssim b$，得到 (1)。

## 连续角档的平均

令 $b_i=2^{-i}$，取 $n\le i<n+N$，$M,\rho$ 先固定，$M/\rho$ 可取二幂。只要 $M b_n/\rho$ 足够小，(1) 左边对 $b_i$ 的平均至多
$$
 \boxed{\quad
   C\left[D M^{-\chi}+M\rho+
    \frac{M^2}{\rho}
      \left\{2^{\sigma J}
          \left(\delta+\frac{1+\log(1/\delta)}N\right)
                      +2^{-\chi J}\right\}\right].
      \quad}                                                        \tag{6}
$$
确实在 $\mathcal E_k$ 第一行先固定 $j$，对 $i$ 求和。两项角标相差至多 $C+j+\log_2(1/\delta)$，由单调性，所余角矩至多为这个数乘 $C P_{k+j+J}$。带 $\delta$ 的额外项直接用同一上盖。第二行按 $P_{k+j+s+1}\lesssim 2^{\sigma(j+s)}P_k$ 求和，$2^{-j}(1+j)2^{\sigma j}$ 可和，得到 (6)。不要求原格之后的压强均值，也不需要先选零角消失的序列。
