# 把一条弱臂的读数精确调为零

**研究推导，待复核。** 取[双弱端放大](zoom.md)的零场三维最近邻球面、固定有限整数 $N\ge3$、偶周期磁化率端点及该温度偶周期热力学极限。假设 W，沿 $3/2<\rho<2$ 的内端宽纪录取所引共同子列。下面不要求两臂质量与单臂质量的乘积可比，也不要求[直连桥二访趋零](zoom.md#结论)。

## 单臂与双臂

取积分为一的非负光滑内窗 $f$，内紧区 $E$ 距其支撑有正距。写 $b=b_r,\ g=g_r,\ p_i=V(i,f)/\sqrt g$。用精确格点单位
$$
    \lambda=V(w,f),\quad \lambda'=V(w',f),\quad
       m=\langle z_w z_{w'}\bar z_f^2\rangle/2,\qquad z=s^1+\mathrm i s^2 .
$$
与放大所用单位的比值趋一。$w,w'$ 是两枚格点，允许相同。对 $i$ 在 $E$ 内置
$$
\begin{aligned}
 h_i&=\frac{V(w,i)}{\lambda\sqrt g},&
 B_i&=\frac{\langle z_w z_f\bar z_i^2\rangle}{\lambda b p_i},\\
 a_i&=\frac{\langle z_w z_{w'}\bar z_i\bar z_f\rangle}{m\sqrt g},&
 A_i&=\frac{\langle z_w z_{w'}\bar z_i^2\rangle}{m b},\\
 C_i&=\frac{\langle z_w z_{w'}\bar z_i^2 |z_f|^2\rangle/(m b)
                                 -A_i V(f,f)}{p_i}.
\end{aligned}
$$
这些量一致有界，前两行还有统一正下界，由[一枚格点](direct.md#一枚格点上的统一界)及[单点弱腿比较](../twoplane/weak.md#第二端放到固定倍数的大胞)。$C_i=A_i d_i+o(1)$，其中 $d_i$ 为[两臂一访的系数](../blocktilt/rank.md#结论)。记 $\alpha$ 为[磁链](../tensor/apply.md#结论)的一访系数。则
$$
       \boxed{\qquad C_i\ \ge\ B_i+\frac{\alpha A_i}{B_i}-o(1).
                 \qquad}                                           \tag{1}
$$
误差在 $E$ 一致，亦可另用 $w'$ 读右边的 $B_i$。更精确地，格点按 $r^{-3}$ 倍计数，在趋于满测度的部分取任何聚点，略下标 $i$，有
$$
\boxed{\begin{gathered}
       B\ge\alpha h,\qquad a\ge h,\\
       \big(hC-A-aB\big)^2
                 \ \le\ 4 A (a-h)(B-\alpha h).
\end{gathered}}                                                     \tag{2}
$$
满测度部分可以为 $w,w'$ 同时选取。例如当一条弱臂只有端点下界 $B=\alpha h$ 时，(2) 迫使 $h C=A+\alpha h a$。这些结论在取格距极限后依旧使用**一处真点**。

## 四个读数的前导系数

在有限图比较。用 $I\subset\{1,2\}$ 表外腿编号，$w_1=w,w_2=w'$，$W_I$ 依次取 $1,\lambda,\lambda',m$。对实数 $\gamma,\theta$，先限 $\theta\ge0$，置
$$
 Z=\left\langle
     (1+\mathrm i\gamma\bar z_i/\sqrt g+\theta\bar z_i^2/b)
          \exp\left\{\mathrm i t\bar z_f+\mathrm i s z_f
                       +\mathrm i\sum_j v_j z_{w_j}\right\}
       \right\rangle,\qquad
 Z_I=\left.\partial_{v_I}Z\right|_{v=0}.
$$
此为实稳定整函数。确实用[实锥逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，在独立的 $\mathrm i\bar z_i$ 变量上施行
$1+(\gamma/\sqrt g)\partial-(\theta/b)\partial^2$，可分成两个实一阶因子，见[两份 Rayleigh 约束](../overlap/marker.md#两份-rayleigh-约束)。共轭和全体自旋反号不影响该论证。

取 $t\ne0$，记 $x=t s p_i$。在任一格点列上可取聚点，使在固定参数下（一次腿项稍后说明）
$$
 \frac{e^{tsV(f,f)}}{(-t)^{|I|} W_I}Z_I
       \ \longrightarrow\
       1+\frac{\gamma}{t}(u_I-x)
              +\frac{\theta}{t^2}(-H_I+L_I x-J_I x^2).
                                                                    \tag{3}
$$
此处 $x$ 用极限值，$p_i$ 有正底，可按需任取 $x$。无插入项由[真实质量的同窗式](rare.md#先保留两枚弱腿再付普通窗)或同号交错得到。二荷项直接按[三项式 (3)](../overlap/marker.md#一枚二荷至多留下三项)逐个 $I$ 取极限。该处推导三项式时只需分子用自己的单位有界。分母改为 $W_I b$，最低三项有界见[格点界 (2)–(3)](direct.md#一枚格点上的统一界)，单外腿时抽取两枚 $-i$ 的伙伴，含外腿用 $B_i$，不含则用 $\langle z_f^2\bar z_i^2\rangle\lesssim b$，余下外腿付 $\lambda$ 或 $\lambda'$。整函数收敛包括 $s$ 导数。暂记
$$
   H_\varnothing=H_1=H_2=0,\quad H_{12}=A,\quad
   L_\varnothing=0,\quad L_1=B,\quad L_{12}=C,\quad J_\varnothing=\alpha .
$$
最后一个系数来自 $\langle z_f^2\bar z_i^2\rangle/(2b p_i^2)\to\alpha$，对位置一致。

事实上 $J_I=\alpha$ 对每个 $I$ 成立。先取 $\gamma=0$，用 $s$ 与 $v_j$ 的 Rayleigh 不等式，$j\notin I$，
$$
                    Z_I\partial_s Z_{I+j}-Z_{I+j}\partial_s Z_I\le0 .
$$
除去公共指数及 $W_I W_{I+j}$，代入 (3)。在 $\theta=0$ 取等，右导数给
$$
              L_{I+j}-L_I-2x(J_{I+j}-J_I)\ge0 .
$$
这里用 $(-t)^{2|I|+1}p_i/t<0$。放开 $x$ 得结论，且 $C\ge B$。与[活动腿的时间相加](../overlap/marker.md#两份-rayleigh-约束)不同，未对两个 $v$ 的不等式在零剂量直接求导。

一次腿项只在 (2) 用到。$u_\varnothing=0$。在 $r^{-3}$ 倍计数下舍去总量趋零的格点后，$u_1=h,\ u_{12}=a$，$u_2$ 对应 $w'$。双外腿按[逐格读一次导数 (5)](direct.md#子窗逐格读一次导数)。单外腿同样先将 $\bar z_i/\sqrt g$ 用任意 $[0,1]$ 格点权乘 $r^{-3}$ 求和，所得内窗记 $l$。沿 $V(w,l)/\lambda,V(f,l)$ 收敛的子列，单外腿除 $\lambda$ 后只有一次项乘高斯指数。确实 $l$ 受固定光滑窗支配，同窗亏损控制所有内配对，单外腿源的固定次数界及交错照[同窗式 (5)](rare.md#先保留两枚弱腿再付普通窗)。在 $\mathrm i\bar z_l$ 上求导，恰给 $-V(w,l)/\lambda+tsV(f,l)$ 乘公共指数。按系数误差的符号取权即得一次均值误差，整函数尾部由逐对抽取以固定正实场支配。可先在逐系数误差同时趋零的格点列上使用，再由可数对角选择得到所述满测度部分。

## 先调零再比较

两个外腿的 Rayleigh 给 $Z_\varnothing Z_{12}\le Z_1 Z_2$。在**每一张图**上选 $\theta,\gamma$ 使 $Z_1=0$，则 $Z_\varnothing Z_{12}\le0$，可以分别按 $1,m$ 除。这一步若将 $Z_1$ 换成 $o(\lambda)$，则不能排除 $\lambda\lambda'/m$ 发散引起的误差。

先取 $t=1,\gamma=0$ 及 $x>B/\alpha$。因 (3) 对 $\theta$ 仿射且斜率趋于负数，有限图有正根 $\theta\to1/(\alpha x^2-B x)$。在此根 $Z_\varnothing$ 的极限严格负，故
$$
               1+\frac{-A+C x-\alpha x^2}{\alpha x^2-B x}\ge0 .
$$
送 $x\downarrow B/\alpha$，得 (1)，没有用一次腿的格点平均。

再取有全部一次腿极限的格点列，$B\ge\alpha h$ 由单点弱腿比较。固定 $\theta\ge0,\ x\ne h$，仍取 $t=1$，改调 $\gamma$。有限图精确根趋于
$$
       \gamma=\frac{\theta(\alpha x^2-B x)-1}{h-x}.
$$
零外腿式右侧为 $(h+\theta(B-\alpha h)x^2)/(h-x)$，分子严格正。两外腿式减去已为零的单外腿式后，得到
$$
   -(a-h)+\theta\left\{
       (a-h)(\alpha x^2-B x)+(h-x)((C-B)x-A)\right\}\le0 .
$$
先取 $\theta=0$，再令 $\theta\to\infty$。故 $a\ge h$，且花括号中的二次式在整条实轴非正。取判别式就是 (2)。

这两次调零只需有限图等式和固定数目的系数极限。格距前每张有限图可取到所用原温度热力学极限任意精度，根的存在由仿射斜率保证。故 (1)–(2) 保留原来的极限次序。

## 上端取等的限制

例如在满足 $a=2,\ h=1$ 的格点聚点，(2) 变成
$$
                |C-A-2B|\le2\sqrt{A(B-\alpha)} .
$$
在任一格点聚点，即使只用 (1)，若 $C\le4\alpha$ 且 $d\le1$，则必有
$$
             C=A=4\alpha,\qquad d=1,\qquad
                         B=B'=2\alpha .
$$
因为 $C\ge2\sqrt{\alpha A}\ge2\sqrt{\alpha C}$，$C>0$，两次用 (1) 都须取等。这里未假定能把两臂的时间相加分解成两份单臂时间。也没有证明这两个上界。
