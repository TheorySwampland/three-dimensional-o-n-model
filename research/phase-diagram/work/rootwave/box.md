# 以同场横核的一次矩控制任意分量的实窗误差

研究推导，待复核。三维最近邻铁磁球面，任意固定 $N\ge2$，任意正逆温度。记 $\pi$ 为无场偶周期极限。对长方体 $R$，取实场 $hX$ 的局部增压与误差
$$
     p_R(h)=|R|^{-1}\log\pi e^{h X_R},\qquad
     d_R(h)=P(h)-p_R(h)\ge0.
$$
$X_R$ 是第一分量在 $R$ 中的和，$P$ 为齐次实场体增压。误差非负由实场棋盘。记 $B_L=[1,L]^3$，一根横向分量在齐次实场中的二点为 $T_h$，置
$$
               J(h)=\tfrac12 h^2\sum_{x\in\mathbb Z^3}
                                           |x_1|T_h(x).
$$

## 结论

对 $0<\alpha<1/2$，有绝对常数 $C$ 使所有 $h>0$、$L\ge1$ 满足
$$
 \boxed{\qquad
        L d_{B_L}(h)
         \le C e^{C/\alpha^2}
                    \int_0^h (h/t)^\alpha J(t)\,\frac{dt}t .
         \qquad}                                                     \tag{1}
$$
因此对任意 $\gamma>0$，$a>0$，
$$
      \int_0^a h^{-\gamma}\sup_{L\ge1} L d_{B_L}(h)\,\frac{dh}h
           \le C_\gamma\int_0^a h^{-\gamma} J(h)\,\frac{dh}h .
                                                                    \tag{2}
