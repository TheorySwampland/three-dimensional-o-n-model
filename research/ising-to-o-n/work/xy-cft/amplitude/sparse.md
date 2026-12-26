# 真实停时后任意稀疏集上的时间

**研究推导，待复核。** 取三维零场临界自由 XY，假设[非零全格距磁极限](../normalization.md)。沿用[普通桥的上占据](occupation.md)的 $G,g_R,b_R,\Gamma_R=R^3 b_R$。取 $|a-t|\asymp R$，最大范数，普通桥 $a\to t$ 按二点归一。允许在任一到达步停下，已知当前点 $u$，未读这次停留及是否结束。可另用独立随机性。记 $\mathcal P$ 为此前的路径含 $u$，$T_i^+$ 为本次起的实际时间。没有停下时各待计集合为空。固定 $C_0$，在 $V=a+Q_{\lfloor C_0 R\rfloor}$ 内取停下时已知的任意点集 $E$。则对任意
$$
                      0<\theta<1-D_2/3
$$
有
$$
 \boxed{\begin{aligned}
        \mathbb E\frac{\sum_{i\in E}T_i^+}{\Gamma_R}
             &\lesssim_\theta (R^{-1}+\mathbb E|E|/R^3)^\theta,\\
        \mathbb E\frac1{\Gamma_R}
             \sum_{\substack{i\in V\\\operatorname{dist}(i,\mathcal P)\le h}}
                        T_i^+
             &\lesssim_\theta ((1+h)/R)^\theta .
 \end{aligned}}                                                       \tag{1}
