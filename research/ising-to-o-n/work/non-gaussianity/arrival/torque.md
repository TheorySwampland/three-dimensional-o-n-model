# 只用第三轴的平方取出平滑乘子的导数

**研究推导，待复核。** [光滑变轴恢复](../plateau/vision.md)由一根观测轴读出此前隐藏的磁场。下述形式在零转角上使用，随机权只需是第三轴的平方的一次函数。代入[变轴二阶恒等式](../reconnect/torque.md)后，两份相减的非负量都必须趋于无穷。这里尚未给出排除发散的上界。

## 一份随机实窗

用三维最近邻零场球面，任意固定有限 $N\ge3$，周期磁化率端点 $\beta_*$、W 和[纯牛顿平台](../plateau/selector.md)的可积二荷纪录。先送偶周期热力学极限，再送格距。记
$$
       X_i=\sqrt2\,s_i^1,\quad Y_i=\sqrt2\,s_i^2,\quad
       Z_i=\sqrt2\,s_i^3,\qquad \alpha=1/\sqrt2,\quad m_R=R^3 b_R .
$$
以 $[v]_i=v(i/R)/(R^3\sqrt{g_R})$ 表普通磁窗，$X_w=\sum_i w_i X_i$。取非负径向光滑紧支函数 $\eta$，积分为一，记 $\eta_l(t)=l^{-3}\eta(t/l)$。给定一个空间坐标 $j$。定义
$$
 \begin{aligned}
     D_R&=\frac1{\alpha m_R}\sum_i\left(\tfrac12 Z_i^2-\frac1N\right)
                                                   \delta_{i/R},
     &c&=\frac2{3N}\int\frac{\eta(t)}{|t|}\,dt,\\
     W_{R,n}(x)&=\frac1{cn}\sum_{k=1}^n
                l_k\,\partial_j(\eta_{l_k}*D_R)(x),
     &l_k&=2^{-k}.
 \end{aligned}
$$
令 $v$ 实光滑紧支，$w_{R,n}(v)=[v W_{R,n}-\partial_j v]$。取任意固定实光滑函数 $a$，乘窗时在 $i/R$ 取值。则对任意固定 $p<\infty$，$p\ge1$，
$$
    \boxed{\qquad
       \limsup_R
         \left\| X_{a w_{R,n}(v)}-X_{[v\partial_j a]}\right\|_p
           \le C_{a,v,p}\,n^{-1/2}.
                \qquad}                                            \tag{1}
$$
下文 $\limsup_R$ 含先送热力学体积。把 $X$ 换成任何与 $Z$ 正交的固定轴都成立，同一份实窗同时可用。因
$a w_{R,n}(v)=w_{R,n}(av)+[v\partial_j a]$，只须证 $a=1$。特别 $w_{R,n}(v)$ 自己在一切这样的磁范数下趋零，乘上光滑函数以后却可得到非零磁腿。

## 一次收缩

