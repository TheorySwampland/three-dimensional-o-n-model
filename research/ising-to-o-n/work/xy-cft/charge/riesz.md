# 任意空间权的单侧磁矩与时间求和

沿用[零场层转移](band.md#单侧投影和形式上界)，三维最近邻 $\beta_\chi$，任意有限自由横截面 $B$。**没有全格距极限或曲率纪录前提。** 写全格自由态点积二点为 $G$，单层复磁窗 $M_f=\sum_{x\in B}f_x e^{\mathrm i\theta_x}$，$f$ 是任意复权。取[严格二点上界](../../large-charge/magneticpower.md#结论)中的 $0<\eta<1/2$。记
$$
     A_f=\sum_{x,y}|f_x f_y| G(0,x-y),\qquad
     D_f=\sum_{x,y}|f_x f_y|\sum_{j\in\mathbb Z}G(j,x-y),\qquad
     \mathcal R_b(f)=\sum_{x,y}\frac{|f_x f_y|}{(1+|x-y|)^b}.
$$

## 两项估计

任意正整数 $k$ 与能量 $E\ge0$ 有
$$
 \boxed{\qquad
    \|M_f^k\Pi_E\|^{2/k}
            \le C(k A_f+ E D_f)
            \le C'(k\mathcal R_{1+\eta}(f)+E\mathcal R_\eta(f)).
       \qquad}                                                       \tag{1}
$$
同样有形式上界
$$
              |M_f|^2\le C(A_f+D_f H).                              \tag{2}
$$
$C,C'$ 与截面、权、阶数、能量都无关。$A_f$ 完全等时，$D_f$ 含任意时间位移。不同于[双低能端的交替估计](../../large-charge/band.md)，(1) 的输出端不作能量截止。与[时间键的高斯表示](../../large-charge/commutator.md)相比，这里不用全空间正场的增压。

例如，当 $|f_x|\le R^{-2}$ 且支撑在边长 $R$ 的方窗中，
$$
       \|M_f^k\Pi_E\|\le
          [C R^{-(1+\eta)/2}\sqrt{k+R E}]^k .
$$
更一般地，若支撑点数至多 $d^2$，由每行最大和得到
$$
      \|M_f^k\Pi_E\|^{2/k}
                     \le C d^{1-\eta}(k+dE)\|f\|_2^2 .
$$
若只在一条长 $d$ 的坐标线上，两个系数可分别改为 $C$ 和 $C d^{1-\eta}$。在一条直线上甚至可允许所有点的另一横向坐标任意，只须沿指定坐标每层至多一点。

## 证明

任意整数 $l\ge1$，对实分量 $F=\operatorname{Re} M_f$，按[叠面与正首向量](band.md#从平稳态到算子)，
$$
 \log\|P^l e^{tF}P^l\|\le C t^2 B_l,\qquad
 B_l=\sum_{x,y}|f_x f_y|\sum_{j\in\mathbb Z}G(2lj,x-y).
$$
实际做法是先将重复 $n$ 张平面上的场全部对齐，增边放大到全格，然后对这一个非负总场只用零场高斯上界。双平面和的每个起始层至多给 $B_l$，取 $n$ 次根即得。这里
$$
                    B_l\le C(A_f+D_f/l).                             \tag{3}
$$
可用时间轴方向的逐格单调性，也可直接由非负转移：对 $g(j)=\sum_{x,y}|f_x f_y|G(j,x-y)$，以有限自由柱逼近，$g$ 是非负转移的同一向量矩，故在 $j\ge0$ 上不增。于是 $2l\sum_{j\ge1}g(2lj)\le\sum_{i\ge1}g(i)$。$D_f<\infty$ 由 $1+\eta>1$。

用实虚两色与正负参数，按[指数夹层尾积分](band.md#从平稳态到算子)并取算子对数，有
$$
  \|M_f^k\Pi_E\|^{2/k}\le C B_l(k+l E),\qquad
                   |M_f|^2\le C B_l(1+l H) .
$$
若 $0<E\le k$，首式用 $l=\lceil k/E\rceil$，若 $E>k$ 用 $l=1$ 及 $A_f\le D_f$，$E=0$ 时令 $l\to\infty$。次式对 $f\ne0$ 用 $l=\lceil D_f/A_f\rceil$。得 (1)、(2) 的第一部分。最后 $G(j,r)\le C(1+|j|+|r|)^{-1-\eta}$ 给相应的两条 Riesz 核上界。

## 一个整带的场试探

在自由横截面上只沿纵轴放置时间恒定的非负纵场 $u_x$。记首值对数增量为 $W_B(u)$。上述两项中的 $D_u$ 还给出
$$
                   W_B(u)\le C D_u .
$$
确实，对连续时间段内的全部层先增边到全格，再作同一高斯估计，按时间长度取平均即可。这一上界对全柱均匀场逐点给
$W_{B_R}(h)\le C h^2 R^{4-\eta}$。因此在[无条件过零判据](finite.md#传至固定反向缝)中，也可直接按 $t'=h R^{(5-\eta)/2}$ 取场强并用 $D=t'\sqrt T$。选 $t'=1$ 即可得到相同的阈值及次数。此处仍是固定有限横截面后的轴向热力极限。
