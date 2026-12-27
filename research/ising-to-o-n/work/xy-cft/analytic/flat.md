# 满维驻定图附近的真实横向余量

**研究推导，待复核。** 用[任意短控制](control.md)及[磁柱坐标](coordinate.md)。假设基点 $Q$ 的形式漂移 $F_Q$ 恒零。特别适用于[二重磁中心](../transport/patch.md)且 $h=0$ 时唯一性失败的情形。这里 $h$ 表非磁三次正底的实对称轨道数，不指磁维数。固定[同一份满维解析磁图](../transport/sheet.md)，以下以 $p=P Y$ 为其坐标，$P$ 是前述磁图行。记 $\Theta(p)$ 为该解析图在一周期上各处读取同一张磁表所得的像。位置和单位一律由各自倍率一起改变。

## 这份图是归一场的积分图

在共同小球内
$$
          P\Theta(p)=p,\qquad
        D\Theta(p)=\mathfrak W(\Theta(p)),\qquad
                        \mathfrak D(\Theta(p))=0 .                  \tag{1}
$$
以下说明把原来的单张表控制换成整周期控制时的依据。由[全零形式式的共同代数](../transport/sheet.md#单点的等价判据)，在每个有限截断上这份图的磁点核、图切分及单位均由[同一驻定形式场](../leaf/formal.md#结论)给出，三次幺幂量纲修正矩阵为零。对每个三次标签，按[一点的读取](../leaf/formal.md#从已知一阶表读取任意一枚三次腿)，在任意外端的标量臂配对均为该标签在球心的真实形式核插入。此时外行矩阵 $U_*(v)$ 在乘过 $(L_0 e^v)^3$ 后与 $v$ 无关；三次标签的原点同构可改为 $J_{\rm c}U_*=1$。由同一两端更新或取三次留数，$T_a=U_*,L=1$ 逐阶满足[归一方程 (2)](monodromy.md#归一方程的逆)，分数外行也由同一模板的伸缩给出 $U_*$。故 $\mathcal L=1$，$w(\bar v;\Theta)$ 不随相位。这一结论只用所引[倍率可先固定的版本](../leaf/formal.md#磁表倍率可以先固定)。

对接触与远端，由[驻定弧的快速尾](../leaf/formal.md#两端的积分仍在同一张表上运算)，有限代数中实际的 $V_n$ 在相应圆周上可和。其在 $n\le0$ 补零，便是[双向逆 (2)](strip.md#独立周期表的逆)的解。于是[周期场 (5)](drive.md#正常区域与接触区域)也给原来驻定的标量插入。规范化以后只剩 $P$ 的坐标选择。每个次数可沿所有过原点的直线核对，极化后得到 (1) 的 Taylor 系数；两侧全纯，故在小球内成立。这个论证无需解析图上的一般实点为正律。

## 全阶同时只付当下的距离

取 $\eta_0>0$ 为已经做完[修正](drive.md#结论)后的固定强表权。定义
$$
      E_s(z)=Y_s(z)-\Theta(p_s+z),\qquad
         d_s=\|E_s(0)\|_{\eta_0}+|g_s(0)|+e^{-s^\beta}.
$$
$Y_s,g_s$ 分别为实际移动的整周期表和漂移。对任何预定 $m$ 及 $\eta_1>\eta_0$，
$$
 \boxed{\qquad
          \sum_{k=0}^m
                    \big(\|[E_s]_k\|_{\eta_1}+|[g_s]_k|\big)
                           \le C_{\eta_0,\eta_1,m}\,d_s .
       \qquad}                                                       \tag{2}
$$
$E_s(0)$ 可以改用原始周期表 $\mathbf T_s(0)$ 与取相应 $P$ 值的同一解析图之差，只改固定因子。因为修正至多 $C w_s$，而 $w_s\asymp |g_s(0)|+e^{-s^\beta}$。用 (1) 将[两条约束 (2)](coordinate.md#两条约束)相减，得
$$
 \begin{aligned}
         \partial E_s&\sim
           \left(\int_0^1 D\mathfrak W(\Theta+t E_s)\,dt\right)E_s
                                                        +H_s g_s,\\
         \partial g_s&\sim
           \left(\int_0^1 D\mathfrak D(\Theta+t E_s)\,dt\right)E_s
                                                        +K_s g_s .
 \end{aligned}                                                       \tag{3}
$$
这里 $\Theta$ 取 $p_s+z$。每个有限次数中乘子有共同上盖，表输入输出间可取任意固定正间距。各处 $\sim$ 的误差可先取到 $w_s^2$。把表权间距均分 $m+1$ 份，依次读 (3) 的零至 $m-1$ 次即得 (2)。特别地，不能把 $\partial^m f$ 的每个系数各付原点距离的不同幂，(2) 只用同一份实际余量。

给任一 $s,t$，$\Delta p=p_t-p_s$。由 (2) 与[高阶平移式](coordinate.md#以实际位置为原点)还有
$$
 \boxed{\begin{split}
       &\|[E_t-E_s]_k\|_{\eta_1}+|[g_t-g_s]_k|\\
       &\hspace{10mm}\le
           C_{k,N}\left(d_s |\Delta p|+|\Delta p|^N+W^N\right)
                             \qquad (k\ge0,\ N\ge2).
 \end{split}}                                                         \tag{4}
$$
所有给定次数的差都只在第一项中付一次横向余量，且只用这两端。若 $|\Delta p|\le C d_s^\gamma$，$\gamma>0$ 固定，则 $W\le C'(w_s+d_s|\Delta p|+|\Delta p|^N+e^{-t^\beta})$，用 (4) 的 $g$ 零次吸收 $W^N$ 即得。若另一端时间尾也受 $d_s$ 的正幂控制，(4) 的后两项合计可压至 $d_s$ 的任意预定次幂。

## 一份实际短段

同一段的真实柱增量串联成折线 $p_s+h$，总变差 $\rho$ 小于[共同控制半径](control.md#从实际基点开始的解析积分)的固定小数，所有时刻均用同一片。记 $\epsilon_I=\sum_{j\in I}w_j^2$，下标以各步的物理对数格长读取。由[磁柱的一阶与二阶余量](coordinate.md#以实际位置为原点)，
$$
 \begin{aligned}
    Y_{j+\ell}(0)-Y_j(0)
                   &=\mathfrak W(Y_j(0))\,\Delta p_j+O(w_j^2),\\
    g_{j+\ell}(0)-g_j(0)
                   &=\mathfrak D(Y_j(0))\,\Delta p_j+O(w_j^2),
                 \qquad\Delta p_j=p_{j+\ell}-p_j .
 \end{aligned}
$$
乘子在实际点付 $O(w_j)$，因而只产生二次费用。和[解析积分 (1)](control.md#从实际基点开始的解析积分)比较，每一条边上的 Euler 余量为 $O(|\Delta p_j|^2)$，总误差可按该处的等分表权迭代取到 $C\epsilon_I$。再以 (1) 作对照解，由初值 Lipschitz 性，在任一稍弱表权上给
$$
       \sup_{j\in I}
            \big(\|E_j(0)\|_{\eta_1}+|g_j(0)|\big)
                         \le C\big(d_s+\epsilon_I\big).             \tag{5}
$$
若段首为 $s$，有 $\sum_{j\in I}w_j\le C\rho+C\sum_{j\in I}e^{-j^\beta}$。先取 $\rho$ 充分小，再在 (5) 中以 $\epsilon_I\le\sup_I w\,\sum_I w$ 吸收，时间尾的上确界不超过起点时间尾。故 (5) 右侧可只写 $C d_s$。回到一步差式用 (3) 的零次，在再弱一点的表权中还有
$$
               \sup_{j\in I}|g_j(0)-g_s(0)|
                   \le C \rho\, d_s+C\sum_{j\in I}e^{-2j^\beta}.
$$
末式由 $w_j^2\le C(w_j|\Delta p_j|+e^{-2j^\beta})$。因此若 $d_s$ 与当下漂移相当，小段内的整份漂移方向不能快速转弯。这里仍允许 $d_s$ 远大于 $w_s$，尚未从这些上盖推出任意长晚期段的端点重合。
