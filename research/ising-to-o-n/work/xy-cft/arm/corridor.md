# 跳删时保留一段窄管及任意长的尺度间隙

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。假设[非零全格距磁极限](../normalization.md)及[标准柱曲率界](../../os/vector/twist.md)。用最大范数，
$$
           g_r=G_\infty(0,r e_1),\qquad
           b_r^2=C_\infty(2\cdot0-2r e_1),\qquad \Gamma_r=r^3b_r .
$$
$g_r,b_r$ 的正规变化指数为 $-2\Delta,-D_2$，其中
$1/2<\Delta<3/4$，$2\Delta<D_2\le3/2$。记当前平方振幅为 $q$，普通桥 $\mu^q_{xy}$ 的质量为含外腿振幅的复二点 $G_q(x,y)$。真实绝对时间为 $T$。所作删路只改振幅，底图也允许预先删边。

## 根闭迹触一座小盒

任意削弱图上，令 $J=w+Q_h$，$d=|x-w|\ge 8h$，$h\ge1$。有 $\theta>1/2$ 使
$$
   \boxed{\quad
       \mu^q_{xx}\{\gamma\cap J\ne\varnothing\}
                      \le C b_d(h/d)^{2\theta}.
   \quad}                                                          \tag{1}
$$
也有 $\mu^q_{xx}\{\gamma\not\subset x+Q_d\}\le C b_d$。

