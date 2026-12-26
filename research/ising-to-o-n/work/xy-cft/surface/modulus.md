# 用单正方向和离散 Hilbert 变换控制分裂一腿的振幅

**原格引理，研究推导待复核。** 在[真中介](relay.md)的三维临界自由 XY 及合格半径 $r\ll R$ 上，仍取 $y=Re_1$，$Q=2y$ 或 $Q=y'+y''$，$y',y''\in y+Q_{C_0 r}$，$d_Q=1$ 或 $d_r$。$\Gamma=b_R^2/(d_r d_Q)$。定义
$$
              f_Q(u,v)= F(u+v,Q)/\Gamma .
$$
这里 $u+v$ 表两枚正标签。对 $u,v,u',v'\in Q_{C_0r}$，$|u-v|\ge c_0 r$，置 $l=|u-u'|+|v-v'|$。若 $0<l\le c_0r/2$，则
$$
        \boxed{\qquad
        |f_Q(u,v)-f_Q(u',v')|
          \ \lesssim\ \frac1{1+\log(r/l)}+\frac rR .
             \qquad}                                               \tag{1}
$$
特别不需控制 $d_r/d_l$，也不需 $l$ 合格。常数可依赖 $c_0,C_0$ 和合格条件。这一结论只用指定半径的逐点及裂腿比较，故在有相同估计的其它半径上也适用。

## 统一有界的 Hilbert 空间分解

先在 $|u|,|v|\le C_1r$（$C_1$ 固定充分大）使用[两端裂腿上界](relay.md#只在指定的几个半径使用裂腿)。即使 $u=v$，仍有 $0\le f_Q(u,v)\lesssim1$。写 $Q=y'+y''$，同点时取两者为 $y$。置 $p(u)=G(y'-u)/a_R\asymp1$。由[任意整数背景的矩阵不等式 (2)](../../switch/background.md#同时对所有端点的矩阵不等式)，取 $B=y', x=y''$，核
$$
                  A(u,v)=f_Q(u,v)/(p(u)p(v))
$$
在总和为零的实测度上为负半定。确实除以两个 $G$ 后，上界是常数核。以原点为锚，
$$
             A(u,o)+A(o,v)-A(o,o)-A(u,v)
$$
半正定且对角有统一上界。将其实现为向量内积，另加三个一维分量，再乘回两个 $p$，给出
$$
            f_Q(u,v)=\langle X(u),Y(v)\rangle,\qquad
                         \|X(u)\|+\|Y(v)\|\lesssim1 .               \tag{2}
$$
此处两个向量族可以不同。正的标量 $G(y'-y'')$ 只在推出负半定性时约去，未用它的下界。

对同一位移 $b$，只要各变量仍在上述区域，有
$$
            |f_Q(u+b,v+b)-f_Q(u,v)|\lesssim |b|/R .                 \tag{3}
$$
按[整组位移 (3)](relay.md#只在指定的几个半径使用裂腿)沿 $e_1,e_1+e_2,e_1+e_3$ 移动整团即可。此时两端反射范数至多 $C b_R/d_r$ 和 $C b_R/d_Q$，它们的积正好是所用单位的常数倍。

## 沿有投影间隙的方向

取
$$
             h\in\{ e_1,\ e_1\pm e_2,\ e_1\pm e_3\}.
$$
设 $p_0=(u-v)\cdot h>0$，$0<m\ll p_0$ 为整数。在 $|t|\le p_0/4$ 的整数段内，$g(t)=f_Q(u+t h,v)$ 非降。事实上将 $u+t h$ 反射到 $u+(t+1)h$，中垂面把 $Q$ 与两枚正标签隔开，即可用[单腿反射](../pole/signal.md#一般阶与单腿反射)。若反射面是坐标半整面，同一证明仍适用，穿面镜像边的因子为 $\exp(b_x\cos(2\delta_x))$。它已在[折叠的稳定系数 (4)](../../embedding/association/harmonic-fold.md#折叠后的系数)中处理，未改变单腿比较的奇偶条件。

令 $n=\lfloor p_0/(4m)\rfloor$，只须处理 $n\ge2$。由 (2)，
$$
   \left|
      \sum_{\substack{1\le i,j\le n\\i\ne j}}
              \frac{f_Q(u+i m h,v+j m h)}{i-j}
   \right|\lesssim n .
$$
这是把两个向量列分别补零到 $\mathbb Z$，再对其中一个用卷积核 $1/k$（$k\ne0$）。其 Fourier 乘子在 $0<\theta<2\pi$ 为 $\mathrm i(\pi-\theta)$，取 $\sum_{k\ne0} e^{\mathrm i k\theta}/k$ 的 Abel 极限即得。因此在 Hilbert 空间值的 $\ell^2$ 上范数至多 $\pi$。

由 (3)，以 $g((i-j)m)$ 代替分子，总误差至多 $C(r/R)n\log n$。合并 $i>j$ 与 $j>i$ 的项，所得和至少是
$$
       (g(m)-g(0))\sum_{k=1}^{n-1}\frac{n-k}{k}
                   \gtrsim(g(m)-g(0))\,n\log n.
$$
故 $g(m)-g(0)\lesssim 1/\log n+r/R$。从移后位置出发可处理负步长。若 $p_0<0$，先交换两个标签，移动另一枚，再按 (3) 整体平移。总之，只要 $m\ge1,\ m\le |(u-v)\cdot h|$，
$$
   \big|f_Q(u\pm m h,v)-f_Q(u,v)\big|
              \lesssim
     \frac1{1+\log\big(|(u-v)\cdot h|/m\big)}+\frac rR .            \tag{4}
$$
当两个量可比时用一致上界。

## 经过一个有三个投影间隙的位置

先用 (3) 将 $v'$ 移至 $v$，只需比较 $(u,v)$ 和 $(u+b,v)$，$|b|\le l$。只考虑 $l/r$ 足够小的情形。取整数基
$$
          h_1=e_1,\qquad h_2=e_1+e_2,\qquad h_3=e_1+e_3 .
$$
两两点积均为正，且有某个 $h_j$ 满足 $|(u-v)\cdot h_j|\gtrsim r$。在 $[\sqrt{rl},2\sqrt{rl}]$ 中可取整数 $k$，使
$$
             |(u+k h_j-v)\cdot h_i|\ge c\sqrt{rl}
                          \qquad (i=1,2,3).
$$
只须取固定充分小的 $c>0$，对每个 $i$ 删去至多 $2c\sqrt{rl}+2$ 个整数。由 (4)，将 $u$ 和 $u+b$ 各移 $k h_j$ 的代价均满足 (1)。在移后位置把 $b$ 按这三个基向量展开，每个整数系数为 $O(l)$。逐次移动时各投影仍有至少 $c\sqrt{rl}/2$ 的间隙，故 (4) 对三段分别应用，仍是 (1) 的上界。合并得证。

同一结论允许 $y$ 在 $|y|\asymp R$ 的任意方向。取主坐标为位移绝对值最大的一轴，再换符号使各坐标非负。只须用上面三个 $h_i$，外团在这三个方向上的投影仍有固定间隙，(2)–(4) 及最后一步均不变。
