# 真整层磁词的复时间上界和实时间极限

**格点定理，研究推导待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。只用[盒二点比较](../../infrared/scale.md)、[严格的磁幂上界](../../large-charge/magneticpower.md)、[逐色配对](../../os/cluster.md)和[整层正转移](../action/transfer.md#原整层一步无零空间)。下面把[连续场的截断延拓](../../os/time.md)做到每个格距的真实转移幂上。不要求全格距收敛、柱曲率、一条子列上的统一双端幂或二点共形。

## 结论

$A$ 是真实无限平面的正自伴一步转移，$\Omega=1$，$H_R=-R\log A$。令
$$
    a_R^2=R^{-3}\sum_{|x|_\infty\le R}\langle s_0^1s_x^1\rangle ,
          \qquad X_j=s_{(0,y_j)}^{i_j}/a_R .
$$
$R\ge1$，每个 $y_j\in\mathbb Z^2$ 可以任取，任取实分量 $i_j$。对 $n\ge2$、$\Re z_j>0$，写
$$
 S_R(z)=\langle\Omega,
        X_1 e^{-z_1 H_R}X_2\cdots e^{-z_{n-1} H_R}X_n\Omega\rangle,
 \qquad \delta=\min_j\Re z_j,\quad M=\max_j |z_j|,\quad
       L=\max(1,\lfloor R\delta\rfloor).
$$
则有绝对常数 $C$，使
$$
 \boxed{\qquad
       |S_R(z)|\le
          (C a_L/a_R)^n
             [\log(e+n)+\log(1+M/\delta)]^{n/2}.
       \qquad}                                                     \tag{1}
$$
特别 $a_L/a_R\lesssim \max(1,\delta^{-3/2})$。同一估计中的 $n$ 不用随 $R$ 截断。先沿任一磁场收敛列送格距，只要点单位分母与 $a_R$ 可比，所得真转移矩在正热隙上局部一致收敛，实时间边值依温和分布收敛。各空间位置 $y_j/R$ 可分别趋于固定位置，允许相等。

式 (1) 用于磁词在真空的作用和配对，不是对任意两端的整层算子范数断言。其一项应用是[原格磁交换子检测四点非零应力](timelike.md)。

## 归一化与有限的截断范围

若 $R\delta<100$，只用 $|S_R|\le a_R^{-n}$ 和 $a_L\ge c>0$。其余情形将物理半径换成 $L$，因 $H_R=(R/L)H_L$，把所有 $X_j$ 的单位也换成 $a_L$，只须证 $\min_j\Re z_j\ge1$、$\max_j |z_j|\le 2M/\delta$ 时对数项的估计。下文的 $z_j$ 已换至此单位。

令 $k=\lfloor L/8\rfloor,\ h=k/L$，各点的自伴夹心为
$$
                  Y_j=A^k (s_{(0,y_j)}^{i_j}/a_L)A^k .
$$
用[转移高次矩](../action/transfer.md#不用物理能带宽度依赖的常数)中取谱根的部分，有
$$
             \|Y_j\|^2\le a_L^{-2}\sum_{m\ge1}g(2mk)
                         \le C_1\log(e+L),                         \tag{2}
$$
其中 $g(r)=\langle s_0^1s_{r e_0}^1\rangle$。确实[两尺度估计 (1)](../../infrared/scale.md#结论与临界点)和盒和单调性给 $g(2mk)\lesssim a_L^2/m$。在 $m>L^D$ 改用 $g(2mk)\lesssim (m L)^{-1-\eta}$ 和 $a_L^2\gtrsim L^{-2}$，取充分大固定 $D$ 即可。没有使用相对行和一致有界。

以 $Y_j^{(p)}=Y_j\mathbf1_{\{|Y_j|\le\sqrt p\}}$ 表截断，$p\ge1$。记
$$
           F_p(w)=\langle\Omega,Y_1^{(p)}
                 e^{-w_1H_L}Y_2^{(p)}\cdots
                 e^{-w_{n-1}H_L}Y_n^{(p)}\Omega\rangle .
$$
各隙实部正时，$|F_p|\le p^{n/2}$。在 $w_j=z_j-2h$，去掉全部截断正是原来要算的真转移矩。由 (2)，$p\ge C_1\log(e+L)$ 时已完全去掉。

## 正整数热步上的双指数误差

仅在各 $w_j$ 为非负整数除以 $L$ 时，按从右向左的次序用未截断点组成长度 $l\le n$ 的准备 $V$，包括下一枚插入前的间隙。对下一枚 $Y$ 有
$$
                  \|Y^m V\|^2
                    \le [C_2\log(e+m+l)]^{m+l}.                   \tag{3}
$$
左右反射拼接后，所有磁点沿时间相隔至少 $2k$ 个整步。任一标签的二点行和至多 $C_2\log(e+m+l)$，因为按时间排列第 $r$ 个邻点费用至多 $C/r$。用逐色 Wick 上盖，每次取一条未配腿再和其余腿配对，即得 (3)。空间点可重合。

令 $p\ge p_0=C_3\log(e+n)$，$C_3$ 充分大。在谱投影 $|Y|>\sqrt p$ 上，取 $m=\lfloor e^{c_0 p}\rfloor$，$c_0>0$ 充分小。由 (3)，
$$
 \|(Y-Y^{(p)})V\|^2
         \le p^{1-m}[C_2\log(e+m+l)]^{m+l}
         \le C\exp[-c\exp(c_0 p)] .
$$
最后一步用 $C_2\log(e+m+l)\le p/4$，且 $p^{1+l}$ 可由 $2^m$ 吸收。逐项换成截断时，左侧仅有截断后的链，代价至多 $p^{n/2}$。对 $2p$ 也这样做，得到
$$
              |F_{2p}(w)-F_p(w)|
                         \le C\exp[-c\exp(c_0p)]                  \tag{4}
$$
在上述全部整数热步成立，增大 $C_3$ 即可吸收词长和幂次。

## 从格点补到一整条实射线

固定 $c_*=1/4$。断言 (4) 对所有实 $w_j\ge c_*$ 成立，允许减小 $c_0$。归一化差
$$
                    f=(F_{2p}-F_p)/(2(2p)^{n/2})
$$
在右半平面乘积上有界于一。只需 $p<C_1\log(e+L)$。取足够小的绝对 $c_4>0$，满足 $c_4<c_0$ 和 $c_4 C_1<1/2$。置 $D=\lfloor e^{c_4 p}\rfloor$，则 $D/L$ 足够小，有限个小 $L$ 可增大 $C_3$ 使不必处理。

在每个 $w_j$ 附近取最近整数格点及其两边各 $D$ 个相邻格点。中央插值的绝对系数和为 $O(\log(e+D))$。确实以步长为一时，目标坐标 $x\in[-1/2,1/2]$，节点 $r=-D,\ldots,D$ 的系数模为
$$
          \frac{(D!)^2}{(D+r)!(D-r)!}
          \left|\frac{x}{x-r}\right|
                         \prod_{j=1}^D |1-x^2/j^2|
                    \lesssim (1+|r|)^{-1}.
$$
一个变量的插值误差为 $O(2^{-D})$，由半径 $c_*/2$ 的 Cauchy 公式对插值节点多项式直接估计。逐变量换成插值，误差至多 $C n[C\log(e+D)]^n2^{-D}$。格点值部分用 (4) 乘同样的插值范数。取 $C_3$ 充分大，使 $n\le e^{c_4p/4}$。故回到未归一化差后仍有 $C\exp[-c\exp(c_4p)]$ 上界。

## 复隙与边界

对 $w_j=z_j-2h$ 置 $w_j-c_*=r_j e^{\mathrm i\theta_j}$，$|\theta_j|<\pi/2$。沿
$$
                        w_j(s)=c_*+r_j e^{\mathrm i\theta_j s}
$$
作三线估计。$\Re s=0$ 时所有值都是上一节的实数；$0\le\Re s\le b=\pi/(2\max_j|\theta_j|)$ 时 $\Re w_j(s)\ge c_*$。全角为零时不需延拓。由于 $1-1/b\gtrsim (1+M/\delta)^{-1}$，在 $s=1$ 得
$$
      |F_{2p}(w)-F_p(w)|
        \le 2(2p)^{n/2}
                \exp\!\left[-\frac{c\exp(c_4p)}{1+M/\delta}\right].
$$
从 $p=C_5[\log(e+n)+\log(1+M/\delta)]$ 开始不断加倍，直至 (2) 允许去掉全部截断。取 $C_5$ 充分大，后续差的和至多常数，首项至多 $p^{n/2}$，得到 (1)。

在磁场收敛列上，由[分离点收敛](../../ward/flux/chart.md)先知正整数热步趋向任意固定严格正实热隙时的极限。正常族及逐变量恒等定理给对应的全纯极限，正是[连续时间延拓](../../os/time.md)；位置随格距收敛时同样成立。最后对任一 Schwartz 测试 $g$ 置
$$
           f_R(s)=\int S_R(s+\mathrm i t_1,\ldots,
                                     s+\mathrm i t_{n-1})g(t)\,dt .
$$
在 $0<s\le1$，对 $s$ 任意固定阶导数都可用 Cauchy–Riemann 关系移到 $g$，故由 (1) 统一至多 $C_{g,n,k}s^{-2n}$。在 $s=1$ 展 Taylor 式至 $2n$ 阶并用积分余项倒推到 $s=0$，余项的权 $s^{2n}$ 正好使支配收敛可用。固定 $R$ 的边界本来就是实际酉演化。因而即使时间次序任意，真时间窗矩也收敛到相应 Wightman 边值。允许部分隙原来还留有固定正热时间，对其余隙做同一论证。
