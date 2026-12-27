# 按绝对长度取样的任意重数方程

**实变量定理，研究推导待复核。** 动机是[真实速度方程的对称形式](../mobility/metric.md#结论)。给定有限维实欧氏空间 $E$ 和完全对称三线性型 $B$，用 $B(u)$ 表对称矩阵。允许 $B=0$。以下论证在任意重数中成立。

## 归一和结论

一列任意长的有限区间 $[0,T]$ 上，$S$ 为实对称矩阵，$v$ 为向量，两者绝对连续。写
$$
 \begin{aligned}
       p(t)&=H+\min(t,T-t),\qquad H\to\infty,\qquad w=|v|,\\
       R&=(\|S\|^4+w^2+p^{-4})^{1/4},\qquad L=\int_0^T w\,dt>0 .
 \end{aligned}
$$
矩阵取 Hilbert–Schmidt 范数。设 $\epsilon\to0$，$C$ 固定，
$$
 \begin{gathered}
      |v'+S v|\le C(w^2+p^{-8}),\qquad
      \|S'+B(v)\|\le\epsilon w+C p^{-8},\\
      \sup R\to0,\qquad R(0)+R(T)=o(L).
 \end{gathered}                                                       \tag{1}
$$
不要求 $L$ 有上界。按 $w\,dt/L$ 读三元组
$$
           (A,b,e)=(S/R,v/R^2,v/w).
$$
在 $w=0$ 处任取单位方向。任一弱极限 $\pi$ 都支在
$$
 \boxed{\quad
        \|A\|^4+|b|^2=1,\qquad A e=0,\qquad
                   b\ne0\ \Longrightarrow\ B(e)=0 .
        \quad}                                                       \tag{2}
$$
这里 $B(e)=0$ 指两槽都任取时矩阵全零。若 $b=0$，暂只断言速度位于非零矩阵的核内。这个结论不要求根矩阵的不同特征值有统一间距。

确实 $\int p^{-2}\,dt\le 2/H=o(L)$，且 $(pR)^{-2}w\le p^{-2}$。故单位球等式成立。总有 $b=|b|e$。后两项用下面的积分恒等式。

## 齐次测试

在去掉共同零点的 $(A,b)$ 空间上，对任意光滑实函数 $\Phi$ 满足
$\Phi(r A,r^2 b)=r\Phi(A,b)$，有
$$
       \int X_e\Phi\,d\pi=0,\qquad
       X_e\Phi=D_A\Phi[-B(e)]+D_b\Phi[-A e].                     \tag{3}
$$
在归一前先把 $\Phi(S,v)$ 乘光滑截断，当 $p^{-1}$ 小于 $(\|S\|^4+w^2)^{1/4}$ 的 $1/4$ 时为一，超过其一半时为零。这样函数值、对 $S$ 的导数、对 $v$ 的导数及对 $p^{-1}$ 的导数分别为 $O(R),O(1),O(R^{-1}),O(1)$。按 (1) 对时间微分，方程的误差积分除以 $L$ 至多
$$
   C_\Phi\Big[\epsilon+\sup R+
                L^{-1}\int(p^{-2}+p^{-7})\,dt\Big]=o(1).
$$
端点值同样可略。含截断的主项因齐次性等于单位球读数乘 $w$，截断在极限律上为一且导数为零。得 (3)。以下加权伸缩的半径记作 $r=(\|A\|^4+|b|^2)^{1/4}$，估计 $X_e r$ 时在单位球有界。

## 先去掉不动的矩阵分量

记 $N=\ker(u\mapsto B(u))$，$U=N^\perp$，取 $J:\operatorname{Sym}(E)\to U$ 使 $J B(u)=\operatorname{pr}_U u$。定义
$$
       x=-J A,\qquad Z=A+B(x),\qquad
                c=b+Z x-\tfrac12 B(x)x .
$$
按 $X_e$ 微分，得到
$$
         X_e x=e_U,\qquad X_e Z=0,\qquad X_e c=-Z e_N .           \tag{4}
$$
因此 $Z$ 为一次齐次的常量，可分 $Z=0$ 和 $Z\ne0$ 两种情况。

(3) 可限制到 $Z=0$。用光滑函数截出 $\|Z\|\le\eta r$，在 $\|Z\|\le\eta r/2$ 恒为一。微分落在截断上时，因 $X_e Z=0$，在单位球上有与 $\eta$ 无关的上盖且逐点趋零。由支配收敛即得。在 $Z\ne0$ 部分，还可乘任何关于 $Z/\|Z\|$ 的有界 Borel 函数。先用光滑函数配合远离零的截断，再对球上有限有号测度用连续函数分离。因而可以在该部分按 $Z|_N$ 的秩及其方向分片。

## 无矩阵常量时的三次函数

在 $Z=0$ 上置
$$
 P=b\cdot x+\tfrac12\langle Zx,x\rangle-\tfrac13 B(x,x,x).
$$
由 (4) 和 $A=Z-B(x)$，在该片有 $X_eP=b\cdot e_U=|b||e_U|^2$。虽然此处已可去掉 $Z$ 项，但保留它更便于对照[三次函数](../mobility/length.md#随速度和矩阵一起构造三次函数)。在 (3) 用光滑齐次测试
$$
                \Phi=\frac{P}{(P^2+\alpha^2 r^6)^{1/3}},
                       \qquad \alpha>0 .
$$
在单位球，微分只落在 $r$ 上的项至多 $C\alpha^{1/3}$，因为
$\alpha^2|P|/(P^2+\alpha^2)^{4/3}\le C\alpha^{1/3}$。其余项至少
$\frac13 (P^2+\alpha^2)^{-1/3}|b||e_U|^2$。送 $\alpha\downarrow0$ 即得 $b\ne0$ 时 $e_U=0$。

## 用矩阵常量重建其余坐标

若 $Z\ne0$，令 $\sigma=\|Z\|$，$T=Z|_N:N\to E$，$N_1=N\ominus\ker T$。按秩及方向分片，在每片有光滑的齐次次数 $-1$ 的 $J_Z:E\to N$ 满足 $J_ZT=\operatorname{pr}_{N_1}$。具体取 $(T^{\mathsf T}T)^{-1}T^{\mathsf T}$ 在大于 $\delta\sigma^2$ 的谱上，低于此门槛的谱取零。在所用方向片将全部正特征值限制在 $2\delta\sigma^2$ 以上。用光滑截断延至邻域，取可数多个 $\delta>0$ 即够。零秩时直接取零。

在该片定义
$$
        y=-J_Z c,\qquad q=x+y,\qquad
        P=b\cdot q+\tfrac12\langle Zq,q\rangle-\tfrac13 B(q,q,q).
$$
$X_e q=e_U+\operatorname{pr}_{N_1}e$，$A=Z-B(q)$，且 $A$ 杀掉 $\ker T$。所以
$$
                 X_eP=|b|\,|e_U+\operatorname{pr}_{N_1} e|^2.
$$
为免在 $\sigma\downarrow0$ 时要求 $q$ 有界，在该片使用
$$
                    \Phi=\sigma\arctan(P/\sigma^3).
$$
先乘一份光滑截断，$\sigma/r\le\eta$ 时为零，$\sigma/r\ge2\eta$ 时为一。微分落在截断上的代价至多 $C\eta$，因为 $|\Phi|\le\pi\sigma/2$。其余项为非负，即截断乘
$$
               \frac{X_e P}{\sigma^2[1+(P/\sigma^3)^2]} .
$$
用 (3) 和 Fatou 得该式在每一片几乎处处为零。局部延拓只用于可微测试，按方向所作的限制是 (4) 后已经允许的限制。于是 $b\ne0$ 时 $e\in N\cap\ker Z$。这时 $B(e)=0$ 且 $A e=0$。在 $Z=0$ 时同样成立。

## 速度比根的平方小时

再用齐次测试
$$
                 \Phi(A,b)=\frac{\langle b,A b\rangle}{|b| r^2},
                  \qquad \Phi(A,0)=0 .
$$
它在 $b=0$ 未必可微，故先在原格的连续时间上对绝对连续的复合求导，不先对极限律微分。该式在每个固定单位环上 Lipschitz，导数按两种权有上述界。沿 $v=0$ 的时间集，复合导数几乎处处为零。其余时刻按 (3) 的证明，除去 $w$ 后在单位球上的主项为
$$
       -2|Ae|^2+\langle e,Ae\rangle^2
           -|b| B(e,e,e)-2|b|\langle e,A e\rangle X_e r .          \tag{5}
$$
右侧按三元组连续延到 $b=0$，所以其对 $\pi$ 的积分为零。仍可用相同截断避开共同零点。在 $b\ne0$ 时所有项已为零。在 $b=0$ 时只剩前两项，合计至多 $-|Ae|^2$。于是 $A e=0$ 在整份极限律上几乎处处成立，由闭性得 (2)。

这给出两项直接可用的积分结论，沿 (1) 的整列有
$$
   \int_0^T\frac{|S v|}{R}\,dt=o(L),\qquad
   \int_0^T\frac{w^2}{R^2}\,\|B(e)\|\,dt=o(L).                     \tag{6}
$$
在 (5) 中使用方向 $e$ 的单独坐标至关重要。若只先用正则化光滑测试再令正则参数趋零，就可能漏掉全部 $b=0$ 的质量。