$$
同一估计适用于边长各取 $L$ 或 $2L$ 的长方体。这给出[单边撤场](mirror.md)在三个方向上的合并，对所有 $N$ 用一个齐次实场量。对于 $N=2,3,4$ 已有更强的逐点同场比较，见[三、四分量的两组场](../pressure/fill.md#三四分量的两组场)及其 XY 输入。与[条带分解 (1)](../response/stripe.md#结论)不同，这里不经过互补单荷的表面增压来估计右端，代价为读小于 $h$ 的场。下文只对先验有限性使用条带分解。没有假设磁化消失。

## 不同场强时先反射再铺满

令 $R=R_k(L)$ 的前三根坐标中，前 $k$ 根的边长为 $2L$，其余边长为 $L$，$k=0,1,2,3$。对 $k\ge1$ 沿第 $k$ 轴镜像平分 $R$，以 $f,g$ 为两半的指示表。取[单边虚角](mirror.md#单边的虚角)的记号 $F,D,B$，均在 $\pi$ 中计算。有限窗传极限只需它们在有限偶周期上的反射及有界局部观测。写 $V=|R|$。

对 $r\ge s>0$、$\theta>0$，有
$$
 \boxed{\quad
     \tfrac12\theta^2 B(r,s)
         \le D(r,s)+\tfrac12 V d_R(s)
                               + C\, \frac V L e^{2\theta} J(s) .
       \quad}                                                       \tag{3}
$$
确实单边虚角下界及反射给右侧 $D(r,s)+L_{s,s}(2\theta)/2$。以整体转角不变及解析延拓将 $L_{s,s}(2\theta)$ 写成两半分别取虚角 $\theta,-\theta$ 的归一增压。把未归一分子作共轭棋盘。具体在边长 $n=2^j L$ 的偶周期上取 $j\ge2$，先在各轴反射倍增，镜射同时作复共轭。所有场源可写成两类非负表，故每次对数均为实。由[棋盘反射](../response/stripe.md#一个平切的交叉代价)，分子的对数乘 $n^3/V$ 不超过全铺后的对数。

全铺表的每点场均为 $s X$ 转虚角 $\pm\theta$。在各轴的长度 $L$ 网格块内符号恒定，令 $A_+,A_-$ 为两种符号的点集。由[同场相对角矩阵](pencil.md#一张矩阵的两次压缩)，铺满后的对数至多
$$
     n^3 P_n(s)+ 2\sinh^2\theta\,s^2
                     \sum_{i\in A_+,j\in A_-} T_{s,n}(j-i).
$$
这里 $P_n,T_{s,n}$ 分别是周期齐次实场增压和横向核。给定最短位移 $x$，连接不同符号的起点比例至多为 $\sum_i|x_i|/L$，按每轴可能越过的网格面计数。因此末项除以 $n^3$ 的上极限至多 $C e^{2\theta}J(s)/L$，使用[正场指数尾](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)。减去原始分母 $V p_R(s)$ 得 (3)。

## 对所有盒同时吸收

固定上限 $h$。令 $V_R(r)=\int_0^r B(r,s)\,ds/s$，定义
$$
 \begin{aligned}
   U&=\sup_{L,\ 1\le k\le3}\frac{L}{|R_k(L)|}
                      \int_0^h r^{-\alpha}V_{R_k(L)}(r)\,\frac{dr}r,\\
   E&=\sup_{L,\ 0\le k\le3} L
                      \int_0^h r^{-\alpha}d_{R_k(L)}(r)\,\frac{dr}r,\qquad
   I=\int_0^h t^{-\alpha}J(t)\,\frac{dt}t .
 \end{aligned}
$$
这些量均有限。由[撤去反荷 (1)](../response/release.md#两次添加的顺序)取固定虚角以及[平切盒的交叉代价 (4)](../response/stripe.md#一个平切的交叉代价)，
$B(t,t)\lesssim L^2\Sigma(c t)$。这里 $\Sigma$ 为互补单荷的表面增压，按[有限盒上界](upper.md#有限盒和体极限)在原点为 $O(\sqrt t)$。因此[三角区域内的吸收](mirror.md#三角区域内的吸收)给出 $U<\infty$，$I<\infty$ 同理由[同场比较 (1)](moment.md#方向和常数)得到。$E$ 的有限性也可由下一步推出。

镜像平分时恰有
$$
      d_{R_{k-1}(L)}(r)=d_{R_k(L)}(r)
                       +\frac2{|R_k(L)|}D(r,0),
        \qquad D(r,0)\le\int_0^r V_{R_k(L)}(t)\frac{dt}t .
$$
从给定的 $R_k(L)$ 逐次放大到 $R_3(L)=R_0(2L)$ 后继续。逐点有 $d_{R_0(2^j L)}(r)\to0$，因固定实场内外界的影响至多按边数计。故这些非负差额之和正好给原误差。每一层至多三项，归一化后的几何和不超过二。逐项先在 $r$ 上积分或取 $r=h$ 即得
$$
            E\le12 U/\alpha,\qquad
                  \sup_{L,k} L d_{R_k(L)}(h)\le12 h^\alpha U .
                                                                    \tag{4}
$$

在 (3) 取 $\theta=K+\tfrac\alpha4\log(r/s)$。与[单边估计](mirror.md#三角区域内的吸收)一样，用 $D(r,s)\le\int_0^r V_R(t)dt/t$。三项依次给
$$
           U\le\frac8{\alpha^2 K} U
                   +\frac4{\alpha K} E+
                       \frac{C e^{2K}}\alpha I,\qquad K\ge1.
$$
其中第二项利用 $\int_s^h(s/r)^\alpha\theta^{-2}dr/r\le4/(\alpha K)$，第三项利用 $(s/r)^\alpha e^{2\theta}=(s/r)^{\alpha/2}e^{2K}$。取 $K=128/\alpha^2$ 后前两项之和由 (4) 至多 $U/2$。再用 (4) 得 (1)。令 $\alpha=\min(\gamma/2,1/4)$ 后交换非负积分得 (2)。

若 $J(t)\le C(t/h)^\delta J(h)$ 于 $0<t\le h$，其中 $\delta>0$，则 (1) 取 $\alpha<\min(\delta,1/2)$ 即给 $L d_{B_L}(h)\lesssim_{C,\delta}J(h)$。不加这一条件时，(2) 仍然允许非单调的 $J$。尚未由这些实窗误差反推 $\Sigma$ 的同阶上界。
