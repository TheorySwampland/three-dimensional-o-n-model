# 三分量正场下的横向指数长度

**研究推导，待复核。** 取三维最近邻球面铁磁，正紧逆温区间，场 $hX$，$0<h\le1$。$T(x)$ 为体极限中一个横向分量的二点，$s=\sum_x T(x)=M/h$，$M$ 为磁化，$L=\log(2+s)$，$D=s/\sqrt L$。则对 **$N=3$** 也有
$$
     \boxed{\qquad
       \sum_x e^{c|x|_\infty/D} T(x)\le C s,\qquad
       \sum_x\sqrt{T(x)}\le C s^2/L^{3/4}.
            \qquad}                                                 \tag{1}
$$
因而[弱场带的估计](../disorder/gap.md)及[转动时间轴](../disorder/tilt-current.md)的同一结论适用于每个 $N\ge3$、$0\le h\le1$ 且 $s<\infty$。这里主要做两处改动。一处是只在真实平面旋转，直接以闭路写参照项。另一处是将[一根空轴的两次标记](single.md)中新出现的误差在两个尺度分开求和。

## 分出较大的磁化

令 $F(r)=\sum_{|x|_\infty\ge r} T(x)$，$w=\lceil D\rceil$。只需讨论 $s$ 充分大。若 $M\ge s^{-49/100}$，沿用[单个频率 (5)](../disorder/stiff.md#单个频率)的首式，仅用 $B_{XY}\le2\beta$ 以及被减的流协方差在频率处非负，就有
$$
            h^2\sum_x |x|_\infty^2 T(x)\le C .
$$
确实在有限周期图上用各方向的首个非零频率累加，再取极限。于是 $F(w)/s\le C L/(sM^2)\le C L s^{-1/50}$。这已给
$F(r)\le Cs e^{-c r/w}$ 于 $0\le r\le s$，因为 $s/w\le\sqrt L$，足以使用文末的出壳延续。

以下设 $M<s^{-49/100}$。取
$$
   \epsilon=s^{-1/400},\qquad v=s^{-37/20},\qquad
          \delta=s(vs)^{6/5}=s^{-1/50}.
$$
将证明对 $24 w\le r\le s$ 的每个整数都有
$$
         F(r)\le C A^2/s,\qquad
         A=F(\lfloor r/2\rfloor-5w)+\epsilon s.                      \tag{2}
$$
余下各步沿用[目标递推和场的选择](../disorder/gap.md#目标递推)，先在边长为 $8r$ 的充分大倍数的周期立方图上工作。记其体积为 $V$，$\Lambda$ 为点集。原横核记 $K_{ij}$。设 $q_i$ 为 $i_1$ 距 $4r\mathbb Z$ 的距离，弱场带的表为
$$
        \lambda_i=
        \begin{cases}
           \epsilon,& q_i<\lfloor r/2\rfloor-2w,\\
           1,&\text{其余}.
        \end{cases}
$$
在真实场 $hX$ 之外叠加 $v\lambda Y$，记新图均值为尖括号。余下一根空轴 $Z$，$U_{ij}=\langle Z_i Z_j\rangle$，$k_i=\sum_j K_{ij}\lambda_j$，$H=\{i:q_i\le2w\}$。

## 两组场和一个真实转动

由[核的两项误差 (5)](../disorder/gap.md#核的两项误差)及[固定垂直背景的半圆证明](../disorder/tilt-current.md#弱场带的后果)，
$$
 \begin{aligned}
     &\langle Y_i\rangle=v\sum_j U_{ij}\lambda_j\le v k_i,\qquad
       k_i\le2s,\qquad k_i\le 2A\quad(i\in H\text{ 或其一层邻点}),\\
     &V^{-1}\sum_{ij}\lambda_i\lambda_j
                     (\sqrt{U_{ij}}-\sqrt{K_{ij}})^2\le C s\delta,\\
     &U_{ij}^2\le C K_{ij}^2+E_{ij},\qquad
       E_{ij}\ge0,\qquad V^{-1}\sum_{ij}E_{ij}\le C v^2s^3\delta/\epsilon^2 .
 \end{aligned}                                                       \tag{3}
$$
这里半圆证明只在 $Y,Z$ 平面使用荷源，$hX$ 保持实值，故在三分量适用。[同场微分](../disorder/average.md#有限图的微分式)使用给定 $X$ 以后的圆周，半径的局部下界不变。$XZ$ 平面的整体转动还给出
$$
              \langle X_i\rangle=h\sum_j U_{ij}
                         \le h k_i/\epsilon\le 2M/\epsilon .         \tag{4}
$$

取[带内转角](../disorder/gap.md#转角与远距下界)中的随机层函数 $\phi$，$b=\nabla\phi$。每个 $4r$ 宽的段独立取公平零一值，仅在交界两侧各 $w$ 宽的区域作线性过渡。$|b|\le 1/w$，只读沿第一格轴的边。记 $P_{YZ}(b)$ 为[角流二次式 (3)](../disorder/slice.md#两个转动的差)中真实的 $Y,Z$ 角代价。用上述新图的无色配对律，闭路记作 $\ell$，两端同接 $Y$ 场的开路记作 $\gamma$。对任意实边表 $b$ 有
$$
 \begin{aligned}
      P_0(b)&=\mathbb E\sum_{\ell}\frac2N\left|\int_\ell b\right|^2,\\
      P_{YZ}(b)-P_0(b)&=\mathbb E\sum_{\gamma}
                                              \left|\int_\gamma b\right|^2 .
 \end{aligned}                                                       \tag{5}
$$
事实上闭路的迹在该平面转过总代数角 $u$ 后为 $N-2+2\cos u$，故闭路的二阶收益就是上式，$X$ 场腿在这个转动中不变。无须另有一根真实空轴来写 $P_0$。取真实梯度时 $P_0=0$，因此按[远距下界 (6)](../disorder/gap.md#转角与远距下界)得到
$$
  \mathcal W=V^{-1}\mathbb E_\phi[P_{YZ}(b)-P_0(b)],\qquad
  \liminf_\Lambda \mathcal W
                 \ge c v^2 (w/r)F(r)-C v^2s\delta .                \tag{6}
$$

## 闭路的两枚标记

在 (5) 两边作极化。考虑在两个不同的普通边 $e=ij,e'=kl$ 上的闭路项系数。其模至多为常数倍
$$
       W_{ik|jl}+W_{il|jk}
          \le\big(\sqrt{U_{ik}U_{jl}}+\sqrt{U_{il}U_{jk}}\big)^2 ,   \tag{7}
$$
这里 $W_{ik|jl}$ 为四腿按指定方式互接的权，路都按一色计算。首步将两枚标记边副本取下。只保留同一闭路时所余两段必交叉连接，副本编号消去阶乘，圈的因子 $N$ 与 (5) 的 $2/N$ 相乘，边强有界。重复访问同一格点不妨碍按先后拆分。

为核对 (7) 的末步，在 $Z$ 加实场 $t d$，$d$ 可有符号。由[实场标记路 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，
$$
              K^\circ_{ij}(t)-\operatorname{Cov}_t(Z_i,Z_j)\ge0 .
$$
前者只保留指定的 $ij$ 连路，不需要一根额外的真轴。零时取等。对 $t$ 的二阶导中，该路和另两枚测试腿之间没有连接的项恰消去，因而
$$
   \big(U_{ik} U_{jl}+U_{il} U_{jk}-W_{ik|jl}-W_{il|jk}\big)_{k,l}
                                  \succeq0 .
$$
取二阶主子式同[两个交叉配对](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)即得 (7)。

## 开路的两枚标记

对 $i,j\in H$，记 $n_i(\gamma)$ 为该开路在 $i$ 的普通边端总数。令
$$
                  d_* = C v s(M/\epsilon+v s)\le C' s^{-107/80}.
$$
对所有 $i,j$ 有如下带内估计，右侧两枚偏移都只要至多一步。
$$
  \mathbb E\sum_\gamma n_i(\gamma)n_j(\gamma)
      \le C\!\!\sum_{|z|_1,|z'|_1\le1}
       \left[(vA)^2 U_{i+z,j+z'}
                       +\min\{U_{i+z,j+z'}^2,d_*^2\}\right] .       \tag{8}
$$
具体地，若两次标记为同一个边副本，则只剩两条路各接 $Y$ 场，由[全接场项](single.md#没有内部连接和只有一条内部连接)及 (3) 至多为 $C(vA)^2$，而 $U_{ii}$ 有统一的单点下界。如果标记为不同副本，沿开路取下这两步，其余为两条通场路和一条中段。两处各将所在边两端的指标相加得到表 $f,g$，用[只余一根空轴 (1)](single.md)，其中 $m\le C v A,\ x\le CM/\epsilon$ 由 (3)、(4) 给出。显式的边强有界，标记副本的选择消去阶乘差。最后，对非负数 $u_j$ 及有界项数，
$\min\{(\sum u_j)^2,d_*^2\}\le C\sum\min\{u_j^2,d_*^2\}$，即得 (8)。

由 (3)，将 (8) 中第二项的 $U^2$ 换成 $C K^2$ 时，另按全体积付 $C v^2s^3\delta/\epsilon^2$。对留下的最小值，先固定全部参数送体积，再用[轴向二点求和 (7)](../disorder/slice.md#各窗口的总和)的 $T(z)\le Cs/(1+|z|_\infty)^3$。对任意 $n\ge1$，
$$
  \begin{aligned}
     J_n^*&=\sum_z \min\left(1,\frac{1+|z|_\infty}{n}\right)^2
                               \min\{T(z)^2,d_*^2\}\\
        &\le Cn^{-2}\sum_{R=1,2,4,\ldots}
                    R^5\min\{s^2/R^6,d_*^2\}
              \le Cn^{-2}s^{5/3}d_*^{1/3}.
  \end{aligned}                                                       \tag{9}
$$
最后在 $R=(s/d_*)^{1/3}$ 分开。有限图送极限只在原核 $K$ 上需要尾控制，它有[固定正场的一致尾](../disorder/extent.md#在另一个齐次场上估计)。对于
$$
                      s^{99/100}\le n\le s^{199/200}
$$
有 $J_n^*\le C s^{-3/4}$。这一步需要同时使用 (8) 中的一致上界和二点平方。

## 开时间窗和求和

取所有落在上列区间的二进 $n$。以第三根格轴作时间，用[两个时间帽](../disorder/slice.md#只对一根时间轴开窗)，记
$$
       J_n=\sum_{|z_3|\le12n}
             \min\left(1,\frac{1+|z|_\infty}{n}\right)^2 T(z).
$$
与[两次标记后的估计 (7)、(9)、(10)](../disorder/gap.md#时间截断及带内两次标记)一样，有
$$
 \limsup_\Lambda\mathcal W\le
 \frac C{w^2}\left[
   \frac wr\left(
      s^2 n^{-3}
       +v^2 A^2(n^2/s+J_n)+J_n^*
             \right)+v^2s^3\delta/\epsilon^2\right].                 \tag{10}
$$
说明各项的来源。两个时间帽卷积后的近处权在时差不超过 $n$ 时严格为一。远处的 $YZ$ 角流自相关按层非负，因为 $\lambda,\phi$ 都与时间无关，舍去它给出上界。剩下闭路部分用 (7)、(3)，原核的平方远尾至多 $C s^2 n^{-3}$。近处两种角代价之差用 (5) 只留下 $Y$ 开路。每条路在帽内扣去局部常量的[逐路估计](../disorder/gap.md#在带内扣去常量)给场腿数乘 $Cn^2/w^2$，并给普通边端对数乘 (9) 中的距离权及 $C/w^2$。第一项的场腿密度至多 $C v^2\epsilon A\le C v^2 A^2/s$。第二项应用 (8)，一次 $U$ 用 $U\le 2K+2(\sqrt U-\sqrt K)^2$，二次项用前一节的处理；有限位置偏移可吸收进距离权的常数。上述原核费用都只有第一端在 $H$ 时出现，故乘 $C w/r$。两次使用 (3) 的全图误差都已列入 (10) 的末项，因 $A\le2s$。

对 (10) 按 $n$ 平均，应用[时间窗求和](../disorder/slice.md#各窗口的总和)的 $\sum_n J_n\le Cs$，二进数共有至少 $cL$ 个。于是
$$
        \limsup_\Lambda\mathcal W\le
         \frac C{w^2}\left[
            \frac wr\big(s^{-97/100}+v^2 A^2 s/L+s^{-3/4}\big)
                           +v^2s^3\delta/\epsilon^2\right].
$$
用到了 $n^2/s\le s^{99/100}$。因 $v^2 A^2 s\ge s^{-141/200}$，$v^2s^3\delta/\epsilon^2=s^{-143/200}$，$r/w\le\sqrt L$，各项都可用 $C(w/r)v^2 A^2 s/(w^2 L)$ 控制。和 (6) 比较，$w^2\asymp s^2/L$ 且 $(r/w)s\delta\le C A^2/s$，即得 (2)。

## 出壳延续

按[指数尾的递推](../disorder/gap.md#指数尾)，由[正场二阶长度 (1)](../disorder/slice.md#逐条开路扣去常量与全尺度盒和的对数增益)，取固定充分大的 $B$ 使 $F(Bw)/s$ 小于 (2) 所需的固定常数。将半径逐次加倍再加 $10w$，(2) 使 $F(r)/s$ 每步至多为上一步的平方乘常数与 $C\epsilon^2$ 的较大者。直至 $r\le s$，得 $F(r)\le Cs e^{-c r/w}$，其中 $\epsilon^2=s^{-1/200}$ 足够小。较大磁化的情形在第一节已得到同样估计。最后在 $s/4$ 至 $s/2$ 之间选一个立方壳，按[切面估计](../disorder/overlap.md#正场尺度)每次出壳后的行和系数至多为 $C F(\lfloor s/4\rfloor)/s\le e^{-c' s/w}$，遂延伸至所有半径。稍减指数率后对尾求和，再用带指数权的 Cauchy，即得 (1)。
