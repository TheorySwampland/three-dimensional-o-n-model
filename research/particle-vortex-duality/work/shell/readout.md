# 端角傅里叶系数下的整张高斯记录

**有限图推导，待复核。** 将[整数荷一阶式](linear.md)的磁词常数控制到指数增长，再用[共同翻转下的高斯张量](../../../ising-to-o-n/work/xy-cft/pressure/joint.md#求和)求和。允许观测秩、精度表、边强及端点场随图改变。所用参考是纯噪声，归一后的非零傅里叶系数可为复数。

## 记录和误差

记号沿用[指定整数通量](sector.md)。给定自由端角 $A,B$，记录内部一批自旋在以 $A$ 为零角的标架下的坐标
$$
           y_i=\sqrt{\lambda_i}\,e^{-\mathrm i A} z_i+N_i ,
$$
$\lambda_i\ge0$，$N_i$ 为独立标准二维高斯。其纯噪声律记 $\gamma$。固定 $B-A=\varphi$ 时，令 $p(\varphi)$ 为相对 $\gamma$ 的记录密度，$p_+=p(0)$，$\dot p=p'(0)$，$p_+^{[a]}$ 另将所有 $\lambda_i$ 乘 $a$。对整数 $Q$ 记
$$
       p_Q=\frac{\mathbb E_{\rm g}
             [e^{\mathrm i Q(B-A)}p(B-A)]}{R_Q},\qquad
             R_Q=\mathbb E_{\rm g}e^{\mathrm i Q(B-A)} .
$$
这里 $p_0$ 是自由端点的真实密度，$p_{-Q}=\overline{p_Q}$。以 $\mathcal E,\mathcal O$ 为 $y\mapsto-y$ 的偶、奇投影，置
$$
   d_{\mathcal O}^2=\sum_i\lambda_i m_i^2,\qquad
   d_{\mathcal E}^2=\sum_{ij}\lambda_i\lambda_j M_{ij}^2 .
$$
$m_i=\langle X_i\rangle_h,\ M_{ij}=\langle z_i z_j\rangle_h$ 均在两端固定对齐时读取。取 $0<\delta<2,\ 1\le p<\infty$，存在 $a,C$ 只依赖 $\delta,p$，对 $1\le |Q|\le(2-\delta)T$、$\mathcal P=\mathcal E,\mathcal O$ 均有
$$
 \boxed{\begin{aligned}
     \|\mathcal P\dot p\|_p
         &\le C d_{\mathcal P}\|p_+^{[a]}\|_2 ,\\
     \|\mathcal P(p_Q-p_0-\mathrm i Q\dot p/T)\|_p
         &\le C (Q/T)^2 d_{\mathcal P}\|p_+^{[a]}\|_2 .
 \end{aligned}}                                                     \tag{1}
$$
特别地整个实部的变化只付二次，偶投影里保留了两色次数都为奇数的词。所有范数相对 $\gamma$。没有把 $p_Q$ 当作概率密度。

## 任意阶的常数

对长度 $n\ge1$ 的带符号词，用[接场腿权](sector.md#结论) $P_I$，$B(\varphi)$ 表原词在 $A=0,B=\varphi$ 的期望。要用的是
$$
 \begin{aligned}
     |B'(0)|&\le C^n P_I,\\
     |C_Q(\sigma)-C_0(\sigma)-\mathrm i(Q/T)B'(0)|
                         &\le C_\delta^n (Q/T)^2 P_I .              \tag{2}
 \end{aligned}
$$
第一行由有向插入路 $d\lambda=w\,d\nu_I$ 的 $w\le 2^{n/2}$、$|l|\le r$ 给出，此处 $d\lambda$ 只在本节表示该路测度。为核对第二行的常数，令 $D_a=r^a_0/r_0$ 为余图与原图的零通量质量比，$r$ 为涉及插入的接场腿数。按[接场权的降损尾](sector.md#接场腿权下的大幅降损)取 $\tan^2\varphi=1/(4n)$，有
$$
      \int r\,\mathbf1_{\{T_a\le T/4\}}d\nu_I
                                \le C e^{-c T/n}P_I .
$$
这里 $(\cos\varphi)^n$ 有绝对常数下界。坏集上 $D_a\le C\sqrt{1+T}$，故对任意固定 $j\le4$，
$$
 \int_{l\ne0,\,T_a\le T/4}D_a\,d\lambda
                     \le C^n (1+T)^{-j} P_I,\qquad
 \int_{l\ne0}D_a\,d\lambda\le C^n P_I .                              \tag{3}
$$
确实 $\sup_{T\ge0}(1+T)^{j+1/2}e^{-c T/n}\le C_j n^{j+1/2}$，好集上 $D_a$ 一致有界。

由[荷系数上切线](sector.md#荷系数的相邻比)，
$R^a_{Q+l}/R_Q\le R_{Q+l}/R_Q\le e^{C_\delta |l|}$。根据[有向配偶公式 (8)](sector.md#保留全部外腿的方向)，在 $C_Q-C_0$ 中 $l=0$ 的部分非正，反向亦然，故 (3) 和对称差非负给 $|C_Q-C_0|\le C_\delta^n P_I$。当 $T\le n^2$、$n|Q|\ge T$ 或 $|Q|\ge T/8$ 时，吸收至多 $64n^4$ 的因子即可得到 (2)。

剩余范围有 $n^2<T,\ n|Q|<T,\ |Q|<T/8$。逐步使用[一阶式的证明](linear.md#换回插入路)，其 (5) 第一行由 $w\le2^{n/2}$ 和[一次交换 (4)](factorial.md#从自由端点恢复零角)给 $C^nP_I$，第二行改用此处 (3)。好集的单角估计 (3)、(4) 用 $C_0=4$ 即可。所有 $1-R_l^a$ 及真实角协方差的估计至多另乘 $n^2$。因此替换主项时仅在 $C^nP_I$ 外乘固定次数的 $n$ 幂，吸收到 $C_\delta^n$ 即得 (2)。

## 以两枚接场腿支付偶词

记 $P(J)=\langle\prod_{j\in J}X_j\rangle_h$。在 $P_I=\int r\,d\nu_I$ 中，若 $n$ 为奇数，指定一枚接场腿，抽去该路，剩余词用零角 Ginibre 放大回原图。若 $n$ 为偶数，$r>0$ 强制 $r\ge2$，用 $r\le r(r-1)$ 并指定两枚接场腿，一起抽取。于是
$$
  P_I\le
  \begin{cases}
     \displaystyle\sum_j m_{i_j}P(I\setminus j),& n\text{ 奇},\\[2mm]
     \displaystyle\sum_{j\ne k} M_{i_j i_k}
                           P(I\setminus\{j,k\}),& n\text{ 偶}.
  \end{cases}                                                       \tag{4}
$$
每条有标位置按其标号删除，同一顶点的不同插入照常计数。换回实坐标，(2) 的各项仍成立，因展开系数的绝对值和为一。

在 Hermite 展开中，$n$ 阶系数张量是带 $\sqrt{\lambda_i}$ 权的实坐标磁矩。将 (2)、(4) 的余项按全部位置和颜色取 Hilbert–Schmidt 范数，得到上界
$$
      C_\delta^n n^2 (Q/T)^2 d_{\mathcal P}\,
        a^{-(n-j)/2}\sqrt{(n-j)!}\,\|p_+^{[a]}\|_2,
$$
$j=1,2$ 分别对应奇、偶阶，使用剩余的全第一色张量由 $p_+^{[a]}$ 的 $n-j$ 阶系数控制。零阶差为零。由高斯超收缩，第 $n$ 阶对应的 $L^p$ 范数至多再乘 $(1\vee(p-1))^{n/2}/\sqrt{n!}$。选 $a$ 固定充分大即可绝对求和，导数项同样去掉 $(Q/T)^2$，证得 (1)。

等价地，对任意奇或偶的测试 $f\in L^{p'}(\gamma)$，在 (1) 的第二式中与 $f$ 配对并乘回 $R_Q$，得到
$$
 \left|\mathbb E\big[(e^{\mathrm i Q(B-A)}-R_Q)f(y)\big]
           -\mathrm i R_Q(Q/T)\int f\dot p\,d\gamma\right|
    \le C R_Q(Q/T)^2 d_{\mathcal P}\|p_+^{[a]}\|_2\|f\|_{p'} .
$$
此式保留在 $Q$ 与 $T$ 同阶时可能指数小的 $R_Q$。若观测过密使纯噪声参考上的平方密度很大，不能据此控制无噪声整面。
