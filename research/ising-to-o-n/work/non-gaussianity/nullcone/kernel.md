# 不留未动侧的整条真桥上，任意两窗之间的磁衰减

**研究推导，待复核。** 起窗、终窗以及另测的两枚磁窗都可以任意相交。先将[同点到磁窗的平方数次幂](../continuation/budget/response.md#同一张角图上的递推)改成两端都是一般窗，再用两种终窗的高荷比较，在所有物理前缀上传递初图的衰减。这里得到的是幂次传递。在[有留侧的双点平滑](../onset/pixel.md)中能取得更好的量级。

## 两端都取一般窗

任意有限零场铁磁球面，整数 $N\ge2$，各腿含实际半径，$X=\sqrt2 s$，$z=(X^1+\mathrm i X^2)/\sqrt2$，单色二点 $V(x,y)=\langle z_x\bar z_y\rangle$。$x,y$ 是任意非负窗。置
$$
      F_k(x,y)=\frac1{k!}\langle z_x^k\bar z_y^k\rangle,\qquad
                  d_k=k(k-1)/2 .
$$
对一切整数 $k\ge1$ 有
$$
  \boxed{\qquad
     V(x,y)^{k^2}\le C_k F_k(x,y)
                             (V(x,x)V(y,y))^{d_k}.
         \qquad}                                                    \tag{1}
$$

先给定平面平方半径，在条件角图上计算，以下暂略条件号。记 $A=V(x,x)$，$B=V(y,y)$，
$$
    T_j=\langle(z_x\bar z_y)^j\rangle,\quad
             U_j=\langle(z_x\bar z_y)^j |z_x|^2 |z_y|^2\rangle.
$$
这些量是非负的平衡荷矩，反号同点仍保留实际半径。先证 $U_j\lesssim_j T_j A B$。$j=0$ 用四阶逐对上界。对 $j\ge1$ 在背景 $(+x,-y)^j$ 上用[四标签三角 (1)](../../large-charge/labelexchange.md#三角不等式)，另外四枚腿为 $+x,+y,-x,-y$。于是
$$
 T_j U_j\le 2T_{j+1}U_{j-1}
        +2\langle(z_x\bar z_y)^j |z_x|^2\rangle
                      \langle(z_x\bar z_y)^j |z_y|^2\rangle .
$$
这里背景也需取窗。先在两组荷源的稳定逼近中把每枚外源按相应窗作非负线性代换，给背景作方向导数，最后四根仍分别编号。保留这四个变量分别至多一次可用每个变量的等权多份极化再只留一枚，单腿系数恢复原归一，最后才反演负变量得到四标签证明的齐次核。所需[球面荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)允许此操作。

第二项两因子分别至多 $(j+1) A T_j,(j+1) B T_j$。例如前者固定全部正源为 $x$，在 $\langle \exp(z_x+\bar z_u)\rangle$ 对 $u$ 作 $j$ 枚 $y$ 导数再添一枚 $x$，按[同号源的偏导比](../reconnect/pin.md#钉点后的同号源)不超过一开始添 $x$ 所得的比，恢复阶乘即得。又 $T_{j+1}T_{j-1}\le (1+1/j)T_j^2$，用同样的连续导数比即可。故归纳给出 $U_j$ 的上界。可先取严格正耦合及窗以避免零分母。

[双角 Gram 的和差比较](../continuation/budget/response.md#同一张角图上的递推)用于 $(z_x\bar z_y)^j,z_x\bar z_y$，得到
$$
         T_j^2 T_1^2\le T_{j+1}U_{j-1}
                    \lesssim_j T_{j+1}T_{j-1} A B .
$$
连乘相邻比即为 (1) 的角图版。取 $k^2$ 次根再对平面半径平均。因 $1+2d_k\le k^2$，Hölder 对 $F_k,A,B$ 各只用一次矩，得全图 (1)。

## 一根弱端以后的下界

在同一图上取任意非负 $i$，$V(i,y)>0$，用 $\mathbb E_{iy}$ 表归一普通桥，星号表示读完的表。则
$$
         (k+1)V(x,y)\,\mathbb E_{iy} F_{k,*}(x,y)
                                   \ge F_{k+1}(x,y)
                    \qquad (k\ge0).                                \tag{2}
$$
事实上
$$
   P(t)=\langle e^{t z_x+\bar z_y}\rangle,\qquad
   Q(t)=\frac{\langle z_i e^{t z_x+\bar z_y}\rangle}{V(i,y)}
$$
在零处的第 $k$ 阶导数分别是 $F_k$ 与 $\mathbb E_{iy} F_{k,*}$，第二式因 $i$ 只能与一根 $y$ 配对。固定负源以后正源实稳定，故沿 $x$ 的 $P$ 与添入一枚正腿所得 $Q$ 有一侧交错。具体在稳定多项式逼近上归一常数项，写 $P(t)=\prod_\nu(1+\lambda_\nu t)$，$\lambda_\nu\ge0$。$Q/P$ 在上半平面虚部非正，是在新增非负源方向的对数导数。由部分分式它是 $1$ 与 $1/(1+\lambda_\nu t)$ 的凸组合，因极点必为简单且留数非负，实正轴上该比非负，故多项式部分为非负常数。于是在每个删除一枚根参数的表 $\lambda'$ 上，
$$
                  e_{k+1}(\lambda)\le e_1(\lambda)e_k(\lambda').
$$
确实每个无重复的 $k+1$ 项乘积都可取下其中一项，使剩下的属于删过的表。恢复阶乘并传极限即证 (2)。

## 任何时刻的最大值

在一张初图上，取非负 $w,f,x,y$，读未归一普通桥 $\mu_{w,f}$。记 $V_0,V_t,V_*$ 为初图、前缀和末图二点，$V_t$ 允许读停留内任一处。缩写
$$
             g=V_0(x,y),\quad V_{uv}=V_0(u,v),
   \qquad
       M=V_{wf} g+
           \min(V_{wy}V_{fx},V_{wx}V_{fy})+V_{wx}+V_{wy}.
$$
给 $K\ge1$ 和 $b>0$，令 $E$ 为存在一个时刻使得
$$
      V_t(x,y)\ge b,\qquad
         V_t(x,x),V_t(y,y),V_t(f,f)\le K .
$$
有
$$
       \boxed{\qquad
            \mu_{w,f}(E)\le C_{k,K}
                      \frac{g^{k-1} M}{b^{k^2}}\quad(k\ge1).
                \qquad}                                            \tag{3}
$$
$C_{k,K}$ 对 $K$ 至多为固定次幂，其次数可依赖 $k$。不需初始 $f$ 的 Wick 假设。

按首个合格时刻停下。为回避等号及终止处的选择，可先将门槛放宽为 $b/2,2K$，在入步及停留内的稠密时间网取首次合格，读完前总能检测连续读数的严格越限。以下仍写 $b,K$。设当前活动点为 $i$，当前二点用 $V$，置
$$
          h=V(i,f),\qquad r_x=V(i,x)/h,\qquad
             r_y=V(i,y)/h,\qquad W=V(x,y).
$$
在 $r_y\ge b/(100K)$ 的部分，把剩余终端换为 $y$，报告测度恰乘 $r_y$。由 (2) 取 $k-1$，再用 (1)，
$$
         \mathbb E_{iy} F_{k-1,*}(x,y)
                     \gtrsim_{k,K} W^{k^2-1}.
$$
这部分原测度乘 $b^{k^2}$ 因而由 $C_{k,K}\int F_{k-1,*}\,d\mu_{w,y}$ 上控。把 $y$ 与 $x$ 交换同样成立。

若 $r_x,r_y<b/(100K)$，保留终窗 $f$。由[空轴二次型 (1)–(2)](../schur/gram.md#何处确实半正定)，
$$
 \begin{aligned}
    h\big(W-\mathbb E_{if}V_*(x,y)\big)
       &=D_{ix}(f,y)+D_{iy}(f,x)-D_{if}(x,y),\\
   |W-\mathbb E_{if}V_*(x,y)|
       &\le\sqrt{K W r_y}+\sqrt{K W r_x}+K\sqrt{r_xr_y}.
 \end{aligned}
$$
例如首项用 $D_{ix}(f,f)\le hV(x,f)$ 和 $D_{ix}(y,y)\le V(i,y)W$。所以条件末值至少为 $W/2$。另外
$\mathbb E_{if}V_*(x,x)\lesssim K+Kr_x$，因为两条指定桥放开配法后可用[普通逐对上界](../../large-charge/labelexchange.md#三角不等式)；$y$ 同理。$b\le K$，故在 (1) 取 $k^2$ 次根再对 $i\to f$ 桥用 Hölder，得到
$$
                        \mathbb E_{if} F_{k,*}(x,y)
                                   \gtrsim_{k,K} W^{k^2}.
$$
于是此部分质量乘 $b^{k^2}$ 由 $C_{k,K}\int F_{k,*}\,d\mu_{w,f}$ 支付。

这些末图积分可以在初图合并。适当指定正负号，保留一路 $w\to y$ 或 $w\to f$，再放掉指定配法，得
$$
 \begin{aligned}
     \int F_{k-1,*}\,d\mu_{w,y}
        &\le \frac1{k!}\langle z_w z_x^{k-1}\bar z_y^k\rangle_0
                       \lesssim_k V_{wy} g^{k-1},\\
     \int F_{k,*}\,d\mu_{w,f}
        &\le \frac1{k!}\langle z_w\bar z_f z_x^k\bar z_y^k\rangle_0
                    \lesssim_k V_{wf}g^k+V_{wy}V_{fx}g^{k-1}.
 \end{aligned}
$$
第一行因负腿全相同，指定其中一枚接 $w$ 后给 $1/k$ 因子。第二行可交换 $x,y$ 再取较好者。两次普通上界都只按异号配对计，见[带标签抽对](../../large-charge/labelexchange.md)。合并给 (3)。

## 可同时查看的表

给一列图，以 $R$ 作参数。设 $V_{wf}\gtrsim1$，$V_{ww},V_{ff}\lesssim1$，另有至多 $R^m$ 对预定的非负窗 $(x,y)$，每枚初图自二点至多常数。对每个固定整数 $k\ge2$，$A,\epsilon>0$，在归一 $w\to f$ 桥上除去 $O(R^{-A})$ 概率，有
$$
     \boxed{\quad
        V_t(x,y)
          \le R^{(A+m+\epsilon)/k^2}
                         V_0(x,y)^{(k-1)/k^2}
            \qquad\text{对全部时刻及表内所有对}.
        \quad}                                                      \tag{4}
$$
确实两窗自二点在全程都可截在 $K=C_{m,A}\log R$，见[整路的指数尾](distance.md#允许按真前缀选盒)的同一放大窗论证。在 (3) 取右边所示门槛，对数损失可由 $\epsilon$ 吸收。零响应时相应的物理二点全程恒零。

例如在[三维宽二荷纪录](duration.md#结论)的零场最近邻单位球面，固定有限整数 $N\ge3$，偶周期磁化率端点 $\beta_*$ 的周期热力学极限，$w,f$ 取固定非负非零光滑体窗。先在每个 $R$ 送热力学极限，再送 $R$。此处只需两窗磁量的上述有界性和正底。取任意固定 $D>0$，$0<\delta<D$，$A>0$。对 $Q_{R^D}$ 内互距至少 $R^\delta$ 的任意两格点，同时有
$$
       \sup_t V_{q_t}(x,y)\le C R^{-c}
$$
除去 $O(R^{-A})$ 概率，$c=c(D,\delta,A)>0$。只须取 $m>6D$ 及 $\delta(k-1)>A+m+\epsilon$，用原图的逐点 $C/|x-y|$ 上界。也可以让一端为任意格点，另一端为固定磁窗，用[磁行上界](../twoplane/regular.md#结论)的 $O(\sqrt{g_R})$ 代替距离幂。任意历史中的当前活动点、过去位置、事后选出的未来位置都允许一同代入，不必保证留在某一侧，也不必先证明当前图的磁四点是 Wick 型。

(4) 只给原核的一个小幂。它对未除以剩余半径的真实腿成立，不提供任意两点相对原图的常数比。

## 活动点和旧点都除回剩余平方半径

有界度及有界边强时，最后的两点结论还能换到两端均除回剩余平方半径。确实，任意当前图上距离大于二的格点由[初次停留比较](duration.md#只付一份归一化响应的导数)在两端各用一次，得
$$
       \frac{V_q(x,y)}{q_x q_y}
           \le \frac14\sum_{j\sim x,\ l\sim y}
                         J_{xj}J_{yl} V_q(j,l).
$$
因此在稍大盒中把距离门槛减二即可。对一枚格点与一枚磁窗，只须把格点换到邻点并添磁窗在该处的显式系数。即使旧点上的剩余量非常小，仍保留同一个小幂。
