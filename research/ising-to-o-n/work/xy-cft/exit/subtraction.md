# 允许二点平方和发散的真角报告熵

**条件推导，待复核。** 对[确定稀疏真角报告](posterior.md)，把相对于独立 Haar 的熵减去一个显式量后，再作开缝与补缝。此处不要求三维尺度极限是高斯场。取固定的 $\beta_\chi$ 自由 XY，给定的资料 $A$ 可为与全部取样点不交的一份任意真自旋记录；也可为空。不假设角测量后有同场关联界。

## 模型和结论

沿用[微盒取样](hole.md)中 $0<\lambda<\infty$ 的互离点表，另用[二点上界](../pressure/mirror.md) $b^{-2}G(x)\le C (|x|/R)^{-p}$，$p=31/20$，在所用固定有界物理范围内，$x\ne0$。写 $W_{ij}=G(x_i-x_j)$ 对 $i\ne j$，$W_{ii}=0$，$a_i=\sum_j W_{ij}^2$。表可以是确定子集。用[给定所有未取点的单点通道 (4)](posterior.md)，令 $k_i$ 为给定其余真自旋后的角密度，报告以密度 $1+t_i(k_i-1)$ 条件独立生成。$0\le t_i\le T$，其中固定 $T>1$ 充分接近一，上下界均为正的常数。这里 $t_i$ 是通道振幅，和取样间距里的报告精度分开。记 $y_i$ 为报告的角度，$w(y)=\sqrt2(\cos y,\sin y)$，$w_i=w(y_i)$，$\nu$ 为圆周均匀概率。于是
$$
        \mathbb E w_i w_i^{\mathsf T}=I_2,\qquad
        \mathbb E w_i w_j^{\mathsf T}=t_i t_j W_{ij} I_2\quad(i\ne j).
$$
对点集 $J$，以 $D_J(t)$ 表所有振幅等于 $t$ 时，给定 $A$ 后该点集报告对 $\nu^{\otimes J}$ 的平均相对熵。置
$$
       d_J(t)=D_J(t)-t^4\sum_{i<j\,\in J} W_{ij}^2,
             \qquad d=d_I\quad(I\text{ 为全表}).
$$
下列结论对 $1\le t\le T$ 成立，常数与格距、$A$ 及点数无关。

