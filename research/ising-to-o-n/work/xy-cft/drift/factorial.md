# 一段可见尺度内的普通桥阶乘矩

**研究推导，待复核。** 三维临界自由 XY，取 $\beta_\chi$。在[易轴变分](axial.md)里把 $m^{C m}$ 收紧为 $m!$ 乘常数的 $m$ 次方。附加条件只涉及从 $R$ 向内到 $R m^{-C}$ 的一段，不要求直至格点单位的平方和有界。方法是逐个选择[任意多枚二荷的辅助位移](../../embedding/association/harmonic-row.md)，在归一化后用算子范数代替最大行和。

## 条件与结论

写 $G(x)$ 为全格复二点，$g(s)=G(se_1)$，
$b(s)^2=C(2\cdot0-2s e_1)$，$P(x)$ 为[无限臂一访](cone.md)。置
$$
    a_R=R^{-3}\sum_{Q_R}G,\qquad d_R=b(R)/a_R,\qquad
               \Gamma_R=R^3 b(R).
$$
距离取最大范数。固定 $3/2<\rho<3$、$1<p<3/2$ 及所有可比常数，假设
$$
                b(s)\lesssim (R/s)^\rho b(R)
                                \qquad(1\le s\le R).
$$
两枚非负窗 $a,b$ 与集合 $S$ 支在 $Q_{L R}$，$L\ge1$ 固定，窗的逐点权至多 $C R^{-3}/\sqrt{a_R}$。

存在常数 $M,C_0,C_1$。取整数 $m\ge2$，置 $r_*=R/(C_0 m)^M\ge1$。在 $r_*\le s\le 100LR$ 加下列条件，
$$
 \begin{gathered}
     g(s)\lesssim a_R(1+R/s)^p,\qquad
          g(s)\asymp g(\lfloor s/2\rfloor),\\
     b(s)+ \sup_{s\le |x|<2s}P(x)\lesssim d_R g(s).
 \end{gathered}                                                       \tag{1}
$$
则对任意有限自由削弱图的普通桥，绝对时间满足
$$
       \boxed{\qquad
       \int [T(S)/\Gamma_R]^m\,d\mu_{ab}\le C_1^m m! .
       \qquad}                                                       \tag{2}
$$
常数只依赖已给参数，允许用自由穷竭传至全格。$m$ 可依 $R$ 变化。这里没有从母尺度单独推出 (1)，特别是荷比条件排除了这一整段上的无界荷比下降。

## 自选长度的偶极

先固定大整数 $A$，令 $l=\lfloor R/(C_*m)^A\rfloor$，其中 $C_*$ 是待取的大常数。增大 $M,C_0$，令 $l\ge 100$。取两个普通端 $u,v$ 和 $m$ 个双荷中心，要求除 $u,v$ 之间以外其余距离至少 $l$。把每个双荷作为一个中心，两个普通端合为第零中心。$D_{ij}$ 取不同中心间的最小距离，$e_{ij}=g(\lfloor D_{ij}/64\rfloor)$。置
$$
                V_i=C_2\big(a_R+\sum_{j\ne i} e_{ij}\big),
$$
$C_2$ 为充分大的固定数。
每个 $i\ge1$ 可取偶数 $h_i$，使
$$
    100r_*\le h_i\le\min_{j\ne i} D_{ij}/128,\qquad
                         U_i=g(h_i)\asymp V_i .
