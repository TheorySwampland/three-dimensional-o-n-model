# 反向磁场只在一侧附加局部探针

**研究推导，待复核。** 在[完整辅助桥](../largefield/ratio.md)上，路径不触及活动点时，扣量密度的变化还含有一颗星的能量差。本页以两次不同的磁场改变，给此差的平方一个按活动点响应计的估计。累计式含有扣桥前后活动响应的比，不能直接删掉。

## 有限图

零场有限铁磁球面，整数 $N\ge2$，实际全色向量 $X_i=\sqrt{2q_i}\,s_i$，$0<q_i\le1$，单色二点 $V(i,j)$。用非负窗 $f$，$V(f,f)\le K$，$K\ge1$。实向量场的配分比记 $P(A)=\langle\exp(\sum_i A_i\cdot X_i)\rangle$。固定单位实轴 $e$，$tf$ 代表 $te f$。在当前图上取一条未归一普通桥 $\gamma:f\to f$，用 $d\mu_{ff}$ 表其测度，$q'=q-T^\gamma$，用撇号表示该余图上的量，$R_A=P'(A)/P(A)$。

取任意实向量场 $p$，记 $g_i=|p_i|$，
$$
        \sum_i\sqrt{2q_i}\,g_i\le B,\qquad b=V(f,g).
$$
$B$ 固定，$b$ 可以任意小。对每个 $t\ge1$ 有
$$
 \boxed{\quad
    \int R_{tf}\left|P'(p)-P(p)\right|^2\,d\mu_{ff}
                \le C_B b/t+C_{B,K,t} b^{3/2}.
      \quad}                                                        \tag{1}
$$
第一项的常数与 $t$ 无关。故可先沿 $b\to0$ 的图列取极限，再送 $t\to\infty$，只用 $o(b)$ 的平方费用。左边一直按 $tf$ 场倾斜。

## 带局部场的亲和度

