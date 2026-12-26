# 四点亏损控制的有限阶乘矩区间

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。沿用[普通桥与双荷标记](factorial.md)的 $G,K,g,b,P,a_R,d_R,\Gamma_R$。具体地，
$$
    a_R=R^{-3}\sum_{Q_R}G,\qquad
    d_R=b(R)/a_R,\qquad \Gamma_R=R^3 b(R).
$$
令 $Z_R=\sum_{Q_R} z_x$，记
$$
                  D_R=1-\frac{\mathbb E|Z_R|^4}
                                   {2(\mathbb E|Z_R|^2)^2}.
$$
这与[单分量相对亏损](../virial/four.md#两组可能碰撞的腿)相等。取二进 $R$，固定 $1<p<2$，仅假设
$$
              a_s/a_R\le C_*(R/s)^p\qquad(1\le s\le R).             \tag{1}
$$
两枚非负窗 $a,b$ 支在 $Q_{LR}$，$L\ge1$ 固定，每点权不超过 $C/(R^3\sqrt{a_R})$。以下常数只依赖上述参数。

有 $\epsilon>0$，使任意有限自由削弱图上，按普通桥 $\mu_{ab}$ 的绝对时间 $T$，有
$$
  \boxed{\quad
       \int (T(Q_{LR})/\Gamma_R)^m\,d\mu_{ab}\le C^m m!
                       \qquad(1\le m\le D_R^{-\epsilon}).
       \quad}                                                       \tag{2}
$$
也包括全格自由极限。这里只用普通磁化率比的幂 $3-p>1$，不需要平方可和的界。若 $D_R\to0$，任意这些时间表的归一总时间极限都有一致的小指数矩。没有断言格点自身越过 (2) 的阶数区间后仍有同一控制。

## 可见尺度的荷比

固定 $1+p<\rho<\lambda<3$。以 $\lambda$ 作指数，取[二进平滑](../virial/ratio.md)的 $A_l,B_l$，即 $s\le l$ 的二进半径上 $(s/l)^\lambda a_s,(s/l)^\lambda b(s)$ 的各自最大值，$l$ 也向下取二幂。由[普通纪录传递 (1)](../winding/record.md)，
$$
         b(s)\lesssim (R/s)^\rho b(R)\qquad (1\le s\le R).
$$
特别 $G(v)\asymp a_R,\ P(v)\asymp\sqrt{K(v)}\asymp b(R)$ 于任一固定倍率环带，见[合格壳 (3)](../../embedding/association/residence-power.md)。写 $D=D_R$。存在 $\eta>0$，对充分小的 $D$ 有
$$
 \begin{aligned}
    B_l/A_l&\asymp d_R &&(R D^\eta\le l\le 100 L R),\\
    P(v)+\sqrt{K(v)}&\lesssim d_R G(v)
                 &&(R D^\eta\le |v|\le 100 L R).
 \end{aligned}                                                     \tag{3}
$$

先取 $0<\kappa<1/9$。若 $R D^\kappa\le s\le R$ 为二进且 $B_s=b(s)$，则
$$
                            b(s)/a_s\lesssim d_R.                   \tag{4}
$$
这是[两个窗之间传递 (6)](../../non-gaussianity/spectrum/transfer.md#外盒的宽度取内半径)的定量用法。写 $t(u)=P(u)/G(u)$。取 $s\le |u|<2s$ 及 $y,v\in B=(R+5s)e_1+Q_{\lfloor s/8\rfloor}$。仍由合格壳，$t(u)\gtrsim b(s)/a_s,\ t(y)\lesssim d_R$。因此除非 (4) 已成立，由[无穷远三角 (2)](cone.md#小锥和两端)有
$$
        C(2\cdot0-u-y)/G(y)\gtrsim b(s)
$$
于全部这些 $u,y$。

记 $D^y_{uv}=C(0+u-y-v)/G(y)$。复四点的逐项 Wick 亏损非负，在上述三标签 $u,y,v$ 上总和至多 $C R^9 a_R^2 D$。确实把四点同时平移 $Q_R$ 中的向量，全部落在固定倍率大盒，对这个大盒由[四窗比较 (1)](../virial/four.md)估计，再除以平移数。故 $D^y_{uv}\ge c a_R$ 的失败比例至多 $C (R/s)^9 D=o(1)$，只须保留 $G(y)G(u-v)$ 这一项。又 $D\gtrsim R^{-9}$，由全同点的亏损不可消去且 $\mathbb E|Z_R|^2\lesssim R^6$，故这些 $s$ 一致趋于无穷。

取 $y,v$ 使合格的 $u$ 形成有 $\gtrsim s^3$ 个点的 $E$。于 $w\in E$ 有 $\sum_{u\in E}D^y_{uw}\lesssim s^3 a_s$，因为跨配对至多 $G(w)G(y-u)/G(y)$。用[二访 Cauchy (3)](../../switch/window.md)得
$$
       \sum_{u\in E}D^y_{uv}
          \le 4D^y_{0v}
             \max_{w\in E}\frac{\sum_{u\in E}D^y_{uw}}{D^y_{0w}}
          \lesssim D^y_{0v}\,s^3 a_s/b(s).
$$
左侧至少 $c s^3 a_R$，右侧中 $D^y_{0v}\lesssim a_R d_R$ 仍用无穷远三角。得到 (4)。

在 $R D^{2\eta}\le l\le R$ 取达到 $B_l$ 的 $s$，必有 $B_s=b(s)$。若 $s\ge R D^\kappa$ 则用 (4) 得 $B_l\lesssim d_R A_l$。否则
$$
       B_l/b(R)\lesssim (s/l)^\lambda(R/s)^\rho
              \lesssim D^{\kappa(\lambda-\rho)-2\eta\lambda}.
$$
取 $\eta$ 充分小，因 $A_l\gtrsim a_R$，上界仍成立。反向用[历史比 (1)](../virial/ratio.md)，固定倍外推由母尺度的两种历史界。对 $R D^\eta\le |v|=r\le100LR$，有
$$
            1+\log(g(\lfloor r/4\rfloor)/g(6r))
                           \lesssim 1+\log_+(R/r)
$$
由 (1) 和母尺度的固定倍比较。故[定向两端 (2)](../virial/ratio.md#定向两端)第一不等式所用半径至少 $R D^{2\eta}$，得 (3)。

## 点态付费

下文先取足够大的固定整数 $J$，再取 $\epsilon$ 充分小。设 $m\le D^{-\epsilon}$ 且 $D$ 小。取 $R'$ 为覆盖 $Q_{LR}$ 的二幂边长，$R'\asymp_L R$，取二幂 $M\in[2m,4m)$。只处理
$$
         l\ge R'M^{-J},\qquad
         R'M^{-J}\ge10^4.
$$
后项由 $D\gtrsim R^{-9}$ 及 $\epsilon$ 小保证。对 $m$ 处互距且离普通端 $u,v$ 至少 $l$ 的标记 $x_i$，全部在所取大格块内，将 $u,v$ 并为第零中心。令 $D_{ij}$ 为不同中心间的最小距离，取
$$
 \begin{gathered}
     e_{ij}=g(\lfloor D_{ij}/512\rfloor),\qquad
     V_i=C_2(a_R+\sum_{j\ne i} e_{ij}),\\
     U_0=V_0+G(u-v),\qquad U_i=V_i\quad (i\ge1).
 \end{gathered}
$$
有
$$
             \int\prod_i T_{x_i}\,d\mu_{uv}
                   \le C^m U_0\prod_{i=1}^m (d_R U_i).              \tag{5}
$$

说明[变长偶极 (3)–(4)](factorial.md#自选长度的偶极)的修改。允许把 $i\ge1$ 的 $U_i$ 向上调常数倍成为 $g(h_i)$，使 $h_i$ 为偶数并满足
$$
      R D^\eta\le h_i\le\min_{j\ne i}D_{ij}/128.
$$
上端向下取偶数后的轴值被 $V_i$ 覆盖，由 $e_{ij}$ 分母取 $512$。另一方面 $V_i\lesssim m M^{Jp}a_R$，而 $g(s)\gtrsim (R/s)a_R$ 于 $s\le R$，见[逐点预测](../../continuity/prediction.md#逐点的尺度比较)并用 $g(R)\asymp a_R$。所以先取 $\epsilon(1+Jp)<\eta/2$，下端向上取偶数后的轴值便足够大。相邻轴值之比至多 $1/g(1)$，由[一次访问](../../switch/background.md)的零背景比较。这就代替了原先的固定倍率倍增。也可使所有 $h_i$ 和 $D_{ij}/512$ 大于 $10R D^\eta$。

三腿配对用 (3) 与无穷远三角，跨中心二点不超过 $e_{ij}$。两处有辅助偶极的配对用同处的反射平方范数，反射距 $s=\lfloor D_{ij}/2\rfloor$，有 $b(s)\lesssim d_R g(s)$ 与 $g(s-2h_i)\le e_{ij}$。这样仍得归一配对代价 $C d_R^k e_{ij}$，$k$ 为两端已有的辅助偶极数。
其余的对称矩阵 Schur 检验、去二荷的行和归纳和按有序切口分出至多 $2^{m+2}$ 种号表均不变。同一号表内实际配对已经给出路上次序，无额外阶乘。这证明 (5)。

## 空间和的圈计数

取边长 $r=R'M^{-j}$ 的格块 $B$，$0\le j<J$，$l=r/M$。在积分 $\int T(B)^m\,d\mu_{ab}$ 中展开 $m$ 重和，只留 (5) 的分离构形，记作 $F_{\rm sep}(B)$。写 $a^*=a_R(R'/r)^p$，则
$$
 \begin{aligned}
   F_{\rm sep}(B)&\le C^m W(r)\,
       \mathbb E_{\rm pos}\left[\mathbf1_{\rm 分离}
                            \prod_{i=0}^m(U_i/a^*)\right],\\
   W(r)&=\Gamma_R^m(r/R')^{m(3-p)-p}.
 \end{aligned}
$$
这里 $x_i$ 按 $B$ 均匀，$u,v$ 按 $Q_{LR}$ 均匀，彼此独立。常数吸收 $r^{3m}(d_Ra^*)^m a^*/a_R$ 和 $W(r)$ 之间的固定底指数比。

在分离处，$e_{ij}/a^*$ 可以下式控制，遇第零中心取两项之和，
$$
                   J_r(x,y)=C(1+r/(|x-y|\vee l))^p.
$$
按 $V_i$ 展开后可去掉分离指标。两个空间的概率密度均不超过 $C/r^3$，故 $J_r$ 的行一范数一致有界，行二范数的平方至多 $C m^{1-\zeta}$，其中 $\zeta>0$ 取小到 $1-\zeta>\max(0,2p-3)$ 即可。

每项对应 $n=m+2$ 个顶点各选一个不同于自身的出边目标，或选同一个虚点表示没有出边。若选中 $G(u-v)/a^*$，则 $u,v$ 都不再有其它出边。各入树由叶起用行一范数，最后 $G(u-v)/a^*$ 的均值有界。每个长度 $d\ge2$ 的有向圈用两次 Hilbert–Schmidt 范数，其余用 Schur 算子范数，费用至多 $C^d m^{1-\zeta}$。这包括两点彼此选中时的平方费用。

常数的 $n$ 次方以外，按圈数 $k$ 求和的费用至多
$$
  \sum_{k\ge0}\frac{(C m^{1-\zeta})^k}{k!}
     \sum_{\substack{d_1,\ldots,d_k\ge2\\ d=\sum d_i\le n}}
        \frac{n^d}{\prod_i d_i}(n+1)^{n-d}
   \le (n+1)^n\exp(Cm^{1-\zeta}\log n)
   \le (Cm)^m .
$$
因为先取有序的各圈和环序，除去循环起点与圈的次序，再放开剩余选择。第零中心的常数项与 $G(u-v)/a^*$ 项至多另添二倍。因此有
$$
                         F_{\rm sep}(B)\le (Cm)^m W(r).             \tag{6}
$$

## 重格的有限次递推

记 $F(B)=\int T(B)^m d\mu_{ab}$。将 $B$ 分为 $M^3$ 个边长 $l$ 的子格。对每份时间，若各子格时间都不超过 $cT(B)/m$，按时间放回独立抽样 $m$ 次时，依次避开两端与以往点的 $l$ 邻域，每次条件成功率至少 $1/2$。因为每个邻域仅交常数个子格，$c$ 可预取足够小。故
$$
               F(B)\le 2^m F_{\rm sep}(B)
                       +(Cm)^m\sum_{B'\ \rm 子格} F(B').
$$
以 $W(r)$ 归一，子项最大值的系数至多
$$
             (Cm)^m M^{3+p-m(3-p)}
                     \le m^{-m(2-p)/2}
$$
对充分大的 $m$ 成立。这里保留 $2^{-m}$ 的分离概率，使重格阈值可取 $c/m$。

在第 $J$ 层用[普通高矩 (6)](axial.md#各阶时间的常数)，参考尺度改为该层的 $r$，指数取 $\lambda$。该式对端点 $u,v$ 不限距离，因点态估计只需两端与标记分开，两端互近已由 $G(u-v)$ 一项计入。故
$$
   F(B)\le (Cm)^{C m}(1+a_r/a_R)(r^3 B_r)^m .
$$
由 (3) 和母尺度历史界，$B_r\lesssim d_R A_r\lesssim b(R)(R'/r)^p$。故 $F(B)/W(r)\le(Cm)^{C_4m}$，$C_4$ 与 $J$ 无关。
 先取 $J> 2(C_4+2)/(2-p)$，再定 $\epsilon$，以 (6) 迭代即得 (2)。有界 $m$ 或 $D$ 有正下界时直接用[普通高矩 (4)](axial.md#各阶时间的常数)，因 $B_R\lesssim b(R)$。

## 易轴响应只损一次对数

在全格用[易轴变分 (1)](axial.md#两个有限图公式)的 $A_h(a,b;c,d)$，两枚新窗仍按上述归一。定义有限正测度
$$
       d\nu_{ab;cd}=(G_{cd}-G^{1-T}_{cd})\,d\mu_{ab}.
$$
其质量是 $4A_0(a,b;c,d)\lesssim D$，由[四窗比较](../virial/four.md)，密度至多为常数。写 $S=Q_{LR}$，$q=\lceil\log(1/D)\rceil$。对 $k\ge1$，$k+q\le D^{-\epsilon}$ 时，用 (2) 的 $m=k+q$ 与 Hölder，
$$
         \int (T(S)/\Gamma_R)^k\,d\nu_{ab;cd}
                       \le D[C(k+q)]^k.
$$
因 $D^{-k/m}\le e^k$。取 $k=1$ 并交换两组窗，得到
$$
 \boxed{\quad
        \left.\sum_{i\in S}|\partial_{h_i} A_h(a,b;c,d)|\right|_{h=0}
                 \lesssim\Gamma_R D(1+\log(1/D)).
       \quad}                                                       \tag{7}
$$
$D$ 不小时直接用一阶矩。全格的计算也可先在大自由盒做再取极限，此时 $4A_0$ 先取该盒的数值，Hölder 后再让盒增大即可。
