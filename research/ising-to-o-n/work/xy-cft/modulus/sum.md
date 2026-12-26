# 零半径的正质量分量迫使一次项满谱

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的 [W](../normalization.md)，沿用[单点高斯空间上的漂移极限](dilation.md)。在 $p>0,\ R=\widehat R>0$ 的表示中，$x=\log R$，$P=-i\partial_x$，$S_t h(x)=h(x-t)$。用[算子笔](../modular/pencil.md)记号，$\mathcal D$ 为 $C$ 的形式域。

## 附加的算子条件

假设存在重数空间 $\mathcal V$ 上自伴算子 $b$，它有一个线性算子核心 $\mathcal C\subset\operatorname{Dom}C$，使
$$
           B(a,w)=2\langle a,bw\rangle
              \qquad(a\in\mathcal D,\ w\in\mathcal C).                \tag{1}
$$
这里 $C$ 的算子域指闭形式所对应的非负自伴算子的域。若 $B$ 在 Hilbert 范数有界，可以取 $b=B/2,\ \mathcal C=\operatorname{Dom}C$。若 $B,C$ [强交换](gamma.md)，取共同紧谱段的并即可。此处只用 (1)，未从一般形式界 $|B[w]|\le2\|w\|\sqrt{C[w]}$ 证明它。

## 结论

