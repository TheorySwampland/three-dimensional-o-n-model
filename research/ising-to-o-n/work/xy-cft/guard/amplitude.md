# 把一份上半壳的普通信息换成纠缠熵

**有限图定理，研究推导待复核。** 对时间反射对称的自由盒测出一部分零面真角，余下的两端若在上半图内可用一张真角表分开，则平均纯态熵可用两项经典互信息控制。这里不求[同一壳角的反射对角积分](../entropy/collar.md#用经典总变差和单个对角积分估计尾熵)，也不假设给定任意角型后的逐点比较。

## 正的秩一分解

先给定经典记录 $M=m$。记 $X,Y$ 在这个条件下的边缘概率为 $p_m^X,p_m^Y$，乘积为 $q_m$，联合律为 $p_m=k_m q_m$。在 $L^2(p_m^X)\otimes L^2(p_m^Y)$ 上取单位向量 $\psi_m=\sqrt{k_m}$。设另有一份记录 $T$，写
$$
 f_t(x,y)=\frac{dP_{T\mid m,x,y}}{dP_{T\mid m}}(t),\qquad
 H_t(x,y)=\psi_m(x,y) f_t(x,y).
$$
假定对几乎每个 $m,t$ 有可测的非负分解
$$
                  H_t(x,y)=a_t(x)b_t(y).                          \tag{1}
$$
给定 $m$ 后的 $t$ 积分采用 $P_{T\mid m}$，故 $\int H_t\,dP_{T\mid m}=\psi_m$。令 $S_m$ 为 $\psi_m$ 的纠缠熵，以下所有对数为自然对数。则
$$
 \boxed{\quad
   E S_M\le C\left[1+ I(X:Y\mid M)+I(XY:T\mid M)\right].
       \quad}                                                      \tag{2}
$$
这里 $XY$ 表示两端合读。式 (2) 对任意满足 (1) 的有密度模型成立。

对实参数 $u\ge0$，取光滑函数 $0\le\chi\le1$，在 $(-\infty,0]$ 为一，在 $[1,\infty)$ 为零。用
$$
       H_t^{(u)}=H_t\chi(\log H_t-u)
$$
截断，零处取零。置 $h(v)=e^v\chi(v)$，则 $h,h''$ 可积，$\widehat h$ 亦可积。Fourier 反演给
$$
 H_t^{(u)}(x,y)=\frac{e^u}{2\pi}\int_{\mathbb R}
     \widehat h(\xi)e^{-i\xi u}
             a_t(x)^{i\xi} b_t(y)^{i\xi}\,d\xi .                    \tag{3}
$$
零值的虚次幂统一取零。各因子在各自概率下二阶范数至多为一。因此将此核看作积分算子，迹范数至多 $Ce^u$。同样的界适用于
$F_m^{(u)}=\int H_t^{(u)}dP_{T\mid m}$。不用对 $a_t,b_t$ 单独作截断。

因为 $0\le\psi_m-F_m^{(u)}\le\psi_m$，按实际的联合律有
$$
 \begin{aligned}
   \|\psi_m-F_m^{(u)}\|_2^2
       &\le \int \psi_m(\psi_m-F_m^{(u)})\,dq_m\\
       &\le P\{\log H_T(X,Y)>u\mid M=m\}.
 \end{aligned}                                                      \tag{4}
$$
记 $\lambda_i(m)$ 为 $\psi_m$ 的降序 Schmidt 系数平方。用 $F_m^{(u)}$ 前 $n$ 个奇异向量逼近，尾部的奇异值平方和至多 $\|F_m^{(u)}\|_1^2/n$，这里 $\|\cdot\|_1$ 为迹范数。于是
$$
       E\sum_{i>e^{4u}}\lambda_i(M)
             \le 2P\{\log H_T(X,Y)>u\}+Ce^{-2u}.                  \tag{5}
$$
用正比于 $i^{-2}$ 的概率作相对熵参考并对 $\log i$ 作层集积分，
$$
 E S_M\le \log\Big(\sum_{i\ge1}i^{-2}\Big)
                 +8\int_0^\infty E\sum_{i>e^{4u}}\lambda_i(M)\,du .
$$
而在实际联合律下
$$
      \log H_T(X,Y)=\tfrac12 i(X:Y\mid M)+i(XY:T\mid M),          \tag{6}
$$
$i$ 为信息密度。每项信息密度的负部满足 $P\{i<-u\}\le e^{-u}$。因此 (5) 的积分只付 (2) 所列的费用。

## 小信息时

令 $d=\min(1,I(X:Y\mid M))$。与乘积向量 $1\otimes1$ 的内积是两律的 Hellinger 亲和度，对 $p_m$ 下的 $k_m^{-1/2}$ 用 Jensen 即得
$$
            E[1-\lambda_1(M)]\le d .
$$
分出首项后用同一个 $i^{-2}$ 参考。二元熵至多 $d\log(e/d)$，积分上界可与 $d$ 取小。若 $p>1$ 且 $\|(\log H_T(X,Y))_+\|_p\le K$，则
$$
           E S_M\le C_p(1+K)d^{1-1/p}.                           \tag{7}
$$
确实 $\int_0^\infty\min(d,K^pu^{-p})\,du\le C_p K d^{1-1/p}$，指数尾积分为 $O(d\log(e/d))$。取 $d=0$ 时两端独立，结论直接成立。

## 对称自由盒上的实现

取三维最近邻铁磁 XY，时间零面为 $\Pi$。在有限时间对称自由盒中，$M,X,Y$ 依次为 $\Pi$ 的三组互不相交真角，合起来读满该面。给定 $M$ 的值以后，测量所得的零面条件态在其余两组上仍纯，波函数为平面条件密度的平方根。分别除以两边缘密度的平方根，恰为上面的 $\psi_m$，所用变换在两侧各自酉。

在闭上半盒中，取一组正时间顶点 $T$，与 $M$ 的位置合起来将 $X,Y$ 分开。固定 $m,x,y$ 后，以上半盒的 Gibbs 指数计权，零面内的键只用半权。再固定 $T=t$ 后将上半盒余点积分，记振幅为 $A_t(x,y)$，用 Haar 积分记 $A=\int A_t\,dt$。则
$$
 p_m(x,y)=\frac{A(x,y)^2}{\int A^2},\qquad
 p(t\mid m,x,y)=\frac{A_t(x,y)}{A(x,y)} .
$$
这是[上半振幅分解](../../ising-ii/screen.md#从平方根态到两项经典信息)。所以 $H_t$ 正比于 $A_t$ 除以两边缘 Haar 密度平方根的乘积，比例因子只依赖 $m,t$。分隔使 $A_t$ 按连通分支分为两端的乘积，给 (1)。在有限盒中各密度连续严格正。因子可由各自分支上的积分取得，满足 (3) 的可测性要求。故 (2) 及 (7) 直接适用。此步只用时间反射、正权和图分隔，也可用于一般球面自旋。
