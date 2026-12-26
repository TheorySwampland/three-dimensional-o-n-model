# 自旋一双腿系数的后裔增益

**条件定理，研究推导待复核。** 取磁共形子列 M 与有限维径向能带，例如[标准柱曲率和 M](../../../ising-to-o-n/work/xy-cft/stress/volume.md)给出的能带。$1/2<\Delta<1$。只用反对称两磁腿及同色 Wick 上界。以 $O_i^d$ 记两腿可见的归一自旋一初级，$\langle O_i^d,O_j^d\rangle=\delta_{ij}$，相应的实系数见[初级配对 (3)](harmonic.md#先按初级分开)，
$$
                \langle O_i^d,A(x,y)\rangle
                         =c_d (x_i-y_i)|x-y|^{d-1-2\Delta}.
$$
每个维数至多一份，$d\ge2$，$c_2^2=B_J$，没有该初级时置零。

## 结论

对 $L\ge2$，
$$
      \boxed{\qquad
                \sum_{2\le d\le L} 4^d \sqrt d\ c_d^2
                          \le C_\Delta L^{4\Delta-2}.
                    \qquad}                                       \tag{1}
$$
若 $\Delta<3/4$，则
$$
  \begin{aligned}
      w_d&=\sqrt\pi\,4^d\frac{d}{d-1}
                        \frac{\Gamma(d-1/2)}{\Gamma(d)}c_d^2,
                   \qquad w_2=16\pi B_J,\\
      \mathcal W&=\sum_{d\ge2} w_d<\infty,\qquad
                 \sum_{d>L} w_d\le C_\Delta L^{4\Delta-3}.
  \end{aligned}                                                     \tag{2}
$$
后式用 Gamma 比的阶 $d^{-1/2}$ 及二进求和。$\mathcal W$ 的用途见[伸缩平均谱下界](average.md)。这里 $\Delta$ 的区间是本项额外限制，未由磁共形子列本身推出。若只在磁对反射平方中保留初级，不计入下面的平移后裔，则 (1) 左端的 $\sqrt d$ 会失去。

## 把两腿先作一次角平均

球面测度 $d\omega$ 取总质量一。对 $1/2\le q<1$ 及固定分量 $i$，
$$
         B_i(q)=3(2q)^{2\Delta}
                    \int_{S^2} n_i [A(qn,-qn)]\,d\omega(n).
$$
按实颜色 Wick，反射平方中的两色在每个配对上各有一条跨端腿。若一个方向为 $n$，另一个为 $m$，两条腿乘积在球反演后为
$((1-q^2)^2+2q^2(1\pm n\cdot m))^{-2\Delta}$。因此
$$
       \|B_i(q)\|^2\le C_\Delta\int_0^2
                    ((1-q^2)^2+2q^2 t)^{-2\Delta}dt
                     \le C_\Delta (1-q)^{2-4\Delta}.                \tag{3}
$$
对每个 $d$ 使用 $U_{m,i}^d=(\sum_a P_a^2)^m O_i^d$，$m\ge0$。不同 $d$ 对应互相正交的初级块，同块不同 $m$ 能量不同，也正交。下文将证明，在 $1\le m\le d$ 的奇数上，
$$
      \frac{|\langle U_{m,i}^d, B_i(q)\rangle|^2}{\|U_{m,i}^d\|^2}
                \ge c,4^d c_d^2 q^{2d+4m} m^{-1/2}.              \tag{4}
$$
取 $q=e^{-1/L}$，对 $d\le L$ 只保留这些奇数 $m$。$q^{2d+4m}\ge e^{-6}$，奇数和至少 $c\sqrt d$。由 Bessel 与 (3) 得 (1)。

## 计算配对

全部指数可按原点的形式级数使用。$K_i=P_i^*$，球面平均满足
$$
       \int_{S^2}e^{t b\cdot K}d\omega(b)
           =\sum_{m\ge0}\frac{t^{2m}(K\cdot K)^m}{(2m+1)!} .
$$
可先对交换实变量用第三坐标均匀分布验证。特殊共形映射将 $x$ 送到 $(x-|x|^2t b)/(1-2t b\cdot x+t^2|x|^2)$。对 $qn,-qn$ 施加此式，记 $s=(qt)^2$，$x=b\cdot n$，$D=(1+s)^2-4s x^2$，则两像之差和长度分别为
$$
            2q\,\frac{(1+s)n-2s x b}D,\qquad \frac{2q}{\sqrt D}.
$$
磁二点因子恰被共形权约去，剩下长度 $d$ 次方乘方向。先求三个 $i$ 的和再除以三，由旋转不变性即得每个 $i$，
$$
  \frac{\langle U_{m,i}^d,B_i(q)\rangle}{(2m+1)!}
        =(2q)^d c_d q^{2m} B_m(d),\qquad
  B_m(d)=[s^m]\int_0^1
          \frac{1-(2x^2-1)s}{(1-2(2x^2-1)s+s^2)^{(d+1)/2}}dx .
                                                               \tag{5}
$$
这些球内微分可直接用[径向生成元](../../../ising-to-o-n/work/xy-cft/stress/radial.md#截能生成元)，无须先把 $O_i^d$ 定义成实时间算子。

令 $\alpha=(d-1)/2$，写
$$
            (1-2zs+s^2)^{-\alpha}=\sum_{m\ge0} C_m^\alpha(z)s^m .
$$
将 $1+(s/(2\alpha))\partial_s$ 作用于左端，得到 (5) 的被积函数，$z=2x^2-1$。故
$$
   B_m(d)=\left(1+\frac m{d-1}\right)
            \sum_{j=0}^m
              \frac{(\alpha)_j(\alpha)_{m-j}}{j!(m-j)!}
                     \frac1{1-4(m-2j)^2}.                           \tag{6}
$$
确实写 $x=\cos(\theta/2)$，把生成函数拆成 $1-se^{\pm\mathrm i\theta}$ 两个因子的负幂，并用
$\tfrac12\int_0^\pi\sin(\theta/2)\cos(k\theta)d\theta=(1-4k^2)^{-1}$。
$(a)_j$ 为上升阶乘。

取 $m=2j+1$ 为奇数，(6) 全部项同为负。只保留两个中央项，
$$
       |B_m(d)|\ge \tfrac23\frac{(\alpha)_j(\alpha)_{j+1}}{j!(j+1)!}
             \ge c\frac{(d-1)_m}{m!\sqrt m}\qquad(m\le d).         \tag{7}
$$
第二步可用 $(2\alpha)_{2j+1}=2^{2j+1}(\alpha)_{j+1}(\alpha+1/2)_j$。当 $j\le\alpha$ 时
$(\alpha)_j/(\alpha+1/2)_j\ge\exp(-j/(2\alpha))$，中央二项系数除以 $2^m$ 至少为 $c/\sqrt m$。

## 计算范数

将两个平移后裔分别按方向平均，仍以三个分量的迹除以三。取 $a,b\in S^2$，$x=a\cdot b$，$t$ 为两边平移长度的积，$D=1-2tx+t^2$，则
$$
   \frac{\|U_{m,i}^d\|^2}{((2m+1)!)^2}
       =[t^{2m}]\int_{-1}^1 D^{-d}
              \left(1-\frac43\frac{(1-x^2)t^2}D\right)\frac{dx}2 .
                                                                  \tag{8}
$$
给出取迹的依据。在单位球内把初级分别平移到 $r a,s b$，$t=rs$。径向反射二点是 $D^{-d}$ 乘 $I(a)I(a-tb)$，$I(n)$ 表沿 $n$ 法向的反射。可直接用[两端带缓冲](../../../ising-to-o-n/work/xy-cft/stress/radial.md#两个任意径向态的分离配对)和初级换图。也可只在 $r,s$ 近零时对 $\langle O^d_i,e^{r a\cdot K}e^{s b\cdot P} O^d_j\rangle$ 作局部特殊共形推前，倍率为 $D^{-1}$，正交部分为这两次反射的积或其转置，剩余平移对初级配对无项。两反射的平均迹就是括号内的表达式。两边作球面平均分别提取偶次 Laplace 后裔即得 (8)。

被减项在每个偶次的系数非负。确实
$$
           t^2 D^{-d-1}=\frac{\partial_x^2 D^{-(d-1)}}{4d(d-1)} .
$$
对 $1-x^2$ 分部积分两次，留下端点两值之和减全积分。对一般 $a>0$，$D^{-a}$ 的 $2m$ 次系数在两个端点均为 $(2a)_{2m}/(2m)!$，而在区间的平均为 $(2a-1)_{2m}/(2m+1)!$，后者可直接积分生成函数得到，$a=1/2$ 取连续值。因此
$$
             \frac{\|U_{m,i}^d\|^2}{((2m+1)!)^2}
                   \le\frac{(2d-1)_{2m}}{(2m+1)!}.                  \tag{9}
$$
注意这里的 $2d-1$ 来自**角平均**，没有将两平移方向预先取成一致。

由 (5)、(7)、(9)，除去 (4) 中的 $4^d c_d^2 q^{2d+4m}$ 后，下界为常数乘
$$
        \frac1m\frac{(2m+1)!}{4^m(m!)^2}
              \frac{(d-1)_m^2}{(d-1/2)_m(d)_m}\ \ge\ c m^{-1/2}.
$$
最后一个比值在 $m\le d, d\ge2$ 时有绝对正下界，可对每一因子取对数求和。所用后裔非零，由 (5)、(7) 和该块的 $c_d\ne0$ 即可。即使 $d=2$ 存在散度零关系也不影响。这证明 (4)。
