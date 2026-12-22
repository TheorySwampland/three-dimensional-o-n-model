# 用横向共同转动支付投影方差中的二阶导数

取[条件二点的四次矩](conditional.md)的有限图与记号，所有 $h_i\ge h>0$。$G_{ij}$ 是原图横向二点，$K_{ij}$ 是给定 $z$ 后的横向二点，$z$ 含 $Y$，隐轴是 $X,Z$。以下为研究证明，待复核。

## 结论

置
$$
            b_i=\sum_j h_j\,\mathbb E(K_{ij}/m_j),\qquad
            c_i=h\sum_j G_{ij}^2,\qquad
            m_j=\langle X_j\rangle .
$$
对每个 $i$ 取光滑实函数 $F_i$ 于 $[-1,1]$，$F_i$ 偶，$|F_i''|\le1$。对任意有符号权 $f_i$，
$$
        \boxed{\qquad
         \operatorname{Var}_\mu\sum_i f_i F_i(Y_i)
              \le C\sum_i\frac{f_i^2}{h}\, b_i^{1/3} c_i^{1/9} .
        \qquad}                                                     \tag{1}
$$
常数绝对。有 $\sum_i h_i b_i=\sum_i h_i$。因此在点传递图和齐次场 $h$ 下，只须一个原图的平方和，
$$
     h\operatorname{Var}_\mu\sum_i f_i Y_i^2
            \le C\left(h\sum_j G_{0j}^2\right)^{1/9}\sum_i f_i^2 .     \tag{2}
$$
不同横轴的平方可分别计费。这里的平方和不要求有界，也没有先假设场撤去后仍有序。本页对单点偶读数改进[条件连通块的方法](component.md)，后者还可处理相隔任意远的多点函数。

## 一　条件圆周的三个读数

给定 $z$，以实际带半径分量定义
$$
       H_{ij}=\langle X_i Z_i Z_j\rangle,\qquad
       M_{ij}=\langle X_i X_j-Z_i Z_j\rangle,\qquad
       A_i=M_{ii}.
$$
在 $XZ$ 平面统一转动，对 $Z_i$ 和 $X_iZ_i$ 分部得到
$$
                  \sum_j h_j K_{ij}=m_i,\qquad
                  \sum_j h_j H_{ij}=A_i .                           \tag{3}