* 有 $d_J(t)\ge-C$，$d'(t)\ge-C$，$d''(t)\ge-C(C_0+d'(t))$。
* 对任何独立随机删点方式，若每点被删概率至多 $\delta$，保留集为 $J$，则
$$
                 |d(t)-\mathbb E_J d_J(t)|
                         \le C\delta(C_0+d'(t)).                   \tag{1}
$$
* 若对每个小 $\delta$ 有以上方式使 $\sup_{1\le t\le T}\mathbb E_J d_J(t)\le C\delta^{-a}$，其中 $a$ 固定有限正数，则 $d(1)$ 与 $d'(1)$ 一致有界。对任一这样的删点方式，在真角度 $t=1$ 有
$$
                 \mathbb E_J I(A:y_I\mid y_J)\le C'\delta .        \tag{2}
$$

第三项仍需有隙的补偿熵界。这里证明即便被删除点之间有不可忽略的短距离二次作用，补缝的代价也只看扣除以后的导数。若只要 (2)，补偿熵的上界只需对含 $A$ 的实验验证。

## 求和前提

以下实际上只用
$$
 \sup_i\sum_j W_{ij}\le C,\quad \max W_{ij}\to0,\qquad
 \sum_i a_i^{3/2}+\operatorname{tr}(W^3+W^4+W^5)\le C .              \tag{3}
$$
还用 $w_i$ 的实线性和满足按各系数的绝对值和 $I+T^2 W$ 作 Wick 配对的四阶上界，允许固定的绝对常数。对通道中的 $t>1$，只须在每个点把测试应用
$f\mapsto t f+(1-t)\int f\,d\nu$，再在真实零场模型计算。四个标签中同点偶数个被改成常数时可以同点配对，故仍有该上界。

为验证 (3)，写 $v=l^3/R^3\asymp b^2$。点表在尺度 $v^{1/3}$ 上均匀互离，$W_{ij}\le C v |(x_i-x_j)/R|^{-p}$。按二进壳求和，行和有界，$a_i\le C v^{2-2p/3}$，故 $\sum a_i^{3/2}\lesssim v^{2-p}$。三次迹由三个 $L^{3/2}$ 核的卷积控制。具体地把每个点扩成边长 $c v^{1/3}$ 的不交小立方体，固定小 $c$，每一非对角的点间核都被两小胞上 $C|x-y|^{-p}$ 控制。于是三次迹至多为该局部核的三步卷积常数。四、五次再用 $L^1$ 范数即可。这里 $3p/2<3$。下文各实线性组合按两分量计算，常数合并。

## 补偿导数和预测的平方误差

令 $X_i(y)=\mathbb E[k_i(y)-1\mid A,y_{I\setminus i}]$，$L_i(y)=t\sum_j W_{ij}\,w_j\cdot w(y)$，以及
$$
          r_i=\mathbb E\int|X_i-L_i|^2\,d\nu,\qquad
          \mathcal R=\sum_i r_i .
$$
$X_i$ 为去掉本站报告后的条件均值，所以给定其余资料的本站报告密度为 $1+tX_i$。记 $\langle U,V\rangle=\mathbb E\int UV\,d\nu$。直接用二点得
$$
    \langle X_i,L_i\rangle=2t^2 a_i,\qquad
    \|L_i\|_2^2=2t^2 a_i+2t^4 (W^3)_{ii}.
$$
由四阶配对和行和界，$\mathbb E\int |L_i|^3d\nu\le C a_i^{3/2}$。$L_i$ 本身也一致有界。对 $f_t(x)=x\log(1+t x)$，在 $X_i$ 所取紧区间内有一致正的二阶导数下界，且
$$
  f_t(x)\ge t(2xy-y^2)+c(x-y)^2-C|y|^3
$$
对 $x=X_i$、$y=L_i$ 成立。事实上 $|y|$ 小时在 $y$ 处展开再吸收 $O(|y|^2|x-y|)$，否则由有界性处理。按[通道偏导](posterior.md)有 $D'_I(t)=\sum_i\mathbb E\int f_t(X_i)d\nu$。因此
$$
                    d'(t)\ge c\mathcal R-C .                        \tag{4}
$$

若只给定 $A$ 和 $J\subset I\setminus i$ 的报告，以 $X_i^J,L_i^J$ 表相应预测及只保留 $J$ 项的线性预测。则
$$
 \begin{aligned}
   \|X_i^J-L_i^J\|_2^2
    &\le C\left[r_i+\sum_j W_{ij} r_j+(W^4+W^5)_{ii}\right].
 \end{aligned}                                                      \tag{5}
$$
首先对 $X_i-L_i$ 用条件压缩。在 $L_i$ 的未给项中用
$$
      \mathbb E[w_j\mid A,y_J]
        =t\mathbb E[\widehat X_j\mid A,y_J],
           \qquad \widehat X_j=\int w X_j\,d\nu .
$$
将 $\widehat X_j$ 换成 $\widehat L_j$ 的整体误差平方由行和与 Cauchy 控制在 $C\sum_j W_{ij}r_j$。剩下的是 $t^2 W^2$ 一行对全部 $w_k$ 的乘积再取条件平均，允许中间求和只含未给位置。未条件化的二次矩逐项非负，放大到整个中间和就给 (5)。

对 $f_t$ 换成 $h_t(x)=(1+t x)\log(1+t x)-t x$，展开得
$$
    |h_t(x)-\tfrac12 t^2(2xy-y^2)|
           \le C((x-y)^2+|y|^3).
$$
用于 $X_i^J,L_i^J$，互配仍精确给出 $2t^2\sum_{j\in J}W_{ij}^2$，自配的附项至多 $2t^4(W^3)_{ii}$。故
$$
 \left|D_{J\cup\{i\}}-D_J-t^4\sum_{j\in J}W_{ij}^2\right|
       \le C\left[r_i+\sum_j W_{ij} r_j+
               (W^3+W^4+W^5)_{ii}+a_i^{3/2}\right].                \tag{6}
$$
下界方向可略去 $r$ 的两类项，因为 $h_t$ 也有一致正的二阶导数下界。任意次序求和即得 $d_J\ge-C$。把删除位置逐一补回，(6) 右端不依赖补回次序，取删除的期望再用 (3)、(4)，便得 (1)。

## 两点微分

为从 $t$ 的积分界回到真角度，须避免把 $D$ 的凸性直接套给 $d$。下述二阶界保留了被减去的全部主项。

只改变位置 $i$ 的振幅 $s$ 时，纯二阶导数为 $\mathbb E\int X_i^2/(1+s X_i)\,d\nu$。在 $s=t$ 由同样的严格凸性展开，其下界为
$$
             2t^2 a_i-C((W^3)_{ii}+a_i^{3/2}).
$$
对不同的 $i,j$，给定 $A$ 及这两点以外的报告，二点条件密度随各自振幅 $s,b'$ 为
$$
      (1+s x)(1+b' y)+s b' C_{ij}.
$$
$x,y$ 是 $k_i-1,k_j-1$ 的条件均值函数，$C_{ij}$ 为条件协方差核。它们的单变量积分分别为零，$C_{ij}$ 两端均如此。置 $\beta=1+b'y$。先对 $s$ 求偏导，二点部分的被积函数为 $\beta f_s(x+b'C_{ij}/\beta)$。再对 $b'$ 求导，积分时去掉 $y f_s(x)+C_{ij} f_s'(x)$ 两个零积分项。由 Taylor 积分公式，剩下
$$
     C_{ij}^2\frac{b'}{\beta^2}\int_0^1
        [1+b' y(1-u)] f_s''(x+u b'C_{ij}/\beta)\,du .               \tag{7}
$$
在 $s=b'=t$，平方前系数一致为正，且与 $2t^2$ 之差至多为 $C(|x|+|y|+|C_{ij}|)$。这只用条件密度在整个振幅区间的上下界及两端插值。

令 $q=W_{ij} w(y_i)\cdot w(y_j)$，这里 $y_i,y_j$ 表两个正在积分的角变量。若系数记作 $a$，由完成平方，
$$
    a C_{ij}^2\ge 2t^2(2q C_{ij}-q^2)
         +c(C_{ij}-q)^2-C' q^2 (|x|+|y|+|q|).
$$
确实先把系数的误差只作用于 $q^2$ 和 $2q(C_{ij}-q)$，后者用正余量吸收，再用 $|C_{ij}|\le|C_{ij}-q|+|q|$。误差在全部有序对求和、积分和取期望后至多 $C(1+\mathcal R)$，因为 $\mathbb E\int |x|\le C(\sqrt{a_i}+\sqrt{r_i})$，且 $\sum_j W_{ij}^3\le a_i^{3/2}$。

现在 $\int q^2=2W_{ij}^2$，而
$$
       \mathbb E\int q C_{ij}
       =2W_{ij}^2-W_{ij}\mathbb E[\widehat x\cdot\widehat y] .
$$
帽为与 $w$ 的积分。将 $\widehat x,\widehat y$ 换成 $\widehat X_i,\widehat X_j$，两者各自条件投影恰是前者。乘积期望之差是两项投影余量的内积，绝对值至多 $C\mathbb E\int C_{ij}^2$。事实上多给 $j$ 处的角后，$x$ 的增量恰是 $t C_{ij}/(1+t y)$，另一端同理。乘 $W_{ij}$ 后，$\max W_{ij}\to0$ 使误差可用上述 $c(C_{ij}-q)^2$ 吸收，剩下 $C\sum W_{ij}^3$。

最后对全部有序对求和，
$$
        \sum_{ij}W_{ij}\mathbb E[\widehat X_i\cdot\widehat X_j]
                                          \le C(1+\mathcal R).
$$
两端都换成 $\widehat L$ 后的和由三、四次迹控制。恰换一端的交叉误差用 $\mathbb E\|W\widehat L\|^2\lesssim\operatorname{tr}(W^4+W^5)$，两端误差用 $\|W\|_{\rm op}\lesssim1$。所以全部混合导数之和至少为 $4t^2\sum_i a_i-C(1+\mathcal R)$，加上纯导数，主项恰为 $\partial_t^2(t^4\sum_{i<j}W_{ij}^2)$。由 (4) 得
$$
                      d''(t)\ge-C(C_0+d'(t)).                       \tag{8}
$$

## 补缝

若所给有隙前提成立，由 (1) 有
$$
                d(t)\le C\delta^{-a}+C\delta(C_0+d'(t)).
$$
当 $d(t)$ 超过固定常数，取 $C\delta^{-a}=d(t)/2$，得 $d'(t)\ge c d(t)^{1+1/a}$。故 $[1,(1+T)/2]$ 上 $d$ 一致有界。由 (8)，$e^{Ct}(C_0+d'(t))$ 非减，再用 $d\ge-C$，得 $d'(1)$ 一致有界。由 (1)，给定 $A$ 的熵损失减去所删各对的平方项后为 $O(\delta)$；不给 $A$ 时由 (6) 的单侧版本，这个差至少为 $-C\delta$。两者相减即得 (2)。