$b$ 与[光面形状](../modular/shape.md)的所有有界谱函数强交换。设 $\mathcal K_0=\ker R$。若 $\mathcal K_0\not\subset\ker\mathsf M$，则对[形状空间](../atlas/spectrum.md#两个切面的归一) $\Sigma$ 的每个非空相对开集 $O$，有
$$
 \boxed{\qquad
         E_b(A)\mathbf1_{\{\sigma\in O\}}\ne0
             \quad\text{对每个 Lebesgue 正测度的 Borel 集 } A\subset\mathbb R.
         \qquad}                                                    \tag{2}
$$
这里的 $\Sigma$ 采用弱拓扑，允许二阶矩小于一。更具体地，任意有界谱区间上都能在 $O$ 内找到 $b$ 的绝对连续谱分量，其密度几乎处处严格正。因而若在任何一个这样的 $O$ 中缺一块正 Lebesgue 测度的谱，便有 $\mathcal K_0\subset\ker\mathsf M$。由于一次磁空间没有零质量原子，这给一次零半径漏失为零。没有使用二进压强前缀均值，也没有得出 $\dim\mathcal K_0<\infty$。

特别，若 $B,C$ 强交换且 $b$ 的谱在任意小的正邻域里总有空隙，W 已足以给出全阶磁共形。确实由 (2) 先消去一次零半径漏失，再用[一个竖直周期](gap.md#一个竖直周期)的谱隙判据。若 $B$ 仅为有界形式，则也已消去一次漏失，可用[形状逼近判据](approximation.md)，尚不能单由有界性消去正半径一次项。

## 正半径上的强极限

将 $b$ 在 $p,Y,x$ 上作恒等延伸。在 $p,R>0$ 有
$$
         V_s(t)\xi\longrightarrow G_t e^{-itb}\xi
                                          \qquad(s\to\infty).         \tag{3}
$$
先取 $\xi=g(p,Y)h(x)w$，其中 $g,h$ 光滑紧支且 $p$ 远离零，$w\in\mathcal C$，在零半径上补零。有算子等式
$$
               \mathsf M^2(h w)
                    =e^{-x}(P^2+2P b+C)e^{-x}(hw) .
                                                                    \tag{4}
$$
为核对全局算子域，先在 $\operatorname{Dom}\mathsf M$ 的任意测试中乘一份对数半径光滑紧支截断，在 $h$ 支撑的邻域恒为一。截断保持形式域，且删去的部分与 $h$ 有正半径距离，由[质量传播与局域性](../atlas/pencil.md#紧支测试与局域性)不改变能量配对。两槽现在都在正半径紧段。[闭形式的 Fourier 表示](../modular/pencil.md#结论)中用 (1)，可将 $b,C$ 均作用于第二槽的 $w$，再作 Fourier 逆变换，得到 (4) 右侧的配对。此向量支在原紧段，故可撤去第一槽截断。这样对全部测试成立，就得完整的算子域结论。

同样适用于在 $g h$ 上乘相位 $e^{-is p(Y^2+e^{2x})}$，因为各维光滑紧支且固定 $s$ 时导数有界。因此 $\xi$ 在 $H_s$ 的[酉搬动核心](../modular/oscillator.md#算子域)上。共轭后的 $P$ 换作 $P-2sp e^{2x}$，将 (4) 代入 $H=(-\partial_Y^2+\mathsf M^2)/(4p)$ 展开，得
$$
              H_s\xi/s=H\xi/s+(L_Y-P-b)\xi,
          \qquad L_Y=i(Y\partial_Y+1/2).
$$
其中径向二次项正好是 $sp e^{2x}$，与倒置振子相消。一次的几何部分由 $e^{-x}(P e^{2x}+e^{2x}P)e^{-x}=2P$ 得到。横向展开同[单粒子的比较 (4)](dilation.md#在单粒子上作强极限)。

令 $L_+=L_Y-P-b$ 按三个变量的共同谱取自伴实现。上述测试的张成是核心。确实先对三个算子分开作紧谱截断，在该直积谱段上图范数由 Hilbert 范数控制，可用有限张量和逼近。再在各因子的图范数用各自的核心逼近。$L_Y$ 用两段 $\pm Y>0$ 上的对数坐标即有紧支光滑核心，$P$ 用通常的一维核心，$b$ 用 (1)。

对核心中的 $\xi$，在全空间施以 $(H_s/s\pm i)^{-1}$ 于 $(L_+\pm i)\xi$，得到与 $\xi$ 的差范数至多 $\|H\xi\|/s$。预解式一致有界，故在整个正半径空间强趋于 $L_+$ 的相应预解式。这不需要 $H_s$ 约化正半径。预解式生成的消失于无穷远的连续函数代数给相同的强收敛，极限谱律的总质量仍为原向量的范数平方，可截去大谱尾而得酉群收敛。因 $e^{it(L_Y-P)}=G_t$ 在此空间上的作用，证明 (3)。

全光面测度在 $G_{-t}V_s(t)$ 的极限下保持，亦可直接在形式上核对 $b$ 与形状交换。对 $w,w'\in\mathcal C$，由[形状的域保持及交换](../modular/shape.md#结论)，
$$
      \langle b w',\Phi_f w\rangle
          =B(w',\Phi_f w)/2=B(\Phi_f w',w)/2
          =\langle w',\Phi_f b w\rangle .
$$
因 $\mathcal C$ 为核心，$\Phi_f w\in\operatorname{Dom}b$ 且 $b\Phi_f w=\Phi_f b w$，再延至 $\operatorname{Dom}b$ 即得强交换。

## 同一群的两种读法

设 $S_t^0=e^{itA_0}$。对 $n\ge2$，[高斯空间的极限 (2)](dilation.md#结论)与 (3) 同时适用于 $\mathcal F_n$，故该空间约化 $b$，且
$$
          \boxed{\qquad
            b|_{\mathcal F_n}
                     =A_0^{(1)}+\cdots+A_0^{(n)} .
             \qquad}                                               \tag{5}
$$
右侧取各单点标签上生成元的谱和。$\sigma$ 则按各 $(p_j,Y_j)$ 给出的 $\sum p_j\delta_{Y_j}$ 平移缩放读出。这里未在任何一个单点标签上要求质量矩。

若 $\mathcal K_0\not\subset\ker\mathsf M$，$A_0$ 有非零的绝对连续部分。确实在 $\mathsf M>0$ 上，$\log\mathsf M$ 和 $S_t$ 满足 Weyl 关系，故 $S_t$ 等价于有重数的实轴平移，谱绝对连续。设 $P_0$ 为 $\mathcal K_0$ 的投影，取 $v\in\mathcal K_0$ 使 $\mathbf1_{\{\mathsf M>0\}}v\ne0$。则 $P_0\mathbf1_{\{\mathsf M>0\}}v$ 非零，因 $P_0$ 与 $S_t$ 交换，其 $A_0$ 谱律仍绝对连续。另由 $j S_t^0=S_t^0 j$ 及反线性知 $j A_0 j=-A_0$，分实虚部可取一个 $j$ 实单位向量 $w$，其谱密度 $a$ 为非零偶函数。

将 $a$ 截到有界区间并截值，取得非零、有界紧支偶下界 $d\ge0$。则 $d*d$ 连续且在零点严格正。故 $a^{*2k}$ 在 $(-k\epsilon,k\epsilon)$ 上有严格正的连续下界，某个 $\epsilon>0$ 对全部 $k$ 通用。给定任一有界谱区间，充分大的每个偶数 $n$ 都给出在该区间处处正的下界。由 (5)，取标签 $w^{\otimes n}$ 乘一份归一的对称位置动量函数即可实现这一卷积。

## 把这些谱放到任意开形状中

固定 $O$ 非空。先以有限支撑均值零、方差一的测度逼近其内一点。具体可截断原测度并把两尾各换成相应的条件均值，再在紧段分格以每格的条件均值代替。所得均值仍为零，方差 $v\le1$。混入总权重 $\epsilon$ 的一对对称点 $\pm\sqrt{(1-(1-\epsilon)v)/\epsilon}$，就得到方差一且弱极限不变的近似。取已落在 $O$ 的一份。把任意一个原子分成数个邻近互异的点，再平移和缩放恢复两矩，可以实现所有充分大的支撑点数 $n$，始终在 $O$。

取其中一个足够大的偶数 $n$。将各位置和正权重略作独立扰动后再归一，形状仍在 $O$。这些参数盒在 $\prod_j dp_j/p_j\,dY_j$ 中为正测度，可取对称归一函数支在盒及其排列的并上。用上一节的标签即得 (2)。它先在已经延伸 $p,Y,x$ 三个因子的空间上成立，因两份投影都只在 $\mathcal V$ 作用，也正是重数空间中的断言。

若 $B$ 仅假设有界，还可由 (5) 得 $S_t^0=1$。否则 $A_0$ 在某个严格正或严格负的有界谱区间有权重，任意偶数次张量幂便迫使 $b$ 无界。这个结论仍允许零质量单点，不涉及独立标签的个数。
