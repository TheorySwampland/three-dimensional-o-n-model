# 镜像偶极的幅度标记与矩形相消

**这条矩形路线仍有限制。** 下文 (7) 只控制独立体积平均，不能直接代入两镜面对齐的余维约束 (8)。全格距非零磁极限下的分离两流正下界已有[改用触面迹的证明](visit.md)，只需一张镜面，无须跨过这一限制。这里保留带幅度标记的原格估计。

**原格推导与缺口，待复核。** 本页只用实角变量。设 $H$ 是第 $0$ 坐标的一张半整镜面，左侧为负侧，$H$ 也表示镜像。穿面的正向流取 $j_e=\beta\sin(\theta_{e^+}-\theta_{e^-})$，从左指向右。写
$$
         P_x=\sin(\theta_{Hx}-\theta_x),\qquad
         R_x=\cos(\theta_{Hx}-\theta_x)\qquad(x<H).
$$
设 $E$ 是穿面键的任一部分。对有限个 $R_z$ 的有界实函数 $F$，置
$$
             J_x(E;F)=\sum_{e\in E}\langle j_e P_x F\rangle .
$$

## 带幅度标记的正测度

有
$$
        F\ge0\quad\Longrightarrow\quad J_x(E;F)\ge0,qquad
        |J_x(E;F)|^2\le J_x(E;1) J_x(H;|F|^2).                       \tag{1}
