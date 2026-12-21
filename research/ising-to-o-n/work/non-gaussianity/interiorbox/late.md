# 空间命中的任意正幂足以控制任意弱外腿的迟返

**研究推导，待复核。** 采用[任意阶相对矩](power.md)的 W 和无纯接触假设，另取[普通上纪录](../clock/volume.md#结论)，尺度记为 $R$，即 $X_d/X_R\lesssim(d/R)^{3/2}$ 对 $1\le d\le R$ 成立。任意有限图在 $Q_{LR}$ 内未动，外端 $w$ 在外，$L$ 充分大。记
$$
   h_z=G^J_{wz},\qquad \mathcal A=h(Q_R)>0,\qquad N=R^3.
$$
在任意固定大盒内 $h$ 的和都至多 $C\mathcal A$，由[外端的平均值下界](../interior/trial.md#一条相反方向的平均值不等式)的同一证明。下文允许先给定所有固定几何常数，再增大 $L$。

## 空间输入和时间结论

设有某个 $\beta\in(0,1]$，对固定几何常数 $0<c<C$，及 $\sqrt R\le l\le R$ 有
$$
 \sum_{\substack{z,v\in Q_{CR}\\|z-v|\ge cR}}
       \mu_{wz}\{\gamma\cap(v+Q_l)\ne\varnothing\}
           \lesssim_{c,C} N\mathcal A (l/R)^\beta .                 \tag{1}
$$
只须对原图作此假设，不需要对停止以后带孔的图假设同一上界。允许只沿所取列成立。这是对**未带时间标记**的普通桥的输入，例如可用[全失败率判据](cover.md#命中不等式)。

对每个 $t$，从 $w$ 到 $t$ 读至首次到达 $t+Q_r$ 的步，后段实际时间记为 $T_x^+$，$1\le r\le R$。则存在 $\xi>0$，
$$
 \boxed{\qquad
 \sum_{t\in Q_{CR}}\int\!
       \sum_{\substack{x\in Q_{CR}\\|x-t|\ge cR}}T_x^+\,d\mu_{wt}
       \lesssim_{c,C,\beta}
       \mathcal A\,m_R\big((r+\sqrt R)/R\big)^\xi .
       \qquad}                                                     \tag{2}
$$
单在时间标记处切开再用 (1)，会多付 $1/q_R$。以下用[两偶极](../clock/dipole.md)和[稀疏集时间](../clock/volume.md)的分层办法去掉这个因子，保留 $\mathcal A$。这一步本身还未证明 (1)。

## 离前缀有一段距离

置 $\delta=(r+\sqrt R)/R$，可设它足够小。依 $t$ 用停止前缀测度 $\nu_t$，实际入步位置 $u$，前缀点集 $\mathcal P$ 含 $u$，剩余半径 $p$。按[停止处换端](../clock/active.md#截止到任一前缀)，在当前图 $pJp$ 上写
$$
     F_{ij}=p_ip_jG^{pJp}_{ij},\qquad U_x(i,j)=p_x^2p_i p_jH^{pJp}_{ij}(x).
$$
半径记在每枚外端处。对同一固定的 $t$，换成任意终点 $z$ 时仍用该 $t$ 的停止规则，
$$
 \int F_{uz}\,d\nu_t
    = \mu_{wz}\{\gamma\cap(t+Q_r)\ne\varnothing\},\qquad
 \int U_x(u,z)\,d\nu_t\le H^J_{wz}(x).                              \tag{3}
$$
第二式只保留换端后的后段时间。即使 $u$ 恰好是某个预设终点，也没有在停止前读取这次终止与否。

先只看满足 $|x-t|\ge cR$ 且 $\operatorname{dist}(x,\mathcal P)\ge\delta R$ 的 $x$。用边长 $d=\lfloor c_0\delta R\rfloor$ 的固定网格覆盖，$c_0$ 充分小。每个用到的胞 $D$ 的固定倍放大仍未动，且离 $t$ 至少 $cR/2$。给定记录后，由[两根外腿的相对矩 (3)](power.md)对该胞付
$$
                  C q_d g_R \sum_{z\in D} F_{uz}.
$$
公共活动端半径已乘入，目标 $t$ 的半径至多一。把右侧的选胞限制放开，只留 $z$ 与 $t$ 分离。先用 (3)，再把命中盒半径扩大到 $\lceil\delta R\rceil$，对 $z,t$ 用 (1)，得到这部分除以 $\mathcal A m_R$ 后的上界
$$
                   C (q_d/q_R)\delta^\beta
                         \lesssim\delta^{\beta-\epsilon}
$$
对任意固定小 $\epsilon>0$。这里使用[区间荷比](../spectrum/transfer.md#普通二点与荷二的区间比较)。

## 贴近前缀的两枚标记

记 $\mathbb P$ 为对 $t\in Q_{CR}$ 的桥求和后除以相应总质量的律，可以先增大 $C$ 到至少二。其分母与 $\mathcal A$ 可比。对
$$
   R^{-1/2}\le a\le\delta,\qquad
   S=\{x\in Q_{CR}: |x-t|\ge cR,\quad
              aR\le\operatorname{dist}(x,\mathcal P)\le2aR\}
$$
有 $\mathbb E|S|\lesssim N a^\beta$，直接用 (1) 计原桥经过的小盒。删去 $|S|>n=N a^{\beta/2}$ 的记录，所需一阶矩除以 $m_R$ 后至多损失 $C a^{\beta/4}$，因为全程二次矩由[相对矩 (2)](power.md)支付。对留下的集合估计后段时间的二次矩。

取 $\theta=\beta/40$，$\epsilon=\beta/100$，
$$
          l=\lfloor R a^\theta\rfloor,\quad
          d=\lfloor c_0 aR\rfloor,\quad
          M=g_d,\quad A=g_l,\quad Q=q_d .
$$
达不到 $|x-y|\ge l$ 的近对角二次矩在未归一桥下不超过
$$
      C N\frac{g_R}{X_l}\mathcal A\,m_l^2
             \lesssim \mathcal A\,m_R^2 (l/R)^{1/2}.               \tag{4}
$$
确实用 $l$ 胞及相邻胞的固定倍加厚装下近对角，两点仍距 $t$ 至少 $cR/2$，用全程的[两外腿矩 (3)](power.md)。最后用滑动红外 $X_R/X_l\lesssim (R/l)^2$ 及上纪录处 $b_l/b_R\lesssim(R/l)^{7/4}$。这些估计与下一段的 $g_l/g_R\lesssim(R/l)^{3/2}$ 均见[稀疏集时间](../clock/volume.md#近端碰撞和步列的体积)。有界 $R$ 或 $a$ 不够小时用整盒时间矩即可。

对分离的 $x,y\in S$，两个切口的上界用当前图上的
$C_p(2x-2y+t-u)$ 及交换 $x,y$ 的项，$C_p$ 含半径因子。这里只需对[稀疏集的切口 (5)](../clock/volume.md#有空隙时)先应用在每一张有限图。由[两偶极 (3)](../clock/dipole.md#两点各有一小段未削弱)，每一项至多
$$
   C\left[
       Q^2 A^2 (F_{ut}+F_{ux}+F_{u j})
       +\frac{Q A^2}{M}U_x(u,i)
       +\frac{Q A^3}{M^2}U_x(u,y)
     \right].                                                      \tag{5}
$$
其中 $i$ 在距 $x$ 为 $d$ 至 $2d$ 的壳中，$j$ 在距 $y$ 同样的壳中，各自独立均匀选取。所引证明只需两个局部偶极二点至少 $c M$、不同偶极间二点至多 $C A$，均由未动小盒保证。其全格六点 (5) 也只用这两个距离和近腿上界，故允许这些位移。其余边可任意削弱，因为交换只在当前图进行，向全格恢复用 Ginibre。

对 $t,\nu_t,x,y$ 积分求和。第一括号内每一项至少缺一个标记位置，先付这个位置的 $n$ 种选择，再用 (3)，整个括号不计系数共至多 $C n N\mathcal A$。例如 $F_{uj}$ 项先付 $x$ 的 $n$ 种选择，放开 $y$ 的限制，再对 $j$ 所在壳平均，每个 $j$ 的总平均系数有界。$U_x(u,i)$ 项也先付 $y$ 的 $n$ 种选择，再用
$$
       \sum_x d^{-3}\!\!\sum_{|i-x|\le2d} H^J_{wi}(x)
                                    \lesssim b_d\mathcal A .
$$
这一步用有界重叠的放大 $d$ 胞和[相对一访 (2)](power.md)，须在放大之前把 $i$ 作壳平均。最后一项不再有 $n$ 增益，但 $\sum_{x,y} H^J_{wy}(x)\lesssim m_R\mathcal A$，仍由同一相对矩得到。因此 (5) 三组项的合计除以 $\mathcal A m_R^2$ 后至多
$$
 C\left[
       (Q/q_R)^2(A/g_R)^2 a^{\beta/2}
       +(Q/q_R)(A/g_R)(A/M)^2
   \right]\lesssim a^{\beta/4}.
$$
最后用 $Q/q_R\lesssim a^{-\epsilon}$，$A/g_R\lesssim a^{-3\theta/2}$，$A/M\lesssim d/l$。加上 (4) 并开平方，得到本层的归一一阶矩至多 $C a^{\beta/160}$。

## 没有空隙的最内层

令 $a_0=R^{-1/2}$，把 $\operatorname{dist}(x,\mathcal P)\le2a_0 R$ 的全部点合在一起。先同样删去集合过大的记录，剩下至多 $n_0=N a_0^{\beta/2}$ 个点。在所选停止规则中有
$$
               \sum_t\int d\nu_t\lesssim r^3\mathcal A .
$$
事实上按入步点 $u\in t+Q_r$ 分开，$u$ 尚未访问，故 $p_u=1$。换终点为 $u$ 时该处贡献 $F_{uu}=1$，于是 $\nu_t$ 的这一部分至多 $h_u$。对 $t$ 求和得到上界。

固定大整数 $p_*>100/\beta$。对每份留下的记录，用[任意削弱图的集合矩 (3)](../../large-charge/finitebridge.md#结论)，允许两端任意近。实际时间至多为经过次数，故本层后段时间除以 $m_R$ 的 $p_*$ 阶矩，在 $\mathbb P$ 下至多
$$
              C_{p_*} r^3
                       \left(n_0/N\right)^{5p_*/12}.
$$
这里用了上纪录给出的平滑二荷界，把集合等体积半径 $\lceil n_0^{1/3}\rceil$ 换成 $R$。取 $p_*$ 次根后至多 $C R^{3/p_*-5\beta/48}$。其余二进层几何求和，得到 (2)，例如可取 $\xi=\beta/200$。

所以 (1) 即足以处理[入步判据 (2)](../interior/entrance.md#在终点小胞的首次入步以前做选择)。终点放大胞包含在终点固定倍数半径盒内，后者的首次到达更早。对紧支观测中距终点正距的时间用 (2)，再利用一访极限在终点对角无质量，最后缩小该正距即可。