$$
第一式和 $K$ 的对称性给出 $b_i$ 的加权总和。忽略零概率的半径零点，则 $A_i\ge m_i^4>0$，由[圆周整数荷下界](../../embedding/charge-axis.md#整数电荷的二次幂下界)。

所需的逐项估计是
$$
 \boxed{\qquad
    0\le H_{ij}\le m_i K_{ij},\qquad
    M_{ij}\ge\frac{A_i m_j}{2m_i},\qquad
    M_{ij}\ge 2 A_i K_{ij}.
       \qquad}                                                     \tag{4}
$$

* 再给定 $X_k^2$，两轴是独立的 Ising 符号。$X_i$ 条件均值与 $Z_i Z_j$ 条件均值均非负。前者随 $X_k^2$ 递增，后者递减，包括实际振幅在内。该表满足 FKG 格条件，因为两个符号配分的混合对数导数各自非负。对不同位置，耦合和场的一阶导数在每个轴内同号，混合二阶导数非负，乘上 Ising 的两条 Griffiths 不等式即可。单点先验因子不影响格条件，参见[振幅的论证](../../os/vector/cluster.md#振幅单调差与正链权)。于是得到第一项。
* 第二项由条件圆周的 $mm^{\mathsf T}-M\succeq0$，同[连通块式 (2)](component.md#一两根隐轴)，保留 $1-\sqrt{1-A_i/m_i^2}\ge A_i/(2m_i^2)$。
* 对第三项，把全部场接到一个半径一的额外点 $o$，改为无场。记 $\theta$ 为角，$a=\theta_o-\theta_i,\ d=\theta_j-\theta_i$，$r_i$ 为给定 $z$ 后的半径。此时
    $$
       \frac{M_{ij}}{r_i r_j}
         =\langle\cos(2a)\cos d\rangle+\langle\sin(2a)\sin d\rangle
         \ge\frac{A_i}{r_i^2}\frac{M_{ij}+2K_{ij}}{r_i r_j}.
    $$
    第一项用圆周余弦的 Ginibre 正关联。第二项非负，因为以 $i$ 为固定零角点后，余图是同向非负场的圆周，读数是 $2\cos a\sin a\sin d$，再给定绝对值用两个符号的非负性即可。若 $j=i$ 第二项为零。用 $r_i\le1$ 和 $M_{ij}\ge0$ 得所需。

## 二　对二阶导数的系数

令 $R_{ij}=H_{ij}^2/M_{ij}$。由 (4) 和 $A_i\ge m_i^4$，同时有
$$
      R_{ij}\le\frac{m_i H_{ij}}{2 A_i},\qquad
      R_{ij}\le \frac{2K_{ij}^2}{m_i m_j},\qquad
      R_{ij}\le \frac{K_{ij}}{2m_i^2}.
$$
对第一项用五次，第二项用三次，末项用一次，显式 $m_i$ 消去，得到
$$
       R_{ij}^9\le
          \left(\frac{H_{ij}}{A_i}\right)^5
          \left(\frac{K_{ij}}{m_j}\right)^3 K_{ij}^4 .
$$
对 $h\mathbb E\sum_j$ 作 Hölder，第一项的积分由 (3) 至多为一，第二项的积分至多为 $b_i$，末项使用[四次矩 (1)](conditional.md#结论)，得
$$
              h\mathbb E\sum_j R_{ij}
                         \le b_i^{1/3}c_i^{1/9}.                     \tag{5}
$$

## 三　未加场平面的转动

对投影边缘的光滑 $\psi$，记 $w_i=\partial_{Y_i}\psi$，$\mathcal L$ 采用[隐去整平面的算子 (6)–(7)](../../center-kernel/projection.md)。以 $F=\sum_i f_iF_i(Y_i)$，有
$$
 \begin{aligned}
         \mu(F\mathcal L\psi)&=\sum_i f_i\mu(X_i F_i'(Y_i)w_i),\\
         \|\mathcal L\psi\|_2^2
            &\ge\mathbb E\sum_{ij} M_{ij}(\partial_{Y_j} w_i)^2 .
 \end{aligned}
$$
利用不同于 (3) 的共同转动。在 $YZ$ 平面取 $\delta Y=Z,\ \delta Z=-Y$，作用权不动。取光滑偶函数
$$
                D_i(y)=F_i'(y)/y,\qquad |D_i|\le1 .
$$
注意转动 $Z_iD_i(Y_i)$ 会多出 $Z_i^2D_i'(Y_i)$，所以平方以外的读数用转动的积分形式。固定全体自旋，记绕 $YZ$ 平面共同转过 $t$ 后为 $s(t)$，速度取上式。对 $0\le t\le2\pi$，导数 $F_i'(Y_i(t))$ 沿整圈平均为零。取其零均值原函数 $B_i(Y_i,Z_i)$ 使
$$
                  \delta B_i=-F_i'(Y_i),\qquad |B_i|\le |Z_i| .
$$
具体令 $r^2=Y_i^2+Z_i^2$，
$$
           B_i=\int_0^{Z_i}D_i(\sqrt{r^2-u^2})\,du .
$$
光滑性由光滑偶函数可写成平方的光滑函数给出，且沿转动 $r$ 不动。由 $X_i$ 不动，
$$
    \mu(X_i F_i'(Y_i)w_i)
      =\sum_j\mathbb E\!\left[
          \langle X_i B_i Z_j\rangle\,\partial_{Y_j}w_i\right].
$$
给定 $z$ 后再给定隐轴绝对值，$B_i$ 等于 $Z_i$ 乘一个模至多一、与符号无关的因子。故 $|\langle X_i B_i Z_j\rangle|\le H_{ij}$。平方 $F_i(y)=y^2/2$ 时 $B_i=Z_i$，这里直接取等。

最后对 $M_{ij}$ 加权用 Cauchy，得
$$
       |\mu(F\mathcal L\psi)|^2
           \le \left(\sum_i f_i^2\,\mathbb E\sum_j R_{ij}\right)
                                    \|\mathcal L\psi\|_2^2 .
$$
用 (5) 和该算子的像稠密性即得 (1)。在点传递且场齐次时 $b_i=1$，对 $F_i(y)=y^2/2$ 应用 (1) 得 (2)。