$$
式中 $H$ 在求和槽表全缝。先在镜像对称自由盒作[同缝折叠](../../../ising-to-o-n/work/ward/lower.md#逐面绝对和)，令
$$
    U=(s_x+s_{Hx})/2,\qquad V=-J(s_{Hx}-s_x)/2.
$$
$J$ 是正九十度旋转。两向量可写成 $U=r u$，$V=\epsilon\sqrt{1-r^2}u$，$u$ 为单位圆向量，$\epsilon$ 为公平号。固定全部幅值 $r$，内部边权按 $U\cdot U'$ 和 $V\cdot V'$ 展开，过面权只读幅值。$P_x=2U_x\cdot V_x$，$R_x=2r_x^2-1$。故固定全部 $r$ 后，$j_e P_x$ 的条件积分非负。对该正测度作 Cauchy 即得 (1)。有限部分和过自由极限，整面总量按[任意荷的逐面式](../current/port.md#结论)计算。对一般连续的 $F$ 可用一致逼近，这里只用多项式。

令 $\mathscr D$ 为右半全体角相对左半的单位转动，即 $\mathscr D P_x=R_x,\ \mathscr D R_x=-P_x$。对只依赖有限个镜像差角的三角多项式 $V$，
$$
                      \sum_{e\pitchfork H}\langle j_e V\rangle
                                        =\langle\mathscr D V\rangle.     \tag{2}
$$
在有限对称盒中旋转半盒即得。全格 $0<\beta\le\beta_\chi$ 按各角色用[全格整面式 (2)](../current/port.md#全格与无穷远)即可，有限谐波逐项绝对收敛。于是
$$
   J_x(H;1)=G(x-Hx),\qquad
   J_x(H;R_y)=\langle R_xR_y-P_xP_y\rangle .                         \tag{3}
$$

## 一张面上的独立平均

取 $L\to\infty$ 为格距倒数，$g(l)$ 为磁轴值。设固定倍数上有 $g(cL)\asymp_c g(L)$，并有
$$
       \sum_{|v|_\infty\le C L} G(v)^2\lesssim_C L^3g(L)^2 .         \tag{4}
$$
例如有[磁纪录界 (5)](selection.md#只测标准柱的充分条件)，或全格距非零磁极限且维数严格小于 $3/4$。对每个固定 $c>0$ 再假定
$$
                              L^4 N(\lfloor cL\rfloor)\to0 .         \tag{5}
$$
在距 $H$ 介于 $cL,CL$ 的任意左侧盒中，取 $0\le f_z\le C L^{-3}$，支撑直径至多 $CL$，置 $F=\sum f_z R_z$。若 $x$ 到 $H$ 也在此距离范围，且与该盒相距至少 $cL$，则
$$
                          J_x(H;F^2)\le C' g(L)^3.                  \tag{6}
$$
由 (2) 对 $P_x F^2$ 微分，只产生六枚磁腿的普通矩。每组位置为 $x,Hx,z,Hz,w,Hw$。用逐色 Wick，短配对只可能是 $z,w$ 和 $Hz,Hw$，其余均至多 $C g(L)$。故上界为 $C g(L)(G(z-w)+g(L))^2$，由 (4) 求和即得。任意符号系数可同样处理。

在横向坐标中取
$$
          E=\{e\pitchfork H:|e_\perp-x_\perp|_\infty\ge c' L\},
                 \qquad c'>0 .
$$
则
$$
                       J_x(E;1)=o(g(L)),\qquad J_x(E;F)=o(g(L)^2).
                                                                         \tag{7}
$$
为见第一式，取沿法向只在 $H$ 与另一张远离两端的后侧面跳跃的矩形势，横向取光滑截断，在 $x_\perp$ 附近为一且不超过一，支在 $c'L$ 以内。后侧面及四片侧面均有同一法向的镜面把它与两源隔开，间隙 $\gtrsim L$。反射 Cauchy 逐键给 $O(g(L))\sqrt{N(\lfloor c''L\rfloor)}$，权绝对和 $O(L^2)$，由 (5) 这些项总和为 $o(g(L))$。梯度 Ward 与 (3) 得过 $H$ 的截断读数为 $G(x-Hx)+o(g(L))$。逐键非负给第一式。再用 (1)、(6) 即得第二式。估计对固定几何的任意上述磁窗权重一致，故也能在 $x$ 固定时逐个 $y$ 取绝对值后再平均。

## 矩形恒等式与尚需的转移

令 $K$ 是与 $H$ 垂直的另一半整坐标镜面。四角按
$$
                 A=x,\qquad B=Hx,\qquad C=Kx,\qquad D=HKx
$$
放置，$x$ 位于两个镜面的负侧。取四点角色分别为
$$
 \begin{aligned}
    C_H&=\langle z_A z_C\bar z_B\bar z_D\rangle,\qquad
    C_K=\langle z_A z_B\bar z_C\bar z_D\rangle,\\
    C_\times&=\langle z_A z_D\bar z_B\bar z_C\rangle .
 \end{aligned}
$$
令 $E_H^+$ 为 $H$ 上处于 $K$ 正侧的过面键，$E_H^-$ 为余下的过面键。沿 $K$ 也作相同约定，$J^H,J^K$ 表示相应镜像差角的读数。则
$$
 \boxed{\quad
 C_H+C_K-C_\times=
         J_A^H(E_H^+;R_C^H)+J_C^H(E_H^-;R_A^H)
        +J_A^K(E_K^+;R_B^K)+J_B^K(E_K^-;R_A^K).
 \quad}                                                              \tag{8}
$$
事实上相对角 $\theta_B-\theta_A-\theta_D+\theta_C$ 的正弦为 $P_A^H R_C^H-P_C^H R_A^H$。把它与两个负半空间交集的出流配对，整角旋转给 $C_\times$。这一步在全格先以大盒截断，余下各远侧面的项由[反射移荷的尾](../current/port.md#全格与无穷远)送零。沿 $H$ 的负半片贡献为 $C_H$ 减右侧前两项，沿 $K$ 同理，得到 (8)。按内部 $O(2)$ 配对分解，左侧为
$$
              8\langle s_A^1 s_B^2 s_C^2 s_D^1\rangle .
$$
例如 $C_H$ 为 $4$ 倍的 $AB|CD$ 与 $AD|BC$ 两个异色配对和，另两式依次置换即可核对。

若 (7) 对这四项的**精确镜像位置**均能保留 $o(g(L)^2)$，则 (8) 将迫使轴平行矩形的交叉异色读数在极限为零，和[非零磁极限下的交叉矩形](../current/crossing.md)矛盾。目前 (7) 在 $H$ 上允许 $x,y$ 独立地作体积平均，(8) 中的 $y=Kx$ 却在给定 $x$ 后已固定。直接用 (1) 于单点 $R_{Kx}$ 会损失一个磁轴值。故 (7) 尚未闭合这一转移。
