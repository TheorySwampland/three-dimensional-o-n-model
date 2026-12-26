# 用带噪声的副本混合梯度位移

**研究推导，待复核。** 采用[截去端点的速度](velocity.md)的图、$z$ 坐标、$v_s,J_s$ 以及原表 $W_s$，仍先给定共同资料 $D$。本页构造一族扰动。在第零份副本上，它们对速度在相邻两个噪声尺度的条件期望之差给出大系数。为使多副本的总映射单射，位移的矩阵还带一个小的对称项。全程用普通的概率密度。

## 三组读数

取 $R=\lceil t^{-0.0002}\rceil$。以下 $s\in(0,1)$ 固定，置 $r_s=s(1-s)$。把 $W_s$ 与资料的联合律 $\rho_s$ 用作原律，给定资料后的表密度是 $p_s$。取 $\sigma_j=2^{-j}$，$0\le j\le J$，其中 $J$ 为使 $\sigma_J\le t^4$ 的最小非负整数。单次实验的第一张表恒为 $W^0\sim p_s$。以下两种方案择一。

* 起始实验。对 $W^0$ 加标准高斯得到 $A_0$，按给定 $A_0,D$ 的后验再取 $R$ 份独立表，编号 $1,\ldots,R$。
* 第 $j$ 个增量实验，$0\le j<J$。先取 $A_{j+1}=W^0+\sigma_{j+1}G$，再给它加独立高斯使总方差为 $\sigma_j^2$，得到 $A_j$。给定已有资料，按只读 $A_{j+1},D$ 的后验取 $R$ 份新表，按只读 $A_j,D$ 的后验另取 $R$ 份新表，所有新表在这一步独立。前一组编号 $1,\ldots,R$，后一组编号 $R+1,\ldots,2R$。

