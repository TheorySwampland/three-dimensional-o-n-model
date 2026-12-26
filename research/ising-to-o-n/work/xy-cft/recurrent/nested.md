# 任意小的相反势已足以扣掉整个同组接触

**研究推导，待复核。** 取[可变号的相反势](signed.md)的极限。固定非负光滑紧支窗 $a,b$，写 $A(f,g)=\mathcal A(f,g;a,b)$。这是交换两位置不变的正测度。以下不要求 $G$ 局部平方可积。相反势的算子半径可以任意小，所得到的接触系数仍为完整的 $1/2$。

## 接触的定义

取任一非负光滑紧支概率密度 $p$，在原点邻域为零。置
$$
      p_h(z)=h^{-3}p(z/h),\quad d_h=\int G(z)p_h(z)\,dz,
       \qquad a_h=|B_h|^{-1}\int_{B_h} G .
$$
沿 $h\to0$ 的某列，假设 $a_h\lesssim d_h$。**允许 $p$ 沿此列改变**，只须各自支撑在原点外的一座共同紧盒内，有统一的密度上界，且每个 $p$ 各自离开原点一段正距离，可以趋于零。例如可在[正规半径](boundary.md#分解及尺度)上取支撑在固定环带的 $p$。$G$ 径向非增，分离处连续而严格正，$a_h\to\infty$。比如近点的下界 $G(r)\gtrsim 1/r$ 由正质量混合得出。在固定紧区，
$$
     A\{|u-v|\le l\}\lesssim l^3 a_l .
                                                                    \tag{1}
$$
这是[只用单符号势的合并界](sign.md#结论)。$A$ 的单位置边缘在紧区有界于体积的常数倍。

取任意局部弱聚点
$$
             B(dx)=\lim_h \frac1{d_h}\int p_h(y-x)A(dx,dy).
                                                                    \tag{2}
$$
这样的极限存在子列，因为 (1) 给出一致的局部质量界。$A$ 对称意味着同时将 $p$ 反射不改变 (2) 的极限，只需将对第一位置的连续测试移至第二位置。

## 结论

对所有非负连续紧支测试有
$$
        \boxed{\qquad
       A(f,g)\ge \tfrac12 B(fGg+gGf) .\qquad}                       \tag{3}
$$
并且 $C(f,g)=A(f,g)-\tfrac12 B(fGg+gGf)$ 在任意稍小的统一算子半径上仍满足
$$
          C((1-wG)^{-1}f,(1+wG)^{-1}g)\ge0 .                         \tag{4}
$$
例如若 (1) 的局部二点次数可取 $\rho<3/2$，(3) 也可由[一对近共振球壳](resonance.md#同时保留两根负修正)的思路取得，但那里需要把相反势推到算子半径几乎一。以下完全避开这个要求。

## 先固定一项小的相反势

置
$$
      R_+=(1-wG)^{-1},\quad R_-=(1+wG)^{-1},\qquad
      G_+=G R_+,\qquad G_-=G R_-,\qquad A_w(f,g)=A(R_+ f,R_-g) .
$$
$w$ 为实连续紧支窗，$\|\sqrt{|w|}G\sqrt{|w|}\|$ 比[可变号势 (1)](signed.md)的统一半径小。$A_w$ 由该式给正测度。也可直接把每个 $R_\pm=1\pm wG_\pm$ 代入，分别按 $A$ 和有界窗在紧区绝对积分。两个 $G_\pm$ 在分离处对称、连续，均非负，且
$$
                |G_\pm(x,y)-G(x-y)|\lesssim 1+|x-y|^{-1/10}.         \tag{5}
$$
确实 $G$ 有次数 $\rho=31/20$ 的局部上幂。一次卷积修正由 $2\rho-3=1/10$ 控制，三重卷积有界，余项用算子余隙，如[三个严格指数](reserve.md#单层估计的指数)。非负性先对 $G(1+|w|G)^{-1}$ 用[正质量混合的保正证明](resonance.md#非负势下的核)，其中紧盒上 Hilbert–Schmidt 收敛换成行一范数及算子范数收敛即可。再加入吸引势 $|w|\pm w$，用几何级数。可把最初的统一半径限在 $1/4$ 以下，故有余隙。

$A_w$ 在两种位置次序下仍有相同的 (2)。事实上展开 $R_\pm$ 后含一枚修正的误差，按位置取绝对值，作 $p_h$ 平均再在紧区积分，至多为
$$
                C\sum_{h\le l\le C} l^{-\rho}l^3 a_l
                    \lesssim h^{3-2\rho},
$$
求和按二进，最小档包含间距小于 $h$ 的部分，使用 (1)、$p_h\lesssim h^{-3}$ 和 (5)。两枚修正时只需对一枚卷积 $G_\pm G_\mp$ 作 $p_h$ 平均，费用至多 $C h^{-1/10}$ 乘紧区上 $A$ 的总质量。两者除以 $d_h\gtrsim h^{-1}$ 均消失。

## 嵌套的两组测试

固定两中心 $x,y$，在一座紧盒上取 $|x-y|\ge l>0$，下列估计对这样的中心一致。给定 $0<\eta<1/10$，在 (2) 的列上取 $n$ 个半径 $h_1>\cdots>h_n$。记
$$
   p_i=p_{h_i},\quad d_i=d_{h_i},\qquad \omega_i=p_i/d_i .
$$
以右上标 $x,y$ 表平移。每个 $p_i$ 的支撑在离零至少 $r_i>0$、至多 $C h_i$ 的环上。先固定 $n$，把所有半径送到零，下一个半径比前一个环的内径充分小，$d_i/d_{i+1}$ 和 $G(r_i/2)/d_{i+1}$ 也趋零。按 $h_n$ 最先、$h_1$ 最后的次序取迭代极限。每个中心的各环支撑互不相交。

下面准备随环形状变化的概率窗，参数 $s>0$ 足够小。记
$$
   Q_i=(1-(1+\eta)s\omega_i G)^{-1}
                [\omega_i(G(\cdot)+\eta d_i)],\quad
   m_i=\int Q_i,\quad q_i=Q_i/m_i .
$$
方括号中的 $G(\cdot)$ 是以零点为源的函数。由于 $p_i\lesssim h_i^{-3}$，$\|G p_i\|_\infty\lesssim a_{h_i}\lesssim d_i$，故 $\omega_i G$ 在一范数下范数至多一个与环内径无关的 $C$，用几何级数即可得
$$
           1+\eta\le m_i\le(1+\eta)/(1-(1+\eta)s C).
$$
在 $\omega_i$ 非零处以 $\omega_i$ 作分母的一致范数下同样有收敛的几何级数；初始输入的相应范数至多 $G(r_i)+\eta d_i$。因此每个 $q_i$ 各自为连续有界的概率窗，不要求统一的密度上界。

以下列出当 $u$ 在第 $i$ 环时的估计，暂把该中心移到零。记 $D$ 为 $G_+$ 或 $G_-$。
$$
 \begin{array}{lll}
 j<i:& Dp_j(u)=d_j(1+o(1)),& Dq_j(u)=o(d_i),\\
 j=i:& Dp_i(u)\le C d_i,& Dq_i(u)\le (1+\eta)Gq_i(u),\\
 j>i:& Dp_j(u)=o(d_j),& Dq_j(u)\le (1+\eta)G(u)+o(d_i).
 \end{array}                                                        \tag{6}
$$
在共同的缩小区域中核 $D$ 逐点介于 $(1\pm o(1))G$ 之间，由 (5) 和 $G(z)\gtrsim 1/|z|$ 得到。对先固定的外层环，利用 $G$ 在其上的一致连续性去掉更小的位移；对固定的 $q_j$，卷积 $Gq_j$ 有界。结合 $G(r_i/2)/d_{i+1}\to0$ 即得各式。不同中心的所有传递都收敛至对应的分离核值。

进一步减小 $s$ 后置
$$
   \lambda=(1+4\eta)s,\qquad \beta=(1-3\eta)s,\quad
   a_i'=\frac{\lambda(1-\lambda)^{i-1}}{1-(1-\lambda)^n},\quad
   b_i'=\beta(1-\beta)^{i-1},
$$
以及
$$
   U_x=\sum_{i=1}^n a_i' q_i^x,\quad
   V_x=\sum_{i=1}^n b_i' p_i^x/d_i,\quad
   v=s\sum_{i=1}^n(p_i^x-p_i^y)/d_i .
$$
$U_y,V_y$ 类同。$v$ 占用的算子半径至多 $C s$，常数与 $n$ 无关。事实上 $\sqrt{|v|}G\sqrt{|v|}$ 在每一环内部的压缩范数至多 $Cs$，用 $\sqrt{p_i}$ 作 Schur 权。两环间的范数至多 $sG(r_i/2)/\sqrt{d_i d_j}$，$i<j$，对固定 $i$ 先让 $h_j$ 趋零即可。异中心另付 $Cs/\sqrt{d_i d_j}$。故在任意固定 $n$ 的上述极限内有此界。由 $\|\sqrt{|w+v|}G\sqrt{|w+v|}\|\le\|G^{1/2}|w|G^{1/2}\|+\|G^{1/2}|v|G^{1/2}\|$，可使用相反势 $w+v$。

取 $0\le m_\pm\le (G_\pm(x,y)-\eta)_+$，定义
$$
      P= U_x-m_+ V_y,\qquad Q=U_y-m_- V_x .
$$
有
$$
                    (1-vG_+)P\ge0,\qquad (1+vG_-)Q\ge0 .            \tag{7}
$$
证明第一式。$x$ 侧第 $i$ 环只需
$$
  a_i' q_i(u)\ge s\omega_i(u)\left[(1+\eta) G(u)\sum_{j>i} a_j'
                          +(1+\eta)a_i'G q_i(u)+o(d_i)\right].
$$
这里已舍去对侧负项。按 $Q_i$ 的定义，左边减去自环项正好是
$a_i'\omega_i(u)(G(u)+\eta d_i)/m_i$。因 $a_i'\ge\lambda\sum_{j>i} a_j'$，可取 $s$ 小到 $\lambda/m_i\ge s(1+\eta)$，余下的 $\eta d_i$ 吸收误差。$y$ 侧当 $m_+>0$ 时，除去 $m_+ p_i^y/d_i$，只需
$$
           b_i'\le s\left[1-\sum_{j<i} b_j'-C b_i'-o(1)\right],
$$
这由 $b_i'=\beta(1-\sum_{j<i} b_j')$ 和足够小的 $s$ 保证。若 $m_+=0$，用 $G_+\ge0$ 即可。第二式交换两中心并换核。

## 接触的费用恰为一半

由 (7)、$(1-(w+v)G)=(1-vG_+)(1-wG)$ 和另一符号的同式，
$$
     A_w(U_x,U_y)+m_+m_- A_w(V_y,V_x)
            \ge m_- A_w(U_x,V_x)+m_+ A_w(V_y,U_y).                   \tag{8}
$$
在 $(x,y)$ 上以非负连续测试作积分，取 $m_\pm=(G_\pm(x,y)-\eta)_+$。左边第一项给 $A_w(dx,dy)$，第二项趋零，因 $V$ 的总质量趋零。右边仅保留 $a_j'b_i'$ 中 $j>i$ 的项。对 $A_w(q_j^x,p_i^x)/d_i$，先将更小的 $h_j$ 送零，$q_j$ 只是近似恒等核；随后送 $h_i$ 到零即得 (2) 的 $B(dx)$。另一项使用相反次序也给同一测度。因此右边所得两个系数均为
$$
          \sum_{i=1}^n b_i' \sum_{j>i} a_j'
      \xrightarrow[n\to\infty]{} \frac{\beta(1-\lambda)}
                                 {\lambda+\beta-\lambda\beta}
      \xrightarrow[s\downarrow0]{} \frac{1-3\eta}{2+\eta} .
$$
送 $\eta\downarrow0$ 再送 $l\downarrow0$，得
$$
   A_w(dx,dy)\ge\tfrac12\left[
        B(dx)G_-(x,y)\,dy+dx\,G_+(x,y)B(dy)\right].
$$
右侧对角无质量。$w=0$ 给 (3)。由于两项 $\pm w(G_+ f)(G_-g)$ 相消，
$$
   (R_+ f)(G R_-g)+(R_-g)(G R_+ f)=fG_-g+gG_+f .
$$
这就给出 (4)。
