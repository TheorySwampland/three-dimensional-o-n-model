# 只读取两份访问集合时的密度发散

**研究推导，待复核。** 使用[真桥相遇](critical.md)的选择，特别是该文尚未普遍证明的二荷纪录假定 (1)。不加任何点。下文第一项只用单窗亏损 $d$，第二项另用仓内的磁场 Wick 反设。两项都不需要极限协方差为牛顿核。

## 结论

取同一固定非负窗 $f$ 和分离盒 $I$，$I$ 可取二进边界半开盒。两条桥只报告它们在 $RI$ 内**各自访问过的格点集** $D_1,D_2$，删去步列顺序、停留时间和盒外资料。记单桥报告律为 $\mu$，同图报告对的未归一律为 $\pi$，总质量为 $m=1-d$。设
$$
             r=\frac{d\pi}{d(\mu\otimes\mu)},\qquad q=\pi/m .
$$
由[有限图密度式 (4)](pressure.md#先给定步列)有绝对连续性。存在固定 $c,\xi>0$，使沿[真桥相遇 (2)](critical.md#真实独立相遇与同图增益)的子列，充分大的 $R$ 和依赖于 $R$ 的充分大偶周期体积上，
$$
       \boxed{\qquad
          \|r\|_{L^2(\mu\otimes\mu)}
                     \ \ge\ c\,(d+R^{-1})^{-\xi}.
              \qquad}                                               \tag{1}
$$
因此，若能在这样的无穷尺度列上给同图对相对于独立对一个统一二阶密度界，就有同窗四点亏损的正下界。

再假设[磁场 Wick 反设](../../tensor/apply.md#结论)，即方差定标的磁场每个子列极限的四点都满足 Wick 式。可再取子列，有只读两份集合的事件 $E_R$ 满足
$$
        \boxed{\qquad
        (\mu\otimes\mu)(E_R)\longrightarrow0,\qquad q(E_R)\ge c .
                 \qquad}                                            \tag{2}
$$
特别 $r$ 不一致可积，同图两份**访问集合**之间的互信息趋向无穷。证明还会给出事件的具体形式。这里没有证明 $q(E_R)\to1$。两点资料来自同一盒，故 (2) 对涉及整条桥的有界密度假设也构成限制。

## 把停留时间换成访问指示

下文取 $b=b_R,\ Y=R^3 b^2$。在 $I$ 中各边长 $1/R$ 的格胞上，定义单桥的两个非负函数
$$
     L(x)=t_i/b,\qquad H(x)=\mathbf1_{\{i\in D\}}/[(\kappa+1)b] .
$$
格胞以 $i/R$ 为左下角。$P_h$ 为边长 $h$ 的二进盒内平均，只取 $R^{-1}\le h$ 且盒划分与 $I$ 相容。取独立第二份加撇号，记
$$
     S=\langle H,H'\rangle=\frac{|D\cap D'|}{(\kappa+1)^2Y},
                 \qquad S_h=\langle P_hH,P_hH'\rangle .
$$
内积总在 $I$ 的 Lebesgue 测度上。把单桥平均记作 $\mathbb E$，两独立桥为 $\mathbb E_P$。有某个 $\gamma>0$ 使
$$
 \begin{gathered}
   \mathbb E H=\mathbb E L,\qquad
   a_R:=\mathbb E_P S=\|\mathbb E H\|_2^2\asymp1,\\
   \mathbb E_P S^2\lesssim1,\qquad
   \|S-S_h\|_{L^2(P)}\lesssim h^\gamma,\qquad
   \int S\,d\pi\le(1-\delta)a_R,\quad \delta=\frac1{\kappa+1}.
 \end{gathered}                                                      \tag{3}
$$
第一项用[一条桥的钉点时间律](../../reconnect/pin.md#真实时间在钉点的分配)，最后一项逐格用[两条桥共同访问上界 (1)](../../reconnect/pin.md)。$a_R$ 的正下界由[四盒选择给出的一访](critical.md#在同一侧放好两端)及 Cauchy 得到。

为证二阶界，写 $M_F=\mathbb E[F\otimes F]$，以 $\|\cdot\|_{\rm HS}$ 表积分算子的 Hilbert–Schmidt 范数。由[先压缩一次相遇](../../symmetric/compact.md#先压缩一次相遇)的 (2) 及其前两段，
$$
   \|M_L\|_{\rm HS}\lesssim1,\qquad
   \|(1-P_h) M_L (1-P_h)\|_{\rm HS}\lesssim h^\chi
$$
对某个 $\chi>0$ 成立。这里只用[二阶幂尾及离对角差分](../../symmetric/shell.md#结论)，所以整个 $1<\rho<3/2$ 都可用。对 $F=H-L$，由[中心化的两点消去 (1)](../../paint/contact.md#有限图结论)取一桥及 $h_i(t)=\mathbf1_{\{t>0\}}/(\kappa+1)-t$，
$$
       |\mathbb E F(x)F(y)|\lesssim b^{-1}K_{ij},\qquad
               K_{ij}=\langle z_i^2\bar z_j^2\rangle .
$$
这里单访至多 $Cb$，由[一访和高次时间 (4)](../../symmetric/intersection.md#一访和高次时间)取单点及钉点时间律。由[四腿界 (2)](../../../continuity/cut.md#两个交叉配对)、[轴向尺度比较](../../../continuity/prediction.md#逐点的尺度比较)及轴向支配，$K_{ij}\lesssim(1+|i-j|)^{-2}$。事实上它是 $8\langle s_i^1s_i^2s_j^1s_j^2\rangle$，用两组跨点配对。固定 $R$ 后这些有限多项上界均可在充分大的周期图使用。因此
$$
            \|M_F\|_{\rm HS}^2\lesssim R^{-3} b^{-2}=Y^{-1}.
$$
在正算子序下 $M_H\le2M_L+2M_F$，投影后仍成立，正算子的 Hilbert–Schmidt 范数随此序递增。独立取两份给
$$
 \|S\|_{L^2(P)}=\|M_H\|_{\rm HS},\qquad
 \|S-S_h\|_{L^2(P)}
 =\|(1-P_h)M_H(1-P_h)\|_{\rm HS}
 \lesssim h^\chi+Y^{-1/2}.
$$
因 $b\gtrsim R^{-\rho}$，取 $\gamma=\min(\chi,3/2-\rho)$ 即得 (3)。同一论证还给
$\mathbb E\|P_h(H-L)\|_2^2\lesssim h^{-3/2}Y^{-1/2}$
（对秩至多 $C h^{-3}$ 的投影取迹）。

## 同图的多条桥近似延拓前两条

本节对任意有限零场铁磁图成立。先用完整桥记录。$\Pi_k$ 为同窗、指定配对、未归一的 $k$ 条桥，质量为 $m_k$。记 $\Pi_k^{[j]}$ 为其前 $j$ 条的边缘，$\|\cdot\|_{\rm var}$ 为变差总质量。则
$$
   \boxed{\qquad
       \|\Pi_k^{[2]}-\Pi_2\|_{\rm var}
               +\|\Pi_k^{[1]}-\Pi_1\|_{\rm var}
                   \lesssim k\sqrt d,\qquad k\ge2 .
           \qquad}                                                   \tag{4}
$$
特别，不能直接把删去其它桥后的投影当成 $\Pi_2$，但误差有不含体积的界。

给定第一条桥，在余图仍用原方差单位的窗方差记为 $U$，用余图自身方差归一的四点亏损记为 $d'$。该图自身归一后的桥律加撇号。由[余图同窗方差界 (6)](../../plateau/affinity.md#同窗方差的线性界)及[高阶质量比 (1)](../../plateau/score.md#有限图不等式)，
$$
  \int(U-1)^2d\Pi_1\lesssim d,\qquad
  \int U^2d'\,d\Pi_1=\int U^2d\Pi_1-m_3\lesssim d .
$$
确实 $\int U\,d\Pi_1=1-d$，$1-\binom l2d\le m_l\le1$。相同质量比适用于余图，其实际半径吸收到边强和端窗中。$\Pi_k^{[1]}$ 相对于 $\Pi_1$ 的密度为 $U^{k-1}m'_{k-1}$，故向下缺额至多
$$
      (k-1)|1-U|+\min(1,k^2d') .
$$
在 $U\ge1/2$ 时第二项至多 $2k U\sqrt{d'}$，其余情形可用 $2|1-U|$。积分后为 $O(k\sqrt d)$。因总质量不增，变差至多是向下缺额的两倍。这先证了一条边缘的结论。

给定第一条桥后，$\Pi_k^{[2]}$ 与 $\Pi_2$ 相对于第一条的 $\Pi_1$ 分别留下 $U^{k-1}(\Pi'_{k-1})^{[1]}$ 与 $U\Pi'_1$。向下缺额至多
$$
         (U-U^{k-1})_+
               +U\|(\Pi'_{k-1})^{[1]}-\Pi'_1\|_{\rm var}
       \lesssim k|1-U|+C k U\sqrt{d'} .
$$
这是先截到两系数较小者，再用刚证的一条边缘结论。积分并用 $m_k\le m_2$ 得 (4)。任意确定性报告不会增加此变差。

## 小亏损与有界二阶密度不相容

取单份报告向量
$$
               v=P_hH\,\mathbf1_{\{\|H\|_1\le M\}} .
$$
由 (3)，$\mathbb E\|H\|_1^2=\langle 1,M_H1\rangle\lesssim1$。故删去大质量样本时，$\mathbb E_P S_h$ 的损失至多 $C/M$，由 Cauchy 和 $\|S_h\|_{L^2(P)}\lesssim1$。又 $S_h$ 的均值与 $a_R$ 相差 $O(h^\gamma)$，所以
$$
      \|\mathbb E v\|_2^2\ge a_R-C(h^\gamma+M^{-1}),
                       \qquad \|v\|_2^2\le M^2 h^{-3}.
$$
对 $\Pi_k$ 取 $\|k^{-1}\sum_{j=1}^k v_j\|_2^2$ 的积分。质量至多一，故积分至少为积分向量的平方范数。展开平方，非对角项全相同，对角项总贡献至多 $M^2 h^{-3}/k$。用 (4) 换回一桥和两桥，向量积分误差至多 $C M h^{-3/2} k\sqrt d$，两向量的范数各至多 $M h^{-3/2}$。因 $H\ge0$，得到
$$
       \int S_h\,d\pi\ \ge\
       a_R-C(h^\gamma+M^{-1})-C M^2 h^{-3}(k^{-1}+k\sqrt d).
                                                                        \tag{5}
$$
取固定充分大 $M$，$k=\lceil d^{-1/4}\rceil$，$h$ 为 $(d+R^{-1})^{1/16}$ 向上取到二进数。有限图非零窗有 $d>0$，因为若 $d=0$，全部实源矩等于高斯矩，与有界支撑矛盾。只需处理 $d+R^{-1}$ 足够小的情形，否则由 $\|r\|_2\ge m\ge1/3$ 调整常数即可。于是 (3)、(5) 给
$$
      0<c_0\le\int(S_h-S)\,d\pi
                  \le C h^\gamma\|r\|_{L^2(\mu\otimes\mu)} .
$$
这证明 (1)，可取 $\xi=\gamma/16$。整个估计只假定选定窗的 $d$ 及尺度条件，无需知道其它窗是否趋于高斯。

## Wick 反设下有固定质量落在独立律的稀有事件上

本节另用[零场全部占用 (1)](../../saturation/zero.md#宽纪录)。沿该文的共同子列，对每个固定 $h$，在同图律和独立律下，两条桥的 $(P_h L,P_h L')$ 收敛到**相同**的乘积律。确实给两条桥各选非负光滑势，先对给定第一条后的第二条桥使用该文的绝对误差结论，再对第一条用无旧桥的结论。由有限维 Laplace 变换得到任意有限个光滑积分的联合收敛。窗归一差别用各自二点质量相除，极限二点质量严格正。二进盒指示可从两面用光滑势夹逼，单桥下边界层的平均误差由 $\mathbb E L(x)\lesssim1$ 控制。同图单边缘与原单桥变差趋零，由 (4) 取 $k=2$。因此误差在同图下也依概率小。最后由 (3) 后的投影迹估计，同一结论对 $(P_h H,P_h H')$ 成立。此处是先固定 $h$ 取极限，没有把光滑势结论直接用于缩小的格盒。

取固定大数 $B$。在独立律下 $\mathbb E_P S_h^2\lesssim1$ 一致。由两种律在固定 $h$ 的共同极限及 $m\to1$，
$$
 \int (S_h\wedge B)\,d\pi
       \ge a_R-C h^\gamma-C/B-o_{R;h,B}(1).
$$
先选 $B$ 充分大，再限制 $h$ 足够小，由 (3) 最后一项得到
$\int(S_h\wedge B-S)d\pi\ge 2c_1$，其中 $c_1>0$ 固定。于是对事件
$$
             E_{R,h}=\{ S_h\wedge B-S>c_1\}
$$
有
$$
             \pi(E_{R,h})\ge c_1/B,\qquad
             (\mu\otimes\mu)(E_{R,h})\le C h^{2\gamma}/c_1^2 .
$$
第二式直接用 (3)。取充分慢的二进 $h_R\downarrow0$ 即得 (2)。这是两份集合在小盒平均下应有较多相遇、但逐格相遇比这个读数少一固定量的事件。

记 $q_1$ 为 $q$ 任一边缘。由 (4)，$\|q_1-\mu\|_{\rm var}\to0$，故 $(q_1\otimes q_1)(E_R)\to0$。将相对熵压到这个二值事件，
$$
      I_q(D_1;D_2)\ge q(E_R)\log\frac1{(q_1\otimes q_1)(E_R)}-\log2
                     \longrightarrow\infty .
$$
这里即使不知道同图的逐格相遇数是否发散也能得到互信息发散，区别于[读取全部时间 (7)](pressure.md#仅由两条桥相互预测也要付出信息)。反设下的结论容许同图两桥在每个固定宏观分辨率看起来独立。没有对 $h_R$ 下降的速度作要求，也未给出排除 (2) 的上界。

## 在多少相遇损失之外还要多少增益

继续假设 Wick 反设。现在恢复原桥的时间。用[有限图密度式](pressure.md#先给定步列)的 $P,Q,V,W$ 及全图相遇数 $K$。改记两步列为 $\mathcal S$，以免与本页的 $S$ 混淆。取资料 $\mathcal F$ 为两步列，或第一条桥的完整记录加第二条步列。令 $\mathcal C=\{t+u<\mathbf1\}$，定义
$$
   A_{\mathcal F}=-\log P(\mathcal C\mid\mathcal F),\qquad
   B_{\mathcal F}=-\log\mathbb E_P[\mathbf1_{\mathcal C}e^{-V}\mid\mathcal F] .
$$
两个条件期望在所用样本上严格正，$B_{\mathcal F}\ge A_{\mathcal F}$。只给两步列时 $A_{\mathcal S}\ge cK$，另给第一条完整桥时
$A_{\mathcal F}\ge e^{-2B_0}\sum_i t_i^\kappa\mathbf1_{\{u_i>0\}}$
（$B_0=\max_i\sum_j J_{ij}$），分别由[可行性 (5)](pressure.md#先给定步列)和[保留历史的估计](critical.md#给定整个第一条桥后)。

有 $v_R\to\infty$，使在同图下有固定正概率**同时**满足 $E_R$ 以及两种资料下的
$$
              W>v_R+\max(B_{\mathcal F},A_{\mathcal F}+V).           \tag{6}
$$
事实上 $E_R$ 是两种资料都能决定的事件。在 $W\le v+B_{\mathcal F}$ 上将 $e^W$ 以右端对应指数放大，在 $W\le v+A_{\mathcal F}+V$ 上将 $e^{W-V}$ 放大，给定资料积分都得到
$$
     mQ(E_R\ \text{且落在所选下尾})\le e^v P(E_R).
$$
取 $v_R=\frac12\log(1/P(E_R))$ 后四个下尾总质量趋零，(2) 给结论。特别，[异点增益 (8)](pressure.md#将正增益定位到不同格点)必须以固定正概率满足
$$
                 W_{\ne}>cK+V+\sigma\sum_i t_i u_i+v_R .
$$
不论同图的逐格相遇数是否保持有界，扣除相遇费用后仍有发散的剩余项。若以 $Q_t$ 读给定第一条完整桥后的第二条，上述同时事件的条件概率在一批原单桥概率有正下界的第一桥上也有统一正下界。先以同图第一边缘平均，再用 (4) 换回原单桥即得。

因而沿所选纪录，若能证明 $W-B_{\mathcal S}$ 或 $W_{\ne}-cK-V-\sigma\sum_i t_i u_i$ 在同图律下的正部紧，就能排除磁场 Wick 反设。这里的配分增益使用整图，访问集合事件只读 $RI$。尚未证明此紧性。

## 只用单窗时的两侧检验

最后撤去 Wick 反设，只假定 $d\to0$。对充分大尺度，存在确定性阈值 $\tau_R$ 落在固定正紧区间，且有固定 $\epsilon>0$ 使
$$
    \mu\left\{D_1:\quad
       \mu\{D_2:S>\tau_R\}-
       q\{S>\tau_R\mid D_1\}\ge\epsilon\right\}\ge\epsilon .
$$
确实，(3) 给 $\mathbb E_P S-\mathbb E_q S\gtrsim1$。将期望差写成两个上尾概率之差的积分，截去很小的阈值段损失至多其长度，截去大于 $T$ 的段损失至多 $\mathbb E_P S^2/T$。故在中段有固定正差。再用 $\|q_1-\mu\|_{\rm var}=o(1)$ 换掉第一边缘，利用概率差至多一即可。也可改为给定第一条桥的完整记录，完全相同。对这些相同的第一桥，第二份集合上高相遇区的概率减少，低相遇区的概率相应增加。本节没有推出低相遇区在独立律下稀有。
