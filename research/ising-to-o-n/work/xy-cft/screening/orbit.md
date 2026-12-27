# 真场偶部的近闭一形式

**S55，固定共形聚点上的推导，待复核。** 使用[真场偶部的球面推进](boost.md)。在三球面的共形群上，若一形式由有限张光滑表给出，且曲率指数小，就可在普通概率空间上积成一个有多项式矩的随机变量，允许指数小的误差。只用一个略大于一的矩。最后应用于[整球的运动](../rayleigh/group.md)。这里没有把所得随机变量写成一个小盒读数的球面积分。

## 量词和结论

沿用上页的 $G,K,o,a_t,U,Q$。用 $\mathfrak g$ 的固定内积测有限维张量，取 $K$ 不变的内积。设 $\theta=\theta_N$ 是 $\mathfrak g$ 上取值于普通真场 $L^u$ 的光滑一余链，$u>1$。把它视为 $G$ 上的等变一形式，左平移标架下在 $g$ 的值为 $U_g\theta$。所有系数均对双色共同反号不变。对它及所需任意固定阶的运动导数要求
$$
     A_u(\theta)\le C N^C,\qquad \|d\theta\|_u\le C e^{-cN},          \tag{1}
$$
其中 $A$ 见[小帽代价](boost.md#小帽代价)，外微分在群上作，单次导数的范数用恒等元处的系数测量。要求 $\theta$ 有[截断近似 (5)](boost.md#有限表的常数)，包括固定阶的导数。若 $d\theta$ 的导数最初只有多项式界，沿各个固定生成元用差商和高一阶界即可依次得到 (1) 的指数小量。

则存在居中偶部上的 $B_N$，使
$$
  \boxed{\qquad
       \|B_N\|_u\le C N^C,\qquad
       \|\theta-dB_N\|_v\le C_v e^{-c_v N}
                  \qquad(1<v<u).
        \qquad}                                                    \tag{2}
$$
这里 $dB_N$ 是 $g\mapsto U_g B_N$ 的外微分。$B_N$ 的每个固定阶群导数也有 $L^u$ 的多项式上界。曲线积分时用相应的左不变长度乘上述误差即可。

## 紧群和基础空间

先减去期望。它本身指数小，因为恒定系数的外微分在 $(X,Y)$ 上为 $-E\theta([X,Y])$，而 $\mathfrak{so}(4,1)$ 由交换子张成。具体地，对应于单位向量 $e_i$ 的四个推进 $\mathcal A_i$ 两两交换子给六个转动，转动与推进的交换子又给推进。以下推进使用双曲度量单位。

在等变形式上对右平移 $R_k$ 作 $K$ 平均，记平均为 $P_K$。有
$$
                       P_K-1=dH+Hd .
$$
对每个 $k$ 沿 $1$ 到 $k$ 的可测分段光滑短路积分内乘再取平均即可；各段可由固定数目的平面转动构成，有一致长度界。系数上 $H$ 只是紧集群作用及有界线性组合，保持 (1) 的多项式界及截断近似。因而原形式与 $P_K\theta-dH\theta$ 的差指数小。平均后在垂直方向的值也指数小。事实上固定 $g$，限制到 $gK$ 是右不变形式，用 $\mathfrak{so}(4)$ 由交换子张成即可。其固定阶运动导数亦然。

留下与垂直方向正交的部分，仍右 $K$ 不变，故降到 $\mathbb H^4$ 成为 $G$ 等变一形式 $\gamma$。它的外微分在每一点的单位标架中有 $L^u$ 界 $\epsilon=C e^{-cN}$。对于沿测地线的积分
$$
           b(g)=\int_{[o,go]}\gamma,\qquad b(gk)=b(g)
$$
有
$$
       \|b(gh)-b(g)-U_g b(h)\|_u\le\pi\epsilon .                    \tag{3}
$$
确实测地三角形包含在全测地双曲平面内，面积等于 $\pi$ 减三内角和，直接用 Stokes 公式。沿紧群方向的平均和以上投影全保持偶性、中心化。

## 减去运动差

对[固定长度的平均](boost.md#固定长度的平均)置
$$
    m=\int b(g)\,d\nu(g),\qquad
            V=-\sum_{j\ge0} Q^j m,\qquad
       \gamma'=\gamma-d(g\mapsto U_g V).
$$
按[指数收缩 (3)](boost.md#固定长度的平均)收敛，且 $V$ 右侧每项都是 $K$ 固定向量，首项用 $b(kg)=U_k b(g)$。故所减项在双曲空间上定义良好。$V$ 及其每个固定阶导数有多项式矩界，因为 $j\ge1$ 时导数只落在首个光滑平均。记 $b'(g)=b(g)-U_g V+V$，则 $\int b'(g)\,d\nu(g)=0$。

取距离 $t$ 的双 $K$ 平均 $\nu_t$，令 $m_t=\int b'\,d\nu_t$。两套双不变平均卷积交换，因为双曲余弦公式给出的合成距离律关于两段长度对称。对两种次序用 (3)，得到
$$
               \|(1-Q)m_t\|_u\le2\pi\epsilon,
                     \qquad \sup_{t\ge0}\|m_t\|_u\le C\epsilon .    \tag{4}
$$
第二步用指数收缩。因此视 $b'$ 为双曲空间上的函数时，它在任意点、任意半径上的球面均值与自身相差至多 $C\epsilon$，由 (3) 搬动球心即可。

## 调和一阶球谐

令 $\widetilde b$ 为 $b'$ 按双曲距离 $\delta=\epsilon^{1/4}$ 磨光，核取固定非负光滑径向函数做尺度变换并正规化。取 $\theta'_i=\gamma'_o(e_i)$，$\mathcal A_i$ 表相应推进。则
$$
 \begin{aligned}
     \sup_x\|\Delta_{\mathbb H}\widetilde b(x)\|_u
               &\le C\epsilon\delta^{-2},\\
     \|d\widetilde b_{go}(g_*e_i)-U_g\theta'_i\|_u
               &\le C N^C\delta+C\epsilon/\delta .
 \end{aligned}                                                      \tag{5}
$$
第一式中 Laplace 核径向、积分零、绝对积分至多 $C\delta^{-2}$，用 (4)。第二式先在 $o$ 用 $b'(\exp_o v)=\gamma'_o(v)+O_{L^u}(N^C|v|^2)$。对核取球心导数，常数项消去，一阶项给原导数及 $O(N^C\delta)$ 的误差。
例如用正规坐标，体积因子为 $(\sinh|v|/|v|)^3=1+O(|v|^2)$，距离的球心导数为单位径向向量的负值。到 $go$ 处由 (3) 将 $b'(gx)$ 换成 $b'(g)+U_g b'(x)$，核导数的绝对积分至多 $C/\delta$。

令 $\psi=(\psi_i)_{i=1}^4$ 是与 $\theta'$ 同样按 $K$ 标准向量变换的有界测试，$|\psi|\le1$。写
$$
 E[\psi_i\,\widetilde b(\exp_o(t n))]=f(t)n_i,\qquad n\in S^3 .
$$
这是因为 $b'(kx)=U_k b'(x)$，固定 $n$ 的转动群只固定该直线。用 (5) 和双曲极坐标，
$$
 \begin{aligned}
  |f''+3\coth(t)f'-3(\sinh t)^{-2}f|&\le C\sqrt\epsilon,\\
  |f'(0)-E[\psi_1\theta'_1]|&\le C e^{-c'N},\\
  \left|\frac{f(t)}{\sinh t}-E[\psi_1 U_{a_t}\theta'_1]\right|
                                                 &\le C e^{-c'N}.
 \end{aligned}                                                      \tag{6}
$$
最后一行在第四轴沿第一横向微分，利用 $a_{t*} e_1$ 为单位横向。

令 $h$ 为齐次径向方程在零点正则且 $h'(0)=1$ 的解，$h(t)=t+O(t^3)$。可直接用 $h(t)=4(\sinh t)^{-3}\int_0^t\sinh^3(s)\,ds$，代回验证。它在 $t\ge1$ 上下均有正界。将 $f$ 除以 $h$，得到
$$
      \left|(\sinh^3 t\, h^2(f/h)')'\right|
                    \le C\sqrt\epsilon\,\sinh^3 t\,h .
$$
从零积分两次知 $|f(t)/h(t)-f'(0)|\le C(1+t)\sqrt\epsilon$。因此对 $1\le t\le N$，
$$
       |E[\psi_1\theta'_1]|
       \le C e^t |E[\psi_1 U_{a_t}\theta'_1]|
                                       + C e^t e^{-c''N}.           \tag{7}
$$

## 只截断对偶测试

$v$ 取 $1<v<u$。按[矩阵元 (1)–(2)](boost.md#固定长度的平均)，
$$
     |E[\psi_1 U_{a_t}\theta'_1]|
              \le C N^C A_{u'}(\psi_1)e^{-\alpha t},\qquad
                       \alpha=2\Delta>1 .                          \tag{8}
$$
$\gamma$ 与 $m$ 都是原 $\theta$ 在固定紧集上的有限变差组合，故保留 (1) 的小帽界。对 $V$ 的导数除首项外，均为在 $Q^{j-1}m$ 左边加固定紧集卷积，以 (2) 的 $\sigma^{j-1}$ 求和。没有截短这一列来作 (8)。

取 $l\ge1$，只在 $j\le l$ 计算 $\theta'$，并在各项使用[截断近似 (5)](boost.md#有限表的常数)。必要时对 $K$ 取标准向量型的协变平均，记所得向量为 $Z_l$。有
$$
     \|\theta'-Z_l\|_u\le C N^C e^{-c_0 l},\qquad
     A_{u'}(Z_l)\le C N^C e^{C_0 l}.
$$
前式用 (3) 控尾，保留的至多 $l+1$ 项中用群作用等距，后式用 $r(g)\le C(l+1)$ 下的小帽代价。取
$\psi=Z_l/\sqrt{e^{-2l}+|Z_l|^2}$，仍按标准向量变换。由 Lipschitz 界，
$A_{u'}(\psi)\le C N^C e^{(C_0+1)l}$。且
$$
   4 E[\psi_1\theta'_1]=E[\psi\cdot\theta']
                     \ge E|\theta'|- C N^C e^{-c_1 l}.
$$
在 (7) 取 $t=\tau N$，先使 $\tau>0$ 小于 $1,c''/2$，再取 $l=\tau' N$，其中 $(C_0+1)\tau'<(\alpha-1)\tau/2$。代入 (8) 得 $E|\theta'|\le C e^{-c_2 N}$。与 $L^u$ 的多项式界内插，得一切所需的 $L^v$ 误差。合并紧群同伦，$B_N=V-H\theta$ 再中心化即满足 (2)。

此处用 $\alpha>1$ 吸收横向微分的 $e^t$。只有普通谱隙而没有这个严格指数，(7)–(8) 不能推出消失。
