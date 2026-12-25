# 一次远标之后的任意奇数次近访问

**研究推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，使用[两种历史最大值](ratio.md)的 $g_l,b_l,a_l$。固定 $3/2<\rho<3$、$C_0\ge1$，设两个二进半径 $r\le R/4$ 满足
$$
 \begin{aligned}
   b_l&\le C_0(n/l)^\rho b_n\quad (1\le l\le n,\ n=r,R),\\
   b_r/a_r&\le C_0 b_R/a_R .
 \end{aligned}                                                       \tag{1}
$$
以下常数只依赖这些固定参数和矩阶。不要求 $\rho<2$，也不要求原格点二点有固定增长指数。

## 同号两腿下界

写 $a=a_r,b=b_r,A=a_R,B=b_R$。若 $h$ 是支于 $Q_{3r}$ 的非负格点概率窗，且在 $Q_{(5/2)r}$ 上至少 $c_0 r^{-3}$，$h'$ 为其关于 $x_1=2R$ 的反射，$z_h=\sum h_i z_i$，则
$$
             \boxed{\quad
           \langle z_h^2\overline{z_{h'}}^2\rangle\ge c A^2
                       \qquad(r\text{ 充分大}).
                     \quad}                                        \tag{2}
$$
常数另可依赖 $c_0$。当仅需小尺度指数 $\rho<2$ 时，[一次远访问与三次近访问](../endpoint/fusion.md#一个保留四点代价的两尺度估计)已给出该结论。这里在高阶标记的交换中保留**两枚远腿所付的整份费用**，使得任意固定 $\rho<3$ 都可使用。

## 标记与要估的磁矩

取 $x=4Re_1$，独立均匀取 $u\in2re_1+Q_{r/16}$、$v\in Q_{r/16}$。用 $H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle$，以 $C(P)$ 记整数角荷表的原格归一磁矩。取小固定 $\epsilon>0$，令 $D_v=\{y:\epsilon r\le|y-v|_\infty\le2\epsilon r\}$。下文格点链计数都先在大有限自由盒中作，固定所有位置再送热力学极限。

按[远标到近标](../../large-charge/gaussmark.md#从远标到三个近标)，在 $u$ 至 $v$ 的第一实色开链上选一次 $x$ 接合，乘该点的球面积分费用，得到质量 $H_{uv}(x)/8$ 的测度 $\nu_{uv}$。令 $P_y$ 为远标以后在 $y$ 的接合数除以 $2+2d_y$，$d_y$ 为该点总配对数。$T=\sum_{D_v}P_y$。选奇数 $m\ge3$ 使 $m(3-\rho)>3$。要证
$$
                  \limsup_{\rm vol}\int T^m d\nu_{uv}
                         \lesssim AB\,(r^3 b)^m .                   \tag{3}
$$
由[二荷纪录的尺度比较 (1)、(3)](../../non-gaussianity/twoplane/regular.md)，$g_n\asymp a_n$、$g_l\lesssim(n/l)^\rho a_n$ 对两端 $n$ 及 $l\le n$ 成立，在两端固定倍率处 $g,b$ 各自上下可比。并且 $B/A\lesssim b/a$。故两个荷比已双向可比。

对 $D_v$ 中互距至少 $l$ 的 $m$ 个点，$1\le l\le\epsilon r$，置
$$
          a[l]=a(r/l)^\rho,\qquad b[l]=b(r/l)^\rho .
$$
将所标记的近接合按链的实际次序排好，记奇数位置为集合 $I$、偶数位置为 $J$，$n=|I|=(m+1)/2$。在每个标记处切开开链，依次放置相反的双荷，从 $x$ 的正双荷起。每段的两端均异号，重新接回恢复指定接合和原路径，见[远标后的有序切口](../../large-charge/gaussmark.md#从远标到三个近标)。遇到同一格点的其它未选接合不切。于是 $\int\prod P_y\,d\nu_{uv}$ 至多为各次序相应磁矩之和乘固定常数。单个次序要证的界为
$$
     P=2x-2\sum_{y\in I}y+2\sum_{z\in J}z-u+v,
              \qquad  C(P)\lesssim AB\, b[l]^m .                    \tag{4}
$$

## 一条辅助远边和 $n-1$ 枚短偶极

先设 $l$ 充分大。任取 $w\in I$，对 $y\in I\setminus\{w\}$ 置 $p_y=y+\lfloor l/M\rfloor e_1$，$D=g(\lfloor l/M\rfloor)$，$M$ 大且固定。定义
$$
                 Q=x-w+\sum_{y\in I\setminus\{w\}}(p_y-y).
$$
有 $D\lesssim_M a[l]$，且 $g(\lfloor l/2\rfloor)\lesssim D/M$，由[逐点尺度比较](../../continuity/prediction.md)。所以
$$
                        C(Q)\gtrsim A D^{n-1}.                      \tag{5}
$$
具体地，从 $x-w$ 开始逐个加入短偶极，两种取向的读数之和由 Ginibre 至少为加入前的两倍乘 $D$。更直接地展开所有短偶极的余弦，平均至少 $G_{xw}D^{n-1}$。在每一张表里，短偶极均内部配对的总实际权与取向无关，按[整组翻转](../stress/ring.md#保留真实配对)即知。其它配对的每一项都含一枚不从 $x$ 出发、跨短偶极中心的近边，最多付 $C D/M$；远边付 $C A$。固定 $m$ 再取 $M$ 足够大即得 (5)。

以下使用局部[单远端交换 (6)](../../large-charge/gaussmark.md#近处辅助偶极)的任意固定双荷数版本。若只有一枚远普通腿 $x$，近处有 $j$ 枚双荷，$k$ 枚普通腿，中心互距至少 $l$，允许在双荷旁带已指定的反号辅助腿，或将释放的普通腿留在原中心，便有
$$
                 C(\text{该表})\lesssim
                              A D^{(k-1)/2} b[l]^j .                \tag{6}
$$
说明适用性。按[任意多个局部标记的递推](../../large-charge/onefar.md#固定倍率和多标记比较)，近普通腿赋权 $\sqrt D$，远腿 $A/\sqrt D$，每一双荷 $b[l]$。取统一的辅助距离 $\lfloor l/M\rfloor$，已有反号辅助腿时沿用同一点，允许同号重复辅助腿。每个中心的辅助偶极分母按短偶极翻转至少为各 $D$ 的积的一半。两个带反号辅助腿的异号双荷之间由[反射估计 (2)](../../large-charge/pointmirror.md)付 $C D b[l]^2$。只余一枚双荷时，若两名伙伴都在近处，同文 (1) 给 $C D b[l]$；若一名是远端，用[任意近尺度的三点界 (3)](../../non-gaussianity/twoplane/regular.md)，另一名距中心至少 $\lfloor l/M\rfloor$，给 $C A b[l]$。这些估计只用 $\max_{h\le l'}(h/l')^\rho b_h\lesssim_M b[l]$ 于 $l'\ge\lfloor l/(64M)\rfloor$。普通配对满足相同的权乘积界。逐次按[双荷数下降的交换](../../large-charge/onefar.md#固定倍率和多标记比较)，$x$ 只会出现在一份输出，每个新添偶极的两份普通权被分母恰好消去。这样无需在全部半径预设 $b$ 倍增。

对 $P,Q$ 作[差方向开迹交换](../../large-charge/dipole.md)，从 $x$ 发出一条差荷腿。终点 $t$ 只可能在以下三行，给出两份新读数的上界。
$$
\begin{array}{c|c|c}
 t&C(P-x+t)&C(Q+x-t)\\ \hline
 t\in I   & C A D b[l]^{m-1} & C(B^2 D^{n-1}+AB b[l]D^{n-2})\\
 t=u       & C A b[l]^m      & C AB D^{n-1}\\
 t=p_y     & C A D b[l]^m    & C AB D^{n-2}
\end{array}                                                         \tag{7}
$$
第一列上界都由 (6) 得到。第二列后两行给 $2x$ 抽两名伙伴，按[真实配对的分组](../stress/ring.md#保留真实配对)取该双荷和两伙伴的三点上界 $C AB$，其余每对至多付 $C D$。

第二列首行，写 $Q+x-t=2x-2t+E$，$E$ 有 $n-1$ 对普通腿，均在近处。再与 $x-t$ 作同一交换，从差荷 $x$ 发出。到 $t$ 时得到 $K_{xt}$ 乘 $C(x-t+E)\lesssim A D^{n-1}$。到 $E$ 中某负腿 $j$ 时得到 $H_{tj}(x)\lesssim AB$ 乘 $C(x-2t+E+j)\lesssim A D^{n-2} b[l]$，后者由 (6)。除去 $G_{xt}\asymp A$ 即得首行。三行的两份乘积各除以 (5)，首行多出的 $B^2 D b[l]^{m-1}$ 也由 $B D\lesssim A b[l]$ 吸收。这样得到 (4)。有界 $l$ 时直接抽出 $2x$ 的两名伙伴，余项由一控制，因 $b[l]\gtrsim1$ 仍有 (4)。

## 从格胞返回磁矩

用[普通桥分格](../../non-gaussianity/twoplane/average.md#普通桥分格)于 $T$。在边长 $s=L^j\le\epsilon r$ 的嵌套格胞内按各处质量抽 $m$ 点，用 $l=s/L$，若有一半的概率出现一对近点，则某一子胞承载至少 $1/(54m^2)$ 的质量。否则可用 (4)；对所有相同边长格胞求和后得递推
$$
   S(s)\le(54m^2)^m S(s/L)+C_{m,L}AB(r^3 b)^m
                                  (s/r)^{m(3-\rho)-3},
$$
$S(s)$ 为格胞内质量的 $m$ 次方积分之和的体积上极限。底层 $S(1)\lesssim AB r^3$，因为总质量至多 $C AB$ 且 $P_y\le1$。取充分大固定 $L$，用 $b\gtrsim r^{-\rho}$，即得 (3)。

最后按[两尺度反向交换 (4)](../endpoint/fusion.md#一个保留四点代价的两尺度估计)，有
$$
 c a B^2\le C r^{-3}\limsup_{\rm vol}\int T\,d\nu_{uv}
                       +C b\,\operatorname{av}_{y\in D_v} H_{yu}(x).
$$
该式所用 $G_{vy}\gg a$ 由 $g_r\asymp a$、$g(6\epsilon r)\gtrsim g_r/\epsilon$ 取得，其余三点直接用 (1) 及[任意近尺度界](../../non-gaussianity/twoplane/regular.md)。令 $M=\langle z_h^2\overline{z_{h'}}^2\rangle$。对 $u,v$ 平均，$\nu_{uv}$ 的平均质量与末项的平均三点各至多 $C B\sqrt M$，由同文的平面反射 Cauchy。结合 (3) 的 Hölder 不等式并用 $b/a\lesssim B/A$，得
$$
                    1\lesssim(\sqrt M/A)^{1-1/m}+\sqrt M/A .
$$
这即 (2)。
