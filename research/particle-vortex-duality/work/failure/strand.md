# 交错荷在一条原能量窄带上的检验

**研究推导，待复核。** 仍用[方涡阵列](fold.md)的真实 $g(h)=G(t,h e_0)$ 和可微点或任一单侧连续真空。这里 $e_0$ 是时间方向。以下读的是**每个观察胞都反号**的时间零磁通，不是[两半平顶](../dopant/stripe.md)中只在宏观中面换号的剖面。取原时间生成元 $H\ge0$，$K_R=RH$ 为观察单位能量，$Q_R(f)=Q(f(\cdot/R))$ 用时间零的真磁通。没有选频压强上界的假设。

## 静态阵列

在 $D=(-1/2,1/2)^2$ 取实 $f\in C_c^\infty(D)$，在两坐标上分别偶，$\int f=1$。设
$$
 \begin{aligned}
   f_n(x)&=\sum_{i_1,i_2=0}^{n-1}(-1)^{i_1+i_2}
                                        f(x-(i_1,i_2)),\\
   A_{R,n}&=Q_R(f_n),\qquad
   V_f(\tau,x)=e_0\mathbf1_{(0,1)}(\tau)f(x),\\
   B_R(s;f)&= C_R(sV_f;(0,1)\times D).
 \end{aligned}
