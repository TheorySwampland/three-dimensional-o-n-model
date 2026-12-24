# 两种化学势的内积和有绕数的圈长

**研究推导，待复核。** 二部零场图上，把两个内部平面同时作实化学偏移，可以得到两份全纯多项式的内积。对单个平面，配分是模平方。化学偏移给有绕数的圈增加权重，但在 $m_*=0$，小偏移下这些圈占据的边数密度仍按正幂变小。这里还给出该密度的一份逐矩阵元导数表示。

## 有限图

用[四个分量的行列式](determinant.md)的二部记号，本页 $u_i=0$。槽分成左右 $L,R$，只保留 $|L|=|R|$ 的表。取两个实反对称底边表 $p,q$，按 $XY,ZW$ 两个内部平面的顺序，给相应的普通箭头 $i\to j$ 分别乘 $e^{p_{ij}},e^{q_{ij}}$。特别同一条底边的相反箭头互为倒数。

令 $z_{ab}$ 在 $a\in L,b\in R$ 上是独立标准复高斯，$\mathbb E|z_{ab}|^2=1$。用底边表的槽提升，置
$$
 f_t(z)=\det\big(\sqrt{c_{ab}}e^{t_{ab}/2} z_{ab}\big)_{a\in L,b\in R},
       \qquad \Psi_t=f_t f_{-t} .
$$
用 (1) 所列权重 $1/\prod_i[d_i!(d_i+1)!]$ 对平衡槽表求和，并作高斯积分。如果还原 $N>4$ 的原图，再对四轴外投影按先验及其边指数权积分。把这些共同积分写作内积，第一项为共轭线性。则偏移后未归一化配分满足
$$
 \boxed{\qquad
          \mathcal Z(p,q)=\langle\Psi_{p-q},\Psi_{p+q}\rangle,\qquad
          \mathcal Z(p,0)=\|\Psi_p\|^2 .
 \qquad}                                                              \tag{1}
$$
这里的 $c_{ab}$ 指 $c_{i(a)i(b)}$。若同一底图取第一格轴匀强偏移 $p=tJ$，其中 $J=1$ 沿第一轴正向、横边为零，简写 $\Psi_{tJ}$ 为 $\Psi_t$。由[正交荷合并](../../../ising-to-o-n/work/continuity/charge-sum.md)两平面体压强只用偏移的无穷范数。故在该文的热力学极限中，任意实数 $a,b$ 有
$$
    \lim\frac1V \log
      \frac{\langle\Psi_a,\Psi_b\rangle}
           {\langle\Psi_0,\Psi_0\rangle}
                  =g((|a|+|b|)/2) .
$$
这里 $g$ 是单平面增压。可取偶横截面、偶时间，先送时间长到无穷，再送横截面长到无穷。有限图上无需荷合并。

### 按单项式展开

$\Psi_t$ 的每个单项式 $z^n$ 由两份槽间完美匹配的并给出，每槽总度数为二。它由重边与长度至少四的简单偶圈组成。固定每个简单圈的一个方向，以
$$
          w_C(t)=\sum_{a\to b\ \text{沿圈方向}}t_{ab}
$$
记沿该方向的总偏移。给定无向并图 $n$，每个简单圈上两个匹配的交错方案可独立交换，乘积符号不变。故系数为
$$
            a_t(n)=\pm\prod_e c_e^{n_e/2}
                      \prod_{C\ {\rm 简单}}2\cosh(w_C(t)/2),
$$
符号只依赖 $n$。高斯内积使不同单项式正交，每条重边的平方范数给二。简单圈的两份系数相乘，给出
$$
       4\cosh(w_C(p-q)/2)\cosh(w_C(p+q)/2)
                  =2\cosh w_C(p)+2\cosh w_C(q).
