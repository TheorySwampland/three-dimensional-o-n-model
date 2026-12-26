# 场端真实路在小目标上的全部固定上矩与一次以下的阶矩

**研究推导，待复核。** 取[外场净荷](net.md)的三维临界自由 XY、非零全格距磁极限及其中两种图。写
$$
     U_*=w^2d_s,\qquad 1\le r\le s,\qquad
           L_r=r^k b_r,\qquad c_r=U_*/b_r.
$$
在内区取 $k=2,3$，即一张格面或体格；整层取 $k=2$，齐次场还可取 $k=3$。$Q$ 是相应维数下边长 $r$ 的方块或立方体，完全在该文允许位置内。令 $\mu=\mu_{hh,h}$ 为[两端取全纵场的实色横向路](../arm/pairing.md)。记
$$
        D=\sum_{x\in Q}T_x,\qquad
        N_Q=\sum_{x\in Q}\mathbf1_{\{T_x>0\}}
$$
分别为该路的实际时间和不同访问点数。整层情形的积分先按有限场自由穷竭上极限读，再允许整层硬场极限。常数不含 $s/r$ 和图大小。

## 同一系数贯穿一次矩两侧

有
$$
 \boxed{\qquad
         \int D^p\,d\mu\le\int N_Q^p\,d\mu
                        \le C_p c_r L_r^p,\qquad 1\le p<\infty .
 \qquad}                                                           \tag{1}
$$
取 $0<\alpha<D_2-2\Delta$、$\kappa=\alpha/(k+\alpha)$。如果在层内，或者内区有一枚距整个 $Q$ 同阶于 $r$ 的点 $y$ 且实际带场复二点满足 $G(x,y)\ge c_* g_r$ 于全部 $x\in Q$，则还有
$$
\boxed{\begin{aligned}
   \int [D\mathbf1_{\{D\le tL_r\}}+
                     N_Q\mathbf1_{\{N_Q\le tL_r\}}]d\mu
             &\le C c_r L_r t^\kappa &&(0<t\le1),\\
   \int (D^p+N_Q^p)d\mu
             &\le C_p c_r L_r^p &&(1-\kappa<p<1).
\end{aligned}}                                                      \tag{2}
$$
内区的 $y$ 仍须位于 $Q_{\lfloor N/40\rfloor}$，其中 $N$ 是大盒半径。整层取同层 $y$，由 Ginibre 得下界。所有上界均可只读任意两组端标签间的开路。

