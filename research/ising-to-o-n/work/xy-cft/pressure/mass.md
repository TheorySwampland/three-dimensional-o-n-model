# 普通桥在小窗上的局部时间有低于一次的阶矩

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$，假设[非零全格距磁场极限](../normalization.md)。用[标点公式](marked.md)的 $g_s,b_s,d_s=b_s/g_s$，$z_i=e^{\mathrm i\theta_i}$，$G(x,y)=\langle z_x\bar z_y\rangle$。$\mu_{ab}$ 是一份普通桥，采用复单位，质量为 $G(a,b)$。真实绝对时间为 $T_x$，$q=1-T$，删路后的复二点为 $G^q$。所有位置可先固定再送自由盒穷竭。

## 窗与端距

以 $o$ 为窗心，令
$$
    L_a=|a-o|_\infty,\qquad L_b=|b-o|_\infty,\qquad
    L=\min(L_a,L_b)\ge20s,\qquad V=g_{L_a}g_{L_b}d_L .
$$
端距比任意。取 $P\subset Q_{\lfloor s/4\rfloor}(o)$ 非空，$n=|P|$，且每个 $1\le r\le s$ 都能以至多 $C_P(s/r)^k$ 个直径 $r$ 的集合覆盖 $P$，$k>0$。写
$$
      D=\sum_{x\in P} T_x,\qquad N=\#\{x\in P:T_x>0\},
           \qquad \Lambda=n b_s .
$$
任取 $0<\alpha<D_2-2\Delta$，$\kappa=\alpha/(k+\alpha)$。则
$$
 \boxed{\begin{aligned}
       \int (D\mathbf1_{\{D\le t\Lambda\}}+
                   N\mathbf1_{\{N\le t\Lambda\}})\,d\mu_{ab}
               &\le C n V t^\kappa
                                     &&(0<t\le1),\\
       \int (D^p+N^p)\,d\mu_{ab}
               &\le C_p \frac V{b_s}\Lambda^p
                                      &&(1-\kappa<p\le1).
 \end{aligned}}                                                      \tag{1}
$$

特别 $V/G(a,b)\le C b_L$，故对归一桥及普通体积窗有
$$
               \mathbb E_{ab} D^p\le
                       C_p \frac{b_L}{b_s}(s^3 b_s)^p .
$$
把体积窗换成格面方块时，用 $k=2$ 及 $s^2 b_s$。在第一行除以总占据时，一阶量若有相应的下界则得带绝对时间标记的相对下尾。这里不要求该项下界。

## 在原测度保留一条配对

写 $C$ 为复荷矩。固定 $y=o+s e_1$，$w\in P$。由[删路后的四点式](../kelvin/bond.md#跨一条边的去协方差公式)，
$$
        0\le \int\big(G(w,y)-G^q(w,y)\big)d\mu_{ab}
                       \le \tfrac12 C(a+b-w-y)\le C' V/d_s.         \tag{2}
$$
具体地，实点积 $\langle(s_a\cdot s_b)(s_w\cdot s_y)\rangle$ 分成 $a,b$ 直接互配与两类交叉配对。第一部分为 $\int G^q(w,y)d\mu_{ab}$，后两种各给相应指定配对的二分之一，合计为 $C(a+b-w-y)/2$。相减只再扣去 Ginibre 非负的两点积协方差。上界末步用[一端裂腿 (3)](../pole/history.md#结论)。

对 $x,w\in P$，$l=1\vee|x-w|_\infty\le s/20$，有
$$
 \begin{aligned}
       \int T_x d\mu_{ab}&=\tfrac12 C(2x-a-b)\le C' V,\\
       \int T_x G^q(w,y)d\mu_{ab}
                 &\le\tfrac12 C(2x+w-a-b-y)
                       \le C' V g_s d_s/d_l .                       \tag{3}
 \end{aligned}
$$
前者是[普通桥的实际时间](../../non-gaussianity/traceaxis/active.md#普通链的绝对时间)。后者作同样的切口，再在余图读 $w\to y$。两条 $x$ 腿到 $a,b$ 有两种分配，去掉配偶限制时保留这两项，所以有因子二。

为证最后一界，在[同号稳定性](../axis/shift.md#反号源固定后的同号比)中取
$$
       Z_\omega=\frac{z_a}{g_{L_a}}+\frac{z_b}{g_{L_b}}
                   +\frac{d_L}{d_s}\frac{z_y}{g_s},\qquad
       c(S)=\frac{1}{|S|!}\langle z^S \bar Z_\omega^{\,|S|}\rangle .
$$
在 $c(x)$ 保留一枚远端即有统一正下界。对 $x,x$ 及 $x,w$ 的两枚正腿，有
$$
                 c(x,x)\lesssim d_L,\qquad c(x,w)\lesssim d_L/d_l .
$$

确实两枚负腿的单位分母先只放 $g$，由同一裂腿式，$x,w$ 项至多为 $C d_t/d_l$，其中 $t$ 为两负腿到 $x$ 的较短距离。$x,x$ 项把 $d_l$ 去掉即可。若 $t\asymp L$ 或更大，则 $d_t\lesssim d_L$。若一枚负腿是 $y$，则 $t\asymp s$ 而权重另有 $d_L/d_s$，两枚都是 $y$ 时多余因子有界。有限自由盒一律先增边到全格作上界；$c(x)$ 的下界只在充分大的盒内用。故 $c(x,x,w)\le c(x,x)c(x,w)/c(x)\lesssim d_L^2/d_l$。只保留 $a,b,y$ 的三枚负腿即得 (3)，包括重复标号。

## 按覆盖数求和

用[任意目标的分数阶证明](fractional.md#按目标的覆盖数计费)，把窗内 $U$ 换成 $V$。在直径 $r\le s/20$ 的每个覆盖块任选一枚代表 $w$。若 $G^q(w,y)<c_*g_s/2$ 则称为低响应，其中 $G(w,y)\ge c_* g_s$ 由全格位置下界给出。由 (2)，至少一块低响应的质量至多为
$$
                         C (s/r)^k V/b_s.
$$
其它路径上在每个 $x$ 用 (3)，得
$$
  \int D\,\mathbf1_{\{D\le t\Lambda\}}d\mu_{ab}
             \le C n V [t(s/r)^k+(r/s)^\alpha].
$$
取 $r=\lceil s t^{1/(k+\alpha)}\rceil$。大 $r$ 用总量，小 $r$ 取整的补项先用实际命中的条件时间下界换到 $N$，再用 $N$ 的分档消去，逐步与前引证明相同，即得 (1)。对所有固定位置均可先在有限盒证明，普通桥的全格相容性见[不损失的方向](../drift/image.md#不损失的方向)。

如果改到有限子图、加入非负纵场并保留实色的横向路，则 (1) 的左侧仍有同一上界，前提是当前未加场的图在 $P$ 到 $y$ 仍给 $c_*g_s$ 下界。事实上先撤场使路权逐项增加，然后在这张子图计算 (2)、(3)，所有用到的磁矩上界仍可增边到全格。余图中的测试核须在撤场后的图里计算，最终 (1) 只涉及原路本身。这里仍以全格的 $V$ 计价，未保证它能被任意削弱图上的真实总质量乘 $b_L$ 代替。
