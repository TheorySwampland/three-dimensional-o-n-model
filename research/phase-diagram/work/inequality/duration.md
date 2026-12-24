# 局部升维的 Laplace 表示与多点下界

研究推导，待复核。任意有限铁磁零场球面图，整数 $N\ge2$，$\alpha=N/2$，边强 $J_{ij}\ge0$。沿用[禁配图](polygon.md)的 $W(D)$。以下用普通球面配对闭圈的访问集合，而不必选择禁配图的处理顺序。

## 结果

按边指数展开、各点半边球面配对，每圈权为 $N$，在全图上归一化。$\lambda$ 遍历这份随机配对的闭圈，$V(\lambda)$ 表示它访问的不同点组成的集合。记
$$
     L(D)=\frac1\alpha\mathbb E\sum_\lambda
                              \big(|D\cap V(\lambda)|-1\big)_+ .
$$
则
$$
  \boxed{\qquad W(D)\ge \exp(-L(D))\ge
         \exp\left(-\sum_{\{i,j\}\subseteq D}c_N(b_{ij})\,q_{ij}\right),
         \quad b_{ij}=\min\left(\sum_u J_{iu},\sum_u J_{ju}\right).\qquad}    \tag{1}
$$
$q_{ij}=(N\langle C_{ij}^2\rangle-1)/(N-1)\le G_{ij}^2$，其中 $C_{ij}=s_i\cdot s_j$，$G_{ij}=\langle C_{ij}\rangle$。$c_N(b)$ 是下文 (6) 的单键函数，在任意有界强度区间上一致有界，$c_N(0)=(N+2)/N$。即使两两禁配概率之和超过一，该下界仍可用于自避路的精确权。特别在三维周期图上，可将 $c_N(b_{ij})$ 统一取作 $c_N(6\beta)$。

## 末次积分的实维数

对实 $t\ge0$，用[最后一步升维](polygon.md#只在最后一步升维)的规则先作 $D$ 外的配对，余下有效图的球面矩按 $N+2t$ 维的配对公式计算。结果除以原配分记为 $W_t(D)$，所以 $W_0(D)=1$，$W_1(D)=W(D)$。设 $d_i$ 是普通展开图在点 $i$ 的半度，$\ell_D$ 是访问 $D$ 至少一次的不同闭圈的个数。则
$$
      W_t(D)=\mathbb E\left[
          (1+t/\alpha)^{\ell_D}
            \prod_{i\in D}\frac{(\alpha)_{d_i}}{(\alpha+t)_{d_i}}\right].
                                                                        \tag{2}
$$
因为只需改变这些闭圈的圈权和 $D$ 中的球面分母，保持原图各处的实际配对。这里 $(x)_k=x(x+1)\cdots(x+k-1)$。

$W_t(D)$ 是某个非负随机变量的 Laplace 变换。为证这一点，在有效图上按一个固定次序逐点积分。每一步先删除所有自环，因单位球面上自环恒为一。设本点剩下 $2m$ 条半边。配对每两条半边后，将它们余下的两端直接用一条边连接，局部配对系数是 $[2^m(\alpha+t)_m]^{-1}$。此处删去自环的等式及逐点配对公式对任意整数维都成立，对每张有限图均为维数的有理函数恒等式，故对所有所用实维数成立。在零维移 $t=0$ 下作全过程的归一化抽样，每一步给每个 $0\le j<m$ 附加一份独立的率为 $\alpha+j$ 的指数时间，所有附加时间相加记作 $T_D$。乘各步的 Laplace 变换即可得到
$$
                            W_t(D)=\mathbb E e^{-tT_D}.                 \tag{3}
$$
这同时证明有效图求和的收敛。$T_D$ 的均值有限，因为所加时间数至多原展开图的总边数，后者有各阶指数矩。

对 (2)、(3) 在 $t=0$ 取右导数。局部导数和总圈数都受总边数的常数倍控制，且 (2) 中被积量在 $0\le t\le1$ 受总边数指数控制，故可直接求导。得到
$$
        \mathbb E T_D
           =\sum_{i\in D}\mathbb E\sum_{j=0}^{d_i-1}\frac1{\alpha+j}
                         -\frac1\alpha\mathbb E\ell_D .
$$
单点 $D=\{i\}$ 时有效图只有自环，$W_t(D)=1$。故每个 $i$ 的和恰为 $\mathbb E\ell_{\{i\}}/\alpha$，代回得到 $\mathbb E T_D=L(D)$。Jensen 给 $W_t(D)\ge e^{-t L(D)}$。尤其对不交点集 $A,B$，
$$
             L(A\cup B)-L(A)-L(B)
                =\frac1\alpha\mathbb E\#\{\lambda:
                             V(\lambda)\cap A\ne\varnothing,\
                             V(\lambda)\cap B\ne\varnothing\}.         \tag{4}