与[既有上矩 (3)](../amplitude/interior.md#只使用更小直径的多标记)相比，(1) 不在 $w/a_r$ 的指数上损失小量。相对[分数阶占据 (3)](fractional.md#按目标的覆盖数计费)，(2) 还把较大半径 $s$ 上的荷比保留下来。两边的系数均为 $c_r=(w/a_r)^2(d_s/d_r)$。

## 用奇数枚切口

$p=1$ 时由[一次接合](../arm/pairing.md#一枚访问点)
$\int T_x d\mu=2C(2x)\lesssim U_*$。对任意固定的奇数 $p$，$p$ 枚标点 $x_i\in Q$ 互距至少 $\delta r$ 时，
$$
        \int\prod_{i=1}^p T_{x_i}\,d\mu
                                   \le C_{p,\delta} U_* b_r^{p-1}.  \tag{3}
$$
确实按[场路上的多个标记 (6)](../amplitude/layer.md#一条场路穿过多个标记)在同一条实色路上依次选取接合，每处放两枚同号复腿，在路的次序上依次交替正负。每个中间段的两腿异号，收缩给二；最初与末尾段各有一枚复腿配到纵场，收缩给一。接回原来的接合可恢复选中步列及次序，点 $x_i$ 的配对分母恰付所选接合分得的平均时间，因各点不同可以相乘。去掉配对限制只会增加。因此保留所有次序并用相应复荷矩上界，费用常数只依赖 $p$。与偶数切口不同，**首末二荷同号，总荷为二**。每一项可用[额外净荷 (1)](net.md)读成 $C_{p,\delta} c_r b_r^p$，即得 (3)。

取 $D_2<\rho<k$。对奇数 $p>1$，把 $Q$ 细分为 $A^k$ 个子格。若从 $T_i/D$ 独立取 $p$ 个位置，它们互距至少 $r/A$ 的概率不到一半，则至少一个子格的时间超过 $c_p D$，其中 $c_p$ 与 $A$ 无关。事实上每一对过近都落在相邻有界多个子格内。否则用 (3)。设 $M(r)$ 为边长至多 $r$ 的这类窗中 $D^p$ 积分的上确界，于是
$$
     M(r)\le C_p A^k M(\lceil r/A\rceil)
                         + C_{p,A} U_* r^{kp} b_r^{p-1}.
$$
这里 $b_l/b_r\le C_\rho(r/l)^\rho$ 对 $l\le r$ 成立，故第二项可吸收更小窗的同类项。整层的穷竭上极限在每个固定方块内先取，再对方块取上确界。底层 $r\le A$ 用 $D\le |Q|$ 及一阶上界。第一项在目标单位中的系数至多为 $C'_p A^{-(p-1)(k-\rho)}$，取 $A$ 大即可吸收。于是任意奇数 $p$ 都有 (1) 的时间界。以一阶和更大的奇阶作插值，中间所有阶都留着相同的 $c_r$。

在给定步列时，每枚已访问点的条件平均绝对时间有一致正下界，见[实际命中](../../large-charge/defect.md#三个精确读数)。这只用本点场及总邻强有界；在整层上，删掉普通边后该点的磁化仍至多 $w$，故局部场一致有界。以条件 Jensen 即得 (1) 的计数上界。

## 在小窗保留原半径的荷比

设 $x,u\in Q$，$l=1\vee|x-u|_\infty\le c_0 r$，$c_0$ 充分小。取上面的测试点 $y$，$q=1-T$ 逐份。需要
$$
 \begin{aligned}
    \int [G(u,y)-G^q(u,y)]\,d\mu &\lesssim U_*/d_r,\\
    \int T_x G^q(u,y)\,d\mu &\lesssim U_* g_r d_r/d_l .
 \end{aligned}                                                       \tag{4}
$$
第一项由[旋转恒等式 (1)](fractional.md#一对位置的损失)至多为 $2C(u+y)$，故是[净荷估计 (1)](net.md)。第二项由[切开一枚标点 (2)](marked.md#保留被选格点)至多为 $2C(2x+u-y)$。在这样的上界里，内区可补齐全格。以下设 $w>0$。

用[同一负源](net.md#在同号比较中同时使用全部负腿)，即
$$
        Z_\omega=\frac{z_\star}w
         +\mathbf1_{\rm 内区}\frac{z_f}{g_s}
         +\frac{d_s}{d_r}\frac{z_y}{g_r} .
$$
沿用该文 $c$ 的定义，仍有 $c(x)\gtrsim1$、$c(x,x)\lesssim d_s$。且
$$
                            c(x,u)\lesssim d_s/d_l .                 \tag{5}
$$
说明裂距由 $r$ 改成 $l$ 的方法。在[留一根外腿的裂腿](holder.md#保留一根外腿的裂腿界)中，以 $y$ 作共同锚点，另一负端 $v$ 可为 $\star,y$ 或内区的 $f$。则
$$
      C(x+u-y-v)
         \lesssim \frac{C(2x-y-v)+C(2u-y-v)}{d_l}.
$$
确实所引背景开迹只用到距 $x,u$ 均同阶于 $l$ 的辅助块 $E$ 上的两个估计。对 $a=x,u$ 及 $z,t\in E$，需要
$$
    C(2a-y-z)\gtrsim g_r b_l,\qquad
    C(y+z-a-t)\lesssim g_r(G_\infty(z,t)+g_l).
$$
首项撤场后用[两枚近腿 (1)](../pole/lattice.md#结论)，次项为普通 Wick。整层只将 $E$ 换成同层方块，行和仍为 $O(|E|g_l)$。另一负端只出现在同点上界中。由[净荷证明的输入 (2)](net.md#同一尺度的输入)及[一近一远 (3)](ghost.md#增广图内的输入)，含 $y$ 者在除去各自 $w,g_r,g_s$ 后至多为 $C d_r/d_l$，再乘 $y$ 的权 $d_s/d_r$ 即可。只含 $f,\star$ 的项同样用共同锚点 $f$；两枚都是 $\star$ 时由同号两腿界直接得到 (5)。有界 $l$ 用有界荷的局部换位；$l$ 与 $r$ 可比时含 $y$ 项直接用普通 Wick。

所以 $c(x,x,u)\le c(x,x)c(x,u)/c(x)\lesssim d_s^2/d_l$，只留两枚 $\star$ 与一枚 $y$，得到 (4)。若 $w=0$，全部场路在窗中时间为零。

最后将 $Q$ 分成 $O((r/l)^k)$ 个直径至多 $l$ 的集合，各选一枚代表 $u$。若至少有一个代表的 $G^q(u,y)<c_*g_r/2$，则这类路质量由 (4) 至多为 $C c_r(r/l)^k$。对其余路逐点用 (4) 第二式。故
$$
      \int D\mathbf1_{\{D\le t L_r\}}d\mu
                    \lesssim c_r L_r[t(r/l)^k+(l/r)^\alpha].
$$
取 $l=\lceil r t^{1/(k+\alpha)}\rceil$。$l$ 大于 $c_0r$ 时改用一阶上界。取整多出的 $r^{-\alpha}$ 先在 $tL_r\ge1$ 时吸收，以给定步列的时间下界改读 $N_Q$，后者在 $t L_r<1$ 时无贡献；再按[分数阶证明](fractional.md#按目标的覆盖数计费)用 $N_Q$ 的分档返回 $D$，得到 (2)。
