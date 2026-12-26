# 环上弱弧与仙人掌图的四点删边

**有限图结论，研究推导待复核。** 零场铁磁 XY，$X_v=\cos\theta_v$，$\mathcal D=-\kappa(X_a,X_b,X_c,X_d)$。任意四枚可重合的标号，若每条边至多属于一个简单圈，且圈上的边强度不超过 $1/2$，则 $\mathcal D$ 随每条边强度不减。桥边强度不限。实际边强下的这个比较允许任意重数，不将原图的圈数当作展开后多重图的圈数。

更一般地，只对**一条**边求导时，其余块无须是仙人掌图。即使在这一块，强度条件也只须用在四枚标号投影所给的部分弧上。

## 四个接点的局部条件

用[环上标号](cycle.md)的四段 $A,B,C,D$，本页将每段在独立取自由态时的 Fourier 系数归一化成零阶为一。写
$$
 x=A_1,\qquad y=B_1,\qquad z=C_1,\qquad d=D_1,\qquad
 h=xz,\qquad w=hy,\qquad T=(x^2+z^2)y+2hd .
$$
允许把相邻接点间的某段缩成一点，谐波均取一。只在 $D$ 内加强分开 $d,a$ 两个接点的一条桥边，这里 $d$ 在接点名与数值间按上下文区分。若
$$
              w\le1/16,\qquad 12 h^2\le x^2+z^2,                    \tag{1}
$$
则有
$$
       8\mathcal D'\ \ge\ (G_{ab}G_{cd})'
                   +\frac{73 T}{675\,\mathcal Z^2}\ \ge\ 0,          \tag{2}
$$
其中 $\mathcal Z=\sum_{n\in\mathbb Z} A_n B_n C_n D_n$，撇号是以该段独自的一阶谐波 $d$ 为变量的导数。这个条件不涉及被改段的强度。特别地，$A,B,C$ 至少两段的一阶谐波不超过 $1/4$ 就足够。其中 $A,C$ 至少一段满足这一上界。

本节先取各段正边连通，且被改边强正。因为 $D$ 中被改边是分开两端的桥，
$$
 \delta_n=D_n',\qquad \delta_0=0,\quad\delta_1=1,\quad
                 0\le\delta_n\le n^2,\quad\delta_2\le4d.             \tag{3}
