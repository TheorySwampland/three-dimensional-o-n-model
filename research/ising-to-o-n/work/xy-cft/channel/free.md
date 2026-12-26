# 自由外盒上的无迹模板预测也有严格超过三半的幂

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。固定 $r$，用[无迹读数类](strict.md) $\mathcal C_r$，记 $p_n(F)=E[F\mid s_{\partial Q_n}]$，$\partial Q_n$ 是半径 $n$ 的格立方最外一层。则有 $\epsilon_r>0$ 使
$$
    \boxed{\qquad
       \left\|\sup_{F\in\mathcal C_r}|p_n(F)|\right\|_{L^2(Q_{4n},{\rm free})}
                        \le C_r n^{-3/2-\epsilon_r}.
       \qquad}                                                     \tag{1}
$$
这与[固定一圈检验 (P)](../stress/fixed.md#两个测试)使用同一真实自由盒和同一层角记录，指数尚未达到该检验的三。自由盒的反向密度目前只有[正阶对数矩](../entropy/log.md)，不能直接把[全格的严格幂](strict.md)逐点移到自由盒。以下只在高频部分使用这个方向的比较，并对整张位置表而非单点使用。

## 固定一张共同壁

以下先固定 $F$。记 $q$ 为 $Q_{3n}$ 的自由图，$p$ 为全格，$Y$ 是 $\partial Q_{\lfloor n/2\rfloor}$ 的全部真角。写
$$
          m_x(Y)=E[F_x\mid Y],\quad F_x=\tau_x F,\qquad
          I=Q_{\lfloor n/10^4\rfloor},\quad J=Q_{\lfloor n/10^3\rfloor}.
$$
$x\in J$ 时 $m_x$ 在两图是同一函数。下证对某个 $\epsilon>0$ 有
$$
                   E_q\sum_{x\in I} |m_x|^2\le C_r n^{-\epsilon}.    \tag{2}
$$
说明如何用它。给定 $x\in I$，先由 $Q_{4n}$ 删边至 $Q_{3n}-x$，原 $\partial Q_n$ 角的密度被新边缘乘以固定常数支配。由[任意记录与删边](../../ising-ii/annulus/twist.md#任意记录与删边集合)及切口分片，常数一致。平移回去，原来的二阶平方至多是 $C E_q |E_q[F_x\mid s_{x+\partial Q_n}]|^2$。$Y$ 在 $x+Q_n$ 内且隔开 $F_x$ 和后一个记录，故还有 $C E_q |m_x|^2$ 的上界。对 $I$ 取平均即得固定读数的 (1)。

## 全部位置同时的矩

取 $X$ 为 $Q_{\lfloor n/100\rfloor}$ 内的真角。$X,Y$ 在 $q$ 下的联合密度相对两侧真实边缘积仍有一致的 $3/2$ 阶矩。事实上[两侧自由乘积支配](../../ising-ii/annulus/twist.md#有限图定理)及[真实边缘换算](../../ising-ii/compact.md#真实边缘下的可积性)均在有限图使用，所需曲率用增边比较放回全格即可。对任意 $\sum|h_x|^2\le1$，$\sum_{x\in J}h_x F_x$ 在 $q$ 下有统一八阶矩，由[自由盒权平方和](../smoothing/weight.md#结论)及二点五次幂得到。故[向量预测 (1)](vector.md#同一记录上的所有预测)给出
$$
                    E_q\Big(\sum_{x\in J}|m_x|^2\Big)^2\le C_r .     \tag{3}
$$
这里只用了局部阵列在自由盒内区的权矩，不需要一个已给定角壁的最大相关界。

## 只在高频部分反向比较

取[完整闭合外部的平滑 (2)–(3)](closed.md#结论)，把半径取为 $\lfloor n/100\rfloor$，参数 $L=n^\delta$，$\delta>0$ 固定充分小。对每个 $x\in I$ 用同一平移核 $P$，其所及的中心都在 $J$ 内。令
$$
              M_x=\sum_y P(y)m_{x+y},\qquad
                    T=\sum_{x\in I}|m_x-M_x|^2 .
$$
在全格中按 $Y$ 读数压缩，$E_p|m_x-M_x|\le C e^{-c L}$。因 $\sum|P|\le C$，有 $p(T>n^{-10})\le C e^{-c'L}$。$T$ 只读 $Y$，故用[反向对数矩 (1)](../entropy/log.md#自由内盒反向密度的正阶对数矩)，
$$
                       q(T>n^{-10})\le C n^{-c_1\delta}
$$
其中 $c_1>0$ 固定。卷积的二阶算子界与 (3) 给 $E_q T^2\le C$，从而 $E_q T\le C n^{-c_2\delta}$。关键是坏表只付整张预测的平方和，不能对每个位置单独付一次概率。

## 自由盒中的平滑项

令 $\kappa>0$ 小于[盒壁的严格幂 (1)](strict.md)和 $1/100$。于是 $a_m=C_r m^{-\kappa}$ 满足[高指数尾的归一化条件](tail.md)。特别在同心半径 $256 l_m$、$l_m=2m+2r+4$ 的自由盒内，
$$
                    \|B_m(F)\|_2\le C_r m^{-\kappa}.
$$
在 $q$ 的中心区域中，任意一座平移后仍有这一上界，只须相应大自由盒放得下，按删去大自由盒的穿壁键作单向比较即可。

取 $m=\lfloor n^{1-\rho}\rfloor$，$\rho>0$ 固定，令
$a=L^B/\lfloor n/100\rfloor$，其中 $B$ 是平滑核中的固定指数。对 $M_x$ 的权按边长 $2m+1$ 的方格分块，换成块平均 $b_i$。按[平滑权的分块](derivative.md#一张平滑权)，权二阶误差至多 $C m a^{5/2}$，在 $q$ 下用自由盒的权二阶界及条件 Jensen 后，预测二阶误差同阶。每块的和可先投到本块的全部外部，各自二阶范数至多 $C_r m^{3/2-\kappa}$。因 $(2m+1)^3\sum |b_i|\le\sum |P|\le C$，有
$$
               \|M_x\|_{L^2(q)}
                    \le C_r(m a^{5/2}+m^{-3/2-\kappa}).
$$
取 $\rho$ 足够小使 $(1-\rho)(3/2+\kappa)>3/2$，再取 $\delta$ 足够小使 $5B\delta/2<\rho$。两项均为 $O(n^{-3/2-\epsilon'})$，某个 $\epsilon'>0$。结合高频部分即得 (2)。

最后用[固定盒的角频率截断](derivative.md#同时对本盒所有函数取上确界)在 $\lceil\log(2n)\rceil$ 处取全部字符。每个角频率先投到所需空间类别及内部不变部分，所得模有统一常数界。余项在给定本盒外任意角时一致小于任意负幂。只多付固定对数幂，故有 (1)。
