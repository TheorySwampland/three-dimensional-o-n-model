# 一边为真实律的矩形传播

**条件推导，待复核。** 采用[实际四配置的耦合](../armmotion/rectangle.md#矩形配置)以及[带号二阶子式](minor.md)。只在一边使用真正的后验。以下的带号律可以取实解析图上的 $q_t^\#$，无需各个盒同时为正。读数的共同通道、中心空位与有限频率选择仍按 L7 及 L10。

## 单个矩形的终止

有限盒分成 $X,Y,Z$ 三部。$P$ 为正概率，$Q$ 为质量一的实带号表。置
$$
   m=(P+|Q|)/2,\qquad S=(Q-P)/(\delta m),\qquad
                      A=\|S\|_{L^p(m)},\qquad 1<p\le2 ,
$$
其中 $|Q|$ 是逐原子绝对值，$\delta>0$ 给定。四份配置共用 $Y$，$X$ 只随行变，$Z$ 只随列变。允许四角次概率的每一个边缘均由 $M P$ 支配。用 $\Delta_\square$ 表四角交错差，$D(P),D(Q)$ 如[无分母子式 (1)](minor.md#无需正性的分隔量)。则
$$
    \boxed{\quad
       \mathbb E|\Delta_\square S|
          \le C_p M\left(
              \frac{\mathcal N(D(P))+\mathcal N(D(Q))}{\delta}
                            +\delta^{p-1}A^p\right).
          \quad}                                                   \tag{1}
$$
此式不含 $\inf Q$、$\inf |Q|$ 或字母总数。

在全盒有 $|S|\le2/\delta$，$|m-P|\le\delta m |S|/2$。对全盒或任一子表 $B$ 记 $a_B=Q_B/P_B$，下标表示投影。若 $a_B\notin[1/2,2]$，则 $E_m[\delta|S|\mid B]\ge c$。
确实 $|Q_B-P_B|/m_B$ 及 $|1-P_B/m_B|$ 均由该条件平均上盖。依 Jensen，四角的 $B=XYZ,XY,YZ,Y$ 中任何一项失配的总概率至多 $C M\delta^p A^p$。这里用的是同一个 $m$ 的边缘，未将 $|Q|$ 的投影当作投影的绝对值。失配上用 $|S|\le 2/\delta$ 即够。

在全部好角上 $Q$ 在对应原子为正，$|S-\delta^{-1}\log a_{XYZ}|\le C\delta |S|^2$，其费用由 $\delta |S|^2\le C\delta^{p-1}|S|^p$ 控制。又因其余三项的四角差相消，只需估计
$$
              b=\log a_{XYZ}+\log a_Y-\log a_{XY}-\log a_{YZ}.
$$
在一角的好集上 $|b|\le C$，且
$$
   P(x,y,z)P(y)|b|\le C\big(|D_y(Q;x,z)|+|D_y(P;x,z)|\big).
$$
只须把 $D_y(Q)$ 减去 $a_{XY}a_{YZ}D_y(P)$，余下为 $P(x,y,z)P(y)a_{XY}a_{YZ}(e^b-1)$。对每个 $y$，先在该角好集对 $x,z$ 求和，取上述上界与 $C P(y)$ 的较小者，得到
$$
       \sum_{x,z}P(x,y,z)\mathbf1_{\rm good}|b|
                  \le C\sqrt{\|D_y(Q)\|_1+\|D_y(P)\|_1}.
$$
对 $y$ 求和及用四角的边缘上盖，得 (1)。若 $p>2$ 且 $\delta A\le1$，先由 $|\,\|m\|_1-1|\le\delta A\|m\|_1^{1-1/p}/2$ 得总质量有界，再用二阶即可。

## 只抽真实一侧

在从细到粗的共同通道 $K$ 上设 $K_*P_f=P_c,\ K_*Q_f=Q_c$。各盒都取与所用粗盒对应的整片细胞，分别定义 $m_f,m_c$。在真实 $P$ 上有
$$
    \left\|S_c-E_P[S_f\mid Y_{\rm coarse}]\right\|_{L^1(P_c)}
                 \le C_p\delta^{p-1}(A_f^p+A_c^p).                 \tag{2}
$$
因为 $K_*(m_f S_f)=m_c S_c$，将两端各自的 $m$ 换成 $P$，费用至多 $\frac{\delta}2\int |S|^2 dm$。即使 $K_*m_f\ne m_c$ 仍成立。

从而[四份后验联合抽取 (3)](../armmotion/rectangle.md#让中间的细字母完全相同)及每步失败处理可只用 $P$。对本层矩形 $E$ 及下层成功次概率 $E'$，粗盒半宽 $r$、两端向中间各推进 $g$ 格后换到细单位，得到
$$
 \begin{split}
   E|\Delta_\square S_c|
   \le E'|\Delta_\square S_f|+
     C_p M\left(
        \delta^{p-1}(A_f^p+A_c^p)
             +(1+r)^C e^{-c g} A_f\right).
 \end{split}                                                        \tag{3}
$$
失败时按真实边缘上盖及 Hölder，$P_f\le2m_f$，可将 $1-1/p$ 乘入指数。各单角完整边缘仍被 $M P_f$ 上盖，成功时的 $M$ 不增加。

## 允许的祖先长度

设 $0<\delta\to0$，$L=\log(e/\delta)$。$Q=q_t^\#$ 是同一解析图上一枚固定的带号参照，$|t|\le d\to0$，全部所用步保持不变。$P_j$ 是实际报告，$j$ 增大朝更细的祖先，$K_* P_{j+1}=P_j$，有共同的真实分隔及正底。令
$$
             n=\lceil 2\log_b L\rceil .
$$
任取 $a_0,C_0,\lambda>0$ 和 $1<p\le2$。假设到 $n$ 层，所有用到的盒上
$$
               \|S_{j,r}\|_{L^p(m_{j,r})}
                     \le C_0 e^{\lambda j}(1+r)^{C_0},\qquad
                     L\le d^{-\epsilon_0} .                         \tag{4}
$$
其中 $\epsilon_0>0$ 可只依赖 $a_0$ 和[带号分隔 (2)](minor.md#无需正性的分隔量)的 $\epsilon$。具体取 $(a_0+2)\epsilon_0<\epsilon$。以下初始半宽 $R\le L^{a_0}$，只用到 $r\le C(1+R)L^2$ 的盒。若 $t=0$ 则无 $L$ 上限。

给任一初层矩形，内端 $B_u$、外端 $B_R\setminus B_v$，$H=v-u\ge1$，四角各有真实边缘上盖 $M$。则对任意预定 $B_*>0$，
$$
    E|\Delta_\square S_{0,R}|
        \le C M(1+R)^C
             \left(e^{-cH}+ L^C\delta^{p-1}+\delta^{B_*}\right).
                                                                    \tag{5}
$$
当 $H$ 小于固定常数时直接用 (4)。否则按[逐步失败的几何](../armmotion/rectangle.md#每次失败只用当层的矩)，$g_j=\lfloor c_* H b^j/(1+j)^2\rfloor$，保留末层距离至少 $H b^n/2$。在 (3) 逐步求和，失败费用至多 $C M (1+R)^C e^{-cH}$，各次 $\delta^{p-1}$ 项合计至多 $C M(1+R)^C L^C\delta^{p-1}$。末层用 (1)，其中真侧由真实分隔，带号侧用二阶子式。末层的盒半宽由 (4) 的范围保证在 $d^{-\epsilon}$ 内，其子式至多
$$
    C ((1+R)L)^C
            \exp\{-c\min(H L^2,L\sqrt{H\log(1/d)})\}.
$$
因 $d\to0$，此项除以 $\delta$ 后小于任意预定 $\delta^{B_*}$，增大门槛即可。完成 (5)。

特别地，若逐盒及逐固定时间偏移可取归一差极限，$P_0\to q$，则固定盒的 $S_{0,R}$ 极限就是带号割线关于 $q$ 的密度。由 (5)，其[单根改字梯度](../armmotion/rectangle.md#只改根和最外面一层)在任意 $1\le s<p$ 阶有指数空间尾。确实先固定 $R=N+1$、$u=0,v=N$，抽两份真实外端并把根各改成两种指定字母，边缘各付一次正底倒数。由 (5) 取极限即得外一层在给定内报告下的根差振荡为 $O(e^{-cN})$。比较 $N$ 盒根差时只用实基点条件概率及匹配分隔。插值后逐层求和即得。若初始另有固定倍 $A_0$ 乘在 (4) 的右侧，极限尾只付该倍的一次幂。

这里的 $\delta$ 是带号参照与实际律比较时的归一量，$d$ 是**带号参数至真实解析中心**的距离上盖。两者不能自动取成同一量级。未证明 $L$ 超过 $d$ 的所有负幂时有 (5)，亦未从 (5) 单独排除归一差逃向越来越大的盒。
