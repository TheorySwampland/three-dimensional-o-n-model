# 大点荷在短于平方根的距离及高阶差分

**研究推导，待复核。** 固定[大点荷极限](macroscopic.md#结论)的同一 GG 层及极限次序，$H$ 扣除完整的格 Maxwell 能。此前的宏观点以荷量的平方根为距离单位。若异号荷在此单位下合并，可改用偶极或更高阶矩选定长度。该方法还区分两次极限的次序。

## 结论

取固定 $w\in\mathbb Z^3\setminus\{0\}$、$k\ge1$，正整数 $b,n$ 满足 $b\to\infty$、$n/\sqrt b\to0$，包括 $n$ 固定。定义整数表
$$
         q_{b,n}^{(k)}
             =b\sum_{j=0}^k(-1)^j\binom kj\delta_{jnw}.
$$
记 $G(x)=1/(4\pi|x|)$，令
$$
   \psi_{k,w}(x)=(w\cdot\nabla)^kG(x),\qquad
   g_{k,w}(x)=-\nabla\psi_{k,w}(x)\qquad(x\ne0) .
$$
有
$$
 \boxed{\quad
      \lim\frac{-\log H_{q_{b,n}^{(k)}}}
                    {(b n^k)^{3/(k+2)}}=
       D_k(w):=
       \min_{\operatorname{div}v=0,\,v\in L^2}
        \left(\frac{\|v\|_2^2}{2c}+\int R(g_{k,w}+v)\right)
                  \in(0,\infty).
       \quad}                                                       \tag{1}
$$
$\psi_{k,w}$ 和 $g_{k,w}$ 在积分中只按点外函数取值，特别不把偶极场当作局部可积函数处理。$D_k$ 也可对非零实向量按右端定义，$D_k(\alpha w)=|\alpha|^{3k/(k+2)}D_k(w)$。同样的 (1) 适用于任意固定整数步模板乘 $b$、位置放大 $n$，只要其 $0,\ldots,k-1$ 阶多项式矩全为零，且第 $k$ 阶给出非零的点外势；相应常数见证明。

对单位方向 $u$ 和 $k=1$，合并[另一端的联合极限](dilute.md#轴向距离远大于荷量的平方根)，有
$$
 \lim_{n\to\infty}\lim_{b\to\infty}
       \frac{-\log H_{b(\delta_0-\delta_{nu})}}{bn}=D_1(u)>0,
 \qquad
 \lim_{b\to\infty}\lim_{n\to\infty}
       \frac{-\log H_{b(\delta_0-\delta_{nu})}}{bn}=h_* .
                                                                    \tag{2}
$$
第二式也由[定层化学势公式 (6)](../current/chemical.md#两个热端点和全部中间态)直接得到。故在[零宽度的参数段](../diagonal/bias.md#结论)这两个极限**确实不同**。未断言正平台时两个常数之间的严格次序。

## 宏观长度与外区极限

取
$$
              L=(b n^k)^{1/(k+2)},\qquad
              \frac nL=(n^2/b)^{1/(k+2)}\longrightarrow0.
$$
写 $\psi_L=G_{\rm lat}q_{b,n}^{(k)}$。在除以 $L$ 的位置离零的任意紧集上，
$$
             L^{j-1}D^j\psi_L
                    \longrightarrow\nabla^j\psi_{k,w},
                               \qquad j=0,1,2 .                    \tag{3}
$$
$D^j$ 可按各个坐标取混合差分。将 $k$ 次长度 $n$、步向 $w$ 的差分，各自沿 $n$ 个固定步望远镜展开，得到 $n^k$ 项。每项的格 Green 差分总阶为 $k+j$，偏移有界于 $C_{k,w} n=o(L)$。按[格核余项分壳](cluster.md#完整-maxwell-扣除在远处的符号)，任一固定 $l$ 阶格差的余项都是 $O_l(|z|^{-3-l})$，因每壳只需乘 $l$ 个有一阶零点的符号。主项普通差分则为导数加 $O_l(|z|^{-2-l})$，故 $b n^k=L^{k+2}$ 给出 (3) 及外部尾
$$
                |D\psi_L(z)|\le C_{k,w} L^{k+2}|z|^{-k-2}
                                                   \quad(|z|\ge L).
$$
由此 $L^{-3}$ 乘半径 $A L$ 以外的平方和至多 $C_{k,w} A^{-2k-1}$，$A\ge1$。

一般模板写为 $\sum_i a_i\delta_{v_i}$，$v_i\in\mathbb Z^3,\ a_i\in\mathbb Z$。此时 $q=b\sum a_i\delta_{n v_i}$，点外势换为
$$
             \frac{(-1)^k}{k!}\sum_i a_i (v_i\cdot\nabla)^k G .
$$
因低次矩消失，Laurent 多项式 $\sum_i a_i z^{v_i}$ 在 $(1,1,1)$ 消失至 $k$ 阶。先乘一个单项式去负幂，再对 $z-1$ 展开，每项至少含 $k$ 个坐标差分。按上述望远镜处理，严格高阶项在固定紧集还多一个 $O(n/L)$，外部尾同上。若模板的 $k$ 阶部分给出纯 Laplace 型而在点外为零，则该次缩放只给零极限，严格正性还需另找首个非零项。

## 局部原格接合

在原点附近取一份紧支光滑截断 $\chi=1$，令 $U_L=-D(\chi(\cdot/L)\psi_L)$，其余同[平滑散度公式 (2)](macroscopic.md#将大荷移到一层光滑的散度)。极限的 $U=-\nabla(\chi\psi_{k,w})$ 在点外定义，$f_*=-\operatorname{div}U$ **先在点外取普通导数**，再以零补入原点附近。$f_*$ 光滑紧支且积分零。确实 $g_{k,w}-U$ 在原点附近为零，远处有可积的平方，穿过大球的通量为零，且其全空间散度就是 $f_*$。在格上 $q_{b,n}^{(k)}-\partial U_L$ 在整个原点邻域精确为零。于是 (3) 和尾界逐项给出该页 (2)，没有对 $U_L$ 最大值作估计。

[位移平方 (3)](macroscopic.md#将大荷移到一层光滑的散度)是有限格恒等式，仍然成立。其后的[局部压强上界](macroscopic.md#局部压强上界)和[试探律](macroscopic.md#局部试探律)只要求外区紧集一致收敛、剩余散度的全域一致收敛、原格散度为整数，以及遗漏区采用中心为 $\operatorname{round}U_L$ 的整数参考。其中近原点的共轭函数按整项
$$
                 p(a+U/c)-a\cdot U-|U|^2/(2c)
$$
积分，仍被 $c|a|^2/2$ 与其减去固定常数夹住。该处不拆开任何含 $U$ 的不可积项。对任一光滑紧支 $w'$ 且 $\operatorname{div}w'=f_*$，该页 (7) 构造的实背景与 $U_L$ 之差全域有界，因此近原点的代价仍按体积控制。故可用全部变分结论，以 $g_{k,w}-U$ 为固定的 $L^2$ 梯度，得到 (1)。

若该最小值为零，则 $v=0$，且点外连续向量场 $g_{k,w}$ 值在 $\mathbb Z^3$ 内，故恒为零。沿 $w$ 所在正射线取 $G$ 的方向导数即排除。一般模板同样只需点外势不恒为零。齐次性则由 $g_{k,w}$ 对位置的 $-k-2$ 次齐次及 $R(-v)=R(v)$，缩放积分变量直接得到。
