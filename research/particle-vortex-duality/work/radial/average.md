# 不用应力时由磁四点给出的对数平均谱重

**条件定理，研究推导待复核。** 同列 M 和 (S)，本页另取 $1/2<\Delta<3/4$。记 $c_d,w_d,\mathcal W$ 为[自旋一初级的双腿系数及权 (2)](descendant.md#结论)，$w_2=16\pi B_J$。原流的分离二点取
$$
            N(t)=-\langle j_0(0)j_0(t e_0)\rangle,\qquad
    N(t)=\frac1{2\pi t^3}\int_0^\infty(1+tM)e^{-tM}d\rho(M),
                        \qquad t>0 ,
$$
其中 $d\rho$ 为[质量谱](../bound/heating.md)。本页不需要 $B>0$、预先存在的 $B_J>0$ 或压缩流的投影取等。

## 结论

有 $0<\mathcal W<\infty$，且
$$
   \boxed{\qquad
    \liminf_{B/A\to\infty}\frac1{\log(B/A)}
                         \int_A^B\frac{d\rho(M)}M
       =\pi\liminf_{b/a\to\infty}\frac1{\log(b/a)}
                         \int_a^b t^4 N(t)\,\frac{dt}t
       \ \ge\ \mathcal W^{-1} .
            \qquad}                                               \tag{1}
$$
两端区间都是任意正数作端点，只要求长度比趋向无穷。若下界取等，则 $B_J>0$，所有 $d>2$ 的自旋一双腿系数都为零。还有一个足够的**缺口检验**。若已有
$$
           \pi\left(\liminf_{b/a\to\infty}
                    \frac{\int_a^b t^4N(t)\,dt/t}{\log(b/a)}\right)
                           \sum_{d>2} w_d<1,                         \tag{2}
$$
则 $B_J>0$。因此可用法向二点任一对数长区间列的上界以及磁四点有限能带以上的[衰减尾界](descendant.md#结论)检验。没有在实际 XY 证明 (2)。本页不声称各个质量区间的谱序，后者可用[零层质量乘子](weight.md)或[R8](weak.md)。

## 伸缩平均和投影的代价

[椭球读数 (1)](ellipse.md#结论)的平均区间可以是任一列 $[\log a,\log b]$，$b/a\to\infty$。任意固定平移对两端所占比例趋零，投影前的缩放点板界与区间位置无关。先取使 (1) 右侧下极限达到的区间列，再取同一弱聚列。以 $\bar k_i$ 记伸缩平均的流真空点向量，始终留有正热时间。由[点流板界](ellipse.md#伸缩平均及两焦点)以及弱下半连续性和凸性，
$$
      \|e^{-H/2}\bar k^0\Omega\|^2\le N_*,
       \qquad N_*:=\liminf_{b/a\to\infty}
                    \frac{\int_a^b t^4N(t)\,dt/t}{\log(b/a)} .     \tag{3}
$$
确实每个 $t$ 上磁压缩后的法向真空范数平方受 $t^4N(t)$ 控制。这里 $\bar k^0$ 含实时间法向因子 $-\mathrm i$。

对单个自旋一块 $P_{d,1}$，令
$$
              C_d=\|P_{d,1}e^{-H/2}\bar k^0\Omega\|^2 .
$$
投影后的自二点是 $C_d I(x)|x|^{-4}$，$I(x)=1-2xx^{\mathsf T}/|x|^2$。具体由投影交织平移、伸缩、Lorentz 与反射，用[严格热隙的谱协变](purity.md#为什么允许用-lorentz-谱分解)，或在有序配对上直接对生成元微分，得到欧氏协变。任一伸缩次数 $-4$ 的极向量二点由 $1,\hat x\hat x^{\mathsf T}$ 两项组成，无散决定比值。真空向量只须有正热时间，未将伸缩平均定义成各阶的共同场。

考察此流与同块归一初级 $O_j^d$ 的交叉二点。后者的真空点向量由小球嵌到半空间取得，其正热时间二点是 $|x|^{-2d}I(x)$，如[平移后裔范数 (8)](descendant.md#计算范数)。交叉二点伸缩次数 $-d-2$，极向量协变且在流端无散，故形状必为
$$
       B^d_{ij}(x)=A_d (\delta_{ij}\Delta_x-\partial_i\partial_j)
                                         |x|^{-d}.
$$
比较[首个点裂系数 (4)](harmonic.md#先按初级分开)，取 $n=N$ 沿时间。此时 $B^d_{00}(t e_0)=-2d A_d t^{-d-2}$，所以
$$
                       K_{d,1}=8\pi d c_d A_d .                    \tag{4}
$$
所有量为实，原单次读数在欧氏时间的法向符号已进入 $B_{00}^d$。

## 一个横向频率

记 $D_{ij}=\delta_{ij}\Delta_x-\partial_i\partial_j$。离零时
$$
 \begin{aligned}
         I_{ij}(x)|x|^{-2d}
          &=\left(\frac{D_{ij}}{(2d-3)2d}
              -\frac{2d-4}{(2d-2)(2d-3)2d}\partial_i\partial_j\right)
                                                      |x|^{2-2d},\\
         |x|^{-s}
          &=\frac{4\pi}{\Gamma(s-1)}
                     \int_0^\infty M^{s-2}
                               \frac{e^{-M|x|}}{4\pi |x|}\,dM
                              \qquad(s>1).
 \end{aligned}                                                     \tag{5}
$$
第一式由两次求导，$d=2$ 时只剩 $D_{ij}/4$。在平面反射下取空间动量的垂直切向分量，第二导数的纵向部分消失，$D$ 在每个 Yukawa 核上只乘 $M^2$。因此两种真空点向量的正谱矩阵，除去共同的
$M^2 dM\,d^2p/((2\pi)^2 2\sqrt{M^2+|p|^2})$ 后，是
$$
       \begin{pmatrix}
            \pi C_d &\displaystyle\frac{4\pi A_d}{\Gamma(d-1)}M^{d-2}\\[4pt]
            \displaystyle\frac{4\pi A_d}{\Gamma(d-1)}M^{d-2}
                  &\displaystyle\frac{2\pi}{d\Gamma(2d-2)}M^{2d-4}
        \end{pmatrix}.
$$
可在 $p\ne0$ 上让切向极化随 $p$ 取正交单位向量。由热时间 Laplace 和空间 Fourier 唯一性，这就是对应联合谱；为用谱定理先在两端留任意小正宽度空带即可。故矩阵半正定。没有使用同时刻接触。

用[角系数的定标](harmonic.md#排除其它角项)、(4) 和行列式非负，
$$
   \begin{aligned}
     |a_{d,1}|^2
        &=4^{d-2} H_{d-2}(1)^2 K_{d,1}^2\\
        &\le \pi C_d\,
            2^{2d-1}\pi d\,
               \frac{\Gamma(d-1)^2}{\Gamma(2d-2)}
                         H_{d-2}(1)^2 c_d^2
          =\pi C_d w_d .
   \end{aligned}                                                     \tag{6}
$$
此处[径向级数](ellipse.md#普通微分方程与端点)的
$$
              H_{d-2}(1)
                 =\frac{\Gamma(d-1/2)}{\Gamma((d+1)/2)\Gamma(d/2)}
                 =\frac{2^{d-1}}{\sqrt\pi}
                                    \frac{\Gamma(d-1/2)}{\Gamma(d)} .
$$
第一式在 $d>2$ 时将超几何级数的一份上升阶乘比写成 Beta 积分再求和，$d=2$ 直接为一。第二式及 (6) 的末步用 Gamma 倍乘公式。

## 绝对求和与取等

由各初级块正交，$\sum C_d\le N_*$。所以有
$$
           \sum_d\frac{|a_{d,1}|^2}{w_d}\le\pi N_*,
                  \qquad
           \sum_d |a_{d,1}|\le \sqrt{\pi N_*\mathcal W}.
$$
只对 $w_d>0$ 求和。因 $0<X_{\nu_d}(u)\le1$，现在可在[端点 (2)](harmonic.md#结论)的第一式逐项通过极限，
$$
                           \sum_d a_{d,1}=1 .
$$
特别 $\mathcal W>0$，给 (1) 的不等号及 (2) 的判据。若 (1) 取等，上述 Cauchy 也取等，所有 $a_{d,1}=w_d/\mathcal W$ 都同号。[一次抵消 (3)](ellipse.md#结论)使所有 $d>2$ 的系数为零，故 $w_d$ 在这些位置也为零。

## 时间平均与质量平均同阶同常数

由 (S) 有 $N(t)\le C t^{-4}$，故 $\rho([0,M])\le C M$，特别在零无原子。写 $t=e^s,M=e^y$，则 $\pi t^4 N(t)$ 等于核
$$
                   K(s+y)=\tfrac12 e^{s+y}(1+e^{s+y})e^{-e^{s+y}}
$$
关于 $d\rho(M)/M$ 的积分。$K$ 在整轴非负、积分一、有有限一阶绝对矩。后一个质量测度在对数轴每个单位段质量一致有界。因此对任意区间 $[a,b]$，
$$
           \left|\pi\int_a^b t^4N(t)\frac{dt}t
                    -\int_{1/b}^{1/a}\frac{d\rho(M)}M\right|\le C .
$$
只须将指示函数与其平移比较，平移量 $z$ 时对称差只占端点附近 $O(1+|z|)$ 个单位段，再用 $K(z)$ 积分。除以对数长度即得 (1) 的等号。这里没有将对数平均下界改写为每个固定比例质量区间上的下界。
