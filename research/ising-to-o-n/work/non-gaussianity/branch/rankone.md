# 二荷链在第二次插入后也只剩一个方向

**研究稿，待复核。** 取[二荷链](chain.md)的三维临界自由 XY、磁高斯及二荷合格子列，$3/2<\rho<2$。下文结合[时间非负给出的磁端公式 (6)–(7)](../clock/laplace.md#三点及全部后续插入的端部)和分离磁源稳定性，进一步确定所有中间插入。此处允许任意磁质量谱。

## 实分量与主结论

仍写 $X_1=\sqrt2\Re Z,\ X_2=\sqrt2\Im Z$，$D_1=\Re U,\ D_2=\Im U$。以 $e=e_1,e_2$ 为两种磁向量，$A=A_1,A_2$ 为两种实二荷核。$Y(r)$ 乘以 $Y_m(r)=e^{-mr}/r$。全部质量积分使用[链的规范](chain.md#规范)。用 $\alpha>0$ 表所引磁端公式中的 $c$，即
$$
     A Y(r)e=vG(r),\qquad
     \langle e,Y(r)v\rangle=\alpha G(r),\qquad
     J(r,s)=2\alpha G(r)G(s).
$$
取
$$
       F(r)=\langle v,Y(r)v\rangle,\qquad
       H(r)=F(r)/\alpha^2 .
$$
此处 $H$ 是一个新的二点核，三点仍用 $J$ 记。则
$$
 \boxed{\begin{aligned}
        A Y(r)v&=v F(r)/\alpha ,\\
        G(r)&\le H(r)\le (1+\sqrt3)G(r),\\
        2\alpha^2 H(r)^2&\le K(r)
                     \le 4\alpha^2\big(G(r) H(r)+G(r)^2\big)
                                       \qquad(0<r<\infty).
 \end{aligned}}                                                      \tag{1}
$$
$H-G$ 和 $K-2\alpha^2H^2$ 还有非负质量谱。向量等式按每个有界质量区间的平方可积范数理解。

由此[普通桥各阶连通核 (3)](chain.md#链公式)中每一项都是
$$
       \boxed{\qquad
          \alpha^l G(r_0)\left(\prod_{i=1}^{l-1}H(r_i)\right)
                                               G(r_l)\quad(l\ge1).
            \qquad}                                                 \tag{2}
$$
两磁端均取 $X_1$，所有二荷均取 $D_1$，$r_0,\ldots,r_l$ 为该项在链上依次所走的边长。$l=1$ 时中间乘积为空。这个公式保留了一个可能的附加高斯方向，因而不能立即将中间的 $H$ 全部改成 $G$。

## 二荷号与三标记

质量空间上有内部 $O(2)$ 的正交作用。可从[共同质量空间的构造](chain.md#构造共同的一粒子空间)直接得到，生成每一级时将两种实分量同时取入。共同转角与时空作用对易，保持实结构。实分量按第一、第二谐波变换。令
$$
        \mathsf e=(e_1+\mathrm i e_2)/\sqrt2,\qquad
        \mathsf A=A_1+\mathrm i A_2 .
$$
复表示的链沿用实双线性型的复线性延拓。由[一荷与二荷同号对易 (1)](../../embedding/association/harmonic-commutator.md#结论)，
$$
             \mathsf A Y(r)\mathsf e=0 .
$$
这里该文只需两种标签的重构和混合二二核的树变量，见[对选列的要求](../spectrum/commute.md#对选列的要求)。在[输出向量 (4)](chain.md#构造共同的一粒子空间)把输入和二荷取同号，所有质量测试的输出均为零，先用紧质量档再作指数阻尼即可。故
$$
     A_1Y(r)e_1=A_2Y(r)e_2=v_1G(r),\qquad
     A_2Y(r)e_1=-A_1Y(r)e_2=v_2G(r),
$$
其中 $v_1=v$，第二式由转角 $\pi/2$ 得到。于是 $\mathsf v=(v_1+\mathrm i v_2)/\sqrt2$ 满足
$$
                     \mathsf A Y(r)\overline{\mathsf e}=2\mathsf v G(r).
$$
所以 $\mathsf v$ 是内部荷一，$v_1,v_2$ 与 $e_1,e_2$ 作相同变换。$v_i$ 不必全局平方可积，以上作用都可先在有界档内作。由 $A$ 的增长界有 $\|d v_i\|<\infty$，其中 $d(m)=(1+m^2)^{-1/2}$，例如取固定 $r=1$，使用 $d A_i d$ 的 Hilbert–Schmidt 界。

记
$$
                      B(r,s)=v^{\mathsf T}Y(r) A Y(s)v .
$$
它在 $(0,\infty)^2$ 上连续。由转角筛选及内部共轭，$\mathsf v^{\mathsf T}Y(r)\overline{\mathsf A}Y(s)\mathsf v=2 B(r,s)$。确实展开 $v_1=(\mathsf v+\overline{\mathsf v})/\sqrt2$ 和 $A_1=(\mathsf A+\overline{\mathsf A})/2$，只有两项非零且相等。

取正二荷 $U(x_i)$，再取唯一一枚负二荷 $\bar U(y)$。普通负源到 $x_i$ 的 $G$ 读数为 $p_i$，普通正源到 $y$ 的 $G$ 读数为 $q$，即[分离磁源](source.md)的 $L_i,L_y$。令 $r_i=|x_i-y|_2,\ F_i=F(r_i),\ K_i=K(r_i)$。在该文 (1) 中，单点的二次式为 $\alpha p_i^2,\alpha q^2$。由[链公式 (3)](chain.md#链公式)有以下读数。

* 二荷对 $\{x_i,y\}$ 的二次式为 $4F_i p_i q$。从负磁端开始只能先接正二荷，最后正磁端只能接负二荷。两端各给因子二。
* 三枚 $\{x_i,x_j,y\}$ 的二次式为 $8B(r_i,r_j)p_i p_j$。两负磁端只能接到 $x_i,x_j$，中间是 $y$。两个端部次序抵消二次式中的 $1/2$。
* 更多二荷的单个二磁腿连通块均由荷号筛选为零。纯二荷的非空矩只可能是 $K_i$。

## 稳定性给出上界

以全部单点二次式中正二荷的乘积 $\prod_i \alpha p_i^2$ 除[分离源多项式 (1)](source.md)，置 $t_i=1/p_i$。由上节得到
$$
      Q(q,t)=\alpha q^2+
           \sum_i\left(\frac{4F_i}{\alpha}q t_i+
                                      \frac{K_i}{\alpha}t_i^2\right)
             +\sum_{i<j}\frac{8 B(r_i,r_j)}{\alpha^2}t_i t_j .      \tag{3}
$$
这是右半平面稳定的齐次二次型。所用的 $q,p_i$ 可独立取右半平面值。确实 $G(\epsilon)\to\infty$，在每个中心附近放一枚反号磁源、系数除以 $G(\epsilon)$，其它中心的贡献趋零。普通源稳定性和同号重合可先用[多项式和允许的对角](source.md#多项式和允许的对角)按窗取极限。这里 (3) 的分离核已经由磁端公式连续延至同号磁端重合，窗的同号重合极限也由分离积分给出。倒数保持右半平面，$Q$ 有非零项，故稳定性保留。

对每个实 $t$，$Q(q,t)$ 作为 $q$ 的二次式必有实根。直接令所有 $t_i$ 取 $\mathrm i t_i$，边界特化后 $Q(q,\mathrm i t)$ 在 $\Re q>0$ 无零且首项非零。若原实二次式有非实共轭根，乘 $\mathrm i$ 后其中一个落入右半平面，矛盾。因此判别式非负。除以正常数即得半正定矩阵
$$
        M_{ii}=F_i^2-\frac{\alpha^2}4 K_i,\qquad
        M_{ij}=F_i F_j-\alpha B(r_i,r_j)\quad(i\ne j).
$$
对每个半径 $r_i$ 可在其球面上选任意多枚互异正二荷点。把第 $i$ 个实测试系数平分在其 $N$ 枚复制点上，所有半径的点彼此错开。令 $N\to\infty$，对角特殊值只占 $1/N$。得到
$$
                      F\otimes F-\alpha B\succeq0                 \tag{4}
$$
作为任意正半径上的核。

## 与正时间谱比较

用[普通桥的紧算子](../clock/laplace.md#一个紧自伴算子)。为避免与二荷二点混淆，记有界球 $E$ 上逐质量的 Yukawa 积分算子为 $\mathcal R$，在 $L^2(E;\mathcal K)$ 上作用。记 $G_E,F_E$ 为 $G,F$ 的标量积分算子。$\mathcal R_m$ 严格正，$\|\mathcal R_m\|\lesssim_E d(m)^2$。取支在 $\overline E$ 上的非负光滑权 $w$，在 $E$ 内严格正。置
$$
    T_w=\mathcal R^{1/2} w A\mathcal R^{1/2},\qquad
    \psi_g=\mathcal R^{1/2} e g,\qquad
    \xi_h=\mathcal R^{1/2} v h\quad(g,h\in L^2(E)).
$$
这些写法即使 $e,v$ 没有全局二次范数也有意义，由 $\|de\|+\|dv\|<\infty$。特别 $G_E,F_E$ 为有界严格正算子。$T_w$ 为有界自伴，因 $w$ 不动质量变量，仍可用 $d A d$ 的 Hilbert–Schmidt 界。

[时钟非负谱结论 (5)](../clock/laplace.md#负谱不可能被磁端看见)仍有
$$
                \mathbf1_{(-\infty,0)}(T_w)\psi_g=0
                                             \qquad(g\in L^2(E)).    \tag{5}
$$
说明两处扩充。以 $\sum_x w(x/R)T_x/(R^3 b(R))$ 为时钟，每个 $A$ 旁恰多乘 $w$。磁源可在 $E$ 内，由[允许重合的积分公式 (7)](chain.md#实际时间的幂)。故仍有第 $l$ 次矩 $l!\langle\psi_g,T_w^l\psi_g\rangle$，零次矩为 $\|\psi_g\|^2$。对非负光滑 $g$ 用同一指数混合与矩唯一性，再作线性组合和 $L^2$ 逼近，得到 (5)。

进而 $\xi_h$ 也在 $T_w$ 的非负谱子空间。确实
$$
                     T_w\psi_g=\xi_{w G_E g}.
$$
右侧的标量权在 $L^2(E)$ 中稠密，因为 $G_E$ 严格正且 $w>0$ 于内部。左侧仍在该闭子空间，故结论成立。

因此对任意实 $g,h$，
$$
 \begin{aligned}
   0&\le\langle\psi_g+\xi_h,T_w(\psi_g+\xi_h)\rangle\\
    &=\int_E w(x)\left[
          \alpha(G_Eg)(x)^2+2(G_Eg)(x)(F_Eh)(x)
         +\int_{E^2}B(|x-z|,|x-z'|) h(z)h(z')\,dz\,dz'\right]dx .
 \end{aligned}                                                       \tag{6}
$$
这里的 $A Y(r)e=v G(r)$ 已用于前两项。最后一项的绝对积分由 $d A d$ 的核范数及 $dv$ 的二次范数控制，在两外点按 Yukawa 行和估计即可。故等式没有未识别的对角项。

取固定内部 $x$，$h$ 为离开 $x$ 的光滑窗，$g$ 光滑。使 $w$ 收缩到该点，同时保留趋于零的正背景。括号内的函数在此点连续，$G_Eg$ 的值可任意指定。取使二次式最小的值，即知
$$
                           \alpha B-F\otimes F\succeq0 .
$$
用大球覆盖所需半径，再使 $h$ 为相应位置处的点源逼近，即得对任意有限半径表的结论。与 (4) 比较便有
$$
                             B= F\otimes F/\alpha .                 \tag{7}
$$

## 从取等恢复整个向量

固定 $w,h$，取 $g_n$ 使 $G_E g_n\to-F_E h/\alpha$ 于 $L^2(E)$。由 (7)，(6) 右边是 $\alpha\int w |G_Eg_n+F_Eh/\alpha|^2$，趋于零。在非负谱子空间上 $\|T_w\eta\|^2\le\|T_w\|\langle\eta,T_w\eta\rangle$。故
$$
                        T_w \xi_h=\xi_{w F_E h/\alpha}.
$$
代入定义，$w>0$，逐质量去掉单射 $\mathcal R_m^{1/2}$ 得
$$
                       A\mathcal R v h = v F_Eh/\alpha .
$$
可先取任意有界质量档，左右均在该档的 $L^2$ 内。取 $h$ 逼近点源，在支撑外用指数阻尼的质量空间连续性，得到 (1) 第一式。这里无需控制 $\|g_n\|_2$。连续使用两种端部公式便得 (2)。

## 两种二点的比较

由 $v=\alpha e+(v-\alpha e)$ 及 $\langle e,Y(r)(v-\alpha e)\rangle=0$，$H-G$ 有非负质量谱。对 $v_2$ 转动 $\pi/2$，(1) 第一式给 $A Y(r)v_2=-v_2 F(r)/\alpha$。两个 $v_i$ 的质量纤维正交且长度相同，由内部旋转和反射得到。在由 $v_i$ 生成的两个正交质量子空间上，$A$ 的相应核是
$$
         \frac1\alpha\big(v_1(m)v_1(n)^{\mathsf T}
                               -v_2(m)v_2(n)^{\mathsf T}\big).
$$
具体地，对 $A Y(r)v_i$ 的式子作 $r$ 变量 Laplace 唯一性，便逐输入质量确定 $A(m,n)v_i(n)$。先取输出有界质量档及任意平方可积测试，再用可数稠密性即可。其 Hilbert–Schmidt 平方在[二粒子投影 (2)](chain.md#规范)中贡献 $2 F^2/\alpha^2=2\alpha^2 H^2$。正交投影子空间在共同平移和洛伦兹群下不变，余项仍有正质量谱。

用[二荷交换 (2)](gap.md#从格点交换传到极限)。复二磁二荷连通核为
$$
     C(x,y;u,v)=4F(|x-y|)\,G(x-v)G(y-u),
$$
由上面两标记的公式取得。代入 $J=2\alpha G G$ 得 $|K-4G F|\le4\alpha^2 G^2$。因而 $2\alpha^2 H^2\le K\le4\alpha^2(GH+G^2)$，解二次不等式即得 (1) 余下结论。

特别对于任意这样的合格子列，纵使磁谱有多枚质量或没有最低质量的原子，二荷仍满足 $K(r)\asymp G(r)^2$ 于全部半径。不能从这个量词直接比较原格点相隔发散倍率的两个尺度。