给出固定 $n$。按[联合矩](../frequency/residual.md#等式)，写 $\Phi$ 为核 $G(x)=|x|^{-1}$ 的独立轴高斯场，$X_{[v]}$ 的极限为 $\Phi_1(v)$。$D_R$ 的极限是
$$
            D=\tfrac12\left({:\Phi_3^2:}
                                   -N^{-1}\sum_r {:\Phi_r^2:}\right).
$$
在 $X_{[vW_{R,n}]}$ 中，每个固定 $l=l_k$ 所用的两位置核
$v(x)l\partial_j \eta_l(x-t)$ 光滑紧支。可将其在所有所需矩中按有限和的乘积核逼近。具体在稍大盒内作 Fourier 展开，再乘两份固定光滑截断。每份单窗的固定矩对频率一致有界，由磁窗矩和[真张量矩](../polar/uniform.md)的绝对包络得到，Fourier 系数绝对可和。

令
$$
       B_l=\iint v(x)\,l\partial_j\eta_l(x-t)
                             \Phi_1(x)D(t)\,dx\,dt .
$$
从 $\Phi_1$ 到 $D$ 收缩一次给 $\Phi_1(v_l)$，其中
$$
   v_l(t)=-\frac1{Nl}
               \int v(t+lr)\,\partial_j\eta(r)\,G(r)\,dr
          =c\partial_j v(t)+O_v(l) .
$$
常数项由奇性消掉，线性项用
$\int r_j\partial_j\eta(r) G(r)dr=-\frac23\int\eta G$，由分部积分及径向对称得到。误差在共同紧支上为一致界。

## 三次项的异尺度内积

令 $P_l=B_l-\Phi_1(v_l)$。对 $0<l\le s\le1$，
$$
                   |\mathbb E P_l P_s|\lesssim (l/s)^{1/2}.        \tag{2}
$$
确实在积分中以 $(x,t),(y,u)$ 为两组变量，除两份测试及平滑核外，只有以下两型，
$$
      G(x-y)G(t-u)^2,\qquad G(x-u)G(t-y)G(t-u) .
$$
这些积分局部绝对可积。可先平滑场再取极限，单条线用常数倍 $G$ 控制。用第一侧核在 $t$ 上积分为零，在两型中都减去把 $t$ 换为 $x$ 的量。对 $d=1,2$ 用
$$
   |G(t-z)^d-G(x-z)^d|\le
       C |t-x|^{1/2}\big(G(t-z)^{d+1/2}+G(x-z)^{d+1/2}\big).
$$
第二型用乘积差。在 $|x-y|\le C_0s$ 上，对 $y,u$ 积分，第二侧核绝对值至多 $Cs^{-3}$，两点均在 $x$ 的 $C'_0s$ 邻域内。去掉 $O(l^{1/2})$，在 $y$ 上的奇性次数至多 $3/2$，在 $u$ 上至多 $5/2$，合计 $7/2$。同一变量的多个奇性用加权算术几何均值合并，故此处得 $O(l^{1/2}s^{-1/2})$。远处 $C_0$ 充分大，先对 $u$ 用核的绝对积分，再用 $C l^{1/2}|x-y|^{-7/2}$ 对 $y$ 求积，得同阶。第一侧核对 $t$ 的绝对积分有界，$x$ 取固定紧集，即证 (2)。

于是 $n^{-1}\sum_{k=1}^n P_{l_k}$ 的二阶范数为 $O(n^{-1/2})$，一次收缩的平均误差为 $O(n^{-1})$。同阶上界可用于每个固定偶数阶范数。对高斯一次和三次 Wick 多项式展开配对，每个图的收缩以各份核的 Hilbert 范数之积上控，逐次将两个相连顶点间的全部边一起缩并即可。因格点有全部固定阶矩收敛，这给出 (1)。

## 一阶转角的预测

取非零非负光滑紧支 $F$，$f=[F]$，实光滑紧支 $\theta$，写 $\theta_i=\theta(i/R)$。用[变轴二阶式](../reconnect/torque.md#有限图等式)的 $A_{ik}=J_{ik}(\theta_i-\theta_k)/2$，
$$
           M_X=X^{\mathsf T} A Y,\qquad M_Z=Z^{\mathsf T} A Y .
$$
若 $\theta$ 不恒为零，则
$$
 \boxed{\qquad
     \lim_R \big\| \mathbb E[X_f M_X\mid (Y_i)_i]\big\|_2
                    =\infty .
          \qquad}                                                  \tag{3}
$$
这里发散可按先热力学下极限再格距下极限理解。所给资料甚至只须是下述 $v$ 的支撑的任意固定开邻域内的 $Y_i$。若 $\theta$ 在该处不变，本论证不给出发散。

为证 (3)，用只读 $Y$ 的测试。以 $Y$ 代 $Z$ 定义 $D_R^Y,W_{R,n}^Y$，常数 $c$ 不变。置
$$
       L=Y_{[v W_{R,n}^Y+(N-1)\partial_j v]} .
$$
在 $X,Y$ 平面上按各点角速率 $\theta_i$ 旋转，记导数为 $\mathcal R$，约定 $\mathcal R X=-\theta Y,\ \mathcal R Y=\theta X$。则
$$
 \begin{aligned}
        \limsup_R\|L\|_2&\le C_v n^{-1/2},\\
        \limsup_R\|\mathcal R L-X_{[v\partial_j\theta]}\|_2
                                &\le C_{v,\theta} n^{-1/2}.          \tag{4}
 \end{aligned}
$$

第一式中 $D^Y$ 的 $\Phi_2$ 平方项系数是 $D$ 的 $\Phi_1$ 平方项系数的 $-(N-1)$ 倍，所以一次项仍消去。对第二式，导数作用于最外的 $Y$ 时，由 (1) 的同样计算，一次项在二进平均后为
$$
    \Phi_1\left(\partial_j(\theta v)+(N-1)\theta\partial_jv\right)
                    +O_{L^2}(n^{-1}) .
$$
导数作用于 $D_R^Y$ 时，它是无迹插入
$\sum_i\theta_i X_iY_i\delta_{i/R}/(\alpha m_R)$，极限为
$\theta\,{:\Phi_1\Phi_2:}$。外腿 $\Phi_2(x)$ 与之收缩，余下的是 $\theta(t)\Phi_1(t)$，故一次项为
$$
       -N\Phi_1(\theta\,\partial_j v)+O_{L^2}(n^{-1}) .
$$
两式相加即所需项。三次部分仍按 (2) 控制，若多出 $\theta(t)$，先换成 $\theta(x)$，其差只添 $O(l)$ 乘未消矩的核积分。该积分至多 $C(1+\log(1/s))$，由 (2) 的近远划分、把奇性合计次数改成三即可。较宽尺度的乘子只用有界性。这证明了 (4)。

有限图上 $\mathcal R$ 作用在 Gibbs 指数上给 $M_X$。旋转不变的参考测度上对 $X_f L$ 分部得到
$$
        \mathbb E[X_f M_X L]=
             \mathbb E[Y_{\theta f}L]-\mathbb E[X_f\mathcal R L] .
$$
取 $j$ 使 $\partial_j\theta$ 非零，再取 $v$ 使 $v\partial_j\theta$ 非负且非零。右边先送两重极限再送 $n$ 后为
$-G(F,v\partial_j\theta)<0$。由 (4) 及 Cauchy 得 (3)。若只给邻域内的 $Y$，在平均中从充分大的固定 $k$ 开始即可。

## 两份发散的非负项

再给出 $Y$ 及 $X,Z$ 以外的所有实轴。条件 $X,Z$ 平面为实际半径的零场圆周模型，其二点记作 $\widehat V$。如[三桥式 (3)](../reconnect/torque.md#固定一根实轴的符号图)，令 $\widehat S_f(i,k)$ 为
$\widehat V(f,i)\widehat V(f,k)-\widehat{\mathbb E} X_f X_i Z_f Z_k$。由 (3) 和条件投影，及该页的有界差值，
$$
      \boxed{\qquad
            \mathbb E|\widehat V(f,A Y)|^2\to\infty,\qquad
            \mathbb E\widehat S_f(A Y,A Y)\to\infty .
                \qquad}                                             \tag{5}
$$
第二量逐样本非负。沿用三桥式的条件符号 Ising 核 $C$，后一均值也就是
$\mathbb E\operatorname{Tr}(\widehat S_f A C A^{\mathsf T})$。从 (5) 的第一份随机变量 $\widehat V(f,A Y)$ 中减去任意预先给定的有限个平滑线性磁读数的和，它的二阶范数仍发散，由三角不等式即可。这里线性系数取固定值。两式都没有关于 $R$ 的给定发散速度。
