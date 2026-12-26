# 两流按长度衰减时，四个镜像的短距增长

**研究推导，待复核。** 接[任意有旋窗](ray.md)。让磁点到流窗的距离随物理短距一起改变，利用[居中旋转](segment.md#只作电流居中的旋转)把偏离直线的代价传给正距两流。再对两端沿射线的位置和方向作平均，得到一条快于任意幂的必要条件。两张最终镜面是固定的。

## 结论

取[原点质量判据](../current/atom.md#结论)的自由 XY 温度列、磁归一化、局部磁二阶界和一对正距可见的磁测试。$R$ 为原观察长度，$N_R$ 是法向角流的负相关，$g_R$ 为磁轴值。设对每个固定的充分小 $s>0$，
$$
               \limsup_R (sR)^4 N_R(\lfloor sR\rfloor)\le C s .      \tag{1}
$$
只须对分离两流有[有界规范乘子的匹配](../bound/tube.md#二点输入与局域结论)，即有 (1)。

在坐标 $(x_1,x_2,x_3)$ 上取 $E=\{x_3=0\}$、$K=\{x_2=0\}$，面名也表示反射。固定任意实光滑紧支一形式 $h$，满足
$$
              dh\ne0,\qquad \operatorname{supp}h\subset
                                  \{x_2>0,\ x_3<0\}.
$$
按格距 $1/r$ 的逐键积分定义 $j_r(h)$，其中逆温始终是 $\beta_R$。写
$$
 T_r(h)=\left\langle j_r(h)j_r(Eh)j_r(Kh)j_r(KEh)\right\rangle .
$$
对每个 $0<\alpha<3/8$，存在一串 $t\downarrow0$，与 $h$ 无关，使在这串上最终有
$$
      \boxed{\qquad
          \liminf_R T_{tR}(h)\ \ge\
               \exp\!\left(c_h t^{-\alpha}\log(1/t)\right).
                 \qquad}                                           \tag{2}
$$
常数 $c_h>0$ 和起用下标可依赖 $h,\alpha$ 和输入。若磁轴值的连续极限需先取子列，则 (2) 中 $R$ 也沿该子列，具体如下。四片互离，故整数流的四点也成立，减掉三项二点配对后仍成立，允许缩小 $c_h$。全程无须重叠流窗方差的假设。

## 选长短两个长度

先取一份磁测度聚点，并取子列使对 $u>0$ 有
$$
                z_R^2g_R(\lfloor uR\rfloor)\longrightarrow g(u)>0 .
$$
这可由[磁见证的轴向换算](../current/atom.md#量词和证明)及对数凸性得到，收敛在正紧区间一致。由 (1) 及[逐键两流上界](rectangle.md#一条体对角线与两个磁场分量)，[原点质量判据 (1)](../current/atom.md#结论)的 $w_j\lesssim 2^{-j}$，故每个 $p>6$ 都有
$$
                       g(u)\lesssim_p u^{-3+1/p}\quad(0<u\le1).
$$
事实上在中心盒的半径 $u/6$ 至 $u/4$ 之间，磁二点不小于该轴值，所引判据控制这圈不计原点的质量。

选 $p>6$ 使可取
$$
              3-1/p<a<3,\qquad \alpha(a-3/2)<1/2 .
$$
取 $u_n=2^{-n}$，保留 $u_n^a g(u_n)\ge u_k^a g(u_k)$ 对全部 $k\ge n$ 成立的下标。因这串正数趋于零，保留的下标无穷多。取固定大数 $C_*=100$，置
$$
       C_* tL=u_n,\qquad L=t^{-\alpha},\qquad
       r=tR,\qquad b=g_R(\lfloor u_n R\rfloor).
$$
先固定所选 $t$ 送 $R\to\infty$。由单调性补齐 dyadic 间隙，有
$$
       \limsup_R\frac{g_R(\lfloor q r\rfloor)}b
                   \le C (L/q)^a\qquad (0<q\le C_* L).              \tag{3}
$$
常数对 $t,q$ 一致，每个固定 $t$ 可在正紧子区间上同时用。(3) 在 $q=C_*L/2$ 的界及对数凸性还给 $g_R(\lfloor q r\rfloor)\gtrsim_A b$ 于 $q\le A L$，任意固定 $A$。因此在 $Lr$ 单位，先送 $R$ 再送 $t$ 时，[直线通量 (2)](segment.md#结论)可对两端的任意互离紧集一致使用。若有反例，按可数个有理倍率对角选列，由 (1) 和 $tL\to0$ 得两流消失，其余倍率用单调性即可。

## 射线的平均

令 $d$ 在单位方向 $(-1,-2,-3)/\sqrt{14}$ 附近的一个小球面片内，$A,B$ 各自在 $[1,2]$。取固定点 $o$，以
$$
           x=o+ALd,\qquad y=o-BLd,\qquad y_s=y+s e_3               \tag{4}
$$
作两枚磁腿的位置，均以 $r$ 为单位。按[直线积分的 Fourier 检验](ray.md#指定方向附近总有一条非零的直线)，可选 $o$ 和小面片，使
$$
                  I_d=\int_{\mathbb R}h(o+v d)\cdot d\,dv\ge c>0
$$
对面片中全部方向成立，必要时把 $h$ 取负。$d,A,B$ 分别用面片和区间中的独立均匀概率，平均记为 $\operatorname{Av}$。$x,y$ 按最近格点取整，$s$ 先取 $r^{-1}\mathbb Z$。记
$$
     F_R(s)=b^{-1}\operatorname{Av}[y_s-x;(n,A_r(h))] ,
$$
用[净流出号](../current/port.md)及其未除去磁二点的方括号。将证明存在固定 $m>1$ 及 $c_0>0$，在所取 $t$ 充分小时有
$$
 \begin{aligned}
        \liminf_R F_R(0)&\ge c'>0,\\
        \limsup_R\sup_{m\le |s|\le c_0 L}|F_R(s)|
                            &\lesssim_h \sqrt t\, L^{a-3/2}.
 \end{aligned}                                                       \tag{5}
$$

### 共同镜面上的三个参数

先说明对单键作平均的上界。固定键心 $w$ 和一张坐标二平面，在该面写 $d$ 的投影极角为 $\theta$，另一参数为离开该面的仰角 $\lambda$。三个坐标都离零有余量，因此所用角图有一致有界密度。固定 $\theta$，在 $(\lambda,A,B)$ 中可带任意模不超过一的权，允许依赖 $w$。只在权的支撑上要求下列条件。

* 从 $y_s$ 到 $w$、从 $w$ 到 $x$ 的有向投影各长 $\asymp L$，夹角至多 $\pi/3$。
* 有一个在该坐标面中的单位法向 $\nu$，与 $(\lambda,A,B)$ 无关，满足
  $$
        \nu\cdot(x-w),\ \nu\cdot(y_s-w)\ge c\rho,\qquad
                  |\nu\cdot d|\le\epsilon ,
  $$
  其中 $\rho\le L$，$\epsilon>0$ 固定充分小，且 $|s|\le c_0 L$。

于是该有权平均的上界为
$$
    \limsup_R\frac{r^2}{b}\,
          |\operatorname{Av}_{\lambda,A,B}[y_s-x;n_e]|
       \ \lesssim\
           \sqrt t\,\rho^{-3/2}(L/\rho)^{a-3/2} .                   \tag{6}
$$
这里在每个固定 $t$ 和 $\rho$ 在正紧区间时可取任意上述几何的上确界，各常数只依赖固定余量及选取的面片。

为证 (6)，用[居中旋转 (5)](segment.md#只作电流居中的旋转)绕键心把 $\nu$ 转到格轴。给定 $t$ 后，固定倍率的磁比较和 $b\gtrsim_t r^{-2}$ 都成立，故旋转误差乘 $r^2/b$ 后趋零。该旋转在整个三参数平均中相同。转后每个分量都可用真实键心陪集的插值，只保留两枚磁点各自在 $c\rho/100$ 内的项，快速下降尾在相同单位趋零，系数绝对和一致有界。此处对每个分量固定一枚实际格键，相对其键心插值两端，故流键在平均中保持不动。

现在可在转后法向距键心 $c\rho/2$ 处放一张共同的格轴镜面。流端范数乘 $r^2$ 后，按 (1) 至多 $C\sqrt t\,\rho^{-3/2}$。磁端取平均后再作反射平方。复 Wick 的一项在每份表内配对，给 $O(b^2)$。另一项把第一份的 $x$ 配到第二份 $x'$ 的像，$y_s$ 配到 $\smash{y'_s}$ 的像，撇号在这里表示另一份参数。令 $z=\rho/L$，每个距离除以 $L$ 后分别至少为常数乘
$$
       z+|\lambda-\lambda'|+|A-A'|,
          \qquad z+|\lambda-\lambda'|+|B-B'| .
$$
确实都有法向余隙 $c'\rho$。切向投影中，$\theta$ 固定后 $d$ 所在圆平面的两根正交基是投影的单位方向和第三根格轴。投到 $\nu^\perp$ 后仍正交、长度有正下界，因 $|\nu\cdot d|\le\epsilon$ 及仰角不靠极点。故切向距离控制径向差与仰角差，减去 $O(\rho)$ 的插值容差即可。第二端的 $s e_3$ 在两份中相同。

由 (3)，磁范数平方除以 $b^2$ 后至多
$$
  C+C\int_0^C\!\int_0^C\!\int_0^C
                 (z+u+v)^{-a}(z+u+w')^{-a}\,du\,dv\,dw'
                \ \lesssim\ z^{3-2a}.
$$
先积 $v,w'$，再积 $u$ 即可。取平方根及反射 Cauchy 得 (6)。在 $\theta$ 上再作普通平均，或按三张坐标面和法向正负号分开，均只需固定倍数。

### 远离中心的平移

对 $m\le|s|\le c_0L$ 及 $w$ 在 $h$ 支撑的单位邻域，在第一、第三坐标面选 $\nu$。先取与 $d$ 的投影正交且 $\nu\cdot(s e_3)>0$ 的方向，故该内积 $\gtrsim |s|$。再向 $d$ 的投影倾斜小角 $\gamma |s|/L$，$\gamma>0$ 足够小且固定。这两步只用 $\theta,s$。因 $\nu\cdot d\asymp\gamma |s|/L$，取 $m$ 足够大后，
$$
              \nu\cdot(x-w),\ \nu\cdot(y_s-w)\gtrsim \gamma |s|.
$$
选 $c_0$ 充分小，投影夹角条件也成立。以 $\rho=|s|$ 用 (6)，逐键系数绝对和为 $O_h(r^2)$，即得 (5) 第二式。

### 中心的有源通量

在 $s=0$ 取 $w=o+v d+q$，$q\perp d$。考虑 $-M\le v\le L/2$、$|q|\le M+\epsilon' L$，$M$ 固定足够大，$\epsilon'>0$ 充分小。投影长度和角度条件在三张坐标面上均成立。在 $|q|\asymp\rho>0$ 的部分，选 $d$ 和 $w-o$ 的二阶子式绝对值最大的一张面。因为 $|d\times(w-o)|=|q|$，该面内与 $d$ 正交的单位法向给两端同一投影距离 $\gtrsim\rho$。按面和符号分组即可用 (6)，即使分组选取本身还读 $\lambda$。

取小的固定 $\delta>0$，以 $M$ 包住 $\operatorname{supp}h-o$ 及余量。构造紧支光滑势
$$
 \begin{aligned}
    H_d(v,q)&=\int_{-\infty}^{v}h(o+z d)\cdot d\,dz
                                   +h(o+v d)\cdot q,\\
    \xi_d(w)&=H_d(v,q)\,\chi(|q|/\ell(v))\,\psi(v/L).
 \end{aligned}
$$
截断 $\chi$ 在 $[0,1]$ 为一，在 $[2,\infty)$ 为零。$\psi$ 在 $(-\infty,1/4]$ 为一，在 $[1/2,\infty)$ 为零。光滑正函数 $\ell$ 在 $v\le M$ 为 $\delta$，在 $v\ge 2M$ 为 $\epsilon' v/4$，中间作固定光滑过渡，始终不小于 $\delta$。势在两源处都为零，故整数流对 $d\xi_d$ 的读数精确为零。此处 $d\xi_d$ 中的首个 $d$ 取微分之意。

在 $|q|\le\delta$、$|v|\le M$，有 $\nabla H_d=h(w)+O_h(\delta)$。由[逐面绝对和 (1)](../current/port.md#结论)及 $G_R(x-y)\lesssim b$，此误差的归一化贡献为 $O_h(\delta)$。其余固定有界区中，$d\xi_d-h$ 只须在 $|q|\ge\delta$ 估计，用 (6) 得 $O_{h,\delta}(\sqrt t L^{a-3/2})$。这些分区可在各键线积分内作，按键心估计时把余隙减半即可。

在 $2M\le v\le L/2$，$H_d=I_d$。对横向截断的微分，按 $v\asymp\rho$ 作二进分层。每层 $|q|\asymp\rho$，微分为 $O(1/\rho)$，所有方向用到的键都在半径 $C\rho$ 的球内。故 (6) 给每层总贡献至多
$$
           C \sqrt t\,L^{a-3/2}\rho^{2-a}.
$$
因 $a>2$ 可求和。最后微分落在 $\psi$ 上的项，在 $Lr$ 单位是一枚固定形状的光滑窗，乘 $I_d$，允许紧参数 $d$ 和趋零平移 $o/L$。按[直线通量](segment.md#结论)先送 $R$ 再送 $t$，除以实际 $G_R(x-y)$ 后，此贡献为 $-I_d+o(1)$，对全部方向和两端半径一致。线段上 $q=0$，故积分恰为从一降至零。又 $b\le G_R(x-y)\lesssim b$，取 $\delta$ 充分小，再由 $\sqrt t L^{a-3/2}\to0$ 得 (5) 第一式。

## 从实平移到四点

沿用[任意有旋窗的四张镜面](ray.md#再分三次)。固定 $B_0>10(1+\sup_{\operatorname{supp}h}|w|)$，令
$$
           S=\{x_2-x_1=3B_0\},\qquad D=\{x_3-x_1=B_0\}
$$
在 $r$ 单位取最近的整数格步截距。$x$ 在 $S$ 的负侧且比 $h$ 更深，$y_s$ 在正侧，两磁点面距都是 $\asymp L$。记
$$
  P_1(x)=\left\langle z_x\bar z_{Sx} j_r(h)j_r(Sh)\right\rangle ,
       \qquad M_R=\sup_x P_1(x)/b
$$
上确界对 (4) 中全部 $x$ 取。在 (4) 的小面片内，后续各次复制的磁点间距均 $\gtrsim L$，由 (3) 给每条 Wick 边上界 $Cb$。两步孤立流窗各由 (1) 给镜像二点上界 $Ct$。于是[反射递推](ray.md#再分三次)给
$$
                     M_R^8\le C t^6 T_{tR}(h)                      \tag{7}
$$
于每个所选 $t$ 和充分大的 $R$，常数不随 $t$ 改变。

在 $S$ 反射空间中，$F_R(s)$ 有在 $|\Im s|\le c_1L$ 上界为 $C\sqrt{M_R}$ 的全纯插值。确实 $x$ 端带窗向量的范数为 $\sqrt{P_1(x)}$，$y$ 端拿出固定比例的面距作转移，余下向量的平方范数仍至多 $Cb$。按[第三轴投影的面对角能隙](../../../ising-to-o-n/work/xy-cft/kelvin/cylinder.md#先转到面对角再转回格轴)，面对角整步转移的负对数控制第三轴主支动量绝对值。故 $e^{i r s P_3}$ 的虚位移由预留转移支付。对每个端点组合使用此式再平均，格点实平移完全相合。

固定 $t$ 取实现 (2) 左侧下极限的子列。若无穷已足，否则再取 $M_R\to M<\infty$ 和正常族聚点 $F$。由 (5) 及实格网格渐密，
$$
       |F(0)|\ge c',\qquad
       |F(s)|\le C_h\sqrt t\,L^{a-3/2}\quad
                             (m\le |s|\le c_0 L,\ s\in\mathbb R).
$$
取 $s=m\sin z$，在 $|\Re z|\le\pi/2$、$|\Im z|\le\operatorname{arcosh}(c_2 L/m)$ 的矩形使用两常数定理，$0<c_2<\min(c_0,c_1)$。两条竖边落在受控的实区间。从零看到两条横边的调和测度至多 $C_h/L$，见[正弦换元的级数](../bound/tail.md#让坏平移区间占固定的小宽度)。因 $\alpha(a-3/2)<1/2$，得
$$
                         \log(1+M)\ge c_h L\log(1/t).
$$
代入 (7) 即得 (2)。

这里只在每个固定 $t$ 先取格距极限。若假定四流在所有位置有一份分布极限，允许任意局部减除，则它在紧集上有限阶，作用于上述四个伸缩的互离窗至多按 $t$ 的负幂增长，与 (2) 矛盾。只给严格分离的**两流**时，本页尚无这样的独立四流上界。
