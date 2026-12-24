# 越过一次幂半径所需的双窗口

研究推导，待复核。采用[加宽近区](reach.md)的温区、标签及 $\lesssim_\circ$。$A=(0,a)$，对两枚远源分别反射再相减，记 $\Delta$。取 $Q=(p,q)$，$\rho(p,q)$ 为[光滑双窗](weak.md#矩形测试的计算)，宽 $1\le s\le N$，两个中心相距至多 $Cs$，全在内区。则
$$
      \boxed{\qquad
             |\sum_{p,q}\rho(p,q)\Delta E_{pq}|
                        \lesssim_\circ 1/(sN^{1+\omega}),
                    \qquad \omega=10^{-11} .
      \qquad}                                                       \tag{1}
$$
指数只为记录严格的正余量。$E$ 包括原点接触行，见[双窗的记号](weak.md#双窗口中的三点积误差)。对 $s$ 大于 $N$ 的用法见[外测试](surpass.md)。

## 用一条局部参考边

取固定 $|a_0|_\infty=4\lceil H\rceil$，$P=(p,p+a_0)$ 归一化，写 $w_v=g(a_0-v)/g(a_0)$。注意 $F_P(p+u,p+v)$ 不依赖 $p$。置
$$
 \begin{aligned}
     r&=\Delta R_{pq},&
       B_{ij}&=\Delta F_{A+Q}(i,j)-r F_P(i,j),\\
     W_i&=\Delta H_{A+Q}(i)-r H_P(i),&
       J_{ij}&=\Delta\mathcal E_{A+Q}(i,j)-r\mathcal E_P(i,j).
 \end{aligned}
$$
这些式子先不作外窗平均。在[连续插边方程](star.md#统一记号)中逐项相减，
$$
 \begin{aligned}
 b\mathcal L_i B_{ij}
   ={}& -W_i g(i-j) -\Delta D_i F_Q(i,j)-H_Q(i)\Delta R_{ij}
                                +J_{ij}/N\\
   &+\mathbf1_{i=0}
      \big(\Delta^j R_{p-j,q-j}-g(-j)r-\Delta F_{A+Q}(0,j)/N\big)\\
   &+\mathbf1_{i=p}
      \big(\Delta R_{qj}-r w_{j-p}-g(p-q)\Delta R_{pj}-B_{pj}/N\big)\\
   &+\mathbf1_{i=q}
      \big(\Delta R_{pj}-g(p-q)\Delta R_{qj}-g(q-j)r
                                  -\Delta F_{A+Q}(q,j)/N\big).
 \end{aligned}                                                     \tag{2}
$$
原点项是把活动边换成 $(j,a)$ 后再平移。$\Delta^j$ 的分母按原值，见[式 (6)–(7)](reach.md#小间距和奇部分)。由[原点恒等式](../../../ising-to-o-n/work/phase-diagram/leg.md#二允许插入长边的局部方程)及[旧比较](reach.md#近区)，
$$
    \Delta E_{pq}=(1-\delta-H_P(p))r-W_p-\mathbf1_{p=0}r,\qquad
              |1-\delta-H_P(p)|\lesssim_\circ N^{-2}.
$$
$r$ 在双窗绝对值平均下为 $O_\circ(1/s)$，可直接用单源界。$p=0$ 项在 $s\le N^{1/100}$ 用[小间距 (5)](reach.md#小间距和奇部分)为 $O_\circ(N^{-2}/s)$。更大 $s$ 时按该页 (3) 为 $O_\circ(s^{-3}/N+s^{-1}/N^2)$。只需求出 $W_p$。

以中心 $p$、半径 $h=N^{69/100}$ 作对角测试，外层仍有 $\rho$。内层较大距离 $t$、间距 $d$ 皆加一，$d\lesssim t\lesssim h$，质量 $O(d^2/t)$。以下每项目标均为 (1) 右侧。所有标有 $\Delta$ 的长边，在下述展宽以前均先固定原点。需要展宽 $o$ 时，先拆成单源，对远端内插并平移全部标签，参考项同步平移。$r$ 乘的参考量只含相对 $p$ 的位置，故可和前项在同一权下展宽，取 $o,q$ 各宽 $s$，如[三窗的光滑分离](broad.md#近标签的光滑展宽)。以下仅在不用显式原点接触的量上作这一操作，不在展宽后假定仍是关于新原点的反射差。

## 分部与换核

分部时在 $t\asymp h$ 的层用宽 $d$ 的两活动平均，另给 $o,q$ 宽 $s$，$p$ 宽 $u=\min(s,h)$。这次对 $p$ 的差分是内核共同平移，按[内测试的差分](weak.md#在插入端作第二次测试)可保留 $h$ 的光滑性。$F_{A+Q}$ 按[粗累积量](star.md#统一记号)给
$$
     O_*\left(\frac{1+\sqrt{d/s}}{s\sqrt u\,d}\right).
$$
分部后层质量 $O(d/h^2)$，修正项可取 $d=h$，故总计 $O_*((1+\sqrt{h/s})/(s\sqrt u\,h^2))$，在 (1) 以内。参考项直接先对 $i-p,j-p$ 两宽窗用单源 $O_*(1/d)$，再平均 $r$ 的绝对值即可。

换核项是[精确的移动卷积](move.md#偏移后的三点积) $\sum_v M_h(v)\sum\rho W_{p+v}$。不能把[新核 (2)](reach.md#近区)的整个绝对和记成 $O_\circ(N^{-1})$，要用
$$
   |M_h(v)|\lesssim_\circ K(v)\left(N^{-1}\langle v\rangle^{-1}+N^{-3/2}\right)
$$
（按[环带的换核计算](annulus.md#换核)逐行求和）。若 $s\le N^{1/100}$，由[固定标签第一行](short.md#几个固定标签的反射差)及 $|r|\lesssim_\circ s^2/N^2$，有 $W_{p+v}=O_\circ(N^{-3/8})$。更大 $s$ 先展宽 $o$，用[参考比较 (1)](reference.md#结论)最后一式，给 $O_\circ(s^{-3/2})$。因 $v$ 固定，后一个计算可对每个 $p$ 固定后应用。这已处理核的第一项。第二项绝对和为 $O_\circ(h N^{-3/2})$，所以也已处理 $s\le N^{1/100}$ 或 $s\ge N^{2/5}$。

剩下的 $s$ 固定 $p$ 并将 $o,q$ 展宽，按 $\langle v\rangle\asymp V$ 平均绝对值，用[两插边定位](induct.md#在新尺度上继续使用偏移星)，共同宽度上界取 $\max(s,N^{1/3})$，得到
$$
   \mathcal A_v |W_{p+v}|
      \lesssim_\circ
       \frac{N^{1/5}}s\big(V^{-1}+N^{-2/3}\big)
                         +\frac1s(V^{-2}+N^{-2}).
$$
末项为参考源的单源界。这里平均以前已取 $o,q$ 两窗，$r$ 只需 $O_\circ(1/s)$。乘 $O_\circ(V N^{-3/2})$ 并求和，得到 $O_\circ(N^{-13/10}(1+h N^{-2/3})/s)$，也在 (1) 内。

## 带有显式 $N^{-1}$ 的项

置
$$
       T_s=\begin{cases}
               N^{1/20},& s\le N^{1/100},\\
               s^{1/200000},&s>N^{1/100}.
           \end{cases}
$$
对 $t\le C T_s$ 先加权 $J_{ij}$ 再乘 $d^2/t$。

* 小 $s$ 用[固定标签](short.md)，$J_{ij}=O_\circ(N^{-1/10})$，其中参考项仍只需 $|r|\lesssim_\circ s^2/N^2$。合计 $O_\circ(N^{-1/20})$。
* 大 $s$ 展宽 $o$ 后固定 $p,i,j$，联合使用[参考比较](reference.md#结论)的两项，合计 $O_\circ(T_s s^{-1-1/50000})$。

在 $t\ge T_s$，$o,q$ 展宽后，给 $p$ 宽 $\min(t,s)$，$i,j$ 各宽 $d$。外权、内核同[分离的次序](propagate.md#使用高阶项界时的先后次序)。由[小插入窗](disperse.md)与[宽插入窗](cluster.md)，$\mathcal E_{A+Q}$ 的每层贡献至多
$$
                  O_\circ\left(\frac{d^{1-1/400}}{st}\right)
                         \lesssim_\circ \frac{1}{s T_s^{1/400}}.
$$
参考项固定 $p$，在相对位置上用[单源式 (4)](reach.md#可调用的估计)及 $i=p$ 的行和。每层给 $O_\circ(1/(st))$，因为 $r$ 单独平均，接触行在较大距离 $t$ 的质量为 $O(t^{-2})$。$T_s^{1/400}\ge N^{1/8000000000}$，乘回 $1/N$ 足够。

$i=p$ 行的 $B_{pj}/N$，在 $|j-p|\le C T_s$ 用与上面相同的固定标签或参考比较。尾部行和 $O(T_s^{-2})$，$B_{pj}$ 用[固定 $p$ 的单源 (2)](cluster.md#两边星与响应)及 $r$ 的绝对值平均，花费 $O_\circ(1/s)$。$i=q,0$ 行的 $N^{-1}$ 项在大 $s$ 直接用粗界乘 $K(p-q),K(p)$ 的平均 $O(1/s^2)$。小 $s$ 下三条行都可在 $|j-i|\le C T_s$ 时用固定标签，其余用行二次矩 $O_*(1)$。

## 两个星乘积

均固定原点。$\Delta D_i F_Q(i,j)$ 固定 $i$，对 $p,q,j$ 分别作宽 $\min(t,s),s,d$ 的平均，合计至多
$$
       O_\circ\left(\frac1{N^2}
                  \sum_{t,d}\frac{d^2}{t\sqrt{\min(t,s)s d}}\right)
                          \lesssim_\circ \frac{\sqrt h}{sN^2}.
$$
对 $H_Q(i)\Delta R_{ij}$，用[单边定位](star.md#加强单边的余项)。先固定 $i,j$。

* $t\le s$ 时，按 $p,q$ 的 $t,s$ 窗给 $O_*((t^2s)^{-1}+1/(N\sqrt{ts}))$。余下 $i,j$ 的边缘都是 $s$ 盒平均，故[式 (3)](reach.md#可调用的估计)给 $\Delta R$ 以 $O_\circ(N^{-1}+d^2/(sN^2))=O_\circ(1/N)$。再乘层质量，即得
  $$
           O_\circ\left(\frac1{sN}\left[t^{-1}+\frac{\sqrt{ts}}N\right]\right).
  $$
* $t\ge s$ 时，$p,q$ 用 $s$ 窗，星上界为两个形如 $1/(s(s+|i-z|)^2)$ 的峰及 $O_*(1/(Ns))$。每个峰按 $i$ 的 $t$ 盒平均得 $O(1/(st^2))$。带 $\Delta R$ 中的 $\phi_i$ 时再多 $O_*(1/t)$，带 $\phi_j$ 时多 $O(1/d)$，见[原来的三次方估计](extend.md#最终双窗口)。因此 $\Delta R$ 的贡献仍为 $O_\circ(1/N)$，每层至多
  $$
                   O_\circ\left(\frac1{sN}[t^{-1}+t/N]\right).
  $$

当 $t\le N^{1/20}$ 时上述 $O_\circ(1/N)$ 均可用[小间距界 (5)](reach.md#小间距和奇部分)改成 $O_\circ(N^{-19/10})$。当 $t$ 更大时，$t\lesssim N^{69/100}$ 已使两个括号够小。

## 接触

$i=q$ 的三个无 $N^{-1}$ 项。固定 $p-q,j-q$ 后，$q$ 按 $s$ 盒平均，故 [式 (3)](reach.md#可调用的估计)给三个 $\Delta R$ 的绝对值平均分别至多
$$
        O_\circ\left(N^{-1}+(s^2+|j-q|^2)/(s N^2)\right).
$$
用行和 $K(p-q)$ 及二次矩，随后平均 $p-q$，即得 $O_\circ(1/(s^2N)+1/(sN^2))$。若 $s\le N^{1/100}$，在 $|j-q|\le N^{1/20}$ 改用小间距界，在其余部分 $N^{-1}$ 乘尾部行和 $O_*(N^{-1/10})$。两种情况均满足 (1)。

$i=0$ 行，在 $s\le N^{1/100}$ 时用[偏移 (6)](reach.md#小间距和奇部分)，$|p-q|\le Cs$，行二次矩给 $O_\circ(s^2/N^2)$。更大的 $s$ 时，$r$ 和 $\Delta^j R_{p-j,q-j}$ 的界分别为
$$
 \begin{aligned}
      O_\circ\big(N^{-1}+s^2 N^{-2}(\phi_p+\phi_q)\big),\\
      O_\circ\big(N^{-1}+(s^2 N^{-2}+|j|/N)
                         (\phi_{p-j}+\phi_{q-j}+N^{-1})\big)
 \end{aligned}
$$
由 (3) 和 (7)。先平均 $q$，相应 $\phi$ 为 $O(1/s)$。对 $\phi_{p-j}$ 用[行的加权界](response.md#对角测试的权)
$$
      \sum_j |T^p_{0j}|\phi_{p-j}\lesssim K(p)\phi_p,
          \qquad
      \sum_j |T^p_{0j}|\,|j|\,\phi_{p-j}\lesssim K(p).
$$
后一式用 $|j|\le|j-p|+|p|$。不带 $\phi$ 的一次矩为 $O_*(\phi_p)$。平均 $p$ 后总计 $O_\circ(1/(s^2N)+1/(s N^2))$。

$i=p$ 行，记 $v=j-p$。$g(p-q)\Delta R_{pj}$ 先对 $q$ 平均得 $O(1/s)$，其余用上述小间距和尾部分割，完全不要求 $s$ 小。$r(1-w_v)$ 的贡献为 $O_\circ(1/(s H^2))$，因行核关于 $v$ 偶，二次矩只需对数。只余
$$
          \sum_{p,q,v}\rho(p,q)T^p_{p,p+v}
                           (\Delta R_{q,p+v}-\Delta R_{q,p}).
$$
当 $s\le N^{1/100}$，直接用小间距和尾部分割即可。当 $s$ 更大且 $|v|\le s$，按偶性将二阶平移移给 $\rho$，得到 $O(|v|^2/s^2)$ 的权增益。余下 $\Delta R$ 的绝对值平均 $O_\circ(N^{-1}+s/N^2)$。当 $|v|>s$，用 $O_\circ(N^{-1}+|v|^2/(sN^2))$ 及行二次矩。两者合计仍满足 (1)。这就证明了全部接触项，从而 (1) 成立。

这里有两次性质不同的相减。大尺度使用远端的反射差，使偏心行多取一次倒数。小尺度扣去 $r$ 倍的真实响应，使两个计算连 $N^{-1}$ 项的局部主部都相同。
