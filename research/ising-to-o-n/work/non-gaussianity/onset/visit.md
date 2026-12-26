# 任意朝向的真桥小盒占时

**研究推导，待复核。** 沿用[指定磁腿](pin.md)的零场三维球面模型、固定有限整数 $N\ge3$、偶周期磁化率端点与合格半径。取 $3/2<\rho<3$。不用 W。以 $\mu_{xx'}$ 为[一条普通桥](../traceaxis/active.md#普通链的绝对时间)的未归一测度，总质量为 $G(x,x')$。以 $T_i$ 为实耗时间，$T_D=\sum_{i\in D}T_i$。每个尺度先取热力学极限，若读数不知有极限，双边界分别指下、上极限。

## 远处小盒

取合格半径 $s,t\le R$，$R$ 也合格。设 $D$ 为边长与 $t$ 可比的格盒，$x,x'$ 到 $D$ 中每点的距离均与 $R$ 可比，$|x-x'|\asymp s$。也可取 $x=x'$，此时约定 $b_s=d_s=1$。对每个固定实数 $k\ge1$，有
$$
 \boxed{\quad
 \mathbb E_{xx'} T_D^k
        \lesssim_k \frac{b_R^2}{b_s b_t}\,(t^3 b_t)^k,\qquad
 \mathbb E_{xx'} T_D\asymp \frac{b_R^2}{b_s b_t}\,t^3 b_t.
 \quad}                                                             \tag{1}
$$
这里期望按桥质量归一。该式容许根闭迹，也容许 $s/t$ 无界或趋零。

写
$$
       A=g_R,\quad a=a_t,\quad b=b_t,\quad
       \Lambda=b_R^2/d_s,\quad K_i=C(x+x'-2i),\quad
       U(i,j)=C(x+x'-i-j).
$$
由[两团逐点界 (1)](pin.md#结论)，
$$
                K_i\asymp\Lambda,\qquad U(i,j)\lesssim\Lambda/d_t
                                  \qquad (i,j\in D).                \tag{2}
$$
一访 $\int T_i\,d\mu_{xx'}=K_i/2$。于是只需对充分大的奇数 $m$ 证明 $\int T_D^m\,d\mu_{xx'}\lesssim_m(\Lambda/b)(t^3b)^m$。中间阶在一阶与高阶之间插值。

## 两枚普通远端与奇数枚切口

取 $m=2n-1\ge3$，$i$ 为 $D$ 内互距至少 $l$ 的 $m$ 个标记，其中 $1\le l\le t$。在一条桥上依实际次序切开，奇位集合记为 $I$，偶位记为 $J$。由[实际时间切口 (4)–(5)](../traceaxis/active.md#普通链的绝对时间)，每个次序对 $\int\prod_i T_i\,d\mu_{xx'}$ 的贡献至多为固定倍的
$$
        C(P),\qquad P=x+x'-2\sum_{i\in I}i+2\sum_{j\in J}j .
$$
始末两端同号，每段异号，每个切口接回指定配对。下证
$$
       C(P)\lesssim_m
                    \Lambda V^{m-1}(t/l)^{2\rho},
                         \qquad V=b(t/l)^\rho .                     \tag{3}
$$

与[保留两种读数 (4)–(6)](../../xy-cft/endpoint/two.md#保留两种读数的标记估计)的两路情况相比，此处去掉近端 $-u+v$。说明减少一对标签后的次数。

取 $l$ 充分大，在 $I$ 留一枚 $w$，其余每个 $i$ 设 $p_i=i+\lfloor l/L\rfloor e_1$。取充分大的固定 $L$，记
$$
     Q=x-w+\sum_{i\in I\setminus\{w\}}(p_i-i),\qquad
     H=g_{\lfloor l/L\rfloor},\qquad H'=g_{\lfloor l/(8L)\rfloor}.
$$
于是 $a\lesssim H\le H'\lesssim a(t/l)^\rho$，由[普通增长 (1)](../twoplane/regular.md#结论)成立。照所引两路证明的 (5)，$C(Q)\gtrsim A H^{n-1}$。这里仅用 $G(x,i)\asymp A$，不同中心间的普通配对至多 $C H/L$。逐一添入短偶极时，交叉配对至少用到一次这样的跨中心费用。

在 $P,Q$ 中冻结 $x$ 和每个 $i\in I$ 的一枚负腿，交换 $x'$。由[带背景单标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)，$C(P)C(Q)$ 至多为下表各行两数乘积之和乘固定常数。两种选择分别是把第一份的一枚负腿也交给第二份、从第二份换回一枚正腿。
$$
\begin{array}{c|c|c}
     \text{位置}&\text{第一份}&\text{第二份}\\ \hline
       j\in I & A V^{m-1}&
            \Lambda H^{n-1}+(\Lambda/d_t)V H^{n-2}(H'/H)\\
       p_i & A V^m &(\Lambda/d_t) H^{n-2}
\end{array}                                                         \tag{4}
$$

* 第一份只余一枚远端 $x$。用[一远端逐腿权](../../xy-cft/endpoint/sphere.md#两枚同号远腿的分离费用)，近端最小间距降为 $\lfloor l/(2L)\rfloor$。每枚二荷付 $O_L(V)$，一枚局部普通腿付 $\sqrt{H'}$，远端付 $A/\sqrt{H'}$。首行被拆的是 $j$，余 $m-1$ 枚二荷、一枚局部普通腿。末行有 $m$ 枚二荷，另有 $p_i$。这里没有在同一项对两枚远端分别估计。
* 第二份的末行，抽取两枚指定的同号远端，它们有两枚不同位置的负伙伴，在 (2) 用 $U$ 上界，另有 $n-2$ 对普通腿。首行有两个 $-j$。同 $x-j$ 交换 $x'$，分母 $G(x,j)\asymp A$。到 $j$ 时得到 $K_j$ 及普通配对 $O(AH^{n-1})$。到别的负腿时得到 $U(j,i)$，另一份有一枚 $-2j$。抽取它的两个正伙伴，含远腿的三点至多 $C A V$，余 $n-2$ 对普通腿。不含远腿时至多 $C H' V$，余普通配对付 $C A H^{n-3}$，此时 $n\ge3$。这正是所引两路估计 (6) 中原样保留的第二份。

两列相乘后除以 $C(Q)$，用 $V/(H d_t)\lesssim(t/l)^\rho$ 及 $H'/H\lesssim(t/l)^\rho$，得到 (3)。对有界 $l$ 直接共同抽取 $x,x'$，同点伙伴用 $K$，异点用 $U$，其余项有界。由于 $V\gtrsim1$、$d_t^{-1}\lesssim t^\rho$，仍有 (3)。

## 分格与带一访的条件律

取 $m$ 充分大，使 $\gamma=(m-1)(3-\rho)-2\rho>0$。用边长 $q=L_1^j\le t$ 的嵌套格胞，$L_1$ 为另一充分大整数。写
$$
      F(q)=\limsup_{\rm vol}\sum_{\text{胞 }E}
                                 \int T_{E\cap D}^m\,d\mu_{xx'}.
$$
按[普通桥分格](../twoplane/average.md#普通桥分格)在每胞独立按时间抽 $m$ 点。若互距至少 $q/L_1$ 的概率低于一半，必有直接子胞承担至少 $1/(54m^2)$ 的份额。否则用 (3) 支付分离的 $m$ 点，同胞内全部有序组数至多 $C t^3 q^{3(m-1)}$。所以
$$
 F(q)\le(54m^2)^m F(q/L_1)
       +C_{m,L_1}\frac{\Lambda}{b}(t^3b)^m(q/t)^\gamma .
$$
底层 $T_i\le1$，故 $F(1)\lesssim t^3\Lambda\lesssim(\Lambda/b)(t^3 b)^m t^{-\gamma}$。选 $(54m^2)^m<L_1^\gamma$ 后求和。最上层只有 $O_{L_1}(1)$ 个格胞与 $D$ 相交，得到 (1)。

记 $\widehat{\Pr}_{D}$ 为在桥上按 $T_D$ 加权再归一。直接有
$$
  \widehat{\Pr}_{D}\{T_D>L t^3b_t\}\lesssim_k L^{-k}
                  \qquad (L\ge1,\ k<\infty).
$$
并且在此律下，取 $i$ 按 $T_i/T_D$ 选一枚标记，边缘密度在 $D$ 上与均匀分布双边可比。若 $h\le t$ 也合格，则
$$
      \widehat{\mathbb E}_{D}\Big[\Big(\frac{T_{i+Q_h}}{h^3 b_h}\Big)^k\Big]
                         \lesssim_k 1                               \tag{5}
$$
只要 $i+Q_h$ 到两远端仍有固定比例间隙，例如 $h\le cR$，$c$ 足够小。将 $D$ 分为 $O((t/h)^3)$ 个边宽 $h$ 的格胞，每胞用中心不变的三倍胞 $E$ 上的 $T_E^{k+1}$，再用 (1) 及一访总质量即可。换言之，从 $i$ 出发的同表两路在每个合格小盒均有正确的高阶上界。

(1) 对 $T_D\ge c\,t^3b_t$ 给出概率上界 $O_c(b_R^2/(b_sb_t))$。若 $b_R^2/(b_s b_t)$ 有正底，用二阶即可给相应下界。比值趋零时，匹配的概率下界等价于
$$
            \widehat{\mathbb E}_D T_D\gtrsim t^3 b_t .              \tag{6}
$$
确实用加权律的二阶上界，(6) 使 $T_D/(t^3 b_t)$ 落在正紧区间的加权概率有正底，再撤去权。逆向直接由二阶矩定义得到。上述分格不提供 (6)。