$$
事实上该段角差为桥的角差与两侧角差之和，各自独立。单桥的 $\delta_n$ 上界由 $\cos(n\theta)$ 作为 $\cos\theta$ 的函数有 Lipschitz 常数 $n^2$，在桥的协方差公式上用两份独立样本即得。串联时其余因子的第 $n$ 阶谐波不超过各自一阶，故保留此界。$\delta_2\le4d$ 则用[两端余弦方差](../deficit/terminal.md#串联)不增。$d$ 随被改边强严格增加。

## 控制两个对边点积的混合导数

记
$$
  H=\operatorname{Cov}\big(\cos(\theta_b-\theta_c),\cos(\theta_a-\theta_d)\big),
 \qquad K_1=G_{ab}G_{cd},\quad K_2=G_{ac}G_{bd},\quad
 F_3=\langle z_a z_d\bar z_b\bar z_c\rangle .
$$
由[对边计算](opposite.md#混合导数)和[同号弧的增强](cycle.md)，
$$
       8\mathcal D=2K_1+2K_2-F_3-2H,\qquad F_3'\le K_1' .
$$
所以只须控制 $H'$ 的正部。下面证明
$$
                        H'\le T/(2\mathcal Z).                        \tag{4}
$$

对整列 $L_n$ 写 $L_n^*=(L_{n-1}+L_{n+1})/2$。置 $g=G_{bc}$，$j=G_{ad}$。在 $\mathcal Z$ 中把 $B_n$ 换为 $B_n^*$ 后是 $\mathcal Z g$，把 $D_n$ 换为 $D_n^*$ 后是 $\mathcal Z j$，两处都换则插入两个余弦之积。故
$$
 H'=\frac1{\mathcal Z}\sum_n A_n C_n
      (B_n^*-gB_n)(\delta_n^*-j\delta_n)
                -\frac{\mathcal Z'}{\mathcal Z}H .
$$
最后一项非正。将第一个括号的 $g$ 改为 $y$，总和除以 $\mathcal Z$ 后增加 $(g-y)j'\ge0$，用 Ginibre。此时零阶项消失，且对 $n\ge1$，由[折叠后的半线次序](cycle.md#绕数的绝对值)及对数凹性，
$$
       0\le 2(B_n^*-yB_n)\le B_{n-1}\le y^{n-1},\qquad A_n C_n\le h^n .
$$
当 $n=1$ 时第二括号用 (3) 和 $j\ge d$ 上界为 $d$。当 $n\ge2$ 时用 $\delta_n^*\le n^2+1$。合并正负下标得
$$
       \mathcal Z H'\le h d +h\sum_{n\ge2}(n^2+1)w^{n-1}
                         \le h d+6h^2 y\le T/2 .
$$
中间一步把提取一个 $w$ 后的非负幂级数在 $1/16$ 处求和。最后一步用 (1)。这些级数也支配上述逐项求导。

## 交错的二点乘积

记 $P=\mathcal Z G_{ac}, Q=\mathcal Z G_{bd}$。在 $P$ 中将 $A,B$ 的下标同时移高一，在 $Q$ 中移高的是 $B,C$。分别保留下标 $0,-1$，求导时保留 $-1$，再用谐波的几何上界求和，得到
$$
 \begin{aligned}
  xy+zd\le P\le\frac{xy+zd}{1-wd},&\qquad P'\ge z,\\
  yz+xd\le Q\le\frac{yz+xd}{1-wd},&\qquad Q'\ge x .
 \end{aligned}
$$
有 $(xy+zd)(yz+xd)\le T$，因为两者之差用 $x^2+z^2\ge2h$ 下界为 $h(y+d)(2-y-d)$。又
$$
 1\le\mathcal Z\le\frac{1+w}{1-w}\le\frac{17}{15},\qquad
    \mathcal Z'\le 2\sum_{n\ge1} n^2 w^n
                  =\frac{2w(1+w)}{(1-w)^3}\le\frac16 .
$$
故
$$
 \mathcal Z^2 K_2'=P'Q+PQ'-2PQ\,\mathcal Z'/\mathcal Z
       \ge T\left(1-\frac{1}{3(1-w)^2}\right)\ge \frac{419}{675}T.
$$
减去 (4) 并用 $\mathcal Z\le17/15$，得 (2)。在固定正强处对其求导的各式也适用于收缩的一段。若有零耦合，则对实际边强的非负导数结论可由连续性得到，取逼近时可从下调整非零弧的强度保留 (1)。

## 接在圈外的任意图

若被改边是桥，直接用[两端比较](../deficit/terminal.md)。若它恰在一个简单圈上，删去该圈的边以后，每张外图至多在一处接到圈上。四个标号若不在同一连通分量，累积量恒为零。否则把它们投到各自外图的接点。若投影至多两点，可由[有旁路的内桥](bridge.md)处理。投影到四个不同接点时，给定各接点自旋后外图独立，因此整项 $\mathcal D$ 是圈上对应项乘四个从外标号到相应接点的二点因子。

若恰有三个投影点，设 $a,b$ 同投到 $o$，其余投到 $l,m$。先提出 $c,d$ 到各自接点的两个二点因子。定义在 $o$ 附图中的
$$
       U=G_{ao} G_{bo},\qquad V=\langle z_a z_b\bar z_o^2\rangle,
                          \qquad 0\le V\le U .
$$
最后的比较见[拆点](../../switch/identity.md#拆点与一次访问)。此时留下的 $8\mathcal D$ 等于
$$
      4 U G_{ol}G_{om}-V F,\qquad F=\langle z_o^2\bar z_l\bar z_m\rangle
$$
其中右侧的 $G,F$ 在圈上读取，直接同侧配对的贡献恰抵消。上式为 $U$ 乘 $8\mathcal D(o,o,l,m)$ 再加 $(U-V)F$。后一项随增强不减。

在圈边强至多 $1/2$ 时，每个非空弧的一阶谐波至多 $1/4$，因为单边 $I_1(J)/I_0(J)\le J/2$，串联再相乘。三个或四个不同投影点时，将包含被改边的弧取为 $D$，其余三段至少两段非空，满足 (1)。故逐边比较成立，依次改变各边即可得到开头的结论。