事实上由[同点触面 (5)](../endpoint/outlet.md#三项基本比较)，前一质量至多为把 $J$ 全钉于零角后的 $x$ 点二荷。该文的分解同样可对任意被触集给定角度，内部取含 $x$ 的补集分支。按 Ginibre 补回所有缺边及振幅即可。后一式直接钉扎距 $x$ 为 $d$ 的盒界，用[本荷反射上界](../crown.md)。

把 $J$ 锁为一枚自由方向 $z_*$。所求的二荷为
$\langle z_x^2\bar z_*^2\rangle$。条件于 $Y=w+\partial Q_{\lfloor d/2\rfloor}$ 上的全部自旋，内外独立。外侧先条件于 $x$ 的半径 $\lfloor d/4\rfloor$ 盒界，任意边界下 $z_x^2$ 条件均值的模至多 $C b_d$，仍由本荷反射界。内侧用[任意角度与全对齐比较](../../ising-ii/annulus/twist.md)，$z_*^2$ 的条件均值的模至多为把 $Y$ 全钉时的二荷，继而至多为一荷的平方。后一比较由两枚同号腿先后接场及 Ginibre，见[正场实际配对](../crown.md#正场中的实际配对)。一荷正是两处接线的方向关联，至多是曲率的两倍。由[小接线的严格幂](../smoothing/pin.md)至多 $C(h/d)^\theta$，得 (1)。为使用分离盒可先在足够大有限自由图中补边。

## 一个格块内的跳动

取边长 $s$ 的格块 $B$ 和 $o\in B$。固定充分大的 $K,A$ 和充分小的 $\delta>0$，以下总令 $\delta s$ 足够大。置
$$
   I=o+[0,2KAs]e_1,\qquad
   V=\{z:\operatorname{dist}(z,I)\le\delta s\},\qquad
   B'=\{z\in B:\operatorname{dist}(z,I)>100\delta s\}.
$$
取[实际时间衰减](damping.md#有场的随机削弱)的速率 $v=\mathbf1_{B'}/\Gamma_s$。即在 $x\in B'$ 以未归一跳动率 $d\mu^q_{xx}(\sigma)/\Gamma_s$ 抽一份根闭迹。令 $U$ 为它的时间表。若 $\sigma$ 出 $o+Q_{As}$ 或触及 $V$，就略去这一跳。其余情形取 $q\mapsto q-U$。运行时间一，所得为 $q'$。

记 $L(q)$ 为略去的总速率。对某些 $\nu>1$ 及 $\chi>0$，
$$
    \epsilon:=\sup_q L(q)
             \le C A^{-\chi}+C K A\delta^{\nu-1}.                 \tag{2}
$$
出大盒一项由根闭迹的大半径界及正规变化。以 $O(K A/\delta)$ 座半径 $h=\lceil 3\delta s\rceil$ 的小盒覆盖 $V$。一座盒的中心 $w$ 与任一启用点相距至少 $8h$。对 $8h\le d\lesssim s$，按二进距离壳用 (1)，总速率上界为
$$
     C\sum_{h\lesssim d\lesssim s}
           \frac{d^3 b_d}{s^3 b_s}(h/d)^{2\theta}
                 \lesssim (h/s)^\nu,\qquad
                    1<\nu<\min(3-D_2,2\theta).
$$
对 $d\gg s$ 只有 $s^3$ 个候选点，$b_d\lesssim b_s$，仍有此界。求和得 (2)。特别 $K$ 先固定，$A$ 取大再取小 $\delta$ 时，$\epsilon$ 可任意小。

对任意有界非负步列和时间函数 $F$，任意端权 $u,v\ge0$，有双向比较
$$
  \boxed{\quad
   e^{-\epsilon}\int F e^{-T(B')/\Gamma_s}d\mu^q_{uv}
    \le \mathbb E_q\int F d\mu^{q'}_{uv}
    \le e^\epsilon\int F e^{-T(B')/\Gamma_s}d\mu^q_{uv}.
  \quad}                                                            \tag{3}
$$
事实上原生成元在路径测试上的作用是插入 $-T(B')/\Gamma_s$。略去一批指定几何的跳动，新增作用正好是插入
$$
                           L(q)-L(q-T).
$$
无跳的对角项给 $L(q)$。另一项把被略去的根闭迹与所测路径交换次序，先读所测路，再在余图抽根闭迹。略去条件只依赖根路本身，故恰给 $L(q-T)$。此处须在**任意**余图上有 (2)。对经过时间 $t$ 时的测试
$F e^{-(1-t)T(B')/\Gamma_s}$ 求平均导数，其绝对值至多为 $\epsilon$ 乘当时平均，故有 (3)。该比较不要求未来带权路径质量随振幅单调。

## 间隙很长时的普通二点

以下先只用非零全格距极限。对全格中距中心 $o$ 至多 $a$ 的点任意削弱，允许改变其外腿与所接的边。设 $u,v$ 距 $o$ 分别为 $l,r$，有 $Ka\le l$，$r\ge 10l$。若另将 $o+Q_{K r}$ 外的图任意削弱，仍有
$$
                          G_q(u,v)\gtrsim g_r                       \tag{4}
$$
只要求 $K$ 取足够大的常数。$r/l$ 不设上界。

先在全格原图上看 $u\to v$ 的归一普通桥。若 $r\le M l$，$M$ 固定，则[小盒命中](../../non-gaussianity/transport/box.md)给触及 $o+Q_{2a}$ 的概率至多 $C_M a/l$。现证明任意大 $r/l$ 时也能使此概率小。取足够大的常数 $N$，按[走远后返回 (1)](../amplitude/late.md)在第一次到距 $u$ 为 $N l$ 的位置以后，返回 $u+Q_{2l}$ 的概率至多 $C N^{-\eta}$。只对 $r>M l$ 使用，$M\ge 20N$。在此之前，按[真实前缀换端 (2)](../amplitude/fresh.md#真实前缀)将终点换到距 $u$ 为 $2Ml$ 的一点，费用至多 $C(N/M)^\eta$，可取较小的 $\eta>0$。换端后命中小盒的概率仍至多 $C'_M a/l$。依次取 $N,M,K$ 足够大，使总概率小于 $1/4$。

同时由[六面反射](../../embedding/association/probe-mirror.md#混合界)，出距 $o$ 为 $Kr/2$ 的盒的概率至多 $C g_{\lfloor Kr/4\rfloor}/g_r$，也小于 $1/4$。避开内外两处的路径在删去未用边时质量只增，由[真实前缀权](../../non-gaussianity/traceaxis/active.md#普通链的绝对时间)中的真空比及 Ginibre。先在大自由盒比较再送穷竭，即得 (4)。

## 串接

取一列二进格块 $B_0\supset B_1\supset\cdots\supset B_n\ni i$，边长 $s_j$。起图在 $i+Q_{10K s_0}$ 完整。$K$ 取 (4) 所需常数的一百倍。相邻比 $s_j/s_{j-1}$ 小于只依赖 $K,A,\delta$ 的充分小常数，$s_n$ 充分大。对每个 $j\ge1$ 用上述跳动，$B=B_j$，选 $o_j\in B_{j+1}$，最后 $o_n=i$。则在任意所得记录上，末图 $p$ 有
$$
      \boxed{\quad
        G_p(i,i+s_0 e_1)\ge e^{-C_*n} g_{s_0}\qquad(n\ge1).
      \quad}                                                        \tag{5}
$$
$C_*$ 可依赖 $K,A,\delta$，不依赖级间的尺度比。

第 $j$ 步的改动全在
$$
     (i+Q_{2A s_j})\setminus(i+Q_{\delta s_j/2}),
$$
并避开以 $i+[0,KA s_j]e_1$ 为轴、半宽 $\delta s_j/2$ 的管，因为 $|o_j-i|\le s_{j+1}\ll\delta s_j$。取轴上从
$$
      u_j=i+\lfloor\delta s_j/K\rfloor e_1
                 \quad\text{到}\quad
      v_j=i+KA s_j e_1
$$
的一列中心，含两端，间距至多 $h_j=\lfloor c\delta s_j/K\rfloor$。$K,A$ 可取整数。在每个中心放一座边长 $h_j$ 的体窗。这里 $c$ 取充分小，级间距再取充分大，则所有窗的充分大固定倍邻域在末图都完整。窗数每级至多 $C K^2 A/(c\delta)$。

由[完整邻域](transfer.md#真实外端)，每座窗可用[双流串接 (3)](../amplitude/point.md#通过一枚窗连接两端)的零场版本。以 $f_Q$ 表所取窗 $Q$ 的裁剪后均匀概率，边长为 $h$ 时对任意非负端权 $x,y$，
$$
         G_p(x,y)\gtrsim G_p(x,f_Q)G_p(f_Q,y)/g_h .
$$
同级相邻窗的两点均至少 $c' g_{h_j}$，仍用完整邻域。第 $j$ 级的 $v_j$ 窗与第 $j-1$ 级的 $u_{j-1}$ 窗之间，按 (4) 至少 $c' g_{h_{j-1}}$，这里内洞半径 $2A s_j$，外界距离 $\delta s_{j-1}/2$。第一级的 $v_1$ 窗到 $i+s_0e_1$ 同理至少 $c'g_{s_0}$。常数允许依赖选好的 $c,K,A,\delta$。最后，$i$ 到 $u_n$ 窗至少 $c'g_{h_n}$，由半径 $\delta s_n/2$ 的完整邻域。按从小到大的顺序串接，每经过一座窗付出的 $g_h$ 分母恰由进入该窗的下界抵消。剩下末端的 $g_{s_0}$ 及至多 $C n$ 个固定因子，得到 (5)。
