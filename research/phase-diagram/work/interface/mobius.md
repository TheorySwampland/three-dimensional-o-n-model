# 用半平面自同构调节转向点的场

**研究推导，待复核。** 沿用[固定场的图](resilient.md#固定场的图)。允许第一色离散点，其余条件同该处。以下改写两列荷，使[把负场转向正交位置](turn-source.md)时，第二色的目标实场也可以任取。对场变动支付的是逐点二次项乘目标图上的第一色磁化。在转向前取一个中间实值，还可按半平面距离控制两组反号代价的比例。

## 一阶量上的二次项

记 $m(A,Y)$ 为场 $(A,Y)$ 下普通点的第一色均值表。令 $D\ge0$、$A\ge0$，$B$ 任意。取任意实表 $Y$，只要求在 $D_i=0$ 时 $Y_i=B_i$。则有绝对常数 $C$ 使
$$
  \boxed{\quad
   L(A,D;B)\le C\log(3+\|D\|_1)
         \sum_{i:D_i>0}
            \left(D_i+\frac{(Y_i-B_i)^2}{D_i}\right)m_i(A,Y).
        \quad}                                                      \tag{1}
$$
特别地，可以对 $Y$ 取下确界。右侧无须用 $\sup_i |Y_i-B_i|/D_i$ 放大整份和。只在零点处的约定仍不能省去。

## 比较两次试验

假设 $D,D'$ 的正支撑相同，且在其补集上 $Y=B$。设 $t\ge1$ 满足
$$
          t+t^{-1}\ge \frac{D_i^2+{D_i'}^2+(Y_i-B_i)^2}{D_iD'_i}
                         \qquad(D_i>0).
$$
则有
$$
   \boxed{\quad
      \frac{L(A,D;B)}{C t\log(3+\|D\|_1)}
          \le L(A,D';Y)
          \le C t\log(3+\|D'\|_1) L(A,D;B).
        \quad}                                                      \tag{2}
$$
在 $Y=B$ 时，要求只为 $D/t\le D'\le tD$。若同一 $t$ 要给多处变场用，可以取逐点所需的最大值。

## 有理函数及零点

记右半平面为 $\mathbb H$。给每个普通点选有理函数 $f_i$，把 $\mathbb H$ 送入自身，满足
$$
    f_i(1)=D_i+\mathrm iB_i,\qquad
    f_i(-\bar z)=-\overline{f_i(z)} .
$$
$D_i=0$ 时允许常数 $\mathrm iB_i$。设 $f_i^*(z)=\overline{f_i(\bar z)}$。取
$$
 P(z)=Z\left(A+\frac{f(z)+f^*(z)}{2},
                       \frac{f(z)-f^*(z)}{2\mathrm i}\right).
$$
第二个条件使全部有限极点都在虚轴上。在实轴上 $f_i$ 的实部奇、虚部偶，故 $\log(P(1)/P(-1))=L(A,D;B)$。正实 $s$ 时，记 $D(s)=\operatorname{Re}f(s), B(s)=\operatorname{Im}f(s)$。

先把离散点用负二次势的圆周点逼近，再作[Lee–Yang 多项式逼近](terminal.md#离散点)。对固定负二次势得到有理函数 $P_m$，右半平面无零点，因两列荷的二倍分别为 $A+f^*,A+f$。全部极点在虚轴上，故在正负相反的实点取模之比时，分母因子恰好抵消。逼近在避开所有极点的紧集上一致。只取充分大指标。在每个预定正实点 $s$ 有
$$
   \begin{aligned}
   L_m(s)&:=\log|P_m(s)/P_m(-s)|
               =\frac12\sum_l\log\frac{1+v_l(s)}{1-v_l(s)},\\
   v_l(s)&=\frac{2s(-\operatorname{Re}\lambda_l)}
                      {s^2+|\lambda_l|^2},
   \end{aligned}                                                     \tag{3}
$$
其中 $\lambda_l$ 遍历全部有限零点，均在闭左半平面。虚轴上的项为零。

对任一 $s>0$，有半径 $c s/(1+\|D(s)\|_1)$ 的圆盘以 $-s$ 为中心，在其中没有 $P_m$ 的零点，$c$ 是绝对正常数。的确由 Schwarz 引理，在 $|z-s|\le s/4$ 内有
$$
            |f_i(z)-f_i(s)|\le C D_i(s)|z-s|/s .
$$
具体地将 $f_i(z)$ 先映到单位圆盘，取 $(f_i(z)-f_i(s))/(f_i(z)+\overline{f_i(s)})$，其模至多 $|(z-s)/(z+s)|$。在 $-s$ 处再用上述对称性。$f^*$ 同理。所以按 $-s$ 的正概率积分，所增指数的模为 $O(c)$，可沿用[零点距离](turn-source.md#零点不能太靠近--1)的论证。逼近指标可依赖 $s$ 及原图，但常数无需依赖。得到
$$
          \sum_l v_l(s)\le L_m(s)
                   \le C\log(3+\|D(s)\|_1)\sum_l v_l(s).          \tag{4}
$$
对 $t\ge1$，有 $t^{-1}v_l(1)\le v_l(t)\le t v_l(1)$。只要选到 $f_i(t)=D'_i+\mathrm iY_i$，由 (4) 在 $s=1,t$ 处的比较即得 (2)。

## 选取两点像

$t=1$ 时两组场必须相同。设 $t>1$，先只看一个 $D_i>0$ 的点。取 $a=D_i+\mathrm i B_i$，$a'=D'_i+\mathrm i Y_i$，记
$$
     w(z)=\frac{z-1}{z+1},\qquad
     \psi_a(z)=\frac{z-a}{z+\bar a},\qquad r=w(t).
$$
对 $t$ 的要求等价于 $|\psi_a(a')|\le r$。取单位圆盘自同构 $g$ 使 $g(r)=\psi_a(a')/r$，模为一时直接取所需的常数。例如在模小于一时，先把 $r$ 移到零再把零移到指定值，用 $(z-b)/(1-\bar b z)$ 及其逆即可。令
$$
                  f_i(z)=\psi_a^{-1}\big(w(z)g(w(z))\big).
$$
此有理函数在虚轴上除极点之外均取纯虚数，因为两处单位圆盘的自同构都保持单位圆。反射对称由有理恒等式即得。它有要求的两点值，所以 (2) 成立。

## 直接取零点处的导数

为证 (1)，在 $D_i>0$ 的每点用
$$
       f_i(z)=\mathrm i Y_i+
                  \frac{D_i^2+(B_i-Y_i)^2}{D_i/z-\mathrm i(B_i-Y_i)} .
$$
它将右半平面映到右半平面，满足全部对称性，且 $f_i(1)=D_i+\mathrm i B_i$。在零点可去，导数为 $D_i+(Y_i-B_i)^2/D_i$。对固定图，充分大指标的 $P_m$ 在零附近无零点或极点。故 (3) 在零点的右导数为
$$
                  L'_m(0)=\sum_l\frac{2(-\operatorname{Re}\lambda_l)}
                                                     {|\lambda_l|^2}
                                    \ge\sum_l v_l(1).
$$
另一方面，取极限后该导数为 $2\sum_i f'_i(0)m_i(A,Y)$。代回 (4)，送逼近指标以及负二次势强度到无穷，得 (1)。

例如在[同一批记录](resilient.md#允许在看过外图后选场)上，可令 $Y$ 在 $D_i>0$ 时取零，其余为原值，得到带权的纯第一色接触估计。在那些未接任何第一色指定簇的点上，仍保留原来的第二色场。
