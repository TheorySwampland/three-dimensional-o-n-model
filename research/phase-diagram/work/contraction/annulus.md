# 隐去一张平面时壳内振幅导数的高阶矩

研究推导，待复核。取[双面预测](projection.md)的三维最近邻铁磁原模型、零场偶周期极限和 $R,k,b,S,L,f,u=X_R/R$，固定 $N\ge3$。改为在壳内**读出 $N-2$ 个分量** $V_j$，留下 $Z,Y$ 两轴。第一根可见轴仍称 $X$。在两面读 $P_i=\sqrt{t_i}V_i+W_i$，噪声为独立的标准 $N-2$ 维高斯。记
$$
    v_i=\sqrt{t_i}P_i+\beta\sum_{j\in S:j\sim i}V_j,\qquad
    a_j=|V_j|^2,\qquad q_j=1-a_j,\qquad
    H=\mathbb E[X_f\mid\mathcal F]=H(v,a),\qquad
    A_j=\partial_{a_j}H .
$$
$\mathcal F$ 是上述记录，求导保持所有 $v_i$ 不变。单轴版本的[结论 (1)](projection.md#结论)仍成立，$D_i$ 取 $\partial_{v_i^X}H$，因为 (3) 的高斯微分改为全部偏导的平方和，仍能控制其中一根。预测只依赖所列变量的理由相同，旋转只用 $XZ$ 平面，未读二点仍用 $ZY$ 平面。

## 结论

给任意整数 $m\ge1$ 记
$$
       \nu_m=2^{-m}\sum_{\epsilon\in\{-1,1\}^m}
                    |\epsilon_1+\cdots+\epsilon_m| .
$$
若以 $j\in S$ 为心的半径 $d$ 格盒包含在 $S$ 内，$d\ge1$，则对某个只依赖 $m$ 的 $c_m>0$，
$$
   \boxed{\qquad
       \mathbb E |A_j|^m\le C_m\log^{m/2}(2+R)\,
                         d^{2m} g(\lfloor c_m d\rfloor)^{m+\nu_m}.
       \qquad}                                                      \tag{1}
$$
这里 $g(n)=G(n e_1)$ 是原图点积轴值。一次矩还允许把对数改成 $\log(2+d)$。更精确地，一次矩可用
$$
           \mathbb E |A_j|\le C\sqrt{\log(2+d)}\,g(\lfloor d/4\rfloor).
                                                                    \tag{2}
$$
例如三次矩中 $\nu_3=3/2$。对任意 $L_0>0$，存在 $\delta>0$ 使在 $X_R\le R^{1+\delta}$ 时
$$
       \Pr\left\{\max_{j:\,j+Q_{\lceil R^{1-\delta}\rceil}\subset S}
                           |A_j|>R^{-\delta}\right\}\le R^{-L_0}
                                                                    \tag{3}
$$
对所有充分大的 $R$ 成立。可先取 $m$ 使 $2\nu_m>L_0+4$，再取得充分小的 $\delta$。因为 $\nu_m\gtrsim\sqrt m$，且 $g(\lfloor c_m d\rfloor)\le C_m X_R/d^3$，在 $d=\lceil R^{1-\delta}\rceil$ 时 (1) 右端的幂次至多 $-2\nu_m+O_m(\delta)$。最后取并即可。

## 条件角图的短桥

先在充分大的偶环面上。给定**全格** $V$，剩下是零场铁磁圆周，键强 $\beta r_i r_j$，$r_i=\sqrt{q_i}$。把 $Z_i+\mathrm i Y_i$ 写成 $z_i=r_i e^{\mathrm i\theta_i}$。角图上记
$$
        C_r(P)=\langle e^{\mathrm i P\cdot\theta}\rangle_r,\qquad
        G_r(j,l)=r_j r_l C_r(j-l).
$$
电荷表中格点名代表该点的单位荷。用 $G_r^S$ 表示只保留 $S$ 诱导子图的读数。对 $l\sim j$ 且 $l\in S$，置
$$
             B_{jl}=\frac{G_r(j,l)-G_r^S(j,l)}{q_j}\ge0 .
$$
此处字母 $B$ 只表示这个差商。Ginibre 给出符号。又有
$$
      0\le B_{jl}\le q_j^{-1} P^r_{jl}(S^c),                        \tag{4}
$$
$P^r_{jl}(S^c)$ 为带端点半径的普通角图开迹从 $j$ 到 $l$ 且访问 $S^c$ 的未归一质量。证明可用[披露后的削弱](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#披露后的精确读数)，披露所有触及 $S^c$ 的普通闭迹。也可固定每条只走在 $S$ 内的开迹和其耗时，把剩余半径相对原半径的配分比在整图与 $S$ 诱导图上比较。由 Ginibre，在其余边强度较高时削弱所付出的代价增大，所以整图内这部分质量至多为 $G_r^S(j,l)$。同点内的停留和重访均用[普通链的时间密度 (4)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)。

记 $\Delta_j=\sum_{l\sim j} B_{jl}$。则
$$
     A_j=-\frac\beta2\operatorname{Cov}
                           (X_f,\Delta_j\mid\mathcal F).            \tag{5}
$$
事实上固定 $v$ 时只有未读坐标的星作用要微分，与[第一轴的导数](cycle.md#只读第一轴的壳)一样。再给出整格 $V$，$X_f$ 已确定，星的每个隐藏点积的条件均值正是 $G_r(j,l)$。减掉的 $G_r^S(j,l)$ 只依赖记录。这里没有把给定振幅的 Gibbs 律当作原模型独立抽样的副本。

## 一根长度很短的边如何支付远处的多次标记

对每个给定 $r$，$B_{jl}\le C$ 一致。因为 $C_r(j-l)$ 在 $r_j=0$ 时为零，且对 $r_j$ 的导数有度数给出的统一上界。考虑 $d$ 大于仅依赖 $m$ 的常数，选 $m$ 个以 $j$ 为心的同心厚环带 $D_1,\ldots,D_m$，都在距离 $d/4$ 至 $3d/4$ 内，每个厚度、任意两个环带间距均至少 $c_m d$。每条计入 (4) 的开迹逐个环带都要访问至少 $c_m d$ 个不同位置。对每个环带分别得
$$
       B_{jl}\le \frac{C_m r_l}{d r_j}
                   \sum_{x\in D_s} C_r(j+l-2x)
                                   \qquad(1\le s\le m).             \tag{6}
$$
确实先对单位圆周自旋取键强 $\beta r_i r_j$，保留 $r_j r_l$ 在路径外。在 $x$ 以外完成球面配对。若 $j,l$ 的两根外腿都连到 $x$，则 $x$ 处其它回线的内积均为一。把两枚平面同号腿放到 $x$ 后，积分给出原开迹访问该点的质量乘一个正常数，因 $x$ 的角度在此积分中均匀。这是[一访恒等式](../../../ising-to-o-n/work/large-charge/visitresponse.md#四枚外腿的拆点恒等式)的两端版本，对不同位置可直接按两枚外腿求和后极化。按 $x$ 求和即得 (6)。

若 $C_r(P)$ 中每个电荷都有整数值，在两份相同角图上分别用和角、差角作 Ginibre 测试，则
$$
             C_r(P)^2 C_r(Q)^2\le C_r(P+Q)C_r(P-Q).
$$
见[双角比较](../../../ising-to-o-n/work/non-gaussianity/slow/angle.md#有限图)。迭代得
$$
       \prod_{s=1}^m C_r(P_s)\le
          \prod_{\epsilon\in\{-1,1\}^m}
            C_r\left(\sum_s\epsilon_s P_s\right)^{2^{-m}}.           \tag{7}
$$
具体地，在 $m-1$ 个荷的式子右边每项都填入 $C_r(P_m)$ 后用双角比较即可。

说明平均时如何处理 $r_j^{-m}$。$P_s=j+l-2x_s$，$x_s\in D_s$。在每份 $C_r(P_s)$ 的未归一分子上，$r_j$ 至少出现一次，因为需平衡 $j$ 的一荷。分子对所有半径是非负系数级数。令 $B=\{j,l,x_1,\ldots,x_m\}$，令 $r'$ 把 $B$ 上的半径换成一，其余不变。有限多处的普通配分比一致有界，故
$$
       r_j^{-m}\prod_s C_r(P_s)\le C_m\prod_s C_{r'}(P_s).
$$
对右侧用 (7)，再用 Hölder 取振幅平均。对任一合并荷 $P=\sum_s\epsilon_s P_s$，有
$$
         \mathbb E C_{r'}(P)
              \le C_m\left\langle
               \prod_{y:P_y>0}z_y^{P_y}
                    \prod_{y:P_y<0}\bar z_y^{-P_y}
                      \right\rangle .                               \tag{8}
$$
给出升高有限个半径的理由。对 $B$ 内各处单独改变入射边强，未归一有荷分子的对数变化有统一上界。固定其它边后每条变动边的期望占用由[固定余荷的单边矩](../../../ising-to-o-n/work/switch/visit/mark.md#余荷固定时的边占用矩)控制，故从 $r_y\ge1/2$ 变到一只损失固定倍。零分子可用连续性或荷的支持处理。给定 $B$ 外振幅，$B$ 上半径全至少 $1/2$ 的概率有正底，因有限能量使其律与球面先验乘积一致可比。这个事件上每枚标签的半径也有正底，故 (8) 成立。

对于 (8) 右侧，若 $h=\sum_s\epsilon_s$，在 $j,l$ 各有 $h$ 荷，每个 $x_s$ 有 $-2\epsilon_s$ 荷。每一对异号标签都相距至少 $c_m d$，总共须配 $m+|h|$ 对。按[真空抽对](../../../ising-to-o-n/work/large-charge/labelexchange.md#多标签交换)和轴值上界，(8) 至多为
$C_m g(\lfloor c_m d\rfloor)^{m+|h|}$。有限体积时先用该周期图的相应轴值，随后送极限。连乘 (6)，有至多 $C_m d^{3m}$ 组点，再用 (7) 中的几何平均，得
$$
       \limsup_{\Lambda\uparrow\mathbb Z^3}
             \mathbb E_\Lambda\Delta_j^m
         \le C_m d^{2m}g(\lfloor c_m d\rfloor)^{m+\nu_m}.           \tag{9}
$$
这里沿偶周期送体积，保持 $R,d$ 不变。没有计算不同环带上访问事件的独立乘积。

## 一次矩与预测

另有
$$
        \limsup_\Lambda\mathbb E_\Lambda\Delta_j
                     \le C g(\lfloor d/4\rfloor).                 \tag{10}
$$
先在 (4) 中去掉 $q_j^{-1}$，只付常数。为此把固定 $r$ 的带端点半径路径写成固定边重数和配对后对路径事件求和，未归一分子中 $r_j$ 的次数至少二。对 $r_j$ 从零到一的积分，在每个 $n\ge2$ 的项上，球面先验下 $r_j^{n-2}$ 与 $r_j^n$ 的积分比一致有界。条件半径密度及角图分母的变化同样有界。这样已可对原振幅律平均。

按[两块卷积](../../../ising-to-o-n/work/non-gaussianity/traceaxis/color.md#一份公共的底层测度)，角图开迹在原振幅律下平均正是原模型的开迹。也可先在实配对中指定 $Z$ 外腿路径，所有着色求和时沿它必同为 $Z$，其余边任意。因条件角图用复点积，两种归一相差因子二。出盒路径必触及距 $j$ 为 $\lfloor d/2\rfloor$ 的六个面之一。分别用[真实预测的触面界](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)，由 Cauchy 和反射给每面代价至多 $C g(\lfloor d/4\rfloor)$。有限偶环面上同时读该面和它的对置面，给定两面后两侧独立同律，故预测二阶矩等于到反射像的二点。小 $d$ 直接用一致上界。

由非负窗的零场 Lee–Yang 比较，$X_f$ 在上述周期图上有统一次高斯尾，因方差有界。由条件 Jensen，$H$ 有相同的尾估计。用 (5)，对 $|X_f-H|$ 在 $C_m\sqrt{\log(2+d)}$ 截断，$\Delta_j\le C$，所以
$$
      \mathbb E |A_j|^m\le C_m\log^{m/2}(2+d)\,\mathbb E\Delta_j^m
                                            +C_m(2+d)^{-4m}.
$$
按 $g(d)\ge c d^{-2}$，误差可吸收。固定 $R$ 后传递局部条件量同[双面预测](projection.md#壳和体积极限)。由此 (1) 的对数也可换成 $\log(2+d)$。尚须控制 $A_j$ 与同一记录上的未读二点及第一轴坐标的乘积和，不能由内层一致小量直接丢掉整片厚壳。
