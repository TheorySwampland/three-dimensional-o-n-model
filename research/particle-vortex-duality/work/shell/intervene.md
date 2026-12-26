# 在未标记贯穿的任意到达步改动未来试验

**有限图推导，待复核。** 由[正交抽取的全路比较](stability.md)可保留已读前段，包括它全部真实时间，再从现在的图上重新抽取普通桥。即使未来只准接指定的另一硬端，且它在当前点的实际权重很小，也不另付该权重的倒数。这一步适用于先观察到达位置、再决定在何处做试验。

## 新增场对一个指定后端的代价

给定第一轴非负场 $h=u+v$ 和一点 $x$，令 $w\ge0$。在当前振幅 $p$ 上，照[正交场抽取](orthogonal.md)使用 $Y_w$，以 $p'$ 记抽去全部新标签路后的振幅。取指定后端 $v$。沿用所有读数和作用都含振幅的约定。对真实横向路有
$$
 \boxed{\qquad
   \|\mu^p_{xv,h}-\mathbb E^p_w\mu^{p'}_{xv,h}\|_{\rm var}
                       \le 2 K^p_h(x,w).
 \qquad}                                                            \tag{1}
$$
这里的范数取 $|F|\le1$ 的上确界。未要求 $K_h^{p'}(x,v)\le K_h^p(x,v)$。

确实两份测度都支配 $\mu^p_{xv,h+w}$，理由与[全路 (1)](stability.md#一根真实路)逐项相同。将 $v$ 换成 $u$ 亦然。两种后端合计，原量为 $m_{p,h}(x)$，抽取后的平均量不超过它，因为磁化随振幅减小而减小。共同下界合计为
$$
          K^p_{h+w}(x,h)=m_{p,h+w}(x)-K^p_{h+w}(x,w)
                             \ge m_{p,h}(x)-K_h^p(x,w).
$$
故两种后端的两个差额合计至多右侧，即得 (1)。

设 $a=K_h^p(x,v)>0$，$a'=K_h^{p'}(x,v)$，$\bar a=\mathbb E_w^p a'$。令 $\widehat{\mathbb P}$ 先按 $a'/\bar a$ 对正交场抽取改权，再把 $x\to v$ 按各图自己的 $a'$ 归一。$\bar a>0$，因为有正概率不抽任何路。此两步合成的未来律为 $\widehat\nu=\mathbb E_w^p\mu^{p'}_{xv,h}/\bar a$。由 (1) 同时控制质量差和全部测试，
$$
 \boxed{\qquad
       \|\mu^p_{xv,h}/a-\widehat\nu\|_{\rm var}
                    \le \min(2,4K^p_h(x,w)/a).
 \qquad}                                                            \tag{2}
$$
此处按**当前指定后端的余图质量**改权是试验的一部分，未将它省去。

## 未来端点的比值

从原图 $u\to v$ 按质量 $T=K_h(u,v)>0$ 归一，沿路在每次到达、当次停留尚未读取时记 $p_j,x_j$。给定历史，未来律为当前 $x_j\to v$ 路的归一律，因前段与后段的配分比相消。对任一预定的 $g\ge0$ 令
$$
              Z_j(g)=\frac{K_h^{p_j}(x_j,g)}{K_h^{p_j}(x_j,v)}.
$$
终止后置零。这是一支非负超鞅，最初均值为 $K_h(u,g)/T$。事实上将[横向核的单步展开](../../../ising-to-o-n/work/lee/phase/stop.md#首击公式)分别用于分子、分母，未终止的传递项相同，只换当前点处的终止项。当后端 $v$ 的相应余权为零时，丢掉 $g$ 的贡献也只减小条件均值。在走完首步以前，先按起点的原权和对应后端质量归一，即得所写初值。因此
$$
             \Pr\{\sup_j Z_j(g)>\rho\}\le \frac{K_h(u,g)}{\rho T}.
$$
若根据前段选择一个到达步停止，并在该处取任意 $0\le w\le g$，用 (2) 改动未来试验，保留原来读过的全部资料，则完整路的边缘总变差范数至多
$$
                    4 K_h(u,g)/T\le 4m_h(g)/T .                     \tag{3}
$$
用可选停止及非负性即可。未停止的路保持不动。最大不等式还允许一次性给出几乎所有原路上每个备选位置的条件比较，而不用计入步数。

## 按后端改权以后仍有全阶磁矩

下面在当前振幅 $p$ 上写 $w=t f$，$f\ge0$，$t\ge1$。令
$$
       \rho=K_h^p(x,f)/a,\qquad W=m_{p,h}(f),\qquad
       B_p(t)=\langle e^{tY_f}\rangle_{p,h}.
$$
取 $t\rho<1$，$\widehat{\mathbb E}$ 为 (2) 中按 $a'$ 改权后的期望。对任意实 $s$，$r=\sqrt{t^2+s^2}$，有
$$
 \boxed{\qquad
   \widehat{\mathbb E}\, B_{p'}(s)
       \le \frac{B_p(r)}{B_p(t)}
               \frac{1+(r+2s^2 W)\rho}{1-t\rho} .
 \qquad}                                                            \tag{4}
$$
这个上界只使用当前实际的测试点到测试窗响应。没有用 $\rho$ 的倒数，也没有付全部后端与指定后端的比。

证明从[横向单项式的正关联](../../../ising-to-o-n/work/xy-cft/amplitude/ward.md#一个逐窗估计)开始。对每份 $p'$，
$$
      K_h^{p'}(x,v)\,B_{p'}(s)
                       \le \langle Y_x Y_v e^{sY_f}\rangle_{p',h}.
$$
给定两色绝对值，横向符号是零场铁磁 Ising，只有偶次项需比较。规定原有振幅时同一证明仍适用，因为可把振幅吸进边、场和各腿。记 $J^{p'}(xf\mid vf)$ 为在余图读取这四腿且只允许指定配偶 $x\to f$、$v\to f$ 的质量。用[平方和公式](semigroup.md#恒等式)先抽原先的 $tf$ 腿及后来加入的 $sf$ 腿，得到
$$
 \mathbb E^p_{tf}\langle Y_xY_v e^{sY_f}\rangle_{p',h}
     =\frac{B_p(r)}{B_p(t)}
        \mathbb E^p_{rf}\!\left[K_h^{p'}(x,v)
                                    +s^2 J^{p'}(xf\mid vf)\right].
$$
这是因为 $x,v$ 可以彼此配对，或者各取一枚后来加入的腿，选取有序两枚消去阶乘。未指定的两批腿仍只在各自批内配对，抽完它们以后才读指定项。

由 (1) 证明中两个后端的总差额，
$$
          \bar a\ge a(1-t\rho),\qquad
          \mathbb E^p_{rf} K_h^{p'}(x,v)\le a(1+r\rho).
$$
另一方面[带号横场检验 (1)](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#一次有号的横场检验)给
$$
         J^{p'}(xf\mid vf)\le K_h^{p'}(x,f)K_h^{p'}(v,f)
                                      \le W K_h^{p'}(x,f).
$$
由[正交场的逐点比较 (2)](quadrant.md#抽去横向新场的全部普通桥)，最后一项在 $rf$ 下的期望至多 $2W K_h^p(x,f)$。合并并除以 $\bar a$，得 (4)。

若当前撤场矩满足 $\|Y_f\|_{2k,p,0}\le C k^\theta$，$0<\theta<1/2$，置 $b=(1-2\theta)/(1-\theta)$。当
$$
                  t\rho\le1/2,\qquad t^b W\rho\le1 ,
$$
有一致常数 $c,C'>0$ 使
$$
               \widehat{\mathbb E}
                     \langle e^{c t^b Y_f^2}\rangle_{p',h}
                           \le C' .                                \tag{5}
$$
确实在 (4) 取 $s=\sqrt{2c}\,t^{b/2}G$，$G$ 标准正态，$B_p(r)/B_p(t)\le \exp(C s^2 t^{-b})$，余下因子至多 $C(1+G^2)$，再积分即可。若 $N$ 是所抽普通桥条数，其按后端改权的指数矩也至多 $\exp(C t^{1/(1-\theta)})$。同样将原抽取改为 $\sqrt e\,tf$，再用上面 $\bar a$ 的上下界。

## 在母尺度选择可见位置

取[正下密度母步](mother.md)的有限标准柱，假设所考察子列上 $T=T_R\to\infty$。以 $F$ 为整张中面的均匀概率除以 $a_R$。固定 $0<\zeta<1$，
$$
        t=T^{(1-\theta)(1-\zeta)},\qquad
          0<\lambda<\min\{1-\theta,1-2\theta\}\zeta .
$$
可以在任一按已读资料决定的到达步选择试验，甚至可取首次来到中面。到达以后再选 $0\le f\le F$，做 (2) 的试验。除概率 $O(T^{-\lambda})$ 的一批原路以外，所有备选步均有
$$
     \rho\le Z_j(F)\le C T^{\theta-1+\lambda},\qquad
     W\le C T^\theta .
$$
第一项用比值超鞅，第二项由母步的一臂及 Ginibre。撤场矩因 $f\le F$ 和余振幅削弱仍有相同上界。故 $t\rho,t^b W\rho$ 分别至多常数乘 $T^{\lambda-(1-\theta)\zeta},T^{\lambda-(1-2\theta)\zeta}$，两者都趋零。

因此可在选定前段以后不改动其任何部分，仅在当前图加上这一批普通桥并按余图补完指定后端。所得完整路的边缘与原未标记路在总变差上相差 $O(T^{-(1-\theta)\zeta})$，直接由 (3) 对 $g=tF$ 得到。在随机改动的图上，按后端改权后仍有
$$
       N=O_{\Pr}(T^{1-\zeta}),\qquad
       \sup_{k\ge1,\ |g_i|\le f_i}
         \frac{\|\,\sum_i g_i\cdot(s_i-\langle s_i\rangle_{p',h})
                                      \,\|_{2k,p',h}}{\sqrt k}
               =O_{\Pr}(T^{-(1-2\theta)(1-\zeta)/2}).
$$
这是 (5) 与[逐份全方向比较](semigroup.md#全阶控制同一份余图)。路的结论允许检验其未来的全部步列，窗口的选择本身不能预读未来。若某个适应选窗能证明这种余图不可能以相同的条件律完成后段，便可排除这类无界母步。尚未取得这种反向几何估计。
