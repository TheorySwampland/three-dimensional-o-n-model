# 双弱端与一枚真二荷之间的单对磁响应

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的偶周期热力学极限。采用[放大小盒](../frame/zoom.md#结论)的 W、二荷纪录和内窗单位，允许宽纪录指数 $\rho<2$。取 $z=s^1+\mathrm i s^2$，$V(k,h)=\langle z_k\bar z_h\rangle$，$G$ 为内尺度极限磁核，$L(h)=\int h$。对格点 $i$ 以 $y_i$ 表其内尺度位置，$k,h$ 是光滑紧支实磁窗，记
$$
 \begin{aligned}
      M(h,l)&=\tfrac12\langle z_w z_{w'}\bar z_h\bar z_l\rangle,
           & B_i&=\langle z_w z_{w'}\bar z_i^2\rangle,\\
      A_i(k,h)&=\langle z_w z_{w'}\bar z_i^2 z_k\bar z_h\rangle,
           & G_y(k)&=\int G(y-x)k(x)\,dx .
 \end{aligned}
$$
$w,w'$ 是两枚非负外腿。允许两端重合。取[真实双臂单位](../frame/rare.md#接口)，即 $M(h,l)/m\to L(h)L(l)$。**不要求** $m$ 与两份单臂质量的乘积可比。

## 结论

在放大小盒的两外点情形，对任意固定内紧盒 $I$ 存在 $d_i\in[0,C_I]$，使对每对固定 $k,h$，
$$
      \boxed{\quad
          \frac{A_i(k,h)}{B_i}
            =V(k,h)+d_i G_{y_i}(k)L(h)+o(1)
                         \qquad(y_i\in I).
         \quad}                                                     \tag{1}
$$
误差对所用格点一致。仍可用任意两枚非负外窗，只要 $B_i>0$ 且上式左侧对非负光滑内窗在 $I$ 一致有界。下文的两向不等式不需要此有界性。

$B_i/2=\int T_i\,d\mu_{ww'}$ 是一访的实际质量，故 (1) 正可按此质量积分。在放大的两外点情形，下文还给出 $d_i$ 在格点平均下的正底。仍不能把两个平滑磁窗直接换成同一个真点。

## 用一枚负二次项精确取零

先在有限零场图。设 $k,u\ge0$，$h$ 可带号，$M(h,h),M(h,u),B_i$ 均严格正，则
$$
       \boxed{\quad
       \frac{A_i(k,h)}{B_i}
           \ \ge\
       \frac{\langle z_w z_{w'} z_k\bar z_h^3\rangle}{6M(h,h)} .
        \quad}                                                      \tag{2}
$$
更一般地，将 $i,i$ 换成任意两枚非负窗也成立，只要替换后的分母为正。

写 $s=M(h,h)/B_i$。考虑
$$
       P(x,y)=
           \big\langle z_w z_{w'} (1-s\bar z_i^2)
                   \exp(-x z_k+\bar z_h+y\bar z_u)\big\rangle .
$$
这个实整函数在 $\Im x,\Im y>0$ 无零点。事实上按[平面荷的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，正荷源反号、负荷源不变后可用两组变量均在上半平面的稳定多项式。这里用到每个单项式正负总次数相同。以两次非负方向微分取出 $z_w z_{w'}$。两枚负腿各给独立变量 $a,b$，对稳定多项式 $Q$ 用
$$
                    (1-s\partial_a\partial_b)Q .
$$
说明这步的稳定性。加一枚上半平面变量 $z_*$，则 $Q+s z_* \partial_b Q$ 稳定，因为 $\partial_b Q/Q$ 的虚部非正。令新变量同时把 $a$ 换成 $a+v$、$z_*$ 换成 $-1/v$，再乘 $v$，所得多项式稳定。对 $v$ 微分并特化 $v=0$ 得到所需式，允许恒零。故此处理也适用于两枚不同的非负窗。最后特化其它未动变量及有号实平移，取复紧极限。下述一阶系数排除了恒零。

按总荷，
$$
  P(0,0)=0,\qquad P_y(0,0)=2M(h,u)>0,\qquad
  P_x(0,0)=s A_i(k,h)-\langle z_w z_{w'} z_k\bar z_h^3\rangle/6 .
$$
若 $P_x(0,0)<0$，则隐函数给出的零点支 $y(x)$ 在零点有正导数，把小的纯正虚 $x$ 送入上半平面，矛盾。这证明 (2)。

交换两端并共轭。记 $M_i(k,l)=\langle\bar z_i^2 z_k z_l\rangle/2$。对 $h,u\ge0$、$k$ 可带号、$M_i(k,k),M_i(k,u),B_i>0$，同理有
$$
       \boxed{\quad
       \frac{A_i(k,h)}{B_i}
           \ \ge\
       \frac{\langle\bar z_i^2\bar z_h z_k^3\rangle}{6M_i(k,k)} .
        \quad}                                                      \tag{3}
$$
每个固定格距上可先取热力学极限，所用实平移可随图选择。

## 两个方向都固定

给定任一格点列 $y_i\to y$，若 $L(h)>0$，则对每个 $k\ge0$，
$$
        \liminf\left(\frac{A_i(k,h)}{B_i}-V(k,h)\right)\ge0 .
                                                                    \tag{4}
$$
在 (2) 取固定非负非零 $u$，分母和 $M(h,u)$ 由[双弱端假设](../frame/rare.md#接口)严格正。分子按该页[无迹二次源 (3)](../frame/rare.md#先保留两枚弱腿再付普通窗)除以 $6m$ 后趋于 $L(h)^2 G(k,h)$。事实上取源 $x z_k+t\bar z_h$，极限带两枚固定正腿的函数是 $t^2 L(h)^2 e^{xtG(k,h)}$，读 $xt^3$ 系数即可。

同理若 $G_y(k)>0$，则 (4) 对每个 $h\ge0$ 也成立，此时用 (3)。具体地，真点有
$$
     M_i(k,l)/b_r\to\alpha G_y(k)G_y(l),\qquad
     \frac{\langle\bar z_i^2\bar z_h z_k^3\rangle}{6b_r}
                    \to \alpha G_y(k)^2 G(k,h).
$$
这两式直接由[宽纪录上的磁链](../tensor/apply.md#结论)得到，在此只含一枚二荷，与磁腿相连时取两腿核。积分可先在分离点进行，再由[逐腿权 (1)](../twoplane/envelope.md#分离多点)去掉近点。具体将真点固定平移到零，按共同大窗控制其它腿。用纪录指数 $1<\rho<2$，每枚普通腿付最近距离的 $-\rho/2$ 次幂，唯一二荷付 $-\rho$ 次幂，所有距离在内尺度一处截断。按最近邻图逐叶积分，每个二点环的总指数至多 $3\rho/2<3$，可将所有指数同时略增，得到一致可积性。真点固定时也可先把全部位置共同平移一个单位盒再作上界。由此 (4) 第二种情形成立。

对两枚外点，[一枚格点上的统一界 (2)–(3)](../frame/direct.md#一枚格点上的统一界)给 $B_i\asymp m b_r$ 及 $A_i(k,h)=O(m b_r)$，先取非负窗再用共同大窗。若只取支撑与 $I$ 分离的窗，就直接用该处的估计。允许支撑重叠时，其证明所用的 $V(i,f)\lesssim\sqrt{g_r}$ 和 $\langle z_w z_f\bar z_i^2\rangle\lesssim\lambda b_r$ 分别由[普通增长和近远三点 (1)、(3)](../twoplane/regular.md#结论)在 $i$ 附近求和得到。后一项将远尺度包络在距离 $l\le r$ 时放至 $C b_r(r/l)^\rho$，$i$ 同点项用单腿界即可。另两项含两远腿，均由[两团上界](../onset/pin.md#结论)。

记 $C_i(k,h)=A_i(k,h)/B_i-V(k,h)$。取一个支撑远离 $I$ 的固定非负非零内窗 $f$，置
$$
                    d_i=\frac{[C_i(f,f)]_+}{G_{y_i}(f)L(f)} .
$$
在所需有限维实窗空间中加入 $f$ 和有限个非负分解窗。对任何收敛子列 $C_i\to C_*$，(4) 给出 $C_*(k,h)\ge0$，一方面对 $k\ge0,\ L(h)>0$，另一方面对 $h\ge0,\ G_y(k)>0$。在第一种情形沿任意 $L$ 的核方向平移 $h$，可正可负且倍数任意，故 $C_*(k,\cdot)$ 正比于 $L$。对第二种情形同理，$C_*(\cdot,h)$ 正比于 $G_y$。线性延拓给
$$
              C_*(k,h)=\frac{C_*(f,f)}{G_y(f)L(f)}G_y(k)L(h).
$$
这正是 (1)。所选 $d_i$ 与以后要检验的窗无关。

## 一致正底

在[双弱端放大](../frame/zoom.md)的两外点情形，还有 $c_I>0$ 使
$$
          r^{-3}\#\{i:y_i\in I,\ d_i<c_I\}\longrightarrow0 .        \tag{5}
$$
事实上用[一访磁矩的对数导数 (7)](../frame/direct.md#让第三色独立增大)，取上节的 $f$，写
$$
       a_i=\frac{\langle z_w z_{w'}\bar z_i\bar z_f\rangle}
                          {m\sqrt{g_r}},\quad
       p_i=V(i,f)/\sqrt{g_r},\quad
       h_0=L(f),\qquad B'_i=B_i/(m b_r).
$$
$B'_i,a_i,p_i$ 一致有正上下界。沿该处允许取极限的格点列，设三者趋于 $B',a,p$，并令 $d_i\to d$。把第三色源取零，平衡荷数使 (7) 写为
$$
       \Re\frac{B'+Cuv+D(uv)^2}{a v+h_0^2 p\,u v^2}
                  \ge0\qquad (\Re u,\Re v>0),
       \qquad C=B'd\,p h_0.
$$
最后一式因分子是除去高斯因子后的读数，$[uv]$ 正是 $B'_i C_i(f,f)$ 的极限，$p=G_y(f)$。取 $u=v$ 为趋于正无穷的实数得 $D\ge0$。再取
$u=v=\epsilon+\mathrm i\sqrt{a/(h_0^2 p)}$，$\epsilon\downarrow0$。分母在该虚轴根的导数为 $-2a$，故
$$
                 B'-\frac{Ca}{h_0^2p}
                     +D\left(\frac a{h_0^2p}\right)^2\le0 ,
                 \qquad d\ge h_0/a .
$$
取 $c_I$ 小于 $h_0$ 除以 $a_i$ 的统一上界，即得 (5)，否则可在正体积的例外集合上抽取该处误差逐个趋零的点，得到矛盾。

## 扣掉直配后的两臂一访

取 $k,h$ 支撑和 $I$ 有正距，定义
$$
 U_i(k,h)=\int T_i^1\,d\Pi_{(w,k),(w',h)}
           +\int T_i^2\,d\Pi_{(w,h),(w',k)} .
$$
这是两臂中读**通向 $k$ 的那条**的时间。仍照各自编号读两份实际共表桥。对 $w=w'$，两项相等。由[一次标记后的磁矩 (1)](../frame/direct.md#结论)和 (1)，
$$
      r^{-3}\!\!\sum_{y_i\in I}
         \left|\,\frac{2U_i(k,h)}{B_i}
                       -d_i G_{y_i}(k)L(h)\,\right|\to0 .            \tag{6}
$$
事实上按 $z_w,z_{w'},z_k$ 分别去配两枚 $\bar z_i$ 和 $\bar z_h$，
$$
          A_i(k,h)
             = 2\int T_i V_q(k,h)\,d\mu_{ww'}+2U_i(k,h).
$$
两枚 $i$ 腿的指派有两个次序。当 $k$ 直接接 $h$ 时先将两个 $i$ 端拼回一条带时间的外桥即可，$q$ 为此桥的末表。极化所引磁矩即得 (6)。

特别在两枚内窗非负非零时，(6) 给 $\sum_{y_i\in I} U_i(k,h)\gtrsim m r^3 b_r$，只需 $I$ 有内部。若改用两个相同真点 $j$ 代替 $k,h$，则
$$
                    U_i(j,j)=\int T_i T_j\,d\mu_{ww'} .
$$
确实在 $j$ 处把外桥按时序分成两条接入臂，再在第一臂或第二臂读 $i$，两种次序相加。此式同址时仍按两个时间标号计算。**(6) 的平滑磁窗不含这份真点替换**，后者需要控制接触对角。

## 正底的常数

用 $h_0=L(f)$ 和 $a_i$ 如上。若 $\psi$ 非负光滑内支于 $I$，则
$$
           \liminf r^{-3}\sum_i\psi(y_i)d_i
                                \ge\tfrac12\int\psi .               \tag{7}
$$
确实虚轴比较还给
$r^{-3}\sum_{y_i\in I}(h_0/a_i-d_i)_+\to0$。另一方面，
$$
         r^{-3}\sum_i\psi(y_i)a_i
                       =2M(\psi,f)/m\to 2h_0\int\psi .
$$
在 $\psi$ 的概率单位下对倒数用 Jensen 即得 (7)。这里给的是以 $B_i$ 逐点归一后的系数，未在 $B_i$ 和 $d_i$ 的乘积中把 $B_i$ 预先替换成均值。
