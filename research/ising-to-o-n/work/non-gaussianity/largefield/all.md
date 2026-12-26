# 弱磁腿的全阶位置平方和

**研究推导，待复核。** 沿用[一枚任意弱磁腿](remote.md#结论)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的偶周期热力学极限、W 和可积二荷纪录。$U$ 为任意非负外窗，$Y_i$ 为主盒内按协方差算子范数定标的读数，$K$ 为其单轴协方差，$Kv=v>0$，$\|v\|=1$。置 $k_i=\mathbb E U^1 Y_i^1$，$c=\|k\|_2>0$。以下先选一根外腿 $U^1$，其余坐标可旋转到此情形。

## 结论

将盒内 $Y$ 的所有位置和内部色拼成欧氏向量 $\mathcal Y$，取
$$
     T_n=\mathbb E\mathcal Y^{\otimes n},\qquad
                B_n=\mathbb E U^1\mathcal Y^{\otimes n}.
$$
高斯比较量 $T_n^{\rm G}$ 用 $K\otimes I_N$ 作全部 Wick 配对。$B_n^{\rm G}$ 先用 $k\otimes e_1$ 接入一枚槽，再对其余各槽作相同配对，求和所有接法。则对 $0<q<1$，
$$
 \boxed{\qquad
    \sum_{n\ge0}\frac{q^n}{n!}
        \left(\|T_n-T_n^{\rm G}\|_{\rm F}^2
            +c^{-2}\|B_n-B_n^{\rm G}\|_{\rm F}^2\right)\to0 .
       \qquad}                                                      \tag{1}
$$
误差一致于外窗。这里还可以在每项前乘以 $n$ 的任意固定多项式。对外腿先固定接入的槽号时，任意固定阶的平方和结论也成立，见下文 (5)。没有要求 $c$ 的下界或 $U$ 的方差上界。

## 先控制各阶大小

记 $T_n^1$ 为全取第一根实轴时的矩张量。对奇数 $n$ 和任何固定内部颜色表，有
$$
 \begin{aligned}
  0\le\mathbb E U^1\prod_{j=1}^n Y_{i_j}^{a_j}
  &\le\mathbb E U^1\prod_{j=1}^n Y_{i_j}^1\\
  &\le n\sum_{j=1}^n k_{i_j}
                       \mathbb E\prod_{l\ne j}Y_{i_l}^1 .
 \end{aligned}                                                      \tag{2}
$$
第一步由非负实配对，第二步把[任意标号交换 (3)](../radiallaw/charge.md#任意标号同时换表)用于同轴表和空表，固定外腿作交换，再用 Cauchy。所引证明只需要沿每个标签的右半平面稳定性，实轴标签可直接使用。故
$$
                 \|B_n\|_{\rm F}
                    \le N^{n/2} n^2 c\,\|T_{n-1}^1\|_{\rm F}.
$$
只取一色时去掉 $N^{n/2}$。而 $\sum r^n\|T_n\|_{\rm F}^2/n!=\mathbb E e^{r W_I}$ 对每个固定 $0\le r<1$ 有界，见[次临界全分量压强](pressure.md#记号和结论)。高斯矩由同一谱的行列式有相同的上界，含外腿的高斯式还可直接用三角不等式提取 $n c$。这样已经可以控制固定阶，并在 $q<1/N$ 对全阶求和。下面将求和推进至 $q<1$。

## 直到任意固定次临界参数

取 $0\le t\le t_*<1$，在实际双层图中按 $e^{tW_I}$ 倾斜归一，期望为 $\langle\cdot\rangle_t$。写 $A_t$ 为盒内两层合起来的单轴协方差，$C_t$ 为跨层块。则一致有
$$
              \|A_t\|_{\rm F}+\operatorname{tr}C_t\lesssim_{t_*}1 .
$$
确实 $\operatorname{tr}C_t$ 乘 $N$ 是对数配分的导数。$\|A_t\|_{\rm F}^2$ 是两组独立图同色重叠的二次矩。两者由[逐步换图 (4)–(5)](pressure.md#把竖直系数从零移到任意固定次临界值)得到，包括 $t$ 随图变化的情形。

把 $k(t)$ 定为 $U^1$ 与两层全部盒内第一轴读数的二点列，$b(t)=\langle U^1(U')^1\rangle_t$。初值 $k(0)=(k,0)$，$b(0)=0$。对 $t$ 求导，乘入竖边的四点先用同轴上界，再用 (2) 的四标签交换。扣去配分导数也可按绝对值上控。逐项及合计得到
$$
 \begin{aligned}
     |k'(t)|&\lesssim_N (\operatorname{tr}C_t) k(t)
                                      + A_t J k(t),\\
       |b'(t)|&\lesssim_N (\operatorname{tr}C_t)b(t)+\|k(t)\|^2,
 \end{aligned}
$$
其中 $J$ 交换盒内两层。两次积分即得 $\|k(t)\|\lesssim c,\ b(t)\lesssim c^2$。由此
$$
   \sum_{n\ge0}\frac{t_*^n}{n!}\|B_n\|_{\rm F}^2
         =\mathbb E U^1(U')^1 e^{t_*W_I}\lesssim c^2 .
$$
对任意 $q<t_*$，带固定多项式的尾部也能一致略去。这一论证保留了全部颜色，没有把 $N^n$ 带到最后。

## 先读外腿

在任一 $k_i>0$ 的位置 $i$，按从 $U$ 到该位置的普通桥抽取末图 $b$，总质量除以 $k_i$。中间读数取实际半径。再在末图上抽一次零场自旋，仍用原来的定标得到 $\widetilde Y$。以 $\nu_i$ 表这整个概率，$k_i=0$ 时可任意指定。置
$$
      A_i=\mathbb E_{\nu_i}\widetilde Y^2
                               (\widetilde Y^2)^{\mathsf T},
        \qquad \omega_i=k_i^2/c^2 .
$$
上标 $2$ 指第二轴。由[实际时间的切口](../traceaxis/active.md)或固定第一轴的一对插入，
$$
   k_i A_i(j,l)=\mathbb E U^1 Y_i^1 Y_j^2 Y_l^2,\qquad
                  \sum_i\omega_i\|A_i-K\|_{\rm F}^2=o(1).          \tag{3}
$$
第二式正是[三位置估计 (1)](remote.md#结论)的两色版本。

为对 $\omega_i$ 作平均，换一枚只用于估计的内部窗
$$
                       f=(v+k/c)/\sigma,\qquad
                      \sigma^2=K(v+k/c,v+k/c).
$$
有 $1\le\sigma\le2$、$\mathbb E U^1Y_f^1\ge c/2$，且 $\omega_i$ 由桥 $U\to f$ 的终点概率乘四控制。的确
$f_i k_i\ge k_i^2/(2c)$，而 $\mathbb E U^1Y_f^1\le2c$。该窗的单轴四阶亏损一致趋零。这里可用如下初图事实，对任意确定实单位空间列的固定表，各轴磁矩都趋于其高斯比较量。先截取高于固定正门槛的主谱子空间，维数有界，单位本征窗由 $C v$ 逐点支配，故由[逐配对比较 (1)](../arrival/linear.md#结论)及拆正负得到该结论。其余方向的二阶矩至多为门槛，而更高的固定矩由拆正负、非负窗的 Lee–Yang 次高斯界控制。用插值再放开门槛即可。

对绝对值受 $C v$ 支配的固定根数内部测试列 $g_j$，以 $W_K$ 表相应的高斯矩。由[弱腿后的末图 (2)](../unmarked/extra/weak.md#结论)在新窗 $f$ 上的结论，
$$
       \sum_i\omega_i\left|
         \mathbb E_{\nu_i}\prod_j \widetilde Y_{g_j}^{a_j}
                                  -W_K\right|=o(1).
$$
该文先对给定末图的配对误差取绝对值，再积外桥，故允许保留终点 $i$，各内部色按实配对求和即可。还可以把绝对值换为平方。确实 $|g_j|\le2Cf$，给定末图时取正包络和同轴矩，用同窗高矩控制任意固定幂，按外桥积分时正好用该文 (4) 的上界。插值即得。

## 两份同终点的独立余图

给定 $i$ 后独立抽两次 $\nu_i$，第二次加撇号。取任一轴 $a$ 的重叠 $H_a=(\widetilde Y^a)^{\mathsf T}(\widetilde Y')^a$。对每个固定整数 $m\ge1$，
$$
 \begin{aligned}
      \sum_i\omega_i\,\mathbb E_{\nu_i^{\otimes2}}H_a^{2m}
         &=c^{-2}\sum_{i,j_1,\dots,j_{2m}}
             \left(\mathbb E U^1Y_i^1\prod_{l=1}^{2m} Y_{j_l}^2\right)^2\\
         &\lesssim_m 1.                                             \tag{4}
 \end{aligned}
$$
确实余图零场可取第二轴，原图中就只有第一轴的一对必须相接。上界用 (2)。这里先给外端和指定终点，再作两次**独立**抽样，没有在同一份余图上附加两个自旋样本。

以 $P_\delta$ 表 $K$ 的特征值小于 $\delta$ 的空间的正交投影。由 (3)，
$$
   \sum_i\omega_i\,\mathbb E_{\nu_i^{\otimes2}}
      \big((\widetilde Y^a)^{\mathsf T} P_\delta
                                        (\widetilde Y')^a\big)^2
      =\sum_i\omega_i\|P_\delta A_i P_\delta\|_{\rm F}^2
      \le 2\|P_\delta K P_\delta\|_{\rm F}^2+o(1).
$$
先取格距极限，再令 $\delta\downarrow0$，右端趋零。

取固定 $m$ 枚内部实轴标签 $a_1,\ldots,a_m$，令 $\widetilde T_m^i$ 为 $\nu_i$ 下对应位置矩张量，$W_m$ 为同色表的初图高斯比较张量。则
$$
   \boxed{\qquad
         \sum_i\omega_i\|\widetilde T_m^i-W_m\|_{\rm F}^2=o(1).
          \qquad}                                                   \tag{5}
$$
事实上只要在一枚槽上投到 $P_\delta$，所得 $\widetilde T_m^i$ 的平方范数就是两独立试验的一份投影重叠乘其余 $m-1$ 份普通重叠的期望。先按 $\omega$ 平均，用上一式及 (4) 作 Cauchy 和 Hölder 即可忽略。高斯比较项同理，或直接用 Wick 配对及 $\|K\|_{\rm F}\lesssim1$。剩余全部槽投到 $I-P_\delta$ 时，固定 $\delta$ 只需有限个由 $C_\delta v$ 控制的测试，用上节末段的平方结论，证毕。

原图的 $B_n$ 按外端先接到哪枚第一轴标签展开。每项恰为 $k_i$ 乘 (5) 的一份 $\widetilde T_{n-1}^i$。尽管余下标签还可以有第一轴，这一步只是按普通路径的首对指定划分，恰有所有配对，没有把这些同轴标号改成第二色。由 (5) 得任意固定阶的外腿结论。不带外腿的 $T_n$ 用同样的高频投影，投影重叠二次矩直接是 $\|P_\delta K P_\delta\|_{\rm F}^2$，高矩由次临界压强控制。低频由初图事实得到。这就证明 (1)。
