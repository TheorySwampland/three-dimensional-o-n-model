# 允许负剂量的判别式与四分量的局部乘积

**研究推导，待复核。** 三维最近邻零场球面 $N=4$，在偶周期磁化率端点先取原温度的周期热力学极限。假设 W，沿 $3/2<\rho<2$ 的宽二荷纪录取[混色分离磁链](../duplicate/mixed.md)的共同子列。真面、$D,V_R(v),L_R(t)$ 用[真面解析逼近](analytic.md#真面空间)的记号，$v$ 为开负侧实光滑紧支窗，$t$ 可正可负。令 $\langle\cdot\rangle_t$ 为乘真实格点权 $e^{t V_R(v)}$ 后归一的期望。记
$$
 z=s^1+\mathrm i s^2,\qquad P=z/\sqrt{g_R},\qquad B=z^2/b_R .
$$
位置写成宏观点，在自旋中实际用相应格点。以下 $\limsup_R$ 含有先取热力学极限的次序。

## 结论

再设整核饱和 $K=4\alpha^2G^2$。在开正侧固定 $x$，$y$ 由同一开侧趋于 $x$，写 $a=G(x-y)$。对所有充分小的实 $|t|$，
$$
 \boxed{
  \limsup_{y\to x}\limsup_R
    \frac1a\operatorname{Re}
     \Big\langle B(x)\bar B(y)-4\alpha^2a^2
                 -8\alpha^2 a\big(P(x)\bar P(y)-a\big)
                \Big\rangle_t \le 0 .
 }                                                                  \tag{1}
$$
单圈三点 $H$ 用[三个零方向](half.md#陈述)的单位。有
$$
 \boxed{\qquad
   \frac{H(x,y,z')}{G(x-y)}
           \ \longrightarrow\ 16\alpha^3 G(x-z')^2
                         \quad(y\to x,\ z'\ne x).
       \qquad}                                                      \tag{2}
$$
在紧集上、远端 $z'$ 与近端有正间隙时收敛一致。原来[单向倾斜](bound.md)只有不超过右边的结论。这里用反号倾斜得到另一向，只对融合的首项有效。

## 在互补平面给定真值

给定包含 $v$ 支撑的开负侧紧盒内 $s^3,s^4$ 的真实坐标，记该资料为 $\mathcal C$，条件期望为 $\nu$。$D$ 的二次型是 $1-2((s^3)^2+(s^4)^2)$，故给定资料后，条件期望在零剂量与剂量 $t$ 完全相同。设 $x,y$ 先固定互异，
$$
     H_R=\nu(P(x)\bar P(y)),\quad K_R=\nu(B(x)\bar B(y)).
$$
两者实且非负，后验保留第一平面的共同旋转与两种荷源的实根性。即使没有局部二荷的平方可积性，对每个固定 $t$ 仍有
$$
      \limsup_R
        \big\langle(K_R-4\alpha^2 H_R^2)_+\big\rangle_t=0 .           \tag{3}
$$
具体用[条件卫星 (3)–(4)](../blocktilt/satellite.md#两组近点)。给定 $\mathcal C$ 后在正侧用两组各 $d$ 枚卫星，间距参数 $\epsilon$。判别式里的逐系数误差在零场真面预测的二阶范数下趋零，因它的反射内积只用互异位置的磁链，先格距再 $\epsilon\downarrow0$。对正侧任意实或复读数 $F$，
$$
         \big\langle |\nu F|\big\rangle_t
              \le\big\langle|\Pi F|\big\rangle_t
              =\mathbb E[L_R(t)|\Pi F|]
              \le C_t\|\Pi F\|_2 .                                 \tag{4}
$$
这里 $\Pi$ 对正侧读数仍用零场的真面预测，因为给定真面后两侧独立。故逐系数近似在倾斜后的一次范数仍成立。固定 $x,y$ 时 $\|\Pi(B(x)\bar B(y))\|_2$ 有界，磁对同理。两条件量在倾斜律下还一致可积。事实上若一族 $F$ 有 $\|\Pi F\|_2\le C$，在 (4) 第一式右侧只计 $|\Pi F|>M$ 的贡献，至多为
$$
      C\left(\mathbb E[L_R(t)^2\,;\,|\Pi F|>M]\right)^{1/2}=o_M(1)
$$
由[平方一致可积 (1)](analytic.md#真面空间)。对 $\nu F$ 可先在 $\Pi F$ 上截断，再用条件 Jensen。故沿任一分布聚点，极限多项式
$$
                  K_*+4\alpha^2 H_* u^2+\alpha^2(1-1/d)^2 u^4
$$
只有虚根。令 $d\to\infty$，正部受 $K_R$ 控制，即得 (3)。没有要求 $\nu$ 给出的磁二点在倾斜后集中。

## 用一阶奇性作单位

置
$$
    F_R=\operatorname{Re}\left[
      \frac{B(x)\bar B(y)-4\alpha^2 a^2}{a}
                         -8\alpha^2\big(P(x)\bar P(y)-a\big)\right].
$$
当 $x,y$ 在正侧固定紧集并相靠时，
$$
   \limsup_R\big[\|\Pi F_R\|_2+
                   \|\Pi(P(x)\bar P(y)-a)\|_2\big]\le C              \tag{5}
$$
有与间距无关的常数。磁对由分离的 Wick 式。在复二荷的中心化反射平方中，二点项正好扣去 $16\alpha^4 a^4$。其余用[两正两负上界 (1)](../duplicate/square.md#逐阶比较)，四点至多
$$
            16\alpha^4[a^2+G(x-\theta x)G(y-\theta y)]^2 .
$$
与所扣常数之差为 $O(1+a^2)$，故得 (5)。

在 $|H_R-a|\le M$ 上，由 (3) 得 $\nu F_R$ 的正部倾斜均值至多 $4\alpha^2 M^2/a+o_R(1)$。补集概率由 (4)–(5) 至多 $C_t/M+o_R(1)$，且 $\nu F_R$ 在先格距后合点时仍按 (4) 后的证明一致可积。先送 $y\to x$ 使 $a\to\infty$，再送 $M\to\infty$ 得 (1)。不需要在倾斜律下一致控制 $H_R-a$ 的二阶矩。

## 两侧取导数

按[真面一阶展开 (2)](dose.md#两处分离的响应)和 (5)，或直接用[两参内积 (5)](analytic.md#真值与系数的交叉内积)的 Taylor 余项，有
$$
 \limsup_R\left|\langle F_R\rangle_t
      - t\int v(z')\left[
          \frac{H(x,y,z')}{2a}
                -8\alpha^3G(x-z')G(y-z')\right]dz'\right|
                           \le C_v |t|^{3/2}.
$$
确实零剂量均值趋零，混合一阶项用[三角形的两个系数](bound.md#重根处沿正方向求导)。由 (1) 同时用正负 $t$，再送 $|t|\downarrow0$，知积分在合点时趋零。

对 $z'$ 处的实际二次型 $s^\top Ds/b_R$，在其所在一侧先预测到分面。其预测的两点内积极限恰为 $K(z'-\theta z'')$，因此在负侧紧集上具有统一的二阶连续模。与 $\Pi F_R$ 用 Cauchy 及 (5)，上式方括号也有不依赖近端间距的连续模。用小光滑窗逼近任何负侧点，得 (2)。任意两个互异位置可用坐标面留正间隙隔开，有限覆盖即给紧集版本。这里未把 (1) 对 $t\ne0$ 提升为等式。