$$
确实右端位置的轴值至多 $V_i$，由 (1) 的固定倍比较。又
$V_i\lesssim C_2 m (R/l)^p a_R$，
且[合格壳 (3)](../../embedding/association/residence-power.md)及[逐点预测](../../continuity/prediction.md#逐点的尺度比较)给
$g(s)\gtrsim (R/s)a_R$ 于 $s\le R$，故把 $M>1+Ap$ 和 $C_0$ 取大可覆盖另一端。用 (1) 的倍增补上偶数。约定
$$
                U_0=V_0+G(u-v).
$$
对任意带号中性表 $F$，含两普通端标签及各双荷中心一枚双荷，证明
$$
        C(F)\le C^m U_0\prod_{i=1}^m (d_R U_i).                   \tag{3}
$$

每个双荷中心 $x_i$ 取一枚 $x_i'=x_i+h_i e_1$，以任一种次序记为 $b_i,a_i$，令 $D_i=b_i-a_i$。在中心各加一枚相反号普通腿来作跨中心配对，若该中心已有 $D_i$ 则规定正腿加于 $b_i$、负腿加于 $a_i$。没有偶极时可在中心或辅助点任选。若一对腿两端自身已有的偶极数为 $k=0,1,2$，且不含其它偶极，则配对的归一读数至多
$$
                            C d_R^k e_{ij}.                         \tag{4}
$$
归一分母为这 $k$ 枚偶极的矩，至多两枚时至少为其单份二点之积的一半，由 Ginibre 及交叉配对界得出。确实交叉配对乘积为 $O(e_{ij}^2)$，可由 $C_2$ 取大压到 $U_i U_j/2$ 以下。$k=0$ 用普通位置上界。$k=1$ 时用[无穷远三角 (2)](cone.md#小锥和两端)与 (1)，归一前至多
$$
                       C d_R U_i e_{ij}.
$$

$k=2$ 时取两中心相差最大的坐标作法向，两侧各取反射距 $s=\lfloor D_{ij}/2\rfloor$，用[两侧平移收缩](../../large-charge/eulermoment.md#两个尺度不同的反射范数)。该处对 $2b_i-a_i$ 的反射平方范数上界为
$$
    \frac{b(s)^2}{g(s)}\big(g(s)g(s-2h_i)+U_i^2\big)
           +\frac{H_{a_i,\theta b_i}(b_i)^2}{g(s)}
                       \lesssim d_R^2 U_i^2 e_{ij}.
$$
确实 $H_{a_i,\theta b_i}(b_i)\lesssim d_R U_i g(s)$，仍用 (1) 与无穷远三角。另一侧也有同一界。反射 Cauchy、除以偶极分母给出 (4)。

## 用对称矩阵代替最大行和

取实对称零对角矩阵 $N$，令
$$
          N_{ij}=C_3 e_{ij}/\sqrt{U_i U_j},\qquad
                      W=\sum_{k\ge1}2^{k-1}N^k .
$$
先取 $C_3$ 覆盖 (4) 的常数，再增大 $C_2$。以向量 $(\sqrt{U_i})$ 作 Schur 检验，可使 $\|N\|\le1/100$，故 $\|W\|\le1/16$。这里选 $h_i$ 时可令 $U_i\ge V_i$，只改上界常数。

若 $I$ 是一批已放偶极的中心，令 $Q_I=\sum_{i\in I}D_i$，$L^I_{xy}=C(Q_I+x-y)/C(Q_I)$。按[加入其它偶极 (6)–(8)](../../embedding/association/harmonic-row.md#加入任意多其它偶极)，
$$
 \begin{aligned}
       L^I_{b_i a_i}&\ge U_i/2 &&(i\notin I,\ i\ge1),\\
       L^I_{xy}&\le
           \sqrt{U_i U_j}\,\alpha_i\alpha_j W^I_{ij}
                     &&(i\ne j),\qquad
       \alpha_i=d_R^{\mathbf1_{i\in I}},
 \end{aligned}
$$
$x,y$ 的放法同 (4)，$W^I$ 只取中间点在 $I$ 的走法。确实去掉中间偶极 $k$ 的一项误差至多为
$2\sqrt{U_i U_j}\,\alpha_i\alpha_j W^{I\setminus k}_{ik} W^{I\setminus k}_{kj}$，
由经过 $k$ 的走法吸收。单个偶极的全部增量之和不超过 $2 U_i\sum_k W_{ik}^2\le U_i/2$。因此这里不需各行的一范数界。

把各中心普通标签赋权 $\sqrt{U_i}$，双荷赋权 $d_R U_i$。用[去掉二荷 (9)](../../embedding/association/harmonic-row.md#去掉二荷)的同一交换。从 $i$ 的正双荷反转一腿，$I$ 取 $i$ 及全部负双荷，必要时先共轭。若目标为 $j\notin I$ 的普通负腿，更新的权比为 $1/(d_R\sqrt{U_i U_j})$。若为 $j\in I$ 的负双荷中心，则权比为 $1/(d_R^2\sqrt{U_i U_j})$。第三种目标为负双荷的空辅助点，此时权比为 $\sqrt{U_j/U_i}/d_R$，对应的
$$
 L^I_{x_i x'_j}
       =L^{I\setminus j}_{x_i x_j}/L^{I\setminus j}_{x'_j x_j}
       \le 2d_R \sqrt{U_i/U_j}\,W_{ij}.
$$
故除去权后的分支总系数至多 $C\sum_j W_{ij}$，第零中心有两标签也只多付二。每一支上，每个中心最多作为出发双荷一次。在最后普通配对中，每个正腿的归一行和至多 $C(1+\sum_j W_{ij})$，含本地配对；同一中心最多两枚正腿。因而全部归一费用至多
$$
       \prod_{i=0}^m \left[C(1+\textstyle\sum_j W_{ij})\right]^3
                       \le C_4^{\,m+1}.
$$
这是按尚存双荷归纳，再用算术几何平均与 $\sum_{ij}W_{ij}\le(m+1)\|W\|$。于是 (3) 得证。

## 空间和

对两两分离的 $m$ 处时间标记用[有序切口 (2)](../../non-gaussianity/branch/cumulant.md#带符号的格点恒等式)。给定各次序交替换号，起点取固定符号，每个规定的号表已经同时覆盖产生它的全部次序，因各接合保留后可以恢复链。每个切口又有两种外标签次序。于是 $\int\prod T_{x_i}\,d\mu_{uv}$ 至多为所有这些中性表矩的和，不乘次序的阶乘。有限图上去掉指定配对再用 Ginibre 放大到全格即可。

将 (3) 乘端窗，对所有分离构形求和。取 $m+2$ 个点在 $Q_{LR}$ 独立均匀，未归一费用上界为
$$
 C^m \Gamma_R^m\,
       \mathbb E\left[
             \mathbf1_{\rm 分离}\prod_{i=0}^m (U_i/a_R)
                  \right].
$$
在分离处把 $e_{ij}/a_R$ 以
$$
              J(x,y)=C\left(1+\frac R{|x-y|\vee l}\right)^p
$$
控制。涉及第零中心时用 $u,v$ 各一项之和。$J$ 在均匀概率下的行二范数有一致界，由 $2p<3$。将 $U_i/a_R$ 按 $V_i/a_R$ 和第零中心的 $G(u-v)/a_R$ 展开，至多 $(Cm)^{m+1}$ 项。
除掉分离指标，每个点最多选一条指向其它点的 $J$ 边。入树从叶起用行一范数，圈至少长二，用行二范数及 Cauchy。若选中 $G(u-v)/a_R$，$u,v$ 都不再有出边，可先去掉全部入树，再用这一对的平均至多为常数。这样每一项只需 $C^{m+1}$，合计可用 $C_5^m m!$。

## 有近接的抽样

只须处理 $m(3-\rho)\ge12$，其余用[普通高矩 (4)](axial.md#各阶时间的常数)。对每份时间表，在 $S$ 内按 $T_x/T(S)$ 独立取 $m$ 次。若上述分离条件的概率至少一半，用刚得的空间和乘二即可。否则在边长不超过 $2l$ 的规则小格上至少有一格拿到 $c/m^2$ 比例的时间，包括某点常靠近外端的情形。以[分格估计 (6)](axial.md#各阶时间的常数)并对 $u,v$ 作端窗和，得到这一部分对 (2) 左边的贡献至多
$$
                (Cm)^{Cm}\,(l/R)^{m(3-\rho)-6}.
$$
因此先按 $\rho$ 选 $A$ 充分大，再定 $M,C_0$，即可控制此项。这证明 (2)。若 (1) 对到某个阶数的范围成立，对所有较低的整数阶也可直接应用上述估计。因此在这段阶数内有指数尾，即 $1\le t\le m$ 时 $\mu_{ab}\{T(S)>C_6 t\Gamma_R\}\le C e^{-c t}$。
