# 按绕圈命中局部柱比较偏移平面

**研究推导，待复核。** 三维最近邻单位球面铁磁，固定有限 $N\ge5$ 和 $\beta>0$，$m_*=0$。记 $r=\lfloor N/2\rfloor$，第一格轴为时间，$g(t)$ 为[单平面化学势体增压](sheet.md)，$f(t)=2g(t)/t^2$。在第一节给出只需检查命中概率的固定中心判据。第二节按**向前、倒退和横移**分开计算这份概率。特别 $N=8,9$ 时，后两种位移的二阶矩幂小于 $642/467$ 已足够。尚未证明所需的位移幂。

## 一次命中

在时间周期 $T$、方形横截面边长 $B$ 的偶周期图上，体积 $V=TB^2$。先令 $T\to\infty$，再令 $B\to\infty$。记各量在这两个极限的上极限为 $\limsup_{\rm cyl}$。以下对固定 $t>0$ 及所有要使用的有限尺度，要求 $T,B$ 是这些尺度中指定柱长和柱宽的偶倍数。若定义事件或矩时不取整除限制，上极限只会更大。

取[普通无色配对图](../center/loop.md#分量次数与配对图)。每条圈 $\gamma$ 任取一个方向，$w_\gamma\in T\mathbb Z$ 为正向时间步数减反向时间步数。以
$$
         \prod_\gamma\left[1+\frac2N(\cosh(t w_\gamma)-1)\right]
$$
重权归一，再给定全图逐圈独立地以概率
$$
       \frac{2(\cosh(t w_\gamma)-1)}
                         {N+2(\cosh(t w_\gamma)-1)}
$$
加记号。只有绕数非零的圈可能入选。写 $\mathbb P_t,\mathbb E_t$ 为含记号的整份概率与期望，令
$$
     H_t(W)=\limsup_{\rm cyl}
              \mathbb P_t\{\text{有记号圈经过 }Q_W\text{ 内一点}\}.
$$

**判据。** 任意 $0<b<a<1$，小 $t>0$，有
$$
 \boxed{\qquad r f(t)\ \le\ f(t^b)+
         C_{a,b}\,[H_t(\lceil t^{-a}\rceil)+t^{\epsilon_{a,b}}] ,
         \qquad \epsilon_{a,b}>0 .\qquad}                            \tag{1}
$$
若有某个 $a>1/r$ 和 $\delta>0$ 使 $H_t(\lceil t^{-a}\rceil)\lesssim t^\delta$，则普通自由立方盒固定中心沿全部整数半径收敛到零场唯一平移不变态。确实可取 $1/r<b<a$，(1) 直接几何迭代得 $f(t)\lesssim\log^{-\nu}(2/t)$，其中 $1<\nu<\log r/\log(1/b)$，见[固定中心采样](../centerstep/center.md#迭代与固定中心)。这里的 $a$ 可先减小至一以内。

**证明。** 固定 $r$ 张两两正交的内部平面。对其中任一张 $P$，按[带记号圈的共同取样](../center/erase.md)构造该平面加 $t$ 偏移后的半径平方表律 $\lambda_P$。未记号圈由普通规则分色，记号圈全部分给 $P$。给定计数后的半径平方按各分量块的半维数加该块的访问数作逐点独立 Dirichlet 分割。对各 $\lambda_P$，同用一份带记号图、未记号圈分色以及定参后的局部随机数。两份表在没有记号的各点**完全一致**。这也由上面每圈的权分拆直接得到。

记 $g_{T,B}(t)$ 为有限图每点增压，$a_t(x_P)$ 为给定平面平方半径 $x_P$ 时普通角图的对数配分增量。对零场表律 $\mu$，$d\lambda_P/d\mu=e^{a_t(x_P)-Vg_{T,B}(t)}$。选
$$
  W=\lceil t^{-a}\rceil,\quad
  L=\lceil t^{-(a+b)/2}\rceil,\quad
  u=t^b,\quad h=t^4 .
$$
用[柱上界 (1) 的逐表证明](sheet.md#移动同一方向的两端角)及 $\lambda_P$ 的平移不变性，有
$$
  g_{T,B}(t)\le V^{-1}\lambda_P a_t(x_P)
      \le\frac{\cosh(tL)-1}{L^2}
                       [\lambda_P A^P_{L,W}+C L/W].
$$
这里 $A^P_{L,W}$ 是时间 $L$ 条键、横宽 $W$、只钉两个端面的条件圆周曲率乘以 $L/W^2$。其值在 $[0,\beta]$ 内。将每个右端换为同一个参考平面 $P_0$ 的 $\lambda_{P_0}$，误差在方括号内至多为 $\beta$ 乘上一根柱的命中概率。

再对这 $r$ 个读数求和。记 $\overline A$ 为全部平铺柱上 $\sum_P A^P_{L,W}$ 的算术平均，
$$
                 v'=\frac{[u(L-2)-2\log(\beta/h)]^2}{2L^2}.
$$
由[柱下界 (2)](sheet.md#移动同一方向的两端角)逐平面使用，给定平面半径后各角图独立。多平面统一偏移的体增压仍是 $g(u)$，见[正交荷的合并](../../../ising-to-o-n/work/continuity/charge-sum.md#定理)。每张平面的齐次实场在时间转移只付 $h$ 的每点代价。因此
$$
 \begin{aligned}
      v'\limsup_{\rm cyl} \lambda_{P_0}\sum_P A^P_{L,W}
        &\le \limsup_{\rm cyl} V^{-1}
            [\log\mu e^{V v'\overline A}
                         +D(\lambda_{P_0}\Vert\mu)]\\
        &\le g(u)+rh+C t^2 .
 \end{aligned}
$$
这里第一行使用平移不变性和熵变分，第二行的熵界直接用 $a_t(x_{P_0})\le C Vt^2$，由偏移后角积分取模即得。由于 $tL,L/W, \log(1/t)/(uL),t/u$ 都按正幂下降，且 $f$ 有界，合并即得 (1)。证明没有将对数移入不同半径表上的联合期望。

## 标记圈的方向

把每条记号圈定向为 $w_\gamma>0$，写 $\ell_\gamma$ 为其总步数，$M$ 为全体记号圈的集合。定义
$$
   \Lambda_{T,B}=\frac1V\mathbb E_t\sum_{\gamma\in M}\ell_\gamma,
    \qquad
   x_{T,B}=\frac1V\mathbb E_t\sum_{\gamma\in M} w_\gamma .
$$
有
$$
    \boxed{\qquad 0\le x_{T,B}\le Ct,\qquad
            \limsup_{\rm cyl}\Lambda_{T,B}\le C_\epsilon
                       t^{124/321-\epsilon}\quad(\epsilon>0).\qquad} \tag{2}
$$
第一式用 $\cosh v-1\le\sinh v$ 对 $v\ge0$ 成立，故 $x_{T,B}\le g'_{T,B}(t)\le g_{T,B}(2t)/t$。最后一项由角积分取模至多 $C t$。对第二式，记点 $i$ 的全部访问数为 $n_i$、记号访问数为 $k_i$。[分色](../center/erase.md#一张非负表给出全部两平面之差)给
$$
       \lambda_P(x_{iP}-x_{iQ})=\mathbb E_t\frac{2k_i}{N+2n_i}
                                      \qquad(Q\perp P).
$$
左边按点平均的上极限至多 $C_q t^{8/q}$，对每个 $q>642/31$ 足够接近该常数成立。这里用[易平面增压 (1)](../centerstep/join.md#整列的谐波检验与三轮扫描接合)和[偏移熵试验](../center/precision.md#交换平面)。易平面增压是普通实作用，两个周期极限仍为同一体增压。由[大访问数截断 (2)](../centerstep/slope.md#访问数和小半径)，$n_i>C\log(2/t)$ 部分的平均访问数至多 $C t^2$。其余乘回至多一个对数即得 (2)。

在 $\mathbb E_t$ 中对全部记号圈的每个步起点求和，除以 $V\Lambda_{T,B}$，记作 $\mathbb E^\circ_t$。沿圈循环移根保持这个概率。以 $D_j$ 表从根出发沿圈 $j$ 步的净位移，在 $\mathbb Z^3$ 上逐步累加，不约去周期。记
$$
      B_t(j)=\mathbb E^\circ_t
           \left[((D_j)_1^-)^2+|(D_j)_\perp|^2\right],
                 \qquad u^-=\max(-u,0).
$$
$B_t$ 依赖 $T,B$，以下只在取极限前的有限图使用。

**有向覆盖。** 对任意二的幂 $m\ge1$，$T>2m$，$B,T>10 W$，及 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
    \mathbb P_t\{\text{有记号圈经过 }Q_W\}
       &\le C W^2 x_{T,B}+C W^3\Lambda_{T,B}/m\\
       &\quad + C_\epsilon W\Lambda_{T,B}
               \sum_{2^j\le m}
                   (m/2^j)^\epsilon \frac{B_t(2^j)}{2^j}.
 \end{aligned}}                                                     \tag{3}
$$
求和从 $j=0$ 起。其第一项只按净通量支付，正向时间位移不进入末项。

**证明。** 对一条记号圈取无限周期延拓的步列，在其上以均匀随机余数选长 $m$ 的分块。考察长 $m\ell_\gamma$ 的一段，首尾都在块边界。每个步起点按周期恰出现 $m$ 次，下面的覆盖是对**每次出现**分别计数。

对每个块给定完整二分树。深度 $j$ 的区间长度 $l=m/2^j$，若其端点位移 $v$ 满足
$$
          v_1^-+|v_\perp|>c_\epsilon W\,2^{-j\epsilon/4}
$$
便称该区间为坏区间，取 $c_\epsilon>0$ 使全部深度门槛之和至多 $W/8$。凡含有坏后代的区间都分裂，区间自身也计为后代。单步区间不再分裂。所得片段数至多为初块数再加上每个坏区间贡献其所在深度加一。对不是单步的终止片段，任一前缀和后缀都可按深度各至多一个区间拼成。故相对起点的横移至多 $W/8$，沿第一轴的全程位置介于起点减 $W/8$ 和终点加 $W/8$ 之间。单步也满足把 $W/8$ 换成 $W$ 的结论。

于是对每个终止片段，包含它某个顶点的 $Q_W$ 的可能中心数，至多
$$
                        C W^2 (v_1+C'W).
$$
选 $C'$ 足够大，此式对 $v_1<0$ 也有效。先在覆盖格中计数，投回环面只会减少。对整个重复序列相加，第一项精确按 $m w_\gamma$ 累加。一枚平移盒若与原圈相交，选中其中一个固定步起点，则 $m$ 份该步起点均被计及。同一终止片段长至多 $m<\ell_\gamma$，不可能含该固定起点的两个周期副本，故计数至少为 $m$。除以 $m$ 后，初块数的费用为 $C W^3\ell_\gamma/m$。

现在均匀选择分块的起始余数。深度 $j$ 的坏区间数除以 $m$ 后的期望，是沿原圈各步起点测试长度 $l$ 的坏条件，再按起点求和除以 $l$。用平方估计坏条件，将 $(j+1)2^{j\epsilon/2}$ 吸收到 $C_\epsilon 2^{j\epsilon}$。对全体记号圈求和取期望并除以 $V$，用平移不变性和并界，得到 (3)。

## 所需的位移幂

例如对 $N\ge8$，设有固定 $1<b_0<642/467$ 和 $\delta_0>0$，对充分小 $t$ 及二进 $j\le t^{-467/1284-\delta_0}$ 有
$$
                 \limsup_{\rm cyl} B_t(j)\le C j^{b_0}.             \tag{4}
$$
则普通自由盒固定中心收敛。确实，可取 $a>1/4$、$d>467/321$ 分别充分接近两个端点，使
$$
     a d<467/1284+\delta_0,\quad d b_0<2,\quad
     a(3-d)<124/321,\quad a<1/2 .
$$
这里先选 $d$ 再选 $a$。在 (3) 取 $W=\lceil t^{-a}\rceil$，$m\asymp W^d$，$\epsilon<b_0-1$。首项至多 $C W^2t$，后两项合计至多
$$
       C_\eta t^{124/321-\eta}\big(W^{3-d}+W^{1+d(b_0-1)}\big)
                   \lesssim_\eta t^{124/321-\eta} W^{3-d} .
$$
取小 $\eta>0$ 即得 (1) 的判据。此处 $467/321=3-4\cdot124/321$。相同计算在 $N=6,7$ 要求 $a>1/3$、$d>3-3\cdot124/321$ 且 $d b_0<2$，相应扩大 (4) 中须控制的步数。对于 $N=5$，上述首项本身仍不足以允许 $a>1/2$。

关键缺口是 (4) 或 (3) 右边的同阶平均小量。只有整圈总长上界时，可直接以 $m=W$ 及步长一得到 $H_t(W)\lesssim_\eta W^2 t^{124/321-\eta}$，对应换尺度幂小于 $62/321$，单凭此式未超出[现有换尺度率](../centerstep/rate.md)。本文也没有把任一类未偏移的开路或其空间旋转不变性假设给有定向的记号圈。
