# 按二荷实际指数估计单色噪声报告

**研究推导，待复核。** 在[偏移镜面](offset.md)中假设非零磁场全格距极限 W。取[实际二荷指数](pair.md#两条外腿的行和)
$$
                  1<q=2\Delta<D_2=q+\alpha<3/2 .
$$
以下把镜奇幂改为 $D_2+1$ 并只损失对数的固定次幂。报告剂量所付的幂不随所取空间指数接近端点而增长。不要求标准柱曲率、正边界或单盒恢复。

## 结论

读任意有限维的 $X(f)+\xi$，$X$ 为第一分量，$\xi$ 为独立标准高斯，$|f(x)|_{\ell^2}\le b w(x)$，$b\ge1$。令 $H_0=E_\xi h(X(f)+\xi)$，$h$ 为任意模至多一的反号偶函数。$w$ 为支在 $B_s(0)$、$0<s<1/64$ 内的有界非负窗，满足
$$
       G(w,w)\le C,\qquad
            \log Z(tw)\le C |t|^{2-\omega},\quad 0<\omega<1 .
$$
可取 $s^{\Delta-3}$ 乘球指标。以下 $\gamma=6-2\omega$，
$$
         B=2+\frac{4+2\gamma(1+\alpha)/q}{\omega},
                  \qquad P=20+3B .
$$
令 $M$ 为过原点的反射。则
$$
 \boxed{\quad
        |E[(H_0-MH_0)F]|
           \lesssim b^B (1+|\log s|)^P s^{D_2+1}
          \quad}                                                    \tag{1}
$$
允许下述任一大端。

* $F=\cos\Phi(u)$，两色实测试 $u$，支撑及 $C^1$ 范数有共同上盖。
* $F$ 为距原点至少一、法向平行于镜面或等于镜面法向的半空间中任意二阶范数至多一的读数。

常数只依赖窗上盖、指数及场。两种大端都可以提前固定内部方向并整体作正交变换。普通偶投影付 $C b^2 s^{D_2}$，直接由[普通 Hessian 和两腿行和 (4)、(5)](pair.md#普通偶读数和刚性平移差)以及 $\int w\lesssim s^\Delta$ 得到。以下在任何有界比例区间可以直接用这个普通界。

## 同时放许多正源

旋转使镜面法向为时间 $e_1$。记
$$
   L=1+|\log s|,\qquad k=\lceil 10 L\rceil,\qquad
       n=k^3,\qquad g=(C_0 n b^2)^{1/\omega},
   \qquad l=s(C_0 n g^\gamma)^{1/q},\qquad d=16 n l .
$$
$C_0$ 充分大，固定不变。下文证明切向反射范数及余弦配对至多
$$
                    C b^2(ng)^2 L\,s^q d^{1+\alpha}.                \tag{2}
$$
代入即为 (1)，所写 $P$ 留有余量。$d\ge1/100$ 时由普通界即可，故设 $d<1/100$。有
$$
        ngs^\Delta\lesssim1,\qquad
              n g^2 (s/l)^q\le 1/C_0 .
$$
第一条由 $d^q=(16n)^q C_0 n g^\gamma s^q$ 及 $q>1$。

取 $d\le t_j\le3d/2$ 的 $n$ 个等距点，记 $M_j$ 为关于 $x_1=-t_j/2$ 的反射。令
$$
       w_j=M_j w,\qquad
       A_j=\frac{\cosh(g X(w_j))}{Z(gw_j)},\qquad
                       A_I=\prod_{j\in I}A_j .
$$
正源中心两两间距至少 $4l$，可用[整链估计 (6)、(7)](train.md#多处插入)。对每个非空 $I$，(2) 对 $H_0 A_I$ 代 $H_0$ 成立，常数不随 $I,n$ 变。先说明这个断言。

## 非空源集的费用

取 $p=w+g\sum_{j\in I}w_j$，$\mathcal Z=\prod_{j\in I} Z(gw_j)$。由[配分相乘 (8)](compare.md#带若干正源的单色测量)及各源有序排布，
$$
          1\le EA_I\le Z(p)/\mathcal Z
              \le C \exp(Cn g^2(s/l)^q)\le C',
                 \qquad \int p\lesssim n g s^\Delta .
$$
写 $H=H_0 A_I$。对任一切向反射 $\Theta$，面距原点在 $[1/4,4]$，以及上述覆盖探针 $F$，
$$
      N_\Theta(H-EH)+|\operatorname{Cov}(H,F)|
                 \lesssim b^2(ng)^2 s^q d^\alpha .                  \tag{3}
$$
确实按[有权比较 (2)、(3)](compare.md#有权比较)，用正窗 $\cosh X(p)$ 上盖，前置费用为 $C b^2/\mathcal Z$。其余归一化正源计算用[保留两条同号链的 (4)、(5)](positive.md#相对费用)，小端取半径 $C d$，此时 $T=C n g(s/d)^\Delta$，$v=C n g s^\Delta\lesssim 1$，故 $T^2 d^{D_2}\lesssim (ng)^2 s^q d^\alpha$。切向反射平方比较时两端都用有权估计，最后开根号。这也适用于整组的反射和平移，只要保持同样的支撑直径和间隙。

把 $H-MH$ 暂换成 $H-M_i H$，其中 $i\in I$。两者之差只是两份读数的相对平移，距离 $O(d)$。对切向反射范数，按[切向谱锥](../mirror/window.md#位移与代价)用 (3) 乘 $C d$。对余弦配对，把平移移到 $F$，用[实轴的多项式插值](compare.md#带若干正源的单色测量)付 $C L d$。插值中的固定复盘先验界不随 $n$ 变，因 $|H|\le A_I$，正源与任一固定大端实指数之积在本归一化下由上述配分界及 $ng s^\Delta\lesssim1$ 控制。故更换镜面的费用已在 (2) 内。

在 $M_i$ 上使用[高斯系数上盖](cover.md#折叠后逐项比较)。总次数 $j\le (g/b)^2/2$ 的系数有两倍上盖，其余二阶范数的总尾至多
$$
          \sum_{j>(g/b)^2/2}
             e^{C n g^{2-\omega}}
               \big[C'(g+b\sqrt j)j^{\theta-1}\big]^j,
                      \qquad \theta=\frac{1-\omega}{2-\omega}.
$$
这里其余强源的四阶矩只需用[配分相乘](compare.md#带若干正源的单色测量)于 $4g$ 及单窗增压。尾段起点为 $C_0 n g^{2-\omega}/2$，且其上 $b\sqrt j\ge g/\sqrt2$，方括号至多 $C'' b (C_0 n g^{2-\omega})^{-\omega/(2(2-\omega))}\le C'''(C_0 n)^{-1/2}$。取 $C_0$ 充分大，尾至多 $s^{10}$。

对低阶段，切向反射平方可同时对两端作上盖，余弦也按两色折叠绝对权作上盖。所得正词正是 $A_I-M_i A_I$ 的对应配对，按[平行镜面的 (6)](positive.md#两张平行镜面)把一次长 $O(d)$ 的差移到对侧。切向反射范数仍用 (3) 中 $H_0=1,b=1$ 的情形。覆盖探针在[两片的计算](positive.md#探针及切片)中确实保留了 $d^\alpha$，因为第一枚薄片腿与另一枚体腿一起适用同号核行和，其余源的相对配分费用仍至多 $C$。更具体地，$A_I$ 的正单项式展开可用 $\cosh X(p)/\mathcal Z$ 上盖，移后每阶求差只在大端选一枚薄片腿，其余费用按上述 $T,v$ 即可。由此证明非空集的 (2)。

## 在零激活率处外推

令 $\mathcal T(U)$ 表任一线性映射
$$
               U\longmapsto E[(U-MU)F],\qquad
             U\longmapsto [U-MU]_{\Theta},
$$
前者只用余弦，后者表示切向反射空间中的向量，范数为 $N_\Theta$。考虑次数至多 $n$ 的标量或向量多项式
$$
         P_n(t)=\mathcal T\left(H_0
                         \prod_{j=1}^n(1+t(A_j-1))\right).
$$
在 $[0,1]$ 中它是对非空和空源集的概率平均，每个源独立以概率 $t$ 启用。空集的权是 $(1-t)^n$。在 $k^{-2}\le t\le1$，该权至多 $e^{-k}$，故 $P_n(t)$ 的范数由 (2) 加 $2e^{-k}$ 上盖。

从另一边按 $t$ 展开，$j$ 次系数的范数至多
$$
             2\binom nj \big[C_1 g^\gamma(s/l)^q\big]^j
                         \le 2(C_1/C_0)^j .
$$
这是[整条链的 (6)、(7)](train.md#多处插入)，对第二项的镜反射移给探针或利用 $M$ 与 $\Theta$ 对易即可。$C_0$ 取到 $C_1/C_0<1/4$。故在 $[0,1]$ 上按次数 $k$ 截断的误差为 $O(4^{-k})$。

对截断后的次数 $k$ 用 Chebyshev 多项式的外推界。从 $[k^{-2},1]$ 延到零，倍数至多
$$
            T_k\left(\frac{1+k^{-2}}{1-k^{-2}}\right)
                     =\cosh(2k\operatorname{arctanh}(1/k))\le C .
$$
向量情形先在零值的一个单位对偶方向取实部。于是 $P_n(0)=\mathcal T(H_0)$ 满足 (2)。这一过程避免了在 $n$ 增长时按所有源集的数目计费。

按[两次反射](offset.md#去掉最后的正源)将切向结论传给法向。每次把尺度比乘二，$b$ 不变，对数因子不增。再对任一所述半空间用反射 Cauchy 即得 (1)。