$$
此外 $L(D)$ 是超模函数，因为对每条闭圈，$|D\cap V(\lambda)|$ 是模函数，其减一后的正部是超模的。没有由此推出 $\log W(D)$ 的次模性。

## 两点函数控制闭圈数

在 $D=\{i,j\}$ 时，记 $x=C_{ij}$。把其余自旋积分成两端权 $K(x)$，则由球面内积的密度，
$$
       W_t(\{i,j\})=
        \frac{\langle (1-x^2)^t\rangle}
             {\mathbb E_0(1-x^2)^t},\qquad
       L(\{i,j\})=\mathbb E_0\log(1-x^2)-\langle\log(1-x^2)\rangle .
$$
下标零指独立均匀的两方向。实际上两端有效图去掉自环后只剩这两点之间的平行边。令 $K(x)=\sum_{n\ge0}a_n x^n/n!$。按权 $a_{2m}\mathbb E_0 x^{2m}/(2m)!$ 归一化抽取 $m\ge0$。利用 $\mathbb E_0 x^{2m}=(1/2)_m/(\alpha)_m$ 及升维后的对应式，
$$
             q_{ij}=\mathbb E\frac{m}{\alpha+m},\qquad
             L(\{i,j\})=\mathbb E H_m,\qquad
             H_m=\sum_{k=0}^{m-1}\frac1{\alpha+k}.                    \tag{5}
$$
由[两端导数对数凹性](../../../ising-to-o-n/work/longitudinal-zero/terminal.md)，$a_n\ge0$，连通时全部严格正且 $a_{n+1}/a_n\le a_1/a_0$。把一个端点在两方向张成的平面内旋转，在 $x=0$ 处对 $x$ 的导数对应单位速度，故 $a_1/a_0\le b_{ij}$，取哪个端点均可。因而上述 $m$ 的权相对于单边权
$$
                         u_m(b)=\frac{(b^2/4)^m}{m!(\alpha)_m}
$$
在 $b=b_{ij}$ 时的比值不增。

定义
$$
         c_N(b)=\frac{\sum_{m\ge1}u_m(b)H_m}
                         {\sum_{m\ge1}u_m(b)\,m/(\alpha+m)}
          \quad (b>0),\qquad c_N(0)=\frac{\alpha+1}\alpha .            \tag{6}
$$
在 $m\ge1$ 上 $H_m(\alpha+m)/m$ 递增。确实相邻差乘 $m(m+1)$ 后为 $m(\alpha+m+1)/(\alpha+m)-\alpha H_m>0$，因为 $\alpha H_m\le m$。两种权再同乘 $m/(\alpha+m)$，一维反向单调比较即给 $L(\{i,j\})\le c_N(b_{ij})q_{ij}$。断开时两侧同为零。相同的权比比较还给 $c_N(b)$ 随 $b$ 不减，级数在有限 $b$ 收敛，零点的极限取自首项。对每条闭圈用 $(k-1)_+\le \binom{k}{2}$ 即完成 (1)。

## 给定其余配对的单点公式

固定 $i\notin D$，先暂不配对 $i$。给定边重数及其余配对，点外有 $d_i$ 段从 $i$ 返回 $i$ 的路，记其中经过 $D$ 的段数为 $k$。以 $W_t(D)$ 在 (2) 的被积量倾斜原配对律并归一化，记为 $\mathbb P_{D,t}$。则
$$
            \frac{W_t(D\cup\{i\})}{W_t(D)}
               =\mathbb E_{D,t}\frac{(\alpha)_k}{(\alpha+t)_k}.       \tag{7}
$$
特别在 $t=1$，由[擦圈后的单点公式](erase.md#记号和结论)，$P_D^{\mathbf1}$ 下完整路命中 $i$ 的概率为 $\mathbb E_{D,1}[k/(\alpha+k)]$。

为证 (7)，对剩下的 $d_i$ 段补配对。在原律下，其最终同圈分组服从参数 $\alpha$ 的 Ewens 置换的循环分组，因为 $q$ 段并为一圈给 $2^{q-1}(q-1)!\,N^{1-q}$。在 (2) 计算 $W_t(D)$ 时只需数碰到那 $k$ 段的循环数。删除其它段后为同参数的 $k$ 元置换，故这一部分的条件平均因子为 $(\alpha+t)_k/(\alpha)_k$。计算 $W_t(D\cup\{i\})$ 时，所有循环都计入，所得比抵消新增的点 $i$ 的局部分母比。两者都保留同一份不经过 $i$ 的闭圈因子，故取前者的倾斜律给 (7)。
