# 相反零向旋转与光面测度的二重交换

**研究推导，待复核。** 三维自由 XY，取[任一磁聚点的应力光线积分](cluster.md)及其符号。不要求 W。除保持 $u=0$ 光面的零向旋转外，取相反的一组
$$
        e^{itN}\colon (u,v,y)\mapsto
                    (u+2ty+t^2v,v,y+tv).
$$
令 $\xi=B\Omega,\ \eta=A\Omega$，其中 $A,B$ 为右、左楔内的光滑局域制备，如[光面推进荷](boost.md)。内积对第二槽线性。给实 $f\in C_c^\infty(\mathbb R)$，先在两端光滑制备上取
$$
   F_f(\xi,\eta)=i\big(\langle N\xi,P_f\eta\rangle
                                    -\langle P_f\xi,N\eta\rangle\big).
$$

## 结论

对 $g\ge0$ 光滑紧支或 $g(y)=y^2$，置 $U_s=e^{-isP_g}$。则对 $s\ge0$，
$$
 \boxed{\begin{aligned}
   F_f(U_s^*\xi,\eta)-F_f(\xi,U_s\eta)
          &=s\langle\xi,P_{\mathcal B(f,g)} U_s\eta\rangle,\\
   \mathcal B(f,g)(y)&=y f'(y)g'(y)-f'(y)g(y)-f(y)g'(y).
 \end{aligned}}                                                     \tag{1}
$$
特别具有弱二重交换公式
$$
        \boxed{\quad
           i\big(F_f(\xi,P_g\eta)-F_f(P_g\xi,\eta)\big)
                         =\langle\xi,P_{\mathcal B(f,g)}\eta\rangle .
             \quad}                                                 \tag{2}
$$
(2) 对任意实光滑紧支 $g$ 也成立。$g=y^2$ 时右端的剖面恰为
$$
                             y^2 f'(y)-2y f(y).
$$
这是一维射影变换作用于向量场系数的导数。这里得到的是弱式，尚未将它积分为横向分式线性变换的酉作用。

准确地说，令
$$
           \|w\|_{\mathcal D_0}^2
                 =\|(1+p)^{7/2}w\|^2+\|\sqrt H(1+p)^3 w\|^2 .
$$
取一侧楔的 Tomita 算子 $S$。当另一端为固定光滑局域制备，$F_f$ 在这一侧按
$$
                     \|w\|_{\mathcal D_0}+\|S w\|_{\mathcal D_0}    \tag{3}
$$
连续延拓。上式 (1)–(2) 所用变动槽均取这一延拓。没有要求 $P_g\eta$ 或 $U_s\eta$ 属于 $N$ 的算子域。

## 一个带权推进读数

对 $h$ 光滑紧支，令
$$
    D_h(\xi,\eta)=-\lim_{L\to\infty}
       \int \beta(v/L)\,v h(y)
                      \langle\xi,T_{vv}(0,v,y)\eta\rangle\,dv\,dy .