$$
这是[任意停时体积界](../../non-gaussianity/clock/volume.md)在严格二荷间隙下的版本。该文所用 $d_l/d_R\lesssim_\epsilon(R/l)^\epsilon$ 对任意 $\epsilon>0$ 在此不可用。改用[闭迹后段多标记](../../non-gaussianity/fourarm/volume.md#同时转移停点和闭迹的末端)，只让有界数目的标记付最近前缀的距离，阶数可以任意大。再按实际随机体积分层得到 (1) 的幂。

## 已读位置留下空隙

写 $Y_E=\sum_{i\in E}T_i^+/\Gamma_R$。固定 $D_2<\rho<7/4$，取 $\theta<\theta'<1-\rho/3$，$\rho$ 可任意接近 $D_2$。先取 $K/R\le d\le d_*$，$K$ 大且 $d_*$ 小，假设
$$
            \operatorname{dist}(E,\mathcal P)\ge dR,\qquad
                    |E|\le \nu R^3,\qquad d\le\nu\le C_1 .
$$
对充分大的固定奇数 $m$，有
$$
         \mathbb E Y_E^m\le C_m d^{-16}\nu^{m\theta'} .                \tag{2}
$$
与 $m$ 无关的 $16$ 可放大。$K,d_*$ 可依赖 $m$。

置 $l=\lfloor c R\nu^{1/3}\rfloor$，$s=\lfloor c' dR\rfloor$，使 $s\ll l\le |a-t|/10$ 且每个 $E$ 点附近足够大固定倍的 $s$ 盒未动。在 $E$ 上按后段时间比例独立抽 $m$ 个标记。若互距及距 $a,t$ 均至少 $l$ 的条件概率小于一半，则有某一边长 $O(l)$ 的盒带 $c_m$ 比例的总和。故此部分由[全程小盒占据 (3)](occupation.md#允许重访)控制在 $C_m\nu^{m\theta'}$。实际时间只比步数多计至多一次最终停留。

## 两个还未同址的负端

按[普通前缀](../axis/erase.md#精确的步权)记传递权为 $d\alpha$，当前余图荷矩为 $C_*$，每枚标签带上实际振幅。对其余标记的 $m$ 次矩，先乘 $G(a,t)\Gamma_R^m$，在这些时间切口赋交替的同号双荷，去掉配偶限制。所得上界是固定倍的
$$
      \int\sum_{x_1,\ldots,x_m\in E}^{*} C_*(P)\,d\alpha ,
       \qquad P=2\sum_i\sigma_i x_i-u-t,\qquad
                    \sigma_i=\pm1,\quad\sum_i\sigma_i=1 .            \tag{3}
$$
星号要求上述分离，另对有限种符号求和。由[时间切口](../drift/triangle.md#两处时间切口)逐次切开，当前点与终点的外腿还未读，均保留在 $C_*$。这里恰因奇数次才使这两腿同号。

令 $I=\{i:\sigma_i=1\}$，$k=|I|$，$z_i=x_i+s e_1$，$Q=\sum_{i\in I}(x_i-z_i)$。有 $C_*(Q)\gtrsim_m g_s^k$，因各短偶极在完整小盒中二点至少 $c g_s$，跨偶极二点至多 $C g_l$，用[辅助偶极的下界](match.md#每次另选辅助位置)即可。在 $P,Q$ 的差方向同时从 $u,t$ 反向两条开迹，正标签 $\xi,\zeta$ 取自 $x_i,z_i$，$i\in I$，不能重复。即使 $u=t$ 也按标号。于是
$$
  C_*(P) C_*(Q)\le\sum_{\xi,\zeta}
         C_*(P+u+t-\xi-\zeta) C_*(Q+\xi+\zeta-u-t).
$$
令 $j$ 为选中的 $x_i$ 数。第一因子有 $m-j$ 枚双荷，两枚普通腿，至多两枚双荷距另一标签不足 $l/2$。由 Ginibre 和[保留普通匹配的上界 (1)](match.md)得
$$
            C_*(P+u+t-\xi-\zeta)
                \lesssim_m g_s b_s^2 b_l^{m-j-2}.
$$
若消去同点异号的标签，只在未动点消去，因子一。

按[右输出的两条弱链](../../non-gaussianity/fourarm/pair.md#右输出的两条弱链)在第二因子只留下含 $u,t$ 的两条路，和它们所到的双荷的另一条路。未留下的每个正双荷付 $C b_s g_s$，每个正单荷付 $C g_s$，因为它们都通往指定负辅助端，距离至少 $s$，可在余图按 Ginibre 放大。留下的读数只涉及至多四个坐标 $x_i$。现可将这些坐标在整个 $V$ 上求和，仍保留彼此及距 $a,t$ 的分离。其余每一枚只须付 $\nu R^3$。

对留下的读数放开配偶限制，积回前缀。$u$ 的负腿恢复成 $a$ 的负腿，$t$ 的负腿保留，负端 $t$ 的剩余振幅正是所需因子。确实对恢复后的表从 $a$ 的负腿读同一停时，非负性允许弃去没有停下的限制，见[活动端公式](../../non-gaussianity/clock/active.md#截止到任一前缀)。这里的恢复给上界，不要求每条轨迹都停下。

* 若两条路到同一双荷，未留部分至多 $C_m b_s^{j-1}g_s^{k-1}$，恢复后的一枚双荷及两普通腿至多 $C b_s g_s$。
* 否则，若留下 $i$ 枚双荷，$0\le i\le2$，未留部分至多 $C_m b_s^{j-i}g_s^{k-2}$，恢复后有 $i$ 枚双荷及四枚普通腿，由同一匹配界至多 $C_m b_s^i g_s^2$。

两种情形计回第二因子的共同费用 $C_m b_s^j g_s^k$。要点是这里的两枚负端没有同址，并未按闭迹的二荷来估计。故 (3) 除回 $G(a,t)\Gamma_R^m$ 后至多
$$
   C_m\nu^{m-4}\frac{g_s}{g_R}
        \left(\frac{b_s}{b_R}\right)^4
        \left(\frac{b_l}{b_R}\right)^{m-4}
                \le C_m d^{-16}\nu^{m\theta'}.
$$
用了 $g_s/g_R\lesssim d^{-3/2}$、$b_s/b_R\lesssim d^{-\rho}$ 及 $\nu\gtrsim d$。这就证明 (2)。

## 按真实体积分层

仍要求空隙 $dR$，但只假设 $\mathbb E|E|\le C d R^3$。将 $E$ 限在 $|E|\le dR^3$ 或 $\nu R^3/2<|E|\le\nu R^3$ 的事件上，不满足时置空，$\nu=2^j d$。由 (2) 与 Hölder，
$$
       \mathbb E Y_E
          \lesssim_m d^{-16/m}\sum_{\nu}
                     \nu^{\theta'}(d/\nu)^{1-1/m}
          \lesssim_m d^{\theta'-16/m}\lesssim_\theta d^\theta
$$
取 $m$ 充分大。所有常数在固定 $m$ 后选取。

## 补上最窄层

由[全程小盒命中](../../non-gaussianity/transport/box.md)，$V$ 内距前缀至多 $2dR$ 的点数均值至多 $C dR^3$，$d\ge1/R$。这是因为距较近端为 $j\ge 32dR$ 的位置的命中概率至多 $C(dR/j)(R/j)^{3/2}$，按 $j$ 求和即可。故在距前缀为 $[dR,2dR]$ 的各层上可用上一节。

取 $d_0=K/R$。对距前缀不超过 $2d_0 R$ 的层不再要求空隙。先把停点在 $a+Q_{R^3}$ 外的情况去掉，由[触面比较](../../embedding/association/probe-mirror.md)其概率至多 $C g_{R^3}/g_R\lesssim R^{-2}$，与全程二次矩合用足够。剩下的前缀有 $\int d\alpha\lesssim R^9$，因为在最后一次入边割开，向前部分已付清，按停点、入边求和至多固定倍的 $\sum_{|x-a|\le R^3+1}G(a,x)$，见[最窄的一层](../../non-gaussianity/clock/volume.md#最窄的一层)。给定前缀，对 $|E|\le\nu R^3$ 用[任意削弱图的集合矩 (3)](../../large-charge/finitebridge.md#结论)，不需付任何终点距离，得到
$$
       \mathbb E Y_E^m
            \lesssim_m R^{11} \nu^{m(1-\rho/3)}
            \lesssim_{m,K} d_0^{-16}\nu^{m\theta'}
            \qquad (\nu\ge d_0).
$$
所引平滑二荷权不超过常数倍的真 $b$，因为 $\rho<7/4$。按上一节分层即可。

把各层几何求和给 (1) 第二行。对任意停时所选 $E$，取 $d=\max(d_0,\mathbb E|E|/R^3)$，距前缀 $dR$ 内用第二行，以外用留有空隙的式子。若 $d$ 大于固定小量，用全程上占据即可。这证明 (1)。各估计先在有限盒证明、再取自由极限，切口和重访沿用[首达前缀](first.md#前缀上的两个平方)的取极限办法。
