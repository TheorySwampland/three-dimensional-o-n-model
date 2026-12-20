# 固定整张端面后的复转角仍不足以控制混合压强

在[光滑两端构造](smooth.md)中，还可以保留真正柱模型对**任意固定的两张端面构形**的整体转角界。需要改动的是各个强度的分布。若在一段对数区间上均匀铺点后突然截断，截断位置附近的反向角曲率不易控制。以下让密度在两端平滑降到零。只用物理内积的解析延拓，不改变球面点的实参考先验。

## 全端面核

沿用 $S=n^2$、$D=n$、固定整数 $N\ge3$。写 $W(x,y)>0$ 为两组单位向量相对于独立球面乘积先验的联合密度，$R_\phi$ 为任一固定二维平面内的共同转动，对第二组所有点同时作用。可以在保持[光滑模型全部结论](smooth.md#结论)的同时使
$$
 \boxed{\qquad
       |W(x,R_{\phi+\mathrm i\theta}y)|
                       \le W(x,R_\phi y)\exp(C_N n\theta^2)
          \quad(\phi,\theta\in\mathbb R).
 \qquad}                                                               \tag{1}
$$
对给定的 $x,y$ 以及平面选择一致。因而在两张端面分别乘任意非负可积函数后再积分，同样有 (1)。特别地，关于实角的负对数二阶导数至多为 $2 C_N n$，这是在每个实角处对虚方向展开所得。这个结论强于只在同向场处控制一次转角曲率。

真实有限柱满足这一种上界，因为在转轴平面内把角积分的虚平移从左端到右端作线性插值，取模的代价至多 $\beta S n(\cosh(\theta/n)-1)$，在 $|\theta|\le n$ 时就是 $O(n\theta^2)$。对真实核，此处只比较这一范围。本例对于任意 $\theta$ 均可用 (1)。

这里仍未实现同一个最近邻层间核的不同次幂。特别地不从 (1) 推断具有任何指定的内部角速度剖面或逐层分解。由 (1) 不能排除[双对数](smooth.md#结论)是对双端数据本身的说明。

## 平滑分布

仍用[原来的块权 (5)](smooth.md#概率构造)和两侧独立的均匀打乱。取
$$
   m=\lfloor n^{3/4}\rfloor,\quad \epsilon=n^{-1/128},\qquad
   A_n=\tfrac1{64}\log n,\quad B_n=\tfrac1{32}\log n .
$$
取光滑不减函数 $\eta$，在 $(-\infty,0]$ 为零，在 $[1,\infty)$ 为一。置
$\sigma_n(x)=\eta(x-A_n)\eta(B_n-x)$。强度 $\lambda_l=e^{x_l}$ 的位置 $x_l$ 依次取
$$
           n\int_{-\infty}^{x_l}\sigma_n(x)\,dx=l+1/2,\qquad
           0\le l<\left\lfloor n\int\sigma_n(x)\,dx\right\rfloor .
$$
记这些整数为 $\mathcal L$，$\Lambda=n^{1/32}$。相邻 $x_l$ 间距至少为 $1/n$，在中段恰为 $1/n$，且位置计数与 $n\sigma_n(x)\,dx$ 的分布函数相差至多二。$\|\sigma_n'\|_1,\|\sigma_n''\|_\infty$ 一致有界。

于是 $|\mathcal L|\asymp n\log n$，$\min_l\epsilon\lambda_l\to\infty$，并且
$$
      \frac{\Lambda^6}{\epsilon^3}\le n^{1/4}.
$$
故[光滑模型](smooth.md)的推导仍适用。具体地，单点振幅上界为 $C\Lambda^2/(m\epsilon)$，对数误差仍为 $O(|\mathcal L|\Lambda^2/(\epsilon\sqrt m))=o(n)$。求和上界只用间距下界及 $\log(1/\epsilon)=O(\log n)$，(4) 的下界只用 $[A_n+2,B_n-2]$ 内的恒定间距。

## 一条一维估计

对任意 $z\ge-1+\epsilon$ 写 $g(r)=\log(\cosh r+z)$。则对所有 $c\in\mathbb R$ 都有
$$
                    \sum_l g''(x_l+c)\le C n.                         \tag{2}
$$
这里保留二阶导数的符号。事实上
$$
        g'=\frac{\sinh r}{\cosh r+z},\qquad
        g''=\frac{1+z\cosh r}{(\cosh r+z)^2}.
$$
在 $z\ge0$ 时，$g''$ 非负且积分为二。在 $-1+\epsilon\le z<0$ 时，把 $\int g''(r)\sigma_n(r-c)\,dr$ 分部积分。在 $|r|\le1$ 上由奇性可从 $\sigma_n'(r-c)$ 减去 $\sigma_n'(-c)$，而 $|r g'(r)|\le C$。其余区域用 $|g'|\le C$ 和 $\|\sigma_n'\|_1\le C$。故两种情形的积分都一致有界。又 $g''$ 作为 $\cosh r$ 的有理函数只有有界多个单调段，且 $\|g''\|_\infty\le C/\epsilon^2$，以分布函数差分部积分将积分换成求和只损失 $O(\epsilon^{-2})$，得到 (2)。

## 两个确定向量

旋转 $y$ 后可以设 $\phi=0$。先令 $b,c$ 是两组全体向量的均值，定义
$$
 G_l^0(a,z)=1+\lambda_l e^a
       [\epsilon(|b|^2+|c|^2)+2 b\cdot R_z c]
                           +\lambda_l^2 e^{2a}|b|^2|c|^2 .
$$
这里 $a$ 用于平移对数强度。若 $|b||c|>0$，写 $r_l=x_l+\log(|b||c|)$，以 $\alpha\in[0,1]$ 表示旋转平面内两投影模长之积除以 $|b||c|$。有某个实角 $\varphi$ 及实数 $h\ge\epsilon+\alpha-1$ 使
$$
  G_l^0(a,z)=2 e^{r_l+a}
          [\cosh(r_l+a)+h+\alpha\cos(\varphi+z)].
$$
因为两向量在平面外的投影模长之积除以 $|b||c|$ 不超过 $1-\alpha$。记 $v=\cos\varphi$。以下 $|\theta|\le1$，取 $a\ge0$ 满足
$$
              \cosh a-1=\alpha(\cosh\theta-1).
$$
有
$$
 \boxed{\quad
   |G_l^0(0,\mathrm i\theta)|^2\le
      (1+C\theta^2 w_l)G_l^0(a,0)G_l^0(-a,0),\qquad
     w_l=1/\cosh r_l .
 \quad}                                                               \tag{3}
$$
确实写 $r=r_l$，先去掉共同指数因子，令 $D_\pm=\cosh(r\pm a)+h+\alpha v$。直接展开得
$$
 \begin{aligned}
  D_+D_- -|\cosh r+h+\alpha\cos(\varphi+\mathrm i\theta)|^2
     =2(\cosh a-1)
          [(1-\alpha)(1-v\cosh r)+h(\cosh r-v)] .
 \end{aligned}
$$
方括号至少为 $-(1-\alpha)(1+v)(\cosh r-1)$。又
$\min D_\pm\ge\alpha(1+v)$，$\max D_\pm\ge\cosh r-1$。
故负部除以 $D_+D_-$ 至多 $C\theta^2$。当 $|r|>3$ 时，因 $a\le1$，两个因子都至少为 $c_0\cosh r$，再得衰减因子 $w_l$，证毕。若有向量为零，则令 $a=0,w_l=0$。

记对 $a$ 的中心二阶差分为
$$
       \delta_a H=\tfrac12[H(a)+H(-a)]-H(0).
$$
由 (2) 取 $z=h+\alpha v$，以三角形权对二阶导数积分，有
$$
      \sum_l \delta_a\log G_l^0(\cdot,0)\le C n a^2,\qquad
                                \sum_l w_l\le C n .                   \tag{4}
$$
后一式只用位置间距。

## 打乱后的偏差

给定一次打乱，$b_l,c_l$ 为各块实际均值，$A_l,B_l$ 为[无对角点积](smooth.md#概率构造)，记
$$
 \begin{aligned}
 G_l(a,z)&=1+\lambda_l e^a
      [\epsilon(A_l+B_l)+2 b_l\cdot R_z c_l]
                           +\lambda_l^2 e^{2a} A_l B_l ,\\
 d_l&=|b_l-b|+|c_l-c|+
                |A_l-|b|^2|+|B_l-|c|^2| .
 \end{aligned}
$$
记 $\mathbb E_*$ 为两边打乱按 $\prod_l G_l(0,0)$ 倾斜后的期望。则对于 $0\le h_0\le C_0 n^{1/4}$，
$$
     \log\mathbb E_* \exp(h_0\sum_l d_l)
                       \le C_{N,C_0} h_0|\mathcal L|/\sqrt m .        \tag{5}
$$
证明时加上任意 $0\le h'\le h_0$ 的相同指数倾斜。一次交换任一侧两个标号只动至多两个块，每个块的 $d_l$ 改变至多 $C/m$，对数密度总改变量至多 $C(\Lambda^2/\epsilon+h_0)/m\le C n^{1/4}/m$。在任一侧顺次揭开一个指定块的 $m$ 个标号。已有记录固定后，对任意两个剩余标号作交换是下一标号两种可能值之间的双射。因此每次条件均值与还未用掉的总体均值最多相差 $C n^{1/4}/m$，与原均值最多再相差 $C m/S$。每次读数减去条件均值后是模至多二的向量鞅差，二阶正交给块均值的期望绝对偏差至多
$$
                  C(m^{-1/2}+n^{1/4}/m+m/S)\le C m^{-1/2}.
$$
对另一个块同理。由 $0\le|b_l|^2-A_l\le1/(m-1)$ 以及另一侧相同的界，得到此倾斜下 $\mathbb E d_l\le C/\sqrt m$。从零到 $h_0$ 对对数矩母函数积分，便得 (5)。

## 复转角

先取 $|\theta|\le1$，仍用**全体均值**确定的 $a,w_l$。对每个实际块有
$$
   \log\frac{|G_l(0,\mathrm i\theta)|}{G_l(0,0)}
       \le \delta_a\log G_l^0(\cdot,0)
                        + C\theta^2(w_l+\Lambda^6\epsilon^{-3} d_l).
                                                                         \tag{6}
$$
这里允许模为零，对数读作负无穷。为验证，将 (3) 左侧减右侧看作 $b,c,|b|^2,|c|^2$ 四个读数的多项式，把它们沿线段变为块读数。这个多项式的各个一次偏导在整段上绝对值至多 $C\Lambda^4\theta^2$。确实，两个乘积都只含有界的转角函数和至多四次的 $\lambda_l$，其差在 $\theta=a=0$ 恒为零，并关于 $\theta,a$ 分别为偶，且 $a\le|\theta|$。因此在实际读数处，(3) 右端只需加 $C\Lambda^4\theta^2 d_l$。实参数 $|a|\le1$ 时整段上的 $G_l(a,0)$ 至少为 $\epsilon/2$，因为[块权的配方](smooth.md#概率构造)仍有 $e\Lambda/(m-1)\le\epsilon/2$。除以两实因子的积并取对数，给出的误差为 $C\Lambda^4\epsilon^{-2}\theta^2d_l$。最后将 $\delta_a\log G_l(\cdot,0)$ 换回全体均值时，先对 $\log G$ 求两次 $a$ 导数再对读数求一次导数，绝对值至多 $C\Lambda^6/\epsilon^3$。按二阶差分积分即得 (6)。

对原密度的打乱平均先取模再用 (6)。由 (4)、(5) 有
$$
   \log\frac{|W(x,R_{\mathrm i\theta} y)|}{W(x,y)}
       \le C n\theta^2+
                    C\theta^2 n^{1/4}|\mathcal L|/\sqrt m
       \le C'n\theta^2.
$$

其次取 $1\le|\theta|\le(\log n)/32$。利用
$|b\cdot R_{\mathrm i\theta}c|\le|b||c|\cosh\theta$ 得
$$
   |G_l(0,\mathrm i\theta)|\le
        F_{\lambda_l}(|b|,|c|,\cosh\theta)+ C\Lambda^2 e^{|\theta|} d_l ,
$$
其中 $F$ 如[齐次因子 (6)](smooth.md#齐次场)，第一项至少为一。实分母的对数与 $\log G_l^0(0,0)$ 差至多 $C\Lambda^2d_l/\epsilon$。两个误差的系数都至多 $Cn^{1/4}$。在确定的因子上，先由[标量转角求和](resonance.md#各尺度相乘)从当前实角变到同向，再用同一处的双曲角估计，总代价至多 $Cn(1+\theta^2)$。误差用 (5)，故仍得 (1)。

最后 $|\theta|\ge(\log n)/32$ 时，每个块直接以上界 $C\Lambda^2 e^{|\theta|}$ 与下界 $\epsilon/2$ 比较。总对数代价至多 $C|\mathcal L|(\log n+|\theta|)\le C'n\theta^2$。这证明全部结论。