$$
这正是两种颜色及两种方向的总权。重边当有向二圈，只用颜色不选方向。由[槽计数](determinant.md#恢复球面偶矩)恢复两个圆周平面所在的四轴子图，得到 (1)。各式按底边强度与偏移在紧集上可求任意固定次数导数，绝对收敛由原图角指数的展开保证。

## 区分两个因子的导数

在 $p=tJ,q=0$，按 $\|\Psi_t\|^2$ 中槽表、投影、单项式 $n$ 的权归一成概率，记 $\mathbb E_t$。令 $w_C=w_C(J)$。在三维偶周期盒上，$w_C$ 是第一轴绕数乘该轴周期。定义
$$
        T(t)=V^{-1}\mathbb E_t
                 \sum_{C\ {\rm 简单}} |C|\tanh^2(tw_C/2).
$$
$|C|$ 是槽上的圈长，每个经过的重访都计入。对每个左至右的槽对 $e$ 用全纯偏导 $\partial_e=\partial_{z_e}$，写
$$
        W_e=(\partial_e f_t)f_{-t}-f_t\partial_e f_{-t},\qquad
        g_V(t)=V^{-1}\log(\mathcal Z(tJ,0)/\mathcal Z(0,0)).
$$
那么
$$
 \boxed{\begin{aligned}
   T(t)&=\frac{\langle\sum_e |W_e|^2\rangle}{V\|\Psi_t\|^2},\\
   g_V'(t)&=\frac{\Re\langle\sum_e J_e\overline{\partial_e\Psi_t}\,W_e\rangle}
                   {V\|\Psi_t\|^2}
          =V^{-1}\mathbb E_t\sum_{C\ {\rm 简单}} w_C\tanh(t w_C/2).
 \end{aligned}}                                                       \tag{2}
$$
单参数的角括号表示刚才共同测度下未归一化积分。槽的张数依赖记录，先在每份记录内作和。对 $n_e=2$，$z_e W_e$ 的该项系数为零，对 $n_e=1$，该系数是 $a_t(n)$ 乘 $\pm\tanh(tw_C/2)$，符号由选定方向决定。去掉 $z_e$ 时佔用从一变零，单项式平方范数不变。因而第一式成立。由 $\partial_t\Psi_t=\tfrac12\sum_e J_e z_e W_e$，高斯内积中乘 $z_e$ 的伴随为 $\partial_e$，得第二式的第一种写法。最后的写法可直接对系数和求导。

## 绕圈的总长度

取三维最近邻零磁化点，$N\ge5$，任取 $0<\theta<1/83$。当三个偶周期的最小值为 $l\ge4$ 时，
$$
  \boxed{\qquad T(t)\le C_\theta (t^2+1/l)^{\theta/2},
                                  \qquad |t|\le1 .
         \qquad}                                                      \tag{3}
$$
这也控制所有 $|t w_C|\ge1$ 的简单圈的总长除以体积的均值。特别先固定 $t\ne0$，第一轴周期充分大时，每个绕数非零的圈均计入。

为证 (3)，将原图 $XY$ 的耦合乘 $e^s$，$ZW$ 的耦合乘 $e^{-s}$，其它作用不变。仍在 $XY$ 平面加偏移 $tJ$。记改变后的每点对数配分为 $P_V(s,t)$，单点先验均归一。箭头展开下它对 $s$ 凸。由 (1) 证明里的着色，给定圈形，每个简单圈两色总权之比是 $\cosh(tw_C):1$，重边为 $1:1$，所以
$$
                          \partial_s P_V(0,t)=T(t).
$$
取角指数绝对值，偏移只使实部的相应竖直耦合多乘 $\cosh t$，故 $P_V(s,t)\le P_V(s,0)+Ct^2$ 对 $s\in[0,1]$ 一致成立。由正项展开或 (1)，$P_V(0,t)\ge P_V(0,0)$。

再令 $\mu$ 为原图零场无偏移律，$\lambda$ 为改变两平面耦合后仍无偏移的律。写 $\delta=1/l+D(\lambda\Vert\mu)/V$。由[省去一轴后的欧氏耦合 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/center/hamming.md#一沿被略去的轴加场)，以[稀疏揭示的磁化幂上界](thinning.md)取任意上述 $\theta$，有一份耦合使任意保留的轴上每点均方差的平均至多 $C\delta^\theta$。若各边长度不同，切缝与平铺的每点损失至多 $C/l$，故该证明不变。取省去轴垂直这四个坐标，故四根轴都保留。记
$$
        E_*=\sum_{i\sim j}\beta
               (X_i X_j+Y_iY_j-Z_i Z_j-W_iW_j).
$$
由旋转不变性和上述耦合，$V^{-1}|\lambda E_*|=V^{-1}|(\lambda-\mu)E_*|\le C\delta^{\theta/2}$。有限图熵恒等式及 Young 不等式给
$$
 \begin{aligned}
    P_V(s,0)-P_V(0,0)
     &\le C s\delta^{\theta/2}+C s^2-\delta+1/l\\
     &\le C s^{2/(2-\theta)}+1/l .
 \end{aligned}
$$
由凸性，$s T(t)\le C(s^{2/(2-\theta)}+t^2+1/l)$。取 $s=(t^2+1/l)^{1-\theta/2}$，若超过一则直接取一，得到 (3)。

当 $N=4$ 时也可对四个坐标的耦合误差分别取不同的省去轴，上述估计仍成立。各坐标的乘积均值不要求用同一份耦合读取。