实际律为 $\Pi$。令 $B$ 是[例外位置](velocity.md#端点的坐标)，与 $D,W^0$ 同用原耦合取样，之后给定 $D,W^0$ 生成的全部读数不用 $B$。参考律 $\Pi_0$ 在各实验把最初的 $\rho_s$ 换成联合零偏移律 $\mu$，全部后验也换成相应的零偏移后验；另以 $B$ 的原边缘独立取 $B$。链式熵及数据处理给出
$$
    D(\Pi\Vert\Pi_0)\le (2R+1)D(\rho_s\Vert\mu)+H(B)
              \le Cn[R(t^2+r_s t^{0.4028})+t^{0.4034}].             \tag{1}
$$
例如一份新表所付的平均后验熵不超过给定资料时的一份完整表的相对熵。这里资料在两份原律下的边缘也可以不同。

每份表都逐点改用 $z$ 坐标，分别记为 $z^a$。把这些列叠在一起记为 $\mathbf z$，把相应的 $v_s(W^a)$ 叠成 $\mathbf v$。还记
$$
       \mathbf u=\epsilon_s\mathbf v,\qquad
       \epsilon_s=\begin{cases}1,&s\le1/2,\\-1,&s>1/2.\end{cases}
$$
于是 $D_{\mathbf z}\mathbf u$ 对称且按矩阵序至多 $C_0 I$，范数至多 $C_0/r_s$，由[速度 (2)](velocity.md#端点的坐标)。下文只把用作微分的 $D$ 带下标。

## 矩阵

令 $e_0$ 为第零份的单位向量，$e_F,e_H$ 为两组各自的归一指示。起始实验只有 $e_F$。所有矩阵只在副本指标上作用，对每个格点使用同一矩阵。取
$$
\begin{array}{c|c|c|c}
      & P & e & k\\ \hline
 \text{起始} & I & e_0 & e_F\\
 \text{增量} & I-\mathbf1\mathbf1^{\mathsf T}/(2R+1)
                & P e_0/\|P e_0\| &(e_F-e_H)/\sqrt2
\end{array}
$$
取常数 $a>0$ 充分小，置
$$
        L=a[-P+\epsilon_s(e k^{\mathsf T}-k e^{\mathsf T})],
        \qquad d=L\mathbf u,\qquad
                 \mathcal T(\mathbf z)=\mathbf z+d .                \tag{2}
$$
$d$ 在本页的无下标写法特指这份位移。该映射不改变共同资料、全部 $A$ 及例外位置 $B$。在第零份、第 $i$ 个坐标，起始实验有
$$
              d_i^0=a\sqrt R\,\bar v_i^F-a\epsilon_s v_i^0 .
$$
增量实验有
$$
         d_i^0=a\|P e_0\|\sqrt{R/2}(\bar v_i^F-\bar v_i^H)
                    -a\epsilon_s\left(v_i^0-
                          \frac{v_i^0+R\bar v_i^F+R\bar v_i^H}{2R+1}\right).
                                                                    \tag{3}
$$
这里 $v_i^a=v_{s,i}(W^a)$，上划线是每组的算术平均。特别地，两种情形各处 $|d_i^a|\le C\sqrt R\,h$，而 $\sqrt R\,h/b=O(t^{0.0004})$。

### 单射及行列式

在 $P$ 的像上，$L$ 可逆且 $L^{-1}$ 的对称部分至多 $-I/(2a)$。取 $1/(2a)>2C_0+1$。若两点被 (2) 送到同一处，其差 $z$ 在 $P$ 像中。两点的 $\mathbf u$ 之差记作 $u$。由梯度的上界，
$$
           C_0 |z|^2\ge z\cdot u=-z\cdot L^{-1}z
                                    \ge |z|^2/(2a),
$$
故 $z=0$。梯度上界用到整条线段时，可先卷积光滑化，或用半凹的一阶形式。

记 $J_*=D_{\mathbf z}\mathbf u$，在几乎处处计算。对 $0\le \tau\le1$，矩阵 $I+\tau L J_*$ 可逆，且 $(I+\tau L J_*)^{-1}L$ 的范数至多 $C$。确实后者在 $P$ 像中就是 $L^{-1}+\tau P J_* P$ 的逆，并在正交补上为零。行列式从一开始始终为正。对数行列式的二阶导数绝对值因此至多 $C\|J_*\|_{\rm HS}^2$。对 $\mathcal T$ 可用单射 Lipschitz 映射的面积公式，且
$$
       \left|\log\det(I+L J_*)-\operatorname{tr}(L J_*)\right|
                                    \le C\|J_*\|_{\rm HS}^2.         \tag{4}
$$
还用反向的小步 $\mathcal T_-(\mathbf z)=\mathbf z-\ell_s d$，其中 $\ell_s=c_0 r_s$，$c_0>0$ 充分小。这时 $\ell_s\|L\|C_0/r_s<1/2$，故同样单射，(4) 的余项上界乘 $\ell_s^2$ 即可。

## 熵的费用

对任一种固定实验，令 $\Pi'=\mathcal T_\#\Pi$。在区间 $I_t=[t^2,1-t^2]$ 有
$$
 \boxed{\qquad
        \frac1n\int_{I_t} D(\Pi'\Vert\Pi_0)\,ds
                                  \le C t^{0.4024}.
         \qquad}                                                    \tag{5}
$$

先准备平方费用。起始实验记 $\sigma=1$，其余取 $\sigma=\sigma_j$。每一份副本相对资料的边缘都相同，因而
$$
 \begin{aligned}
       \frac1n\int_0^1\mathbb E\|J_*\|_{\rm HS}^2\,ds
                  &\le C R t^{0.4055},\\
       \frac1n\mathbb E|d|^2&\le C R t^{0.4356},\\
       \frac1n\int_0^1\mathbb E|d|^2\,ds
                  &\le C R\sigma^2 t^{0.4054}.
 \end{aligned}                                                      \tag{6}
$$
前两式用[速度界](velocity.md#端点的坐标)和 $\|L\|\le C$。最后一式在起始实验直接由第二式得到，在增量实验用 $L\mathbf1=0$。可先把每份速度都减去第零份的速度。给定较粗或较细的那次观测及共同资料后，对应的新表与第零份是两份独立的同一后验，故可按[速度 (2)](velocity.md#端点的坐标)末行求和。

固定资料及全部高斯读数，在 $\Pi_0$ 下 $\mathbf z$ 的对数密度 $H$ 除常数外是逐份的和。对应于一张表 $w=w(z)$ 的项为
$$
          F(w)+F(d_{\rm tot}-w)+\sum_i\log\varphi_i(w_i)
                 -\frac1{2\sigma_a^2}|w-A|^2 .
$$
其中 $d_{\rm tot}$ 为逐点四轴总半径平方表，$A$ 取该表所用的观测，$\sigma/2\le\sigma_a\le\sigma$。第零份用细观测，若没有细观测就用起始观测。这一表达式只对 $\mathbf z$ 求导，不对观测的归一化因子求导。

普通对数配分 $F$ 沿对数半径平方是凸的，且对每个自然参数的一阶导数为非负的到访期望，至多 $C$。最后一个界由普通角图的单点删点积分给出。故 $H$ 的前三项二阶导数矩阵下界是 $-C b^{-2}I$，由[坐标的导数](velocity.md#端点的坐标)。对最后一项，$|\Delta w_i|\le|\Delta z_i|$，且线性项之外 $|\Delta w_i-\varphi_i\Delta z_i|\le C(\Delta z_i)^2/b$。所以对 $\lambda=1,-\ell_s$ 有
$$
     H(\mathbf z+\lambda d)\ge H(\mathbf z)+\lambda \nabla H\cdot d
         -C\lambda^2 \sum_{a,i}
         \left[b^{-2}+\sigma_a^{-2}
            +\frac{|W_i^a-A_i|}{b\sigma_a^2}\right]\,(d_i^a)^2 .
$$
注意在实际律下，$|W_i^a-A_i|/\sigma_a$ 逐个都是标准高斯的绝对值。它们无需相互独立。截在 $t^{-0.0001}$，在保留部分用 $2/(b\sigma_a)\le b^{-2}+\sigma_a^{-2}$；在余下部分用 $|d_i^a|\le C\sqrt R\,h$、$\sigma_a\ge c t^4$ 及高斯尾。故该式余项中除去 $\lambda^2$ 的平均，和 (4) 右侧的平均之和记作 $E_s$，有
$$
           n^{-1}\int_0^1 E_s\,ds\le C R t^{0.4053}.
$$
这里 $b^{-2}$ 配 (6) 第二式，$\sigma_a^{-2}$ 配 (6) 第三式。

变换公式给
$$
    D((I+\lambda d)_\#\Pi\Vert\Pi_0)
      \le D(\Pi\Vert\Pi_0)+\lambda L_s+\lambda^2 E_s,\qquad
    L_s=-\mathbb E_\Pi[\nabla H\cdot d+\operatorname{tr}(LJ_*)].
$$
先用 $\lambda=-\ell_s$ 和左边非负，再用 $\lambda=1$，消去 $L_s$，得到
$$
        D(\Pi'\Vert\Pi_0)
           \le (1+1/\ell_s)D(\Pi\Vert\Pi_0)+(1+\ell_s)E_s .
$$
由 (1) 在 $I_t$ 上积分，只有 $t^2$ 和 $t^{0.4034}$ 两个费用多付对数，即得 (5)。这一做法不需要实际内插密度 $p_s$ 的对数导数。