$$
$C_R$ 为[真空反射阵列的每胞对数矩](fold.md#任意长方体胞)。$n$ 沿正二幂取值。令 $\mathcal V$ 可取真空磁通反射子空间，也可取所有带荷扇区直和，投影 $P_E=\mathbf1_{[0,E]}(K_R)$。有
$$
 \boxed{\begin{aligned}
        R^3g(s/R)&\le B_R(s;f)\\
        &=\lim_{n\to\infty} n^{-2}
                    \sup_{\psi\in\mathcal V,\ \|\psi\|=1}
                                (\psi,(sA_{R,n}-K_R)\psi)\\
        &=\sup_{E>0}\{ |s|\,b_R(E;f)-E\},\\
    b_R(E;f)&=\limsup_{n\to\infty} n^{-2}
               \|P_{En^2} A_{R,n}P_{En^2}\|_{\mathcal V}.
 \end{aligned}}                                                     \tag{1}
$$
中行在有限能量型域取值，最后一行的反号对称可由荷共轭实现。若 $B_R(\cdot;f)$ 在 $s>0$ 可微，令
$$
                b=B_R'(s;f),\qquad e=sb-B_R(s;f)\ge0 .
$$
存在 $\varepsilon_n\downarrow0$ 及单位向量 $\zeta_n\in\mathcal V$，使
$$
 \boxed{\quad
     \zeta_n=\mathbf1_{\{|K_R/n^2-e|\le\varepsilon_n\}}\zeta_n,
               \qquad
                \|(A_{R,n}/n^2-b)\zeta_n\|\longrightarrow0 .
       \quad}                                                      \tag{2}
$$
所以只需原能量窄带和交错荷的**线性测量**，无须控制指数向量在整片能带内的一切分量。这里先固定 $R$，$n$ 可任意大，未限制 $n$ 关于 $R$ 的增长速度。

### 两个反射方向

时间反射保持 $V_f$，任一次空间反射则换号，故固定横向 $n\times n$ 个胞后，沿时间将阵列加长，得到[真空静态长板](../match/plane.md#没有平台时的反向)
$$
       p_R(sf_n)=
          \lim_{T\to\infty}T^{-1}\log E e^{s Z_R(e_0\mathbf1_{(0,T)} f_n)}.
$$
固定 $R$ 的 Maxwell 界容许指示窗。这份 $p_R(sf_n)$ 不超过真空子空间上 $s A_{R,n}-K_R$ 的谱顶。这里仅使用所引证明最后的生成元公式，那个公式无需平台条件。时间长度取二幂已足够，由逐方向加倍单调，
$$
            \lim_{n\to\infty}n^{-2}p_R(sf_n)=B_R(s;f).
$$
反过来，取最右侧空间胞壁的镜面。$f_n$ 严格支在一侧，反号镜射后正好得到 $2n\times n$ 个交错胞。于是由[全部整数扇区的一张横镜 (5)](../match/plane.md#一张镜面保住系数)，在整个能量型域有
$$
                s A_{R,n}-K_R\le n^2 B_R(s;f).                    \tag{3}
$$
以上两式及[胞均值下界 (1)](fold.md#任意长方体胞)证明 (1) 前两行。对 (3) 用 $P_{En^2}$，得最后一项的上界。$n$ 不随 $T$ 的极限同步改变。

### 切一条原能带

先固定 $s>0$。按[时间零磁通的型域界](../lattice/form.md#任意有限能量向量)，$sA_{R,n}-K_R$ 在 $\operatorname{Dom}K_R$ 上自伴且有上界。取单位向量 $\psi_n$ 在谱顶以下一宽度内，则
$$
    \|(s A_{R,n}-K_R-n^2 B_R(s;f))\psi_n\|=o(n^2),\qquad
    \limsup n^{-2}(\psi_n,K_R\psi_n)
                            \le B_R(2s;f)-2B_R(s;f).
                                                                    \tag{4}
$$
第二式对 $2s$ 用 (3)。对任意固定 $\phi\in C_c^\infty(\mathbb R)$，有
$$
           \|[A_{R,n},\phi(K_R/n^2)]\|
                                  \le C_{\phi,f}\sqrt R .          \tag{5}
$$
确实由[板闭性 (10) 及一次导数 (3)](../lattice/sector.md#同列完备化)，对实光滑 $h$ 有
$$
               \|[Q_R(h),e^{-u K_R}]\|
                          \le C_e\sqrt{R u}\,\|\nabla h\|_2 .
$$
也可从[时间零酉的二阶差商](../lattice/form.md#通量窗的平方分割)直接得到。对 $e^{-izQ_R(h)}e^{-uK_R}e^{izQ_R(h)}$ 的任一单位向量矩阵元，实轴有界，二阶导数以分布计模至多 $C_e R u\|\nabla h\|_2^2$，沿实轴平移保持该界。对称差商取步长 $(R u\|\nabla h\|_2^2)^{-1/2}$ 控制一阶导数，用定义域向量先求交换子即可。梯度零时直接成立。取 $u=n^{-2}$，$\|\nabla f_n\|_2=n\|\nabla f\|_2$。在 $[0,1]$ 上以光滑函数 $G(x)=\phi(-\log x)$ 表示所需演算，近零恒为零，可做光滑紧支延拓。对 $G$ 用 Fourier 演算及有界算子指数的交换子积分，只付 $\int |t\widehat G(t)|dt$，证明 (5)。

因此把 $\psi_n$ 换成 $\phi(K_R/n^2)\psi_n$，(4) 第一式仍成立，允许不归一。若 $s$ 为可微点，在此向量上用 (3) 的左右差商，得
$$
 \begin{aligned}
   &\big\langle\phi\psi_n,
               (A_{R,n}/n^2-b)\phi\psi_n\big\rangle\to0,\\
   &\big\langle\phi\psi_n,
               (K_R/n^2-e)\phi\psi_n\big\rangle\to0 .
 \end{aligned}
$$
$\phi$ 简记相应演算。(4) 给 $K_R/n^2$ 的概率谱紧，各极限只能支在 $e$。对每个固定宽度取相应光滑谱内切口，取足够缓慢收缩的对角序列，归一化仍满足 (4) 第一式。于是得 (2)，而 (1) 第三行在 $s$ 处只需 $E\downarrow e$。该行右侧是有限凸偶函数，因 (3) 局部有界。由稠密的可微点即得所有 $s$。上述论证可直接在真空磁通子空间取向量，时间零酉和法向静态板在该空间按[真空长板](../match/plane.md#没有平台时的反向)作用。

## 一条固定面积能带

在[可细分的正模板](record.md#一枚可缩小的模板)中改用二维密度 $\rho\ge0$，径向、积分一、支在半径 $1/8$ 内，用相同无穷卷积取 $f$，此时 $f=\rho*f_{1/q}$ 及 $f_a=a^{-2}f(\cdot/a)$。取 $q$ 足够大，则
$$
                       B_R(2s;f)\le q^3 B_{R/q}(s;f).              \tag{6}
$$
仍是按步长 $1/q$ 的均匀二维网格偏置作 Jensen。阵列在时间上为常量，时间区间也切成 $q$ 份，各小胞用 $R/q$ 读时振幅上限为 $2s\|\rho\|_\infty/q\le s$。在小胞中虽然只沿空间卷积，时间上恰为原指示窗。每枚原胞至多付 $q^3$ 份，符号任意，由全空间棋盘即得。

若 $g(h)/h^3$ 在零点无界，以 (1)、(6) 取[首次增压的共同长度上限](record.md#在增压首次可见时选剂量)，有 $R\to\infty,\ s\downarrow0$ 使
$$
         B_R(s;f)\ge3/4,\qquad B_R(2s;f)\le q^3 .
$$
对 $s<s'<3s/2$ 选可微点，$b=B'_R(s';f)\ge 1/(2s)$ 且 $b\le 2q^3/s$，故 $0\le e\le3 q^3$。由 (2)，
$$
  \boxed{\quad
       \limsup_{h\downarrow0} g(h)/h^3=\infty
           \quad\Longrightarrow\quad
       \limsup_{R\to\infty} b_R(4q^3;f)=\infty .
       \quad}                                                       \tag{7}
$$
在 (7) 右侧只需要真空磁通子空间，$f$ 和截面能量上界均已固定。更确切地，对每个这样的 $R$ 有 (2) 的两份窄带读数。这条证据不需要真空红外匹配。其排除需要额外的算子估计。

## 与 XY 的一次交错荷比较

给定 $c_*>0$，写 $a_*=2/(3\sqrt{3c_*})$、$\overline b(E;f)=\limsup_{R\to\infty} b_R(E;f)$。取非负的 $f$ 趋于 $D$ 的指标，保留单位积分、偶性及开胞光滑紧支，且 $\int_D f^3\to1$。若每一份这样的固定 $f$ 满足
$$
        \limsup_{E\to\infty} E^{-2/3}\overline b(E;f)
                           \le a_*^{-2/3}\|f\|_3 ,
                                                                    \tag{8}
$$
则
$$
                      \limsup_{h\downarrow0} g(h)/h^3\le c_* .
$$

这里须注意不能只按点交换 (1) 最后一行的上确界。证明在给定 $s,f$ 时另有对大 $E$ 的截断。以下可只取由[平滑模板](record.md#一枚可缩小的模板)的二维版本卷积得到的 $f$。具体先取上述固定的二维 $f_0$ 满足 (6)，再用 $f=(f_0)_{1/l}*w$，$w\ge0$ 为稍小同心方形的归一化指标，$l$ 足够大。要求 (8) 在这些 $f$ 及 $f_0$ 上成立。由后者及 $b_R(E;f_0)$ 的单调性，(7) 右侧不成立。该证明给每个固定 $s$ 有 $\sup_R B_R(s;f_0)<\infty$，因为若所有正剂量均无界，仍可取同一列记录，反之只须迭代 (6)。再按二维网格偏置和时间等分，有
$$
                   B_R(s;f)\le
                 l^3 B_{R/l}(s\|w\|_\infty/l;f_0) .
$$
所以每一份固定的 $s,f$ 的压强也一致有界。一般已知此上界时可不用这项几何选择。

现在由 (3) 在 $2s$ 的界，$s b_R(E;f)-E\le(\sup_R B_R(2s;f)-E)/2$，故固定 $s>0$ 时 (1) 的能量上确界可截在共同的有限区间。将区间分成宽度 $\varepsilon$ 的格，在每格的右端估计 $b_R$，线性项只损失 $\varepsilon$。先送 $R\to\infty$ 及 $\varepsilon\downarrow0$，得
$$
   s^3\limsup_{h\downarrow0} g(h)/h^3
                   \le\sup_{E>0}\{s\overline b(E;f)-E\}.
$$
按 (8) 在大能量段优化，小能量段只付 $O_f(s)$，便得左边的系数至多为 $c_*\int f^3$。送 $f$ 到指标即可。

### 为何 (8) 是自旋侧的上界

在[临界 XY 一步切线](../match/spin.md#法向一步)的假设下，$Q_{\rm X}(f)$ 按时间零型压缩到有限能带。记 $b_{\rm X}(E;f)$ 为 (1) 的最后一行改用该型和自旋侧能量。则
$$
          \limsup_{E\to\infty} E^{-2/3} b_{\rm X}(E;f)
                             \le a_*^{-2/3}\|f\|_3 .               \tag{9}
$$
具体地，将[格上一次切线至连续式 (4)](../match/spin.md#取连续极限)用于 $f_n(\cdot/W)$。每份有限的 $n,W$ 可以先送格距。该页的 $o_W(1)$ 在除以 $n^2$ 后对 $n$ 一致。为见此，沿原格先用一步凸性，横镜可取最右胞壁。两带中留白相对于 $W$ 有共同正下界。按[任意长方形的一分量估计 (4)](../insertion/vector.md#可放大到任意长方形阵列的一分量界)的分块，一致性只需 $f_n$ 的固定两阶导数上界及外盒面积上界 $C n^2$。时间是静态的，端部按先送柱长消失，见[静态两带 (3)](../match/spin.md#法向一步)。因此在全部有限能量向量上，
$$
          \pm Q_{\rm X}(f_n(\cdot/W))-H_{\rm X}
                    \le W^2 n^2 \left(c_*\int |f|^3+o_W(1)\right).
$$
将能量和荷按共形伸缩变回 $f_n$ 的单位，$Q_{\rm X}$ 没有额外伸缩因子，能量变为 $H_{\rm X}/W$。乘 $W$ 得
$$
           W b_{\rm X}(E;f)
                   \le E+W^3\big(c_*\int |f|^3+o_W(1)\big).
$$
取 $W=(E/(2c_*\int |f|^3))^{1/3}$，证明 (9)。即使固定的欧氏窗实压强已匹配，仍未将 (9) 传回 (8)。这里检验的是广阔平面上的压缩算子范数，单个时空窗的真空矩阵元没有提供该范数的上极限。