对任意两份实向量场 $A,D$，以 $m_f(A)$ 表场下 $e\cdot X_f$ 的均值，$d_i=|A_i-D_i|$。按[磁场亲和度 (4)–(5)](../plateau/affinity.md#只跟踪一根带微分的交替路)，
$$
       |m_f(A)-m_f(D)|\le
                       \int\sqrt{R_A R_D}\,d\mu_{f,d}.               \tag{2}
$$
此处的 $R$ 改按被积的 $f\to d$ 桥。为说明向量形式，沿原证明把两份高斯张量的平移改为 $CA/\sqrt2,CD/\sqrt2$，$C$ 为逐点非负的正则化高斯核，半径可先吸收入原边和外腿。两份范数各自归一化后取同一个保持实内积的自适应泛函和收缩，起槽导数仍用 $(Cf)e/\sqrt2$。末槽是两实向量之差乘 $C/\sqrt2$，可能有整体反号，其长度至多 $(Cd)_i/\sqrt2$。以该长度上界作权，端向量范数至多一，原来的逐路收缩及剩余槽变分上界照用。无槽直项随槽数趋于无穷消失。按该文的实际时间传递即得 (2)。没有将两个场方向限制在同一内部平面。

记 $K_{i,j}(A)=\int R_A\,d\mu_{i,j}$，这是[实向量场中的标记路核](../../continuity/real-wick.md#被标记的一条路)，即使场张满全部轴也可以用。标明一根外腿所接的场端，得 $m_f(A)=\sum_i (e\cdot A_i) K_{f,i}(A)$。代入
$$
                  A=tf+p,\qquad D=-tf
$$
并用 $d\le2tf+g$，$R_D=R_{tf}$。把两份 $K_{ff}$ 移到同一侧，有
$$
 t\int(\sqrt{R_A}-\sqrt{R_{tf}})^2\,d\mu_{ff}
                   \le K_{f,g}(A)+\sqrt{K_{f,g}(A)K_{f,g}(tf)} .
$$
局部场在任何剩余图上总作用绝对值至多 $B$，故 $K_{f,g}(A)\le e^{2B}K_{f,g}(tf)$。而 $K_{f,g}(tf)\le b$，由[转动与单腿交错](../plateau/current.md#无场时的任意弱探针)。这样右侧至多 $C_B b$。

## 分开两份配分

对同一图及扣桥后的图各有
$$
        |\log P(tf+p)-\log P(tf)-\log P(p)|\le e^{2B} t\, b         \tag{3}
$$
及带撇的对应式，用 $b'=V'(f,g)$。事实上对两份场分别沿线段积分，混合导数绝对值由[实向量协方差上界](../../continuity/real-wick.md#被标记的一条路)以 $K_{f,g}(uf+vp)$ 支配。对 $0\le u\le t,0\le v\le1$，用上一节同一比较。

还需要
$$
          \int (b')^2\,d\mu_{ff}\lesssim_K b^2,\qquad
          \int R_{tf} (b')^2\,d\mu_{ff}\lesssim_{K,t,B} b^{3/2}.
                                                                    \tag{4}
$$
首式是[任意弱探针的全局二阶界](../overlap/relative.md#先不追求小量)按 $V(f,f)$ 规范后恢复单位，有零值时直接用非负性。次式用 $|b'|\le B\sqrt{V'(f,f)}$，将 $(b')^{3/2}$ 作 Hölder 的 $4/3$ 次方一侧，余下因子有四阶积分界。具体 $\int R_{tf}^8 d\mu_{ff}\le P(8tf)K_{f,f}(8tf)\lesssim_{K,t}1$，用了 Jensen 及磁配分的根乘积。$\int V'(f,f)^2d\mu_{ff}$ 可用余图四次矩及初图六次矩上控。

由于 $P(p),P'(p)$ 和 $P(tf+p)/P(tf)$ 及带撇版本都在 $[e^{-B},e^B]$，(3) 给
$$
    |P'(p)-P(p)|\lesssim_B
           \left|\sqrt{R_A/R_{tf}}-1\right|+t(b+b').
$$
平方乘 $R_{tf}$，用 (4) 和上一节的平方费用，即得 (1)。此处 $b\le B\sqrt K$。

## 邻边能量

再取度及边强有界，非零边强有固定正下界，$c_i=V(i,f)/q_i$，$h_i=V(i,f)$。设
$$
 U_i(q)=\sum_{j\sim i}J_{ij}V_q(i,j).
$$
则
$$
 \boxed{\quad
    \int R_{tf}\,|U_i(q')-U_i(q)|^2\,d\mu_{ff}
                       \le C h_i/t+C_{K,t}h_i\sqrt{c_i}.
      \quad}                                                        \tag{5}
$$
常数还可依赖 $N$ 及图的三项界。由[归一化响应的比较](duration.md#只付一份归一化响应的导数)，$V(j,f)\lesssim c_i$ 于每个邻点。故在 (1) 取
$$
           p_i=u/\sqrt{q_i},\qquad p_j=v
$$
其余为零，$u,v$ 为内部单位向量，则 $B\le2\sqrt2$，$b\lesssim c_i$。也可只取其中一点。

具体由这些配分读回二点。记 $\lambda_i=q'_i/q_i,\lambda_j=q'_j$。令 $s$ 为任意固定单位向量，积分取单位球概率，
$$
  F(x)=\int e^{\sqrt{2x}\,u\cdot s}du,\qquad
  \int u\, e^{\sqrt{2x}\,u\cdot s}du=\sqrt{2x}\,B_1(x)s.
$$
在 $[0,1]$ 上 $F'$ 和 $B_1$ 有正底且有界，$B_1$ 一阶导数有界，由幂级数即得。单点配分分别是 $F(\lambda_i),F(\lambda_j)$，按两方向作乘积积分则
$$
       \iint (u\cdot v)P'(p)\,du\,dv
       =N B_1(\lambda_i)B_1(\lambda_j)\,V_{q'}(i,j)/\sqrt{q_i}.
$$
无撇版本取 $1,q_j$。所以先分别用单点式控制两个 $B_1$ 的变化，再用双点式及 $|V_q(i,j)|\lesssim\sqrt{q_i}$，以 (1) 及积分 Cauchy 得
$$
   \int R_{tf}\frac{|V_{q'}(i,j)-V_q(i,j)|^2}{q_i}\,d\mu_{ff}
                      \lesssim c_i/t+C_{K,t} c_i^{3/2}.
$$
这就给出 (5)，邻点可以被访问。

## 在上冲段累计

使用[完整辅助桥与上冲段](../returnpath/interval.md#设置与结论)的 $\mathbb P_1$、一枚辅助桥 $\gamma$ 和主桥的入步表 $\mathcal E$。在每次入步 $e$ 当前图是 $q_e$，扣去辅助桥后是 $q'_e$，$i=I_e$，$a_e,a'_e$ 是相应的方差上冲，$Z_e=h'_e/h_e$ 是活动响应之比。要求上述度和键的界以及 $\|f\|_\infty$ 一致有界。沿此段有 $a_e\ge\delta$，$\sum_e h_e\le C_0$。再假设
$$
                     \max_{e\in\mathcal E} c_e\to0
$$
于单独主桥的概率意义。此条件在[临界宽纪录](duration.md#结论)上对整路都成立。则依 $\mathbb P_1$ 测度有
$$
 \boxed{\quad
     \sum_{e\in\mathcal E}
          \frac{|U_{I_e}(q'_e)-U_{I_e}(q_e)|^2}{Z_e}
                                     \longrightarrow0 .
       \quad}                                                       \tag{6}
$$

事实上，先限 $P_e=V_{q_e}(f,f)\le K$ 及 $c_e\le\eta$。对每个入步都按单独主桥的前缀测度取平均，给出辅助桥的条件因子为 $Z_e\,d\mu_{ff}^{q_e}$。于是按 (5)，
$$
 \int\sum_{e\in\mathcal E}
   \mathbf1_{\{P_e\le K,\ c_e\le\eta\}}
       R_{tf}(q_e,\gamma)\,
          \frac{|U_{I_e}(q'_e)-U_{I_e}(q_e)|^2}{Z_e}\,d\mathbb P_1
                  \le C_0\big(C/t+C_{K,t}\sqrt\eta\big).
$$
上式中 $R_{tf}(q_e,\gamma)=P_{q'_e}(tf)/P_{q_e}(tf)$，分子分母均指配分比。固定 $t$，按[两图同时的单根公式及全段正底](../returnpath/interval.md#全段变差与下界)，在 $\inf_e a'_e\ge\epsilon$、$\sup_e a_e\le K$ 时，除了趋零测度的例外，
$$
                 \min_{e\in\mathcal E}R_{tf}(q_e,\gamma)
                      \ge \tfrac12\min(1,\epsilon/K).
$$
先让图列趋于极限，再依次送 $\eta\downarrow0,t\uparrow\infty$，最后放开 $\epsilon,K$，用主桥边缘的总变差恢复即得 (6)。

在 $\gamma$ 未触该点时，设 $H_N$ 为[绝对时间密度](../traceaxis/active.md#普通链的绝对时间)中的函数，$S=T^\gamma$，则
$$
       q_i\partial_{q_i}\log\frac{H_N(q-S)}{H_N(q)}
                        =\tfrac N4\big(U_i(q-S)-U_i(q)\big).
$$
确实两份半径幂项相消，方向配分只对邻边求导。由[上冲段的避开性质](../returnpath/interval.md#一次入步的相遇概率)，(6) 也就控制该对数导数在所有入步处的平方和，保留权 $1/Z_e$。例如在 $\sup_e Z_e$ 紧的附加条件下，或只在 $Z_e$ 不超过固定常数的入步上，可去掉此权。尚不能由 (6) 直接控制有号导数积分的一次变差。
