# 普通增长超过一次时，每个半径都是二荷近纪录

**研究推导，待复核。** 三维最近邻自由 XY，零场，固定 $\beta_\chi$。沿用[原格裂腿](split.md)的 $G,C,U,D,K_u,a_l,b_l,B(l),t$，写 $X_l=l^3 a_l$，$d_l=b_l/a_l$。假设只涉及普通二点的下增长
$$
          X_l/X_R\le C_0(l/R)^{1+\eta}
                    \qquad(1\le l\le R),\qquad 0<\eta\le1 .       \tag{1}
$$
此时 $G(x)\asymp a_R$ 于 $|x|\asymp R$，由[内盒删去和轴向对数凸](../../large-charge/outerleg.md#临界输入与一个远端的相对-wick-误差)得到。下文固定 $3-\eta<\rho<3$，即 $B(R)=\max_{1\le k\le R}(k/R)^\rho b_k$。所有长度用格距作单位。

## 结论

无须磁场全列收敛，也无须假设没有高斯子列。在 (1) 下有
$$
  \boxed{\quad B(R)\asymp b_R,\qquad
       c\,l/R\le d_R/d_l\le C \qquad(1\le l\le R).\quad}          \tag{2}
$$
特别，$t(x)\asymp d_R$ 于 $|x|\asymp R$。在 $u,v\in Q_r$，$R=\min(|x|,|x'|)\ge 10r$ 时有
$$
             \frac{C(x+x'-u-v)}{G_{xu}G_{x'v}}
                            \lesssim d_R/d_r .                       \tag{3}
$$
若还有 $|x-x'|\le s\le R/10$，则右边可改为 $C(d_R/d_r)(d_R/d_s)$。约定零直径以一代入。任意两个窗口均可正平均。

在 (1) 下，下述两项等价。

* 任一按盒方差归一的磁场弱子列极限都非高斯。
* 对某个 $\epsilon>0$ 和所有 $1\le r\le R$ 有 $d_R/d_r\lesssim(r/R)^\epsilon$。

因此非零[全格距极限](../normalization.md)成立时，在原格的整个区间 $1\le r\le R/10$ 上，[小窗的首参数和方向质量](split.md#无条件的小窗结论)满足
$$
   0\le1-\Lambda(f,g)/G(f,g)\lesssim (r/R)^\epsilon,\qquad
   0\le1-\tau_h(\{\Lambda\})/G(f,h)\lesssim (r/R)^\epsilon .       \tag{4}
$$
这里 $f$ 支在 $Q_r$，$g,h$ 支在 $Q_R$ 外，外窗直径任意。这也是连续极限中[单端集中](channel.md)在 $d=1$ 时的定量版。若两外窗均在同一个直径 $r$ 的远盒内，右边可平方。全列假设给二点正规变化，指数 $-2\Delta>-2$，故确实蕴含 (1)。这些推论不以反演律为前提。

## 迫使真二荷跟上历史上界

先取使 $B(R)$ 达到最大值的一个 $k\le R$。于是 $B(k)=b_k$。写 $q=2-\eta$，由 (1) 和滑动红外有
$$
   c\,R/l\le a_l/a_R\le C(R/l)^q,\qquad
   d_k\ge c(R/k)^{\rho-q} B(R)/a_R.                                \tag{5}
$$
置 $L=M R$，其中整数 $M\ge 16$ 稍后固定。取正腿 $x=0,x'=NLe_1$，负腿 $u=Le_2,v=x'+Le_2$，$N$ 为另一个大整数。于是
$$
                        U(u,v)\ge c a_L^2.                          \tag{6}
$$
确实由 Ginibre 余弦乘积下界及反取一对的复 Wick 上界，有
$U(u,v)\ge G_{xu}G_{x'v}-G_{xx'}G_{uv}$。后项至多 $C a_L^2/N^2$，先取 $N$ 充分大。

在 $u$ 到 $v$ 的直线格段上，全部位置 $y$ 都满足 $L\le |x-y|,|x'-y|\le (N+1)L$。于是 $G_{xy}\asymp a_L$，在各个 $8k$ 邻域仍成立。若 $b_R\ge M^{-\rho} B(R)$，已经得到所需结论。否则对 $l\ge L$，
$$
  B(l)\le \max\{(R/l)^\rho B(R), b_R\}
       \le M^{-\rho} B(R),
$$
因为 $b$ 递减。由[任意方向的单臂上界 (1)](../../embedding/association/residence-power.md#结论)及 (5)，
$$
        t(x-y)\le C_N M^{q-\rho} B(R)/a_R
                              \le C'_N M^{q-\rho} d_k .
$$
现在把 $M$ 取得充分大，使[两访单段 (4)](split.md#二荷纪录处的一段)适用于直线段上任意距离至多 $k$ 的两个位置。各分段端点上的 $K_y$ 由[真二荷逐腿反射 (1)](../../large-charge/pointmirror.md)至多为 $C_N b_R a_L$，此处用了 $\lfloor L/8\rfloor\ge R$。沿长至多 $C_N L/k$ 步的分段用[不带倍数的三角 (3)](split.md#裂腿三角和短段)，得到
$$
          c a_L^2\le U(u,v)\lesssim (L/k) b_R a_L/d_k .
$$
故在这一分支也有
$$
          d_R\gtrsim(k/R)d_k
              \gtrsim (R/k)^{\rho-q-1} B(R)/a_R
              \gtrsim B(R)/a_R .
$$
常数可依赖已固定的 $M,N$。这就证明 $B(R)\asymp b_R$。

## 两个尺度的精确比较

由这个结论，各 $R$ 的[单臂比较 (3)](../../embedding/association/residence-power.md#结论)及[单向比值 (2)](../drift/ratio.md#任意前两尺度的单向界)均可用统一常数。普通历史最大值与 $a_R$ 可比由 (5) 直接得到。于是 $t(x)\asymp d_R$ 于 $|x|\asymp R$，且 $d_R/d_l\lesssim1$。这些结果从二进尺度延至全部整数只用 $b$ 递减和已证 $B\asymp b$。为得反向界固定 $l\le R$，在上述构形中改取 $k=l$，$M=16$。若线段上有一点的 $t(x-y)$ 超过单段允许的小常数倍 $d_l$，则 $d_R\gtrsim d_l$。否则使用原来的分段，得到 $d_R\gtrsim(l/R)d_l$。这就给出 (2)。

在 (3) 中不妨 $|x|=R$，$|x'|=R'\ge R$。固定倍率范围 $R/r$ 有界时直接用复 Wick 和 (2) 即可。否则取单段 $k=2r$。若 $d_R/d_r$ 不小，仍用复 Wick。若充分小，由 $t(x-y)\lesssim d_R$ 可用[单段比较 (4)](split.md#二荷纪录处的一段)，且对 $y=u,v$ 有
$$
              K_y\lesssim a_{R'} B(R)\lesssim a_{R'} b_R ,
$$
这正是[两条腿任意远近的一访上界 (1)](../../embedding/association/residence-power.md#结论)。得 (3)。当 $|x-x'|\le s$ 时，$R'\asymp R$，上述 $K_y$ 由 (3) 交换正负端得到 $C a_R^2 d_R/d_s$。在 $d_R/d_r$ 充分小的分支代回即得乘积上界，在其余分支直接交换两端使用 (3) 即可。

## 如何判别严格上幂

设所有磁场聚点均非高斯。若严格上幂不成立，则存在整数区间 $[i_n,j_n]$，$j_n-i_n\to\infty$，以及 $c_*>0$，使
$$
                  d_{2^{j_n}}/d_{2^{i_n}}\ge c_* .
$$
否则由 (2) 存在一个固定长度，在每个起点都使比值小于 $1/2$，分段相乘即得幂降。再用 (2)，所选区间内任意两项之比均被同一对正常数夹住。

在这些区间内等权取根，对[盒磁场的平移表](../../non-gaussianity/selection/return.md#用磁场律作为表中坐标)取一份平稳极限。固定 $m\ge2$，除去最初和最后 $m$ 项不改极限。对剩余根 $j$，取 $R=2^j,r=2^{j-m}$，由 (2) 和整段的比值界，满足[远标后奇次访问 (1)](../drift/visits.md)的条件，常数与 $m$ 无关。固定支于 $Q_3$、在 $Q_{5/2}$ 上有正常数下界的光滑概率窗，将其按概率缩至半径单位 $2^{-m}$，取 $x_1=2$ 的反射。由该文 (2)，所得同号平方的反射配对在盒单位有一致严格正下界。这个下界先在每个固定 $m$ 下通过矩收敛传至经验极限几乎处处，再取可数交。于是该不变概率几乎处处都有非零二荷点裂。由[伸缩不变概率的非高斯样本](../kelvin/orbit.md)，这些样本只能高斯，与前提矛盾。

反之若有严格上幂，(3) 使相隔单位距离、半径 $\delta$ 的两个平滑概率窗的同号四点至多 $C\delta^\epsilon$，这里取盒单位，并在每个固定 $\delta$ 下过场极限。两窗间二点由 (1) 一致远离零，故该极限不可能高斯。最后 (4) 及其双端版由[首根方向的一阶矩](split.md#首参数和首根留数)直接得到。
