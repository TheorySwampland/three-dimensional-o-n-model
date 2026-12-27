# 弱轴二次势和一份无限阶偶势的压强幂

**研究推导，待复核。** 三维最近邻，$N\ge5$，$m_*(\beta)=0$。用[强平面的协方差支配](../../../ising-to-o-n/work/ising-ii/lorentz.md#任意分量数的协方差支配)、[横向四腿与换色](../../../ising-to-o-n/work/large-charge/tensorpressure.md#单轴二次权与横向四腿)、[正场周期图的横向平方和](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#一正场周期图上的横向平方和)。输入仅为齐次磁场的每点增压
$$
              \Psi(t)\le C t^{1+\alpha},\qquad 0\le t\le1,
                       \qquad 0<\alpha\le1/5 .
$$
例如[终点场幂](../anisotropy/combine.md#终点横向磁化率与两种稀疏记录)允许任意 $\alpha<7/135$。下文写 $a=\alpha/(1+\alpha)$。

## 结论

取一根坐标 $W$。令 $\phi(x)$ 在 $[0,1]$ 上非降、连续可微，$w\mapsto\phi(w^2)$ 凸，并有收敛表示
$$
               -\phi(x)=c_0+\sum_{k\ge1}c_k(1-x)^k,\qquad c_k\ge0.
$$
以 $\sigma$ 为单点均匀球面律，置 $D(s)=\sigma\phi(W^2)-\phi(W^2)$。包括 $\phi(x)=x$ 及 $\phi(x)=1-(1+\epsilon x)^{-1}$，$0<\epsilon<1/3$。则对平移不变原态 $\mu$、任意 $n$ 点集 $S$、$0\le u\le1$，
$$
 \boxed{\qquad
        \log\mu\exp\left(u\sum_{i\in S}D(s_i)\right)
                          \le C n u^{(1+\alpha)/(1-\alpha)} .
        \qquad}                                                     \tag{1}
$$
常数可读 $\phi$。特别对 $W^2-1/N$ 也有正负两侧的同一估计，因其正侧是其余 $N-1$ 轴的 $1/N-(s^b)^2$ 之和，按 Hölder 即得。对 $N\ge5$ 幂可任取严格低于 $71/64$ 者。

## 留两根空轴再加实场

先在齐次偶周期图上，每处加
$$
                   v D(s_i)+t X_i,\qquad 0\le v\le u,\quad t>0 .
$$
$X$ 与 $W$ 正交，另取 $Y,Z$ 两根正交空轴。记该图平均为尖括号，
$$
       M=\langle X_i\rangle,\qquad B=\langle D(s_i)\rangle,\qquad
                    T_{ij}=\langle Y_iY_j\rangle .
$$
其中 $M\ge0$，$\langle Y_i^2\rangle=\langle Z_i^2\rangle$。有
$$
       0\le B\le C\big[M^2+v\sum_j T_{ij}^2\big].                   \tag{2}
$$

第一步，$W_i^2$ 的边缘被先验随机支配。把 $i$ 处整根自旋留出，按普通边、$tX$ 及 $v c_k(\sum_{b\ne W}(s^b)^2)^k$ 展开，所有系数非负。在其余各点作实配对，只剩常数、$s_i$ 在非 $W$ 轴上的坐标单项式、以及回到 $i$ 点的路给出的 $s_i\cdot s_i=1$ 的乘积。确实每条从 $i$ 出发的线若没有回到 $i$，就终止于一枚标了非 $W$ 色的外腿。固定 $W_i^2$ 平均其它方向后，剩余各项均为 $1-W_i^2$ 的非负整数幂乘非负数。故密度相对先验非增。单调耦合及导数上界给
$$
     0\le B\le \|\phi'\|_\infty(1/N-\langle W_i^2\rangle).
$$

第二步，以 $Y,Z$ 为强平面，弱轴势的对数凹性给
$$
                 \langle X_i^2-Y_i^2\rangle\le M^2 .
$$
再在 $Y,W$ 之间转动，取 $\dot Y=W,\ \dot W=-Y$，得到
$$
  \langle Y_i^2-W_i^2\rangle
       =2v\sum_j \langle Y_i W_i Y_j W_j\phi'(W_j^2)\rangle
       \le 2v\|\phi'\|_\infty\sum_j\langle Y_iW_iY_jW_j\rangle .
$$
末步先给定绝对值，$Y,W$ 的符号是独立零场铁磁。下面还要用
$$
         0\le\langle Y_iW_iY_jW_j\rangle
             \le\langle Y_i Z_i Y_j Z_j\rangle\le T_{ij}^2.         \tag{3}
$$
中间换色在第一步的正展开上作。$W$ 的两腿只能通过普通路互连，改成 $Z$ 色，其权不变。新增的 $Z$ 标签保留编号，故由它们相连的路可逆改回。若 $i=j$，允许这两个标签原地配对。

最后一项可直接按[横向四腿 (2)](../../../ising-to-o-n/work/large-charge/tensorpressure.md#单轴二次权与横向四腿)的证明。在 $j$ 增加实源 $hY_j$，用 $Z$ 和另外一根空轴对 $Y$ 的方差作支配，即
$\operatorname{Var}_h Y_i\le\langle Z_i^2\rangle_h$。这一步留下的空轴数解释了 $N\ge5$。零处取等。对 $h$ 作二阶展开，再用 $Y,Z$ 共同旋转给
$\langle Y_i^2Y_j^2\rangle-\langle Z_i^2Y_j^2\rangle=2\langle Y_i Z_iY_j Z_j\rangle$，恰给所需上界。最后按 $X^2+(N-2)Y^2+W^2$ 的期望为一，得 (2)。

由 $X,Y$ 的整体转动有 $t\sum_j T_{ij}=M$。周期非零频率的红外界沿用[横向平方和](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#一正场周期图上的横向平方和)的证明，因为所有点有相同的单点先验，平移差棋盘仍适用。于是
$$
             \sum_j T_{ij}^2\le C\sqrt{M/t}+M^2/(t^2 V) ,           \tag{4}
$$
其中 $V$ 为体积。

## 同时解两个小量

固定 $0<u\le1$，置
$$
          t=u^{1/(1-\alpha)},\qquad M_*=t^\alpha,\qquad
                            u=t/M_* .
$$
对任意 $v\in[0,u]$，令 $M,B$ 暂记有限周期的任意共同极限值。由 (2)、(4)，
$$
                         B\le C\big[M^2+u\sqrt{M/t}\big].
$$
在有限图上，上述改权对原图的相对熵除以体积至多为 $t M+v B$，因为相对原图的每点增压按 Jensen 非负。以任意齐次场 $sX$ 作熵对偶，送至同一子列极限，得
$$
                  sM\le t M+u B+C s^{1+\alpha},\qquad 0\le s\le1 .
$$
故 $M^{1+1/\alpha}\le C(t M+u B)$，取 $s$ 为 $M^{1/\alpha}$ 的小固定倍即可。

若 $M\ge M_*$，由 $\alpha\le1/5$，
$$
                   u\sqrt{M/t}\le M^2,\qquad t M\le u M^2 .
$$
确实第一式只需在 $M=M_*$ 时检验，即 $t\le M_*^5$。于是 $M^{1/\alpha-1}\le C u$，得 $M\le C M_*$。若 $M<M_*$ 亦足够，两种情况均给 $B\le C M_*^2$。对固定 $u$ 此界适用于所有 $v$ 的上极限，不需要热力学导数存在。有限图上沿 $v$ 积分后取体极限，移去正场使压强降低，故
$$
    \lim_{V\to\infty} V^{-1}\log
       \left\langle e^{u\sum_i D(s_i)}\right\rangle_{0,0}
             \le \Psi(t)+C u M_*^2\le C u^{(1+\alpha)/(1-\alpha)} .
$$
按[逐点棋盘](../anisotropy/range.md#增压与一个行列式)，在 $S$ 内加势、其它位置取零，再取极限就得到 (1)。本页没有对温度或强弱差假定磁化单调。
