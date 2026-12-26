# 切态在热斜率端点的联合唯一性

**研究推导，待复核。** 固定[全轴压强](bulk.md)的实质量 $b$，令 $\mathcal K$ 为[全格平移压强的切态](tangent.md#结论)。写 $r_\pm=P'_\pm(b)$，$\mathbb E_\nu T(f)=-2e\,r_\nu\int f$。记 $\mathbb P_{b\pm}$ 为[两侧的齐次极限](../gauge/unique.md#两份单侧律与折点)。

## 结论

对每个 $b\in\mathbb R$ 和两种符号 $\sigma=\pm$，
$$
          \boxed{\qquad
             \{\nu\in\mathcal K\colon r_\nu=r_\sigma\}
                                      =\{\mathbb P_{b\sigma}\}.
                              \qquad}                              \tag{1}
$$
这是**热场和磁通整份联合律**的等号。切态本身不用满足反射正性、磁通反号对称或两副本正性。若 $P$ 在 $b$ 可微，则 $\mathcal K$ 为单点，每个[全格压强](translate.md#结论)在零沿任意有界 Lipschitz 柱函数 $F$ 的方向可微，导数为 $\mathbb E_b F$。

若 $P$ 在 $b$ 有折点，则任何不等于两份端态混合的切态均有正的遍历分解质量在 $r_-<r<r_+$，由[分量仍是切态](simplex.md#结论)及 (1) 即得。这里遍历群是全平移和三轴反射生成的群。对于原有齐次候选仍可只用平移群。

## 从一侧接近时的小盒权

取 $D\in d\mathbb N$ 大到使光滑紧支窗 $f\ge0,h$ 都在同一盒内部。写 $U=T(f), Z=Y(h)$，用[两种探针](poisson.md#一份可比较的参考权)中的 $G=g$ 或 $L$。每个反射复制盒 $B$ 乘
$$
                  1+u A_B,\qquad A_B=e^{U_B}G(Z_B),\quad u\ge0 .
$$
$I_{N,M}(t,v;u)$ 表示在[真实二次源压强](quadratic.md#结论) $\Pi_{N,M}(t,v)$ 上再乘这些盒权后的压力，所有压力同减真空仿射项。$v$ 为各盒 $Z_B^2$ 的指数系数。热场以同环面零质量差均值为中心。每轴取偶数枚盒。对 $t$ 在给定紧集，$|v|\le v_0$ 足够小及 $0\le u\le1$，有
$$
 \begin{aligned}
       &0\le I_{N,M}(t,v;u)-\Pi_{N,M}(t,v)\le C u,\\
       &\mathbb E_{t,v;u}\exp(c Z_B^2+C_0 |U_B|)\le C(C_0) .
 \end{aligned}                                                       \tag{2}
$$
第二式对每个固定 $C_0$ 成立，也可加固定有限个热窗和整盒热场。均在充分大层及每层充分大的环面上使用。

具体先证第二式。所有盒因子互为反射、非负，故棋盘估计继续成立。全复制分母有[小二次源下界](quadratic.md#局部指数矩)，$1+u A_B\ge1$。分子中这些因子至多 $(1+\|G\|_\infty)e^{|U_B|}$，磁通指数至多 $(v_0+c)\sum Z_B^2$，选 $v_0,c$ 充分小。热源的符号和与磁通的高斯线性化按[耦合盒源的局部估计](coupled.md#压强和窗口矩)给对数上界 $C V$，所以单盒矩一致。第一式由对 $u$ 求导并用
$0\le A/(1+u A)\le A$ 得出。这里只需真实有限格的估计，无须预设 $I$ 对 $u$ 的连续极限。

## 热均值与磁通二阶矩都受迫取端值

取 $\tau\downarrow0$，$t=b+\sigma\tau$，$0\le u\le s(\tau)=o(\tau)$，在 $v=0$ 读数。先取热力学、去格距两次极限，再送 $\tau\downarrow0$。在这一顺序中具有一致结论
$$
 \begin{split}
   -\frac1{2eD^3}\mathbb E_{t,0;u}T_N(\mathbf1_B)&\longrightarrow r_\sigma,\\
             D^{-3}\mathbb E_{t,0;u} Z_B^2
                    &\longrightarrow v_\sigma
                        =D^{-3}\mathbb E_{b\sigma} Z^2 .
 \end{split}                                                        \tag{3}
$$
这里允许取所有聚点，整盒热场在共有格点平分。事实上 $I$ 对 $(t,v)$ 联合凸，两个读数正是其梯度。由 (2) 和 $\Pi_{N,M}\to\Pi$ 的局部一致性，任意最终梯度聚值 $(r,y)$ 属于 $\partial\Pi(b,0)$。另一方面以 $(b,0)$ 在当前点切平面上的不等式，得
$$
      \sigma r\ \ge\
          \lim_{\tau\downarrow0}
          \frac{P(b+\sigma\tau)-P(b)-C s(\tau)}{\tau}
          =\sigma r_\sigma .
$$
因为固定 $\tau$ 后先过两次压力极限，误差可取为 $o(\tau)$。故 $r=r_\sigma$。由[二次源次梯度的端面式 (1)](face.md#结论)，$y$ 只能等于 $v_\sigma$。这就证 (3)，对未加盒权律也成立。

把 $W_g$ 和未加权律各自与相同 $t,u$ 的 $W_L$ 比较，用[Poisson 核的两对副本](poisson.md#一份可比较的参考权)。在每对中都有
$$
  0\le \mathbb E_0 U-\mathbb E_1 U
      \le \|f\|_\infty
           \big(\mathbb E_0 T_N(\mathbf1_B)
                       -\mathbb E_1 T_N(\mathbf1_B)\big).
$$
这里 $f$ 严格在盒内，右端应用的是余下非负窗。两份的均值均指真实有限格。于是按 (3)，极限中两份 $U$ 均值相同，$Z$ 二阶矩也相同。下标零的 $W_L$ 对磁通反号不变。由 (2) 和[两个均值的零向量式](poisson.md#由两个均值识别单盒联合律)，三份的 $(U,Z)$ 极限律全同。未加权律有[单侧极限](../gauge/unique.md#两份单侧律与折点)，故另两份也给相应端态的联合读数。全过程允许 $u$ 在上述区间任选。若一致结论失败，取达到固定偏差的 $u$ 和相同两次压力误差趋零的有限格列，就与刚证的聚点结论矛盾。

特别对 $G=g$，在 $[0,s]$ 上积分 $u$ 导数，$(2)$ 允许把 $A/(1+u A)$ 换为 $A$，得
$$
 \lim_{\tau\downarrow0}\limsup_N\limsup_M
 \left|
   \frac1{sV}\log\mathbb E_{b+\sigma\tau}^{N,M}
                      \prod_B(1+s A_B)
                       -D^{-3}\mathbb E_{b\sigma} A
 \right|=0                                                          \tag{4}
$$
对每条 $0<s(\tau)=o(\tau)$ 成立。这里 $s$ 在每个固定 $\tau$ 下先不变。

## 从压力界确定任意切态

现在取任一 $\nu\in\mathcal K$ 且 $r_\nu=r_\sigma$。记
$$
     R(\tau)=P(b+\sigma\tau)-P(b)-\sigma\tau r_\sigma=o(\tau).
$$
由凸性 $R(\tau)\ge0$。选 $s(\tau)=\sqrt{\tau R(\tau)}+\tau^2$，则 $s=o(\tau)$ 且 $R=o(s)$。在[切态盒源不等式 (3)](envelope.md#盒源的支撑不等式)取 $x=\sigma\tau$ 和上述 $A=e^U g(Z)$，由 (4) 得
$$
           \mathbb E_\nu e^U(1+z C(Z))
                 \le \mathbb E_{b\sigma} e^U(1+z C(Z)),
                      \qquad C=\cos,\sin,\quad |z|\le q .
$$
取极限时用 $\log(1+sA)/s\to A$ 及非负性。由[热场序的端值情形](envelope.md#结论)，两份热场边缘相同，所以常数项精确相消。取 $z$ 两种符号，得到
$$
                \mathbb E_\nu e^{T(f)+\mathrm iY(h)}
                         =\mathbb E_{b\sigma} e^{T(f)+\mathrm iY(h)}
                   \qquad(f\ge0,\ h\text{ 任意}).
$$
$D$ 可随固定测试增大。有限组非负热窗的非负线性组合及任意磁通窗的实线性组合确定其联合律，由[切态局部指数矩](tangent.md#局部矩与紧性)可用有限维解析唯一性。任意实光滑热窗分成两份非负光滑窗之差，即得全律。反过来两份齐次单侧律本来就是切态，故 (1) 成立。
