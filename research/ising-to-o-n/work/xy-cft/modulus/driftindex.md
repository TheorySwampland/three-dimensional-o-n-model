# 线性漂移的维三系数

**固定共形聚点上的推导，待复核。** 取[三点递推的真实双向列](angularshift.md#真实缓增列的剩余自由度)，转到光滑表后写 $f_j=\mathcal H_T h^T_j$。用[Casimir 势 (4)](casimir.md#得到真正的势)计算 $H_j$。本页给出仿射项的一个单层判据。它只用 $h_j^T$ 本身，不在光滑表上假设有真实的一步通道。

## 物理总差上的能量读数

记 $j_\lambda^B$ 为[物理读数 (3)](label.md#从一格字母读到全部有限能带)到有限群不变部分 $\mathcal E_\lambda$ 的投影。它在 $0<\lambda\le3$ 只读标量初级，因而对每个物理平移不变，亦不受空间旋转影响。设 $Y$ 有某个 $p>1$ 的全部多项式物理层权，则
$$
           \mathcal I Y=0\quad\Longrightarrow\quad
                   j_\lambda^B Y=0\qquad(0<\lambda\le3).             \tag{1}
$$
$\mathcal I$ 的零在全部同外配对上取。维三只需[维三的根单射](detect.md)，更低层用[全部低层的根单射](../pruning/relevant.md#结论)。

证明时先作有限群平均。按[连续相位 (3)](../weakform/phase.md#一份无格点的等式)取 $N=1$，在原固定表 $W$ 上有
$$
             \partial\mathcal R A_1Y=0,\qquad
                       A_1Y=\int_{[-1/2,1/2]^3}\tau_xY\,dx .
$$
$\mathcal R$ 是给定 $W$ 的整表后预测真磁读数。由[后验层尾](label.md#后验的局部性)的截断和插值证明，$\mathcal R A_1Y$ 有任意略低于 $p$ 的有限矩及全部多项式层权。
具体地，对单层 $Y_r$，在 $C(1+r)$ 以内取整体的柱投影并用条件收缩。在外部用匹配总变差，将 $Y_r$ 截在 $e^{c n}\|Y_r\|_p$，$c>0$ 足够小，一阶误差指数小，再同 $p$ 阶上界插值。故按半径求和只损失多项式。先在有界柱上用[远字母分离](label.md#远字母分离球面能量)，再按这一连续性和有限能量变量的全部实矩逼近，得
$J_\lambda(\mathcal R A_1Y)=j_\lambda^B Y$。由[有限改写](letter.md#商上的作用)和[弱矩整格幂 (6)](moment.md#不扩大势的支撑费用)，该势每次前推后的根差仍为零。这里对 (6) 的末端两份根补法作尾部最大耦合，$L^s$ 用 Hölder 即可。逐幂比较[弱矩式 (2)](moment.md)后由低层单射得 (1)。

因此在这些物理势的像上可置
$$
         \mathfrak j_\lambda(\mathcal I Y)=j_\lambda^B Y,\qquad
         \mathfrak j_\lambda((\mathcal IY)^{t,R})
                       =e^{(\lambda-3)t}j_\lambda^B Y .             \tag{2}
$$
上标表示对两份场同时作 $x\mapsto e^t R x$。第二式来自 $S_{t,R}Y=e^{-3t}Y(\cdot^{\,t,R})$ 的初级系数。连续求和和积分在物理势的层权中进行，不假定 $\mathfrak j_\lambda$ 对更弱的总差拓扑连续。

## 伸缩导数也有局部势

以 $g_j=\int_{SO(3)}f_j^{0,R}\,dR$ 表示旋转平均。置 $\ell=\log b$，$\overline H_j$ 为 $H_j$ 的旋转平均。则
$$
     Dg_j=\mathcal I V_j,\qquad
               j_\lambda^B H_j=\lambda j_\lambda^B V_j
                                           \quad(0<\lambda\le3).    \tag{3}
$$
$V_j$ 有某个 $s>1$ 的全部多项式物理层权，时间增长服从所用列的同一上盖。

确实，[三点递推 (1)、(2)](angularshift.md#条件和物理结论)给 $g_j^{\ell,1}-g_j=\mathcal I L_j$。对旋转平均的 [Casimir 方程 (1)](casimir.md#记号和结论) 在 $[0,\ell]$ 解一次，设 $d(t)=(1-e^{-3t})/3$，即得
$$
   d(\ell) Dg_j
      =\mathcal I\left[L_j-
            \int_0^\ell d(\ell-u)S_{u,1}\overline H_j\,du\right] .
$$
取括号除以 $d(\ell)$ 为 $V_j$。特别地，无需对 $L_j$ 本身的伸缩可微性作假设。对导数在 $[0,t]$ 重新积分，有
$$
     (\mathcal I V_j)^{t,1}
        = e^{-3t}\mathcal I V_j
                +\int_0^t e^{-3(t-u)}\mathcal I S_{u,1}\overline H_j\,du .
$$
两侧取 (2)，得到
$(e^{\lambda t}-1) j_\lambda^B V_j=
\lambda^{-1}(e^{\lambda t}-1) j_\lambda^B H_j$，即 (3)。再对 $Dg_j$ 积分并取维三读数，
$$
                       j_3^B L_j=\ell j_3^B V_j .                  \tag{4}
$$

## 正负号和实际系数

设
$$
       \nu_{j+1}-\nu_j=D_z,\qquad
                  h_{j+1}-h_j=\partial U_3 z
$$
由[真实双向列 (9)](angularshift.md#真实缓增列的剩余自由度)给出。则
$$
             \boxed{\qquad j_3^B H_j=-\,\frac{3}{\log b}\,z .\qquad} \tag{5}
$$
这是固定任意一层的读数，左侧不随 $j$ 变。

记 $f^W_j=\mathcal H_W h_j$，原表[一次补读](../comparison/step.md#记号与结论)的每细位势记为 $F_j$，$\mathcal U^W$ 表给定磁场后对原表取平均。由[物理改写 (2)、(5)](../weakform/path.md#一步传递与任意倍率路径)，
$$
     f^W_{j+1}-f^W_j=\mathcal I\mathcal U^W U_3 z,\qquad
     f^W_j-(f^W_{j+1})^{\ell,1}=\mathcal I\mathcal U^W F_j .
$$
第一式的 $\mathfrak j_3$ 为 $z$。第二式的 $\mathfrak j_3$ 为零，由[真实补读的临界读数 (3)](../weakform/closure.md#真实输入和结论)，其所需有限盒根差尾由同一矩形条件提供。故
$$
           \mathfrak j_3((f^W_j)^{\ell,1}-f^W_j)=-z .
$$
[换表 (3)](../rayleigh/switch.md#同一份真磁场上的四种读数)只减去一份普通物理势的总差，其伸缩差的 $\mathfrak j_3$ 按 (2) 为零。再取旋转平均不变，得到 $j_3^B L_j=-z$，联用 (3)、(4) 即得 (5)。

由此排除实际线性对数项只须证明 (4) 的[单点和双点 Casimir 势](casimir.md#得到真正的势)在一个光滑表上的维三投影为零。该投影的消失并非由 (5) 自身给出。

## 只用一枚位置导数的等式

固定 $Z\in\mathcal E_3$，记 $\lambda(F)=\langle Z,j_3(F)\rangle$。对下式的每个局部乘积，$\lambda$ 只在磁窗紧支的有限半径处使用，后按快速层尾求和。由初级性、标量性及[有限带的生成元](../stress/radial.md#截能生成元)，有
$\lambda P_i=\lambda M_{ij}=0,\ \lambda D=3\lambda,\ \lambda C=0$。置
$$
         Y_c=\mathcal U h^T_{j,c},\qquad
             A_i=\sum_c(P_iT_c)Y_c,\qquad B=\sum_c(DT_c)Y_c ,
$$
其中 $\mathcal U$ 用光滑表。则
$$
                \lambda H_j=3\lambda B-
                            \tfrac12\sum_i\lambda K_i A_i .         \tag{6}
$$
确实[Casimir 势 (4)](casimir.md#得到真正的势)的双和就是
$\sum_c[T_c,Y_c]_C$，因为 $h^T_{j,c}$ 不读根。因此
$$
        2\lambda H_j=
             \sum_c\lambda\big[(CT_c)Y_c-T_c CY_c\big].
$$
对一般两槽 $T,Y$，将 $C$ 写成 $D^2+3D-\sum M^2-\sum_i K_iP_i$。$D^2+3D$ 的两次序差贡献
$12\lambda((DT)Y)-18\lambda(TY)$，转动部分为零。又
$$
 \begin{aligned}
       &\lambda\big[(K_iP_iT)Y-T K_iP_iY\big]\\
       &\quad=\lambda K_i((P_iT)Y)-2\lambda(T DY).
 \end{aligned}
$$
这里在 $\lambda((P_i T)K_i Y)$ 中把 $P_i$ 移到另一槽，再用 $[K_i,P_i]=2D$。对三个坐标加总，以 $\lambda(T DY)=3\lambda(TY)-\lambda((DT)Y)$ 消去所有 $\lambda(TY)$，即得 (6)。
