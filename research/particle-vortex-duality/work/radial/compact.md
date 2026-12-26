# 紧化圆柱上的 Casimir 传播与局部旋转

**条件定理，研究推导待复核。** 取[磁共形输入 M](template.md)，$1/2<\Delta<1$，及[实时间磁实现](../../../ising-to-o-n/work/xy-cft/modular/local.md)。下文只要求局部旋转，对旋转荷的真空方差只要求有限。特别不取应力四点、周期的一致界、谱矩增长或原流的伸缩平均。

## 一份局部旋转的检验

平面时空坐标为 $(t,y,x)$，置 $W_\pm=\{\pm y>|t|\}$。固定 $0<h<\pi/2$，取实紧支磁测试 $f,g$ 在 $(0,1,0),(0,-1,0)$ 的充分小邻域，$G(f,g)\ne0$。记
$$
            a=a(f,g)=\tfrac12
        (\phi^1(f)\phi^2(g)-\phi^2(f)\phi^1(g))\Omega .
$$
$G$ 是两窗的磁二点。用[换图](quarter.md)将上半空间送到球内，把径向能量搬回来，仍记为 $D$。要一枚自伴 $Q$，真空在定义域，其酉群在下列两段轨迹的开邻域中分别实现内部旋转及恒等变换，
$$
                (t,y,x)=(\tan s,\pm\sec s,0),
                          \qquad |s|\le h.                          \tag{1}
$$
窗取小到圆柱时间移动 $|s|\le h$ 后仍在上述邻域内。这里的 $h$ 是角宽，磁维数另记为 $\Delta$。

这一要求可用[单周期的局部电荷](../insertion/single-field.md)给出，也可由[纯磁双锥内的旋转](collar.md)给出。确实两段轨迹分别紧含于相反楔，取足够大的 $R$，以 $(0,R,0)$ 为中心的半径 $R-\delta$ 双锥包含正段，半径 $R$ 双锥与负段类空，其中 $0<\delta<\sec h-\tan h$。对后一个双锥用内部旋转即可。若用压缩流则只需[内外区的荷公式](../insertion/projection.md)，不必先将流放在原磁双锥。下文不同的 $h$ 允许用不同的 $Q,f,g$。

在反对称两磁腿空间的初级维数 $d$、自旋 $l$ 及其整份后裔上，记
$$
              A=d-3/2,\qquad B=l+1/2,
        \qquad \mathsf C=d(d-3)+l(l+1)=A^2+B^2-5/2 .
$$
这里 $l=1,3,5,\ldots$，$d\ge l+1$。$A,B$ 只须成对无序读取。记 $v=P_2Q\Omega$，$P_2$ 是反对称磁对投影。对称波记
$$
       W_{u,w}(A,B)=\tfrac12(\cos(uA)\cos(wB)+\cos(wA)\cos(uB)).
$$

**结论。** 对上述原有的一枚局部荷，不需先作任何平均，
$$
 \begin{aligned}
     2\Im\langle v,W_{u,w}(A,B)a\rangle
         &= W_{u,w}(1/2,3/2)G(f,g)
                                      &&(|u|+|w|<h),\
     2\Im\langle v,\cos(u\sqrt{\mathsf C})a\rangle
         &=G(f,g)                    &&(\sqrt2|u|<h).
 \end{aligned}                                                       \tag{2}
