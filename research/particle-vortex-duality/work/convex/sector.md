# 单极与实源插入对遍历分量的权重

**研究推导，待复核。** 沿用[外荷远处的遍历分量](tail.md)。$P=\int P_\alpha\,d\lambda$ 是可能在真折点的任一周期真空，$B(q)=\int B_\alpha(q)\,d\lambda$ 是同一份相标记下的带荷正测度。$B_\alpha(q)$ 已用完整 Coulomb 能和磁行列式补偿，尚未除以自身总质量。$P_\pm,B_\pm(q)$ 为[单侧律](../current/unique.md#结论)。以下各式可先对任意固定有界整数荷表 $q$ 取共同子列和满测集，再在任一可数族上同时用。

## 分量上的两面比较

设 $f,h$ 为实光滑紧支窗，记
$$
       U(f,h)=e^{T(f)+J(h)},\qquad
       L_\alpha(q;f,h)=
               \frac{B_\alpha(q)[U(f,h)]}{P_\alpha[e^{T(f)}]} .
$$
对 $L_\pm$ 使用相同定义。则
$$
   \boxed{\qquad
            L_-(q;f,h)\ \le\ L_\alpha(q;f,h)\
                               \le\ L_+(q;f,h)
                  \quad(\lambda\text{ 几乎处处}) .
   \qquad}                                                         \tag{1}
$$
热源与磁通源均可取任意实符号，热窗不受避开各荷的限制。$q=0$ 亦适用。特别
$$
   \boxed{\quad
         R_-(q)\le B_\alpha(q)[1]\le R_+(q),\qquad
       \frac{d\,\operatorname{Law}_{B(q)/B(q)[1]}(\alpha)}
             {d\lambda}=\frac{B_\alpha(q)[1]}{B(q)[1]} .
    \quad}                                                         \tag{2}
$$
两端为与内点分量无关的确定数，在有界位置及荷总变差上一致远离零和无穷。从而端点或中间的任何相集在插荷后仍保留可比权重。若在真空与带荷测度上再加同一实局部质量变化和磁通倾斜，权重分别乘 $P_\alpha[U(f,h)]$ 与 $B_\alpha(q)[U(f,h)]$ 并归一。两者之比由 (1) 分别用于 $q,0$ 给两面界。

## 和差核中的单份整数串

先给有限格恒等式。两份独立真空的常质量有序，$t_1\ge t_0$，可带共同误差。用最细动能单位 $\mathfrak f_i$ 表真面，因此 $J_i(h)=(v,\mathfrak f_i)$ 对某一确定实表 $v$。取 $s$ 为支在物理固定立方内、$ds=q_N$ 的整数面串。记
$$
         d_s=2\pi s/g_N,\qquad
           T_\Sigma=T_1+T_0,\qquad
         S=\mathfrak f_1+\mathfrak f_0,\quad
         D=\mathfrak f_1-\mathfrak f_0 .
$$
这里用整串，不向闭面投影。令 $A(T_\Sigma,X)$ 为有界的实测试，其磁通读数支在不碰该串的外部。用每一副本拟插荷时记
$$
  D_{i,q_N}[V]=
          \mathcal R_{t_i,N}(q_N)\mathbb E_{t_i,q_N} V ,
                       \qquad D_{i,0}[V]=\mathbb E_{t_i,0} V .
$$
取 $t_i$ 的下标仅为节省记号。定义
$$
 \begin{aligned}
   \mathcal B_1^\sigma &=
     (D_{1,\sigma q_N}\otimes D_{0,0})
       [e^{T_\Sigma(f)+\sigma J_1(h)} A(T_\Sigma,S) A(T_\Sigma,D)],\\
   \mathcal B_0^\sigma &=
     (D_{1,0}\otimes D_{0,\sigma q_N})
       [e^{T_\Sigma(f)+\sigma J_0(h)} A(T_\Sigma,S) A(T_\Sigma,D)],
                      \qquad \sigma=\pm1 .
 \end{aligned}
$$
则
$$
            \mathcal B_1^++\mathcal B_1^-
                       \ \ge\ \mathcal B_0^++\mathcal B_0^- .        \tag{3}
$$
确实在[和热场正核 (6)](tail.md#每个真空分量的磁通反号)取
$$
      F(T_\Sigma,X)=A(T_\Sigma,X)\,
           e^{T_\Sigma(f)/2}
                   \sinh\big((v-d_s,X)/2\big).
$$
绝对积分有限，可先截断再放开。乘开双曲正弦，四项分别在一个副本上出现 $\exp(\sigma(v-d_s,\mathfrak f_i))$。给该份面整数加 $\sigma s$，物理真面变成 $\mathfrak f_i+\sigma d_s$，热场及 $A$ 的全部数据不动。完成平方后每一项都有同一正因子
$$
     \tfrac14\exp\left\{\tfrac12\|d_s\|^2-(v,d_s)
                          -E_{q_N}/(2c)-\mathcal D(q_N)\right\},
$$
$E_{q_N}$ 为该周期的 Coulomb 能，$c=g_N^2/(4\pi^2)$。余下正是 (3) 左边减右边。整个串的巨大高斯指数在有限格已约去。

## 在两槽读同一相

先以 $s_*>b$ 为固定的热压强可微点，作副本一。副本零为形成 $P,B$ 的原周期列。取共同周期时的质量序对所有充分大层成立，副本一在这些周期上的全部带荷极限由[任意周期的联合唯一性](../current/unique.md#结论)确定。记其真空为 $P_*$、带荷有限测度为 $B_*(q)$。

用[远处乘积平均 (4)](tail.md#在远处读取同一相)，取有限组测试 $u_j,k_j$，使 $p_*(u_j,k_j)\ne0$。令 $A$ 为下列复向量的有界连续非负函数 $\sqrt w$，
$$
       \left(
        \frac{A_L(u_j,k_j)(T_\Sigma,X)}
                      {p_*(u_j,k_j)}
        \right)_j .
$$
这里把 $X$ 先按 $J$ 的单位读出。$A_L$ 中删去与装串固定立方相交的平移。可先取离散平移的有限 Riemann 和，在 (3) 固定这些窗，先送周期再送格距，按[联合矩界](period.md#结论)传递实指数。过连续极限后再取空间积分，因窗平移连续，删去部分可按固定扩大盒切掉。同一组测试也用于没有插荷的副本。

令 $L\to\infty$。在 (3) 四项的两槽上，该向量都趋向同一份 $(p_\alpha(u_j,k_j))_j$。带荷用[外部绝对连续性 (1)](tail.md#外部绝对连续性)，两个磁通符号用[分量反号 (5)](tail.md#每个真空分量的磁通反号)。故 $A(T_\Sigma,S)A(T_\Sigma,D)$ 在每一项都给同一个 $w(\alpha)$。再把负荷项的磁通反号，它与正荷项相同。得到
$$
    B_*(q)[U(f,h)]\int w(\alpha) P_\alpha[e^{T(f)}]\,d\lambda
       \ \ge\
    P_*[e^{T(f)}]\int w(\alpha) B_\alpha(q)[U(f,h)]\,d\lambda .
$$
整条计算对任意非负有界连续 $w$ 成立。允许的 $p_\alpha$ 坐标生成不变信息，因为每个有限窗族在原点附近的 $p_*$ 不为零，而 $P_\alpha$ 在可数窗上有全指数矩，局部特征值可确定全部联合律。于是可用单调类或测度正性取任意非负有界可测 $w$。令一列可微点 $s_*\downarrow b$ 得 (1) 上界。下界改取 $s_*<b$ 作副本零，完全相同。取 $f=h=0$ 给 (2)。

## 条件矩与同时选取

同一读相方法用于[带非负热差的和权正核](../diagonal/fiber.md#任意非负和权)，只须用 $A$ 乘原来的一枚测试，不插入双曲正弦。因此 $P_\alpha$ 与两端分别有同向的两种正核，允许再作共同的任意实局部质量改变。对可数稠密窗先在同一满测集上用。特别取常函数得每个非负热窗在共同改权后的均值序，沿该方向积分有
$$
       P_+[e^{T(u)}]\le P_\alpha[e^{T(u)}]\le P_-[e^{T(u)}],
                     \qquad u\ge0 ,
$$
负号指数两端反向。任意符号用正负两部和 Cauchy。故由[真空热指数界 (4)](../guard/source.md#真空压强在整条有限层轴上的界)及 Jensen，两符号对数均值上界为 $C(\|u\|_1+\|u\|_2^2)$。将 (1) 与此界合用，另对 $P_+$ 的分母用 Jensen、对 $B_+(q)$ 用[实源界](period.md#结论)。用 (2) 除以总量后，得
$$
  \left\|T(f)+J(h)\right\|_{L^p(B_\alpha(q)/B_\alpha(q)[1])}
             \le C\sqrt p\,(\mathcal A(f)+\mathcal A(h)),
                 \qquad 1\le p<\infty .                           \tag{4}
$$
确实两个符号的实倍数 $s$ 给对数上界 $C(1+|s|A+s^2 A^2)$，$A=\mathcal A(f)+\mathcal A(h)$，再由指数尾积分。常数不依赖 $\alpha$，只用原荷表与质量的紧段上界。因而所有光滑紧支窗可从稠密子集传递，亦可按 $\mathcal A$ 范数延拓，实窗的 (1) 同时成立。