$$
其中 $\beta$ 如[光线积分 (2)](cluster.md#结论)。若 $k$ 光滑且
$$
                       k'=f-y f',
$$
取任一原函数，两端最终常值，则
$$
             F_f=D_{f'}-2\,i[H,P_k] .                              \tag{4}
$$
最后一项只取弱交换，即 $i(H(\xi,P_k\eta)-H(P_k\xi,\eta))$ 乘 $-2$，$H(\cdot,\cdot)$ 表能量形式。

先证明 $D_h$ 及无 $v$ 因子的光线积分在一端满足 (3) 的连续性。在右端把 $A$ 换成任意 $D\in M(W)$，$D\Omega,D^*\Omega\in\mathcal D_0$。$v<0$ 时应力可与 $B$ 移位，读数为真空应力向量配 $B^*D\Omega$。$v>0$ 时应力可与 $D$ 移位，读数为 $B D^*\Omega$ 配真空应力向量。后一式可先从 $u<0$ 取紧支涂抹，用楔从属再以切向形式连续性收至光面。$B,B^*$ 的光滑平均使它们在 $(1+H)^{1/2}$ 图上连续。因此在 $|v|\sim R\ge1$ 的光滑二进带上，用[固定横宽的 $R^{-5/4}$ 真空界](cluster.md#小光向动量的横向平均)，含 $v$ 的式子付 $C_{B,h} R^{-1/4}$ 乘 (3)，无 $v$ 的付 $C_{B,h}R^{-5/4}$ 乘 (3)。零附近用[切向形式的能量图界](null.md#横向积分的能量改进)。这给逐带极限及连续性。左端变动时同理。

在 (3) 中，光滑局域制备对任一所述 $D\Omega$ 稠密。先用有界紧内制备强星逼近 $D$，再在 $u>0,\ v<0$ 的小平移上作固定光滑平均。后者在真空向量上从 Hilbert 空间连续到 $\mathcal D_0$，伴随亦然。紧内制备可以取 Gevrey 磁酉的有限线性组合及乘积，按需在更小的庞加莱群邻域内光滑化，保持两槽收敛。最后将平移平均送至单位。更一般的 $w,Sw$ 先在普通 Tomita 图范数中以楔内有界元逼近，再作同样的平移平均即可。这也证明无 $v$ 的积分在一端延拓后仍是 $P_h$，因为 $|P_h|\le\|h\|_\infty p$。

## 旋转后用守恒

在光滑制备上，将两端同作 $e^{-itN}$，小的实 $t$ 保持各自支撑在原楔内。对光线积分求导，外端导数仍为光滑制备，大端估计一致。先取有限截断，由协变性，对中间的 $T_{vv}$ 求导给
$$
            (2y\partial_u+v\partial_y)T_{vv}+2T_{yv}.
$$
在这一步两端制备光滑，未要求 $T_{yv}$ 是 $\mathcal D_0$ 上的光面连续形式。积分中可将 $T_{ij}$ 的矩阵元换成
$$
       \mathfrak T_{ij}
                =\langle B\Omega,[T_{ij},A]\Omega\rangle .
$$
对 $T_{vv}$ 的无权积分等式在小 $t$ 时均可如此替换。带 $v$ 的积分同样可从 $D_h$ 换到 $\mathfrak T_{vv}$，误差在整条线上是固定横宽的 $O(L^{-1/4})$ 真空项。对应的导数也可先在有限带上取，再以同一小光向动量估计或下文的因果带估计取极限。

用
$$
         \partial_u\mathfrak T_{vv}
                =-\partial_v\mathfrak T_{uv}
                                 +\tfrac12\partial_y\mathfrak T_{yv}
$$
分部，横向权得到
$$
      -v f'(y)\mathfrak T_{vv}
                         +(f(y)-y f'(y))\mathfrak T_{yv}.
$$
$v$ 的截止导数项趋零。具体由[因果带估计 (3)](trace.md#因果支撑及大负时间)及其[逐聚点版本](cluster.md#小光向动量的横向平均)， $\mathfrak T_{uv}$ 只需有界权，$\mathfrak T_{yv}$ 可容许 $O(\sqrt L)$ 的权。另有
$$
            i[H,P_k]=-\tfrac12\int k'\mathfrak T_{yv}\,dv\,dy
$$
取同一两槽。因为 $k$ 有界，可先带横向截止，再按物理平移微分及同一守恒式操作。具体在因果带上 $|y|\le C\sqrt L$，$k$ 及加截止后的导数一致有界，$\partial_u\mathfrak T_{vv}$ 的带界可和，故去横向截止与积分分部相容。常数原函数的选择无影响。合并即得 (4)。

$P_k$ 在 $p$ 有界带上保持 $H$ 形式域。由[精确速度 (1)](../action/speed.md#结论)，光向能量上界为 $b$ 时
$$
     \|H^{1/2}P_k w\|
          \le C_k\big(b\|H^{1/2}w\|+\sqrt b\|w\|\big).
$$
可对 $P_k/b$ 使用在其谱段上等于自变量的光滑紧支函数，作 Fourier 积分。按 $p$ 二幂带求和即知 (4) 右端在一槽有 (3) 的连续延拓，因而确定了所用的 $F_f$。

## 有限位移

设 $s\ge0$，由半侧包含 $U_s^*B U_s$ 在左楔、$U_s A U_s^*$ 在右楔。它们及伴随作用在真空后的 (3) 皆有限。对紧支 $g$ 用精确速度，对 $g=y^2$ 用同一公式的[抛物线版本](../action/speed.md#抛物线)与[楔内高矩](moment.md)。由[光面切向作用 (1)](cluster.md#结论)，
$$
      D_h(U_s^*\xi,\eta)-D_h(\xi,U_s\eta)
                   =-s\langle\xi,P_{gh}U_s\eta\rangle .             \tag{5}
$$
确实左边第一项等于对 $U_s T_{vv} U_s^*$ 用 $-v h$ 取矩，右槽换为 $U_s\eta$。换元使一阶权变成 $-(v+s g)h$。截止的平移在 $|v|\sim L$ 上仅多一份有界权，$g$ 在 $h$ 支撑内有界，故该误差由无 $v$ 的尾界趋零。余项按上文延拓后的光线积分读取。

另一方面，令 $C_k=i[H,P_k]$。有
$$
      C_k(U_s^*\xi,\eta)-C_k(\xi,U_s\eta)
                    =\tfrac s2\langle\xi,P_{g'k'} U_s\eta\rangle .  \tag{6}
$$
先限于 $p$ 有界带，$C_k$ 是 $H[e^{itP_k}w]$ 在零点的一阶导数。将输入换成 $e^{isP_g}w$，由相位二次项的极化，一阶导数只增加 $sP_{g'k'}/2$。对 $g=y^2$ 可用 $g_n=y^2\chi(y/n)$，导数有共同的一次增长上界。相位在 $\sqrt H,\sqrt Q$ 共同图范数的强收敛由[精确速度](../action/speed.md#抛物线)及同文 (3) 的差估计得到。原式可对两槽极化，取 $w$ 的两槽为 $\xi,U_s\eta$，去掉 $p$ 截断即得 (6)。由 (4)–(6)，$(gh+g'k')|_{h=f'}=-\mathcal B(f,g)$，证得 (1)。

## 图范数中的一次导数

说明从 (1) 到 (2) 的域问题。设 $Z=P_g,\ W_g=P_{(g')^2}/4$，对光滑制备的真空向量 $w$ 及其伴随向量均有
$$
              \frac{e^{-isZ}-1}{s}w\longrightarrow -iZw
                                       \qquad\text{在 }\mathcal D_0 .
                                                                    \tag{7}
$$
紧支情形直接用 $p$ 谱带上的指数级数及上文 $P_k$ 的界。对 $Z=Q$，先注意任意实 $P\in C_c^\infty(\mathbb R)$ 有
$$
       H[P(Q)w]=\Re\langle Hw,P(Q)^2 w\rangle
                                  +\langle w,Q\,P'(Q)^2w\rangle . \tag{8}
$$
此式可从[径向截断的局部相位](../modular/pencil.md#局部相位的精确系数)得到，也可直接证明。把 $P$ 写为实轴 Fourier 积分。$H(e^{itQ}w,e^{it'Q}w)$ 同时平移两参数的二阶导数等于
$2\langle w,Q e^{i(t'-t)Q}w\rangle$，因为相位二次式对两槽极化，第一、第二槽的平移差不变。故在该 Fourier 核上对两槽各乘 $P(Q)$ 再减去一端乘 $P(Q)^2$ 的对称平均，等于施以两份除差，作用于支在相同谱点的二重交换子。具体地，在 $Q$ 的两谱变量 $x,x'$ 中，被乘子是 $-(P(x)-P(x'))^2/2$，原核乘 $-(x-x')^2/2$ 正是 $Q$ 的对角形式。用
$$
     \frac{P(x)-P(x')}{x-x'}=\int_0^1
                           P'((1-r)x+rx')\,dr
$$
解释商，导数有界，所乘的是温和分布。$H$ 形式图中的 Fourier 积分由相位一次增长上界控制。$w\in\operatorname{Dom}H$ 给 (8) 的第一项。

取 $P(x)$ 分别为 $(\cos(sx)-1)/s$ 和 $\sin(sx)/s$，先作远端光滑截断。各函数绝对值至多 $C|x|$，导数绝对值有共同常数。对两个截断及参数的差应用 (8)，用 $Q^2w\in\mathcal H$ 及谱定理，按 $H^{1/2}$ 图范数收敛到相应的零和 $Qw$。将 $w$ 换成 $(1+p)^3 w$ 也可这样做，因整数平移微分仍是同类制备，$\|(1+p)^{7/2}\cdot\|$ 那一项直接用高矩与谱定理。这证明 (7)。

Tomita 图的另一槽对 $U_s A U_s^*$ 只须把 $A$ 换成 $A^*$，左楔同理。差商因而在 (3) 中收敛；特别 $S(P_g\eta)=-P_g S\eta$，负号来自反线性。将 (1) 在 $s=0+$ 微分即得 (2)。任意实光滑紧支 $g$ 可由两个非负者相减。式 (2) 只在所述图延拓意义下成立，不声称四个未闭算子单项都可分别相乘。
