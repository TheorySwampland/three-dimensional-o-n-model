# 一个无三次非磁正底的聚点足以保证磁场唯一

**研究推导，待复核。** 三维最近邻铁磁 XY 在零外场的临界自由态，沿用[磁场归一化](../normalization.md)。$K$ 是[全轴的磁聚点集](../equator/global.md)。在 $Q\in K$，以 $d_\chi(Q)$ 表[非磁物理荷](../analytic/threshold.md)的正底能。

## 结论

$$
  \boxed{\qquad
        \exists Q\in K\quad\forall\chi\ne1,\quad
                  d_\chi(Q)\ne3
                \qquad\Longrightarrow\qquad W .
        \qquad}                                                     \tag{1}
$$

$W$ 为原格归一磁场的全列唯一非零极限。这里允许对称磁能量三的任意有限重数。也允许存在底能小于三的非磁荷。若这些结果成立，余下的反例必须在**每一份**磁聚点上都有非磁荷正底能恰好为三。

## 真实一步

无三次非磁正底在 $K$ 中为[开条件](../analytic/threshold.md#正底能的极限)，磁能量三的不变重数上半连续。可在这份相对开集内改取重数最小的一点 $Q$ 及重数恒定的一份相对开片。重数至多二或[中心形式漂移全零](../joining/sheet.md)时已有 (1)。以下固定[驻定参照及实际链](reference.md)所用的同一套选择。实际轴 $s=s_0+i\ell$，$\ell=\log b$。写
$$
              \epsilon_s=e^{-s^\beta},\qquad w_s=H_\nu(s)+\epsilon_s ,
                         \qquad 0<\beta<\xi/2.
$$
以下只在趋近 $Q$ 的列上给出估计，然后取小邻域及晚期。

在这一片可按[共同窗口](../rigidity/extension.md#固定端之间的-taylor-余项)逐时刻选取同一规则的 $K_s$，在每一列趋于 $Q$ 时有[实际展开](../analytic/jets.md#有限窗的选法)所需的全部余量。即使只考虑趋于 $Q$ 的列，也可按到达的实际磁律与 $Q$ 的距离、前后窗口内至 $Q$ 的最大距离选增长倍数，在不合要求的早期点补任意定义。[双向深度](../precision/depth.md)使每个固定倍数及每个固定容差在该列最终合格。修正表及其系数的对角截断按[有界系数](../analytic/germ.md#有界系数的意义)选取。这里只有每个时刻一份 $p_s$，不随比较的另一端改变。

取[短路的磁柱坐标](path.md) $\xi_s$。由[相遇 (1)](meet.md#真实移动展开与正驻定表的高阶相遇)在 $k$ 满足 $\delta(k+1)>1$ 时应用[短路比较 (2)](path.md#相遇条件)，得到
$$
        v_s:=\xi_{s+\ell}-\xi_s
              =f(\xi_s)+o(1)|f(\xi_s)|+O(w_s^2).
                                                                    \tag{2}
$$
注意 (2) 在 $\epsilon_s$ 占优时也成立。由[柱检测](../precision/speed.md#固定柱检测)及[修正后坐标的真实一步](../analytic/coordinate.md#以实际位置为原点)，再用 $\phi^{-1}$ 的稳定逆界，
$$
        |v_s|\le C w_s,\qquad
        w_s\ge2\epsilon_s\ \Longrightarrow\ |v_s|\ge c w_s .
                                                                    \tag{3}
$$
故 $|f(\xi_s)|\le C w_s$，后一种情形还有 $|f(\xi_s)|\ge c' w_s$。

## 解析配对给长度

取[同一份解析正配对](../transport/force.md#解析替代与相对配对) $G$，写 $\alpha=(G f)\cdot dx$。则 $D\alpha(0)=0$，$|d\alpha|\le C |f|$，$|f|\asymp|h|$。由[同时收缩](../isolation/weighted.md#同时收缩)，存在局部 Lipschitz 的实函数 $U$，在 $S=\{f=0\}$ 上为零，满足
$$
 \begin{split}
       \left|U(y)-U(x)-\int_{[x,y]}\alpha\right|
                   &\le C \int_{[x,y]} |x'|\,|f(x')|\,d\ell(x'),\\
                 |U(x)|&\le C|f(x)|^{1+\delta}.
 \end{split}                                                        \tag{4}
$$
为明确第一行，只须用 [Valette 定理 3.4.1 及注 3.4.4](https://guillaume-valette.u.matinf.uj.edu.pl/images/articles/subanalytic.pdf#page=102) 对 $|f|$ 取收缩 $r_t$。它是 $Ct$-Lipschitz，速度至多 $C|x|$，沿路 $|f(r_t(x))|\le C|f(x)|$。取 $U$ 为从原点沿收缩的反向至 $x$ 的一形式积分。用[运动线段的积分式 (6)](../isolation/weighted.md#同时收缩)，对小段 $[x,y]$ 的误差至多 $C |y-x| (|x|+|y-x|)(|f(x)|+|y-x|)$，等分并取极限即可。第二行可直接用[主化短路](resolve.md#在一份图内先到零层)。在该路上 $|f|\le C|f(x)|$，从 $U=0$ 开始用第一行逐段相加，长度至多 $C|f(x)|^\delta$。

令 $H(x)=\operatorname{sgn}(U(x)) |U(x)|^{\delta/(1+\delta)}$。若 $w_s\ge2\epsilon_s$，由 (2)–(4) 及 $\xi_s\to0$，
$$
     U(\xi_{s+\ell})-U(\xi_s)
                \ge f(\xi_s)^\top G(\xi_s) f(\xi_s)-o(w_s^2)
                \ge c w_s^2 .
$$
的确直线段上 $|f|\le Cw_s$，积分替换为 $\alpha(\xi_s)[v_s]$ 的误差由 $D\alpha(0)=0$ 给出。两端 $|H|\le C w_s^\delta$，从 $H$ 还原 $U$ 的逆函数在整个值区间的导数至多 $C w_s$。故这一步 $H$ 的增量至少为 $c' w_s$。当 $w_s<2\epsilon_s$ 时，两端的 $|H|$ 至多 $C\epsilon_s^\delta$。两种步合起来，在某一固定小邻域内的全部充分晚实际步上有
$$
       \boxed{\quad
            c' w_s\le H(\xi_{s+\ell})-H(\xi_s)+ C\epsilon_s^\delta ,
                 \qquad |H(\xi_s)|\le C w_s^\delta .
          \quad}                                                    \tag{5}
$$
从趋于 $Q$ 的任意列到固定邻域可用[短路比较的末段](path.md#沿同一控制比较)的反例列方法。第二端也可由这一步的始点直接得到 $Cw_s^\delta$ 上界。

## 排除首出

选取磁律趋于 $Q$ 的轴点 $a$，若有首次离开一只小开球的轴点 $b'$，则对从 $a$ 到 $b'$ 的各步求和，得
$$
        \sum_{a\le s<b'} w_s\le
              C\left(w_a^\delta+w_{b'-\ell}^\delta
                          +\sum_{s\ge a}e^{-\delta s^\beta}\right)
                               \longrightarrow0 .                  \tag{6}
$$
求和限于同一轴。这里用[平方速度可积](../equator/global.md#作用于整个尾部)和指数包络在固定长度区间可比，故 $w_s\to0$。小开球闭包在 (5) 的邻域内，报告优先区另取大一层。

沿各步积分[实际磁矩速度 (1)](../copy/speed.md#实际磁坐标)，(6) 使任一固定互离磁矩的总改变量趋零。故 $b'$ 处的任一磁聚点仍为 $Q$，与首出矛盾。也可对任意更小的球应用。由此轴上趋于 $Q$，[有界时间偏移](../equator/global.md#作用于整个尾部)补齐整个实轴，证 (1)。

同样对已留在小球内的整个尾部求和，得 $\int^\infty H_\nu(t)\,dt<\infty$，这里限于使用 (2)–(5) 的情形。上界的核心是 (2) 里没有到选定基点或到聚点集的绝对幂余项。
