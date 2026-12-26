# 指定两端的真实单色路有幂次占据下尾

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距极限](../normalization.md)。用[中间点换端](root.md)的零场记号 $G_\infty,g_r,b_r,d_r,\Gamma_r$ 和绝对时间 $T_i$。若 $1\le s\le |x-y|_\infty$，$D_s=\sum_{i\in Q_s(x)}T_i$，则有统一的 $C,c>0$ 使
$$
 \boxed{\qquad
       \limsup_{\rm box}\mu_{xy}\{D_s\le z\Gamma_s\}
                           \le C z^c G_\infty(x,y)
                       \qquad(1/\Gamma_s\le z\le1).
 \qquad}                                                        \tag{1}
$$
$\mu_{xy}$ 是单实色的未归一测度，固定端点及尺度后送自由盒穷竭。左端允许加任意非负纵场，右端仍用零场值。只计 $Q_s(x)$ 中的不同访问点数时 $0<z\le1$ 均可。取到二荷维数 $D_2=3/2$ 也不例外。

[中间点法](root.md)中含 $y$ 的全格四点误差按未衰减的二点计费。以下改对两枚**近端**的损失率作比较。选取启用点时要求所有后代窗和根到启用点的核相对接近，可以借中间点只检查更小盒的二点。当前环带的下界则用背景开迹移动其中一枚普通腿。

## 当前图与一个环带