$$
这使[有限带下界 (2)](wave.md#一个有限带检验)可直接用至 $u<h/\sqrt2$。例如若 $\mathsf C$ 的正谱支在 $[\lambda^2,\infty)$ 且
$$
                  2\|v\|\,\|a\| < |G(f,g)|\cosh(h\lambda/\sqrt2),
$$
则 $B_J>0$。另一条完全不要求校准范数的判据见下文。这里每段传播都保留时间余量，未在固定 $Q,f,g$ 上把 $h$ 取成 $\pi/2$。

## 两个实微分

[二次 Casimir](casimir.md#非负算子和零空间)已在每个有限径向带上定义。说明还可同时使用
$$
                \mathsf F=(A^2-1/4)(B^2-1/4)
                         =(d-1)(d-2)l(l+1)
$$
这一四次 Casimir。用[移带生成元](../../../ising-to-o-n/work/xy-cft/stress/radial.md#截能生成元)，写五阶反对称阵
$$
     J_{ij}=M_{ij},\qquad J_{i4}=\mathrm i(P_i-K_i)/2,
       \quad J_{i5}=(P_i+K_i)/2,\qquad J_{45}=\mathrm iD
                                  \qquad(1\le i,j\le3).
$$
它满足 $[J_{ab},J_{cd}]=\delta_{bc}J_{ad}-\delta_{ac}J_{bd}-\delta_{bd}J_{ac}+\delta_{ad}J_{bc}$。置
$$
       W_a=\tfrac18\sum_{bcde}\epsilon_{abcde}J_{bc}J_{de},
               \qquad \mathsf F=\sum_{a=1}^5 W_a^2 .
$$
以交换子对乘积分配及交错张量不变性，$W_a$ 作为五维矢量变换，故平方和与所有生成元对易。其系数在 $P,K,M,D$ 中为实。它在任一有限能量带上有界自伴。确实 $J_{i4},J_{i5}$ 对称，$M_{ij},J_{45}$ 反对称，同一 $W_a$ 的两份因子不共指标且对易。所以 $W_i$ 对称，$W_4,W_5$ 反对称，平方均对称。对 $J_{45}=\mathrm iD$ 的交换也保证保带。

核对特征值。令 $R=(M_{23},M_{31},M_{12})$，则
$$
  W_i=\mathrm i((D-1)R_i-(P\times K)_i/2),\qquad
  W_4=-R\cdot(P+K)/2,\qquad W_5=\mathrm i R\cdot(P-K)/2 .
$$
前式由 $[K_j,P_k]=-2M_{jk}$ 于 $j\ne k$。在初级上 $\sum_{i\le3}W_i^2=-(d-1)^2 R^2$。余两项之和等于
$\{R\cdot P,R\cdot K\}/2$，花括号是反对易子。在初级上只留
$$
      (R\cdot K)(R\cdot P)/2
        =d R^2-\sum_{ij}R_i M_{ij} R_j=(d-1)R^2 ,
$$
最后一步用 $[R_i,R_j]=-\sum_k\epsilon_{ijk}R_k$。代入 $R^2=-l(l+1)$ 即得所称值。对各级后裔相同。按[带内分解](casimir.md#非负算子和零空间)，没有要求表示为离散和。两个 Casimir 与 $D$ 逐带可交换，按 $D$ 的单位带作直和，其谱由初级及后裔的联合谱读出。$A^2,B^2$ 的对称多项式均为 $\mathsf C,\mathsf F$ 的多项式，因为和与积都能由二者表达。选两个非负根的任一种可测顺序即可，且总有
$$
                  0\le A,B\le D,\qquad 0\le\mathsf C\le2D^2
$$
在该磁对空间上成立。单个有序根不当作实微分使用。

对任意实对称多项式 $p(A^2,B^2)$，它在实时间磁对上是有限阶的**实**局部微分。事实上在正时间磁词上按上述生成元作用，再作[共形微分的实时间边值](casimir.md#实时间磁对上的微分)。换图对 $J$ 为正交基变换，交错张量至多乘行列式符号，平方和保持。约掉两份交错张量后，所有坐标指标用度量成对收缩，时间坐标 Wick 替换只引入偶数个虚数单位。任一固定阶的 $D$ 作用在实窗上也存在，按 $\mathrm iD$ 的实局部时间微分即可。可先投有限能量带核对分布微分，再由实测试后真空向量存在给无界算子的图域。

## 圆柱时间的内外区余量

圆柱时间 $s$ 的移动由 $e^{\mathrm isD}$ 实现。平面上的实坐标写成
$$
       (t,\mathbf x)=
       \frac{(\sin s,\mathbf n)}{\cos s-n_0},
                 \qquad n_0^2+|\mathbf n|^2=1 .
$$
这直接来自[球图 $c$](quarter.md) 中用 $e^{\mathrm i s}(n_0,\mathbf n)$ 代入逆图，再将欧氏时间化为 $-\mathrm i t$。在 $s=0$、$\mathbf n=(\pm1,0)$ 给出 (1) 的中心。只在分母严格为正的紧片移动。对磁对的推前可在有序欧氏点上先对 $D$ 求导，延拓到实时间测试，再沿路径积分，见[实双锥换图证明](quarter.md#实双锥的读法)。具体地，实窗推前含两个 $\Delta$ 权，沿路径的向量导数是 $\mathrm iD$ 作用，且推前及导数均依参数连续。乘 $e^{-\mathrm i sD}$ 后导数为零。互类空由该共形图保持，在所选路径也可直接由相反楔看出。

故对 $|s|<h$，
$$
      2\Im\langle v,e^{\mathrm i sD}p(A^2,B^2)a\rangle
                            = p(1/4,9/4)G(f,g).                    \tag{3}
$$
证明同[局部荷的精确矩](casimir.md#一串精确矩)，内腿转角后余下的是同色二点，所有总群导数湮灭该二点，所以 $\mathsf C,\mathsf F$ 均取零。对称多项式在真空的无序根便为 $1/4,9/4$。圆柱推前不改变二点。$Q$ 本身无须对圆柱旋转可微。

## 在谱锥上逼近余弦

设 $0\le X\le D$，且二者强交换。对 $t\in\mathbb R$ 作展开
$$
     \cos(tX)=J_0(tD)+2\sum_{n\ge1}(-1)^n
                       J_{2n}(tD) T_{2n}(X/D),                    \tag{4}
$$
$J_j$ 是第一类 Bessel 函数，$T_j(\cos\theta)=\cos(j\theta)$。取 $X=D=0$ 时直接取连续值。式 (4) 的标量版本是 $\cos(z\cos\theta)$ 的 Fourier 展开，积分后展开指数即可得到
$J_m(z)=\sum_{j\ge0}(-1)^j(z/2)^{m+2j}/(j!(m+j)!)$。部分和在谱锥上有与截项无关的上界 $C_t(1+D)$。确实 $|T_{2n}|\le1$，对 Fourier 系数用 $\sum_j(1+j^2)^{-1}<\infty$ 的 Cauchy 及原函数一阶角导数的平方积分即得。因此在 $a$ 上可取强极限，两份余弦的乘积也可同时取极限，因 $a\in\operatorname{Dom}D^2$。

关键在每个有限项都能作 (3) 的时间平均。确实
$$
       J_{2n}(tz)/z^{2n}=\frac{(t/2)^{2n}}
                         {\sqrt\pi\,\Gamma(2n+1/2)}
                \int_{-1}^{1} e^{\mathrm i t z r}
                                (1-r^2)^{2n-1/2}\,dr .
$$
由级数与 Beta 积分即得，包括 $n=0$。它是支在 $[-|t|,|t|]$ 的实偶测度的 Fourier 变换。另一个因子 $D^{2n}T_{2n}(X/D)$ 是 $D^2,X^2$ 的实多项式。取 $X=A,B$ 的两份展开，先对称化，剩下的是 $A^2,B^2$ 的对称多项式及 $D^2$ 的幂。每份 $D^2$ 对 (3) 作 $-\partial_s^2$，常数右端被湮灭。两份时窗卷积只占 $|s|\le |u|+|w|$，故可以逐个有限项使用 (3)。

剩在右端的纯代数读法就是 $D=0$，$A,B=1/2,3/2$ 的无序对。$n\ge1$ 时 $T_{2n}$ 的最高系数 $2^{2n-1}$ 配上
$J_{2n}(tz)/z^{2n}$ 在零的值 $(t/2)^{2n}/(2n)!$，给普通余弦的 Taylor 项。故极限恰为第一条 (2)。取 $X=\sqrt{\mathsf C/2},\ t=\sqrt2 u$ 做一份展开，即得第二条。整个证明保留了传播角宽，没有将 $\cos(tX)$ 在无界谱上直接换成 Taylor 截断。

## 用二次 Casimir 直接计数

记 $\mathscr L$ 为反对称双腿可见的**不同正** $\sqrt{\mathsf C}$ 谱值。假设每个有界段有限，且
$$
         \boxed{\qquad
           \liminf_{R\to\infty}
               \frac2R\sum_{\lambda\in\mathscr L,\ \lambda<R}
                                    \log(R/\lambda)<1/\sqrt2 .
                     \qquad}                                      \tag{5}
$$
只要对所有 $h<\pi/2$ 能实现 (1) 所述旋转，就有 $B_J>0$。取 $h$ 使 (5) 左端严格小于 $2h/(\sqrt2\pi)$，则甚至在该份具体 $Q,f,g$ 上有
$$
  2\Im\langle \mathbf1_{\{\lambda\}}(\sqrt{\mathsf C})v,a\rangle
                   =\mathbf1_{\{\lambda=0\}}G(f,g)
                          \qquad(\lambda\ge0).                     \tag{6}
$$
事实上 (2) 第二行与 $G$ 之差是有空段的余弦级数，系数绝对可和，由正交谱投影与 Cauchy 即知。若非零，按[余弦级数的亚纯函数证明](density.md#一个有空区的余弦展开)有
$$
       2\sum_{0<\lambda<R}\log(R/\lambda)
                \ge \frac{2h}{\sqrt2\pi}R-O(\log R) .
$$
这里单独的常数项在 Cauchy 变换中用 $b_0/z$，零点处至多为一阶极点，只改变对数项。故 (5) 矛盾。取 $G(f,g)\ne0$ 及[零空间的识别](casimir.md#非负算子和零空间)，得到所称非零流。

此处不要求原压缩流的真空向量有根 Casimir 指数矩，亦未从 M 证明 (5)。对正的计数密度，(6) 只在具有足够**圆柱时间余量**的内外测试上获得，故没有据此将全部实际单次插入换成磁初级。