以 $q$ 表平方振幅，$G_q,C_q,H^q$ 如[两个有限图不等式](root.md#两个有限图不等式)，带实际振幅。$Q=Q_R(x)$，$R$ 充分大，$y$ 在 $10Q$ 外，$f$ 为 $Q$ 上均匀概率，$I=Q\setminus Q_{\lfloor R/2\rfloor}(x)$。简写 $g=g_R,b=b_R$ 及
$$
     A_i=G_q(i,y),\qquad A_f=\sum_i f_i A_i,\qquad A_x=G_q(x,y).
$$
定义非负误差
$$
 \begin{aligned}
    d_i(q)&=(G_\infty-G_q)(i,f)/g,\\
    d_*(q)&=\frac1{g\Gamma_R}\sum_{i\in I}
                      (H^\infty_{ff}(i)-H^q_{ff}(i)),\\
    E(q)&=d_x(q)+\sum_i f_i d_i(q)+d_*(q),\qquad
      B(q)=\sum_i f_i A_i d_i(q).
 \end{aligned}
$$
$d_i(q)$ 含点下标，和只有尺度下标的荷比 $d_R=b_R/g_R$ 分开。$H_{ff}$ 按两枚独立 $f$ 端加权。$d_i(q),d_*(q)$ 均随削弱不减。

存在小常数 $\delta>0$，满足如下结论。若 $E(q)\le\delta$，令
$$
                J=\{i\in I:G_q(i,x)\ge c_0 g\},
$$
其中 $c_0>0$ 小于全格同窗二点下界常数的一半。对任意预定的小常数 $\epsilon>0$，有 $c_1>0,C_1<\infty$ 使
$$
 \begin{aligned}
   \Gamma_R^{-1}\sum_{i\in J}H^q_{xy}(i)
        &\ge c_1(A_f-\epsilon A_x)-C_1 B(q),\\
   \Gamma_R^{-1}\sum_{i\in J}H^q_{fy}(i)
        &\le C_1\left[A_f+\Gamma_R^{-1}
                                      \sum_{i\in J}H^q_{xy}(i)\right].
 \end{aligned}                                                    \tag{2}
$$

第二式由[同号三角](../../large-charge/collisionlimit.md#两条格点比较)逐点得到。确实
$$
 H^q_{fy}(i)G_q(i,x)\le H^q_{xy}(i)G_q(i,f)+H^q_{xf}(i)A_i .
$$
$G_q(i,f)\le Cg$，且 $H^q_{xf}(i)\le Cgb$，后者先增边到全格，在 $i$ 离 $x$ 至少 $R/2$ 时，用[一枚远端 (2)](../../large-charge/onefar.md#结论)及 $b_l/b_R\le C_\rho(R/l)^\rho$，$D_2<\rho<3$，对 $f$ 求和。

## 在环带里移到指定根

证 (2) 第一式。只需考虑 $A_f>0$、$A_x\le \epsilon^{-1} A_f$ 及 $B(q)\le \delta' A_f$，其中 $\delta'$ 充分小。固定小阈值 $\delta_1>0$，先使 $\delta$ 充分小于 $\delta_1$。由[体窗好行的单点下界](../amplitude/point.md#三维窗)，
$$
                A_i\ge c A_f\qquad(d_i(q)\le\delta_1).
$$
这是因为好行承载至少一半的 $f_j A_j$，取 $\delta'\ll\delta_1$ 即可。应用所引文时，按 $\delta_1^2$ 控制未加权的总行损失。对好行还有 $q_i\ge c$，由 $G_q(i,f)\le\sqrt{q_i}\,G_\infty(i,f)$ 得到。

在 $I$ 中取满足下列三项的点 $i$，
$$
 i\in J,\qquad d_i(q)\le\delta_1,\qquad
         H^\infty_{ff}(i)-H^q_{ff}(i)\le\delta_1 g b .
$$
这些点数至少为 $cR^3$，因为 $d_x,\sum f_i d_i,d_*$ 都小。对任意这样的 $i$，存在 $E_i\subset Q$ 满足 $|E_i|\ge c R^3$，其上
$$
 \begin{gathered}
   |u-i|_\infty, |u-x|_\infty\ge cR,\quad
    G_q(i,u), G_q(x,u)\ge c g,\qquad A_u\le C A_f,\\
                         H^q_{yu}(i)\ge c b A_i .                 \tag{3}
 \end{gathered}
$$
具体地，先选 $c$ 小，再选 $\delta_1$ 小，$C$ 大，使第一行排除的 $f$ 质量任意小。此处用 $x,i$ 的行损失和 $A_f$ 的定义。独立选 $u,v$ 还可要求两者相距至少 $cR$。由[分离的二荷三点下界](../../embedding/association/harmonic-bridge.md#结论)和上述 $H_{ff}$ 损失，仍有固定正比例的点对使 $H^q_{uv}(i)\ge c' g b$。由
$$
                H^q_{uv}(i) A_i
            \le H^q_{yu}(i)G_q(i,v)+H^q_{yv}(i)G_q(i,u)
$$
每对至少有一端满足 (3) 末行，即得所需集合。

从 $E_i$ 固定一枚 $v$，取其中离 $v$ 至少 $c'R$ 的部分 $E'$，仍有 $|E'|\gtrsim R^3$。用[普通腿的背景换位](../pole/lattice.md#移动外端)。为免消去同点标签时改变振幅，暂用单位读数磁矩 $\widehat C$，把 $q$ 只吸入耦合。用帽号表示相应的二点和三点。$x,i,v$ 和 $E'$ 的振幅都至少为固定正数，由上述好行及 (3) 的二点下界可知。涉及 $y$ 的各式在换单位后都多同一个 $1/\sqrt{q_y}$，可设 $q_y>0$。记
$$
      P=2i-y-v,\qquad
      D_{ab}=\widehat C(P-a+b)/\widehat C(P).
$$
则对 $w\in E'$ 有 $D_{xw}\asymp_\epsilon g$，对 $w,t\in E'$ 有 $D_{wt}\lesssim G_\infty(w,t)+g$。为证上界，在 $P-a+b$ 和 $i-v$ 间从差方向的 $i$ 作[交换](../../large-charge/dipole.md#输入和交换)，得
$$
   \widehat G(i,v)\widehat C(P-a+b)
     \le \widehat C(i-v-a+b)\widehat C(P)
          +\widehat C(i-v-y+b)\widehat H_{va}(i).
$$
对 $a,b\in E'\cup\{x\}$，第一项中的四点由复 Wick 至多 $C g[G_\infty(a,b)+g]$。第二项的四点至多 $C_\epsilon g A_i/\sqrt{q_y}$，因为 $A_b\lesssim_\epsilon A_i$。三点至多 $C g b_R$，而 $\widehat C(P)\ge c b_R A_i/\sqrt{q_y}$。除以分母得所需上界。再由[双份乘积](../../infrared/charged.md#证明) $D_{xw}D_{wx}\ge\widehat G(x,w)^2$ 得下界。

在[背景开迹 (1)](../../switch/background.md#定理)取背景 $-P$，端点 $x,v$，对 $E'$ 的被访点数用 Cauchy，有
$$
 \Big(\sum_{w\in E'}D_{xw}D_{wv}\Big)^2
     \le 4D_{xv}\sum_{w,t\in E'}D_{xw}D_{wt}D_{tv}
     \le C_\epsilon D_{xv} g^2 |E'|\sum_{t\in E'}D_{tv}.
$$
最后用全格行和。故 $D_{xv}\ge c_\epsilon |E'|^{-1}\sum_{w\in E'}D_{wv}$。乘回 $\widehat C(P)$，由 (3) 得 $H^q_{xy}(i)\ge c_\epsilon b_R A_i$。这里无需假设各 $D_{wv}$ 有同一上界。对选出的 $i$ 求和给 (2)。

## 在大环带保护近端的损失率

取固定大整数 $L$，半径 $R_j=\lfloor s/L^j\rfloor$，$1\le j\le k$，只用 $R_k\ge R_0$ 的情形。以 $f_j$ 表 $Q_{R_j}(x)$ 上的均匀概率，按 $j$ 依次运行[适应删路](active.md#任意终止阈值)。本级记 $R=R_j$。对于每个 $m>j$，用
$$
       r=R_m,\quad l=\lfloor\sqrt{rR}\rfloor,\quad w=x+l e_1,\qquad
       e_{jm}(q)=\frac{(G_\infty-G_q)(w,x)
                               +(G_\infty-G_q)(w,f_m)}{g_l}.
$$
固定小指数 $\tau>0$，下文选择。仅在当前图同时满足
$$
        E(q)\le\delta,\qquad
        e_{jm}(q)\le (R_m/R_j)^\tau\quad(j<m\le k)                   \tag{4}
$$
时，启用集合 $J$，速率表 $\mathbf1_J/\Gamma_R$，否则停在当前表直至本级结束。$J$ 和所有条件都按当前表重算。记本级生成元为 $\mathcal L$，令 $V_a=-\mathcal L A_a$，也用于概率窗 $a$。由[适应删路的生成元](active.md#任意终止阈值)和 $\int T_u\,d\mu^q_{ay}=H^q_{ay}(u)/4$，启用时
$$
                      V_a=\frac{1}{2\Gamma_R}
                                \sum_{u\in J}H^q_{ay}(u).
$$
这些量都非负。对于任意 $m>j$，
$$
   \boxed{\quad
      |V_x-V_{f_m}|\le C(R_m/R_j)^\tau\,[V_x+A_{f_j}].
    \quad}                                                         \tag{5}
$$

证明时可设正在启用。对 $u\in J,\ i\in Q_r(x)$，用[四腿行列式](root.md#两个有限图不等式)及[一端裂腿 (3)](../pole/history.md#结论)，
$$
  |G_q(u,x)G_q(w,i)-G_q(u,i)G_q(w,x)|
       \le C_\infty(u+w-x-i)\le C g_R g_l (r/l)^\alpha,
$$
其中 $0<\alpha<D_2-2\Delta$ 固定。对 $i$ 作 $f_m$ 平均。全格轴向比较及轴值凸性给
$|G_\infty(w,x)-G_\infty(w,f_m)|\lesssim g_l r/l$。由 (4) 及 $G_q(w,x)\gtrsim g_l$，取 $\tau<\min(1,\alpha)/2$ 后得到
$$
                  |G_q(u,x)-G_q(u,f_m)|
                             \le C g_R (r/R)^\tau.
$$
在同号三角中调换 $x,i$，再按 $f_m$ 平均，
$$
 \left| H^q_{xy}(u)G_q(u,f_m)-H^q_{f_m y}(u)G_q(u,x)\right|
                    \le A_u H^q_{x f_m}(u).
$$
最后这个三点只涉及局部位置。由[远二荷和近团](../pole/exponent.md#两端的逐点上界)及 $d_R/d_r\lesssim (r/R)^\alpha$，
$$
            H^q_{x f_m}(u)\le C b_R^2/d_r
                   \le C g_R b_R(r/R)^\alpha.
$$
利用 $G_q(u,x)\ge c_0g_R$，对 $J$ 求和即得 (5)。特别，所有含 $y$ 的量均在当前图中保留。

## 检查条件的平均费用

在第 $j$ 级，用下标 $j$ 标识 $E,B$，置
$$
        F_j(q)=\delta^{-1}E_j(q)
                   +\sum_{m>j}(R_j/R_m)^\tau e_{jm}(q),\qquad
        U_j(q)= A_{f_j}F_j(q)+ B_j(q).
$$
于是 (4) 失败时 $F_j\ge1$。从任意表 $q$ 出发，在第 $a$ 级按上述规则运行时间 $0\le t\le1$，$a\le j$。则对某个 $\nu>0$，若 $\tau$ 取充分小，
$$
       \mathbb E_q U_j(q(t))
         \le U_j(q)+C\sqrt t\, (R_j/R_a)^\nu A_{f_j}(q).             \tag{6}
$$

为证，注意 $A_i$ 沿每条记录只减。对 $d_i(q)$ 和 $d_*(q)$ 只需分别估计单独的平均增量。按[两尺度的误差](damping.md#两个尺度)至多为 $C\sqrt t (R_j/R_a)^\nu$。对环带上部分一访的 $d_*$，同样用当级总绝对时间上控。说明为何可在适应速率下使用此估计。对任意非负路径读数 $W$，在该级记 $v=\mathbf1_{Q_{R_a}}/\Gamma_{R_a}$，则
$$
        \mathbb E_q\int W\,d\mu^{q(t)}
                     \ge \int W e^{-t\, v\cdot T}\,d\mu^q .
$$
确实在时刻 $u\in[0,t]$ 使用读数 $W e^{-(t-u)v\cdot T}$，时间偏导抵消实际生成元后余项非负，因为实际速率表逐点至多为 $v$。有限图各项有界，非负读数亦可先截断。因而确定速率的损失上界适用。这里和下文 $Q_{R_a}=Q_{R_a}(x)$。

对 $e_{jm}$ 用[两枚相距 $l$ 的指定端](root.md#较大尺度的影响)的第一矩估计。对于 $b=x$ 或 $b\in Q_{R_m}$，
$$
             \int D_{R_a}\,d\mu^q_{w b}
                  \le C g_l\Gamma_{R_a}(l/R_a)^\nu .
$$
这是因为 $|w-b|_\infty\asymp l$，同在 $Q_{2l}$。必要时一致减小 $\nu$。故 $e_{jm}$ 的平均增量至多 $C t(R_j/R_a)^\nu(R_m/R_j)^{\nu/2}$。选 $\tau<\nu/2$，求和后即得 (6)。每级的条件数虽随总级数增加，常数与总级数无关。

## 各级质量的相对递推

每级时间取同一固定小数 $\lambda>0$。$q_j$ 是第 $j$ 级进入时的表，$q_j(t)$ 为该级进行 $t$ 后的表，$q_{j+1}=q_j(\lambda)$。记
$$
    S_j=\mathbb E A_x(q_j),\qquad P_{a j}=\mathbb E A_{f_j}(q_a)
                       \quad(1\le a\le j),\qquad A=G_\infty(x,y).
$$
先把自由盒取大，对有限多读数可同时保证
$$
    |P_{1j}-S_1|\le C L^{-j\tau}A,\qquad
                     U_j(q_1)\le L^{-j\tau}A .                      \tag{7}
$$
第二项随自由盒穷竭趋零。第一项用全格
$|G_\infty(i,y)-G_\infty(x,y)|\le C A (R_j/|x-y|_\infty)^{1/2}$
对 $i\in Q_{R_j}$。沿最大分离坐标取中间格点镜面，反射 Cauchy 后差向量的平方范数是两个自镜像二点及一个交叉项的组合，各自由轴向比较及轴值凸性在距离改变 $O(R_j)$ 时控制到 $O(A R_j/|x-y|_\infty)$ 的误差，见[镜面上的小幅移动](../amplitude/nearfield.md#小幅移动)。

对 $a\le j$，按 (5) 积分，利用各 $A$ 的逐份单调性，
$$
    |P_{a j}-S_a|\le C L^{-j\tau} A
       +C\sum_{b<a} L^{-\tau(j-b)}\,[S_b-S_{b+1}+\lambda P_{bb}].
                                                                      \tag{8}
$$
特别是 $a=j$ 时，最靠近当前级的一项仍有 $L^{-\tau}$。另一方面，由 (6)、(7)，
$$
   \sup_{0\le t\le\lambda}\mathbb E U_j(q_j(t))
       \le L^{-j\tau} A
          +C\sqrt\lambda\sum_{a\le j} L^{-\nu(j-a)}P_{a j}.          \tag{9}
$$
这里保留了在每个大尺度步骤之前，较小窗的真实响应。

令 $D_j'=S_j-S_{j+1}$。在本级任意时刻，(2) 的第二式及未启用时 $V_x=V_{f_j}=0$ 给
$$
       \mathbb E A_{f_j}(q_j(t))\ge(1-C\lambda)P_{jj}-C D_j'.
$$
由 (2) 的第一式，在所有状态都有
$V_x\ge c'(A_{f_j}-\epsilon A_x)-C' U_j$。取 $\epsilon=1/8$，积分得
$$
   (1+C\lambda)D_j'\ge
     c'\lambda[(1-C\lambda)P_{jj}-S_j/8]
                 -C'\lambda\sup_{t\le\lambda}\mathbb E U_j(q_j(t)).
                                                                      \tag{10}
$$

取 $\theta=1-c_2\lambda\ge1/2$，$c_2$ 足够小。归纳有
$$
         S_j\le A\theta^{j-1},\qquad
         P_{a j}\le 2 A\theta^{a-1}\quad(1\le a\le j).
$$
确实若已有 $S_a$ 至 $a=j$ 的界及更早各级的 $P_{bb}$ 界，则 (8) 的几何和至多 $C L^{-\tau}A\theta^{a-1}$，这同时给出本列全部 $P_{a j}$ 的界。于是 (9) 至多为 $C(L^{-\tau}+\sqrt\lambda)A\theta^{j-1}$。代入 (10)，得
$$
      S_{j+1}\le (1-c_3\lambda)S_j
             + C\lambda(L^{-\tau}+\sqrt\lambda) A\theta^{j-1}
$$
其中 $c_3>0$ 固定。取 $c_2<c_3/2$，$\lambda$ 充分小，$L$ 固定充分大即闭合。初始 $S_1\le A$。

由 (6) 证明中的有界速率比较，按各级依次使用，得
$$
    2\int \exp\!\left(-\lambda\sum_{j=1}^k D_{R_j}/\Gamma_{R_j}\right)
                            d\mu_{xy}\le S_{k+1}.
$$
取 $k$ 为 $\log(1/z)/\log L$ 的充分小固定倍数并向下取整。若此数小于一则直接用总量。其余情形 $z\Gamma_s\ge1$ 保证可使 $R_k\ge R_0$。由 $\Gamma$ 的尺度幂次比较和 $b$ 单调，$D_s\le z\Gamma_s$ 时指数费用至多 $C\lambda z(s/R_k)^3\le C'$。送自由盒穷竭即得 (1)。
