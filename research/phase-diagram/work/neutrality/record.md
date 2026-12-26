# 二荷纪录上的相对旋转误差与同一份质量谱

**研究推导，待复核。** 取三维最近邻 $O(N)$ 球面，$N\ge2$ 固定有限，在周期磁化率端点 $\beta_*$ 读平移不变零场态。沿用[宽二荷纪录](../../../ising-to-o-n/work/non-gaussianity/twoplane/regular.md)的
$$
       z=s^1+\mathrm i s^2,\qquad
       K(x)=\langle z_0^2\bar z_x^2\rangle,\qquad
       k(r)=K(r e_1),\qquad b_r=\sqrt{k(r)},\qquad
       G(x)=\langle z_0\bar z_x\rangle .
$$
非整数 $r>0$ 用轴向正转移谱插值。$K$ 是两个有界实单点自配对之和，取 $(s^1)^2-(s^2)^2$ 与 $2s^1s^2$ 即可，交叉项由反射消失。只要求当前二进半径 $R$ 满足
$$
     \max_{1\le l\le R}(l/R)^\rho b_l\le C_0 b_R,\qquad
              3/2<\rho<2 ,                                        \tag{1}
$$
可先在二进 $l$ 检验，再由不增性扩大常数。特别地，固定 $N\ge3$ 时，[两处首交的二荷时间增益 (1)](../../../ising-to-o-n/work/non-gaussianity/returnpath/power.md)给 $p=\limsup\log_r(r^3 b_r)>1$。所以对每个 $\max(3/2,3-p)<\rho<2$ 都能取到无穷多个这样的半径。确实在变为二进半径时向下取整使 $b_r$ 不减，故二进 $R^\rho b_R$ 的历史纪录高度无界。这不保证所有半径满足 (1)。

## 结论

写 $r=|x|_2$，$L=\log(2R)$。在任一 $0<c<C<\infty$ 给出的 $cR\le r\le CR$ 上，$k(r)\asymp b_R^2$，并且对任意固定 $m\ge0$ 和任意 $m$ 次坐标一步差分，
$$
 \boxed{\quad
       \frac{R^m}{b_R^2}\big|\nabla^m(K(x)-k(r))\big|
                   \lesssim_m R^{-(2-\rho)}L^{9(2-\rho)/2+m}.
 \quad}                                                            \tag{2}
$$
另有一份与 $R,\rho$ 及所取子列无关的有限正测度 $\mu_2$ 于 $[0,1]$，使
$$
 \boxed{\quad
   \frac{R^m}{b_R^2}
      \left|\nabla^m\left(K(x)-\int H_a(x)\,d\mu_2(a)\right)\right|
                 \lesssim_m R^{-(2-\rho)} L^{9(2-\rho)/2+1+m}.
 \quad}                                                            \tag{3}
$$
$H_a$ 可取[连续或格点基本解](mass.md)中的任一种。式 (3) 取 $H_a=Y_a$ 且在轴上读 $k(r)$ 时，允许把差分换成普通导数。以上不需要 Wick 假设。

对普通 $G$，令 $g$ 为相应轴值，在 (2)、(3) 中把 $K,k,b_R^2,\rho$ 分别换为 $G,g,g(R),\rho/2$，同一批纪录上结论仍成立。此时质量测度取普通磁二点的那份，按 $G$ 的归一化调整。

## 只在当前半径向内付费

下面同时证明两种荷的结论。对待测二点 $F$ 写轴向插值为 $f$，记 $u=2\rho$ 或 $u=\rho$，分别对应二荷或一荷，置 $A=f(R)$。两种情形都有
$$
        f(t)\lesssim A\max(1,(R/t)^u)\quad(t\ge1),
           \qquad A\gtrsim R^{-u} .                                \tag{4}
$$
二荷来自 (1)，普通荷来自[纪录上的普通增长 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/regular.md#结论)。实轴上 $f$ 为非负不增的正 Laplace 混合，故对数凸。由 $f(R/2)\lesssim f(R)$ 得 $f(CR)\gtrsim_C f(R)$。从而固定倍数环上 $f(t)\asymp A$，且对任意固定 $m$ 有 $|f^{(m)}(t)|\lesssim_m A t^{-m}$ 于 $t\ge cR$。两种荷也都满足全局 $f(t)\lesssim1/t$，由[单点预测](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)，用平移混合及相应自配对即可。

取任一 $r\ge cR$。在[移动截断的复转角](rotation.md#随高度移动谱截断)中，实轴相合误差、矩形上的界和两片的接缝误差仍可原样用，因为只要求有界。用 $s\asymp r$ 记旋转平面内的半径。在该文 (5) 中保留 $f(c_1 s e^{-|y|})$，在高度 $Y$ 按 (4) 取
$$
                C A\left(1+(R/s)^u e^{uY}\right).
$$
对非零谐波积分，最低频率四，故该文 (10) 的右侧变为
$$
     C A\left(e^{-4Y}+(R/s)^u e^{-(4-u)Y}\right)
                + C\exp[-c_2(\log s)^2].
$$
用 $Y\ge\frac12\log s-\frac94\log\log s$ 及 (4) 吸收最后一项。于是，记
$$
   \delta=2-u/2,\quad B=9(4-u)/4,\quad L_r=\log(2r),
   \qquad W_R(r)=r^{-2} L_r^9
                            + R^u r^{-2-u/2}L_r^B ,
$$
有
$$
         \big|\nabla^m(F(x)-f(r))\big|
                     \le C_m A r^{-m} L_r^m W_R(r)\qquad(r\ge cR).
                                                                    \tag{5}
$$
差分版本用[小复球的多项式逼近](difference.md#角误差的差分)，此时以 (4) 将小复球上的粗界取为 $C A$。因 $r\asymp R$ 时 $W_R(r)\lesssim R^{-\delta} L^B$，这就给出 (2)。

## 把同一张格面上的远尾算入

沿用[格面差的正测度](mass.md#面和是矩序列)的 $S(n),\nu$，但以 $F$ 替代该处的普通点积。全局 $f(t)\lesssim1/t$ 及[全局角误差](rotation.md#结论)连同[差分论证](difference.md#角误差的差分)确保各固定 $n$ 的面和绝对收敛，故仍在**全部半径**得到同一份有限正测度。对 $n\asymp R$，
$$
  \left|\Delta_+^m\big[S(n)-2\pi(n+1/2)f(n+1/2)\big]\right|
                         \lesssim_m A R^{1-m-\delta} L^{B+1+m}.
                                                                    \tag{6}
$$
只须重算[面和估计 (3)](mass.md#与轴向读数的定量关系)中非紧的横向和。对 $\Delta_+^m S$，在 $r=|(n,y)|_2$ 为 $r_0$ 阶的每个二进环带上，(5) 中 $m+1$ 阶的代价至多
$$
                   C_m A r_0^{1-m} L_{r_0}^{1+m} W_R(r_0).
$$
$W_R$ 两项的 $r_0$ 幂次都至多为 $-2$，故从 $r_0\asymp R$ 起求和得 (6) 右侧。径向项的 Poisson 误差由全局 $1/t$ 上界给任意高次负幂，按 $A\gtrsim R^{-u}$ 即可吸收。中点误差用固定倍率环上的导数界，只付 $C_m A R^{-1-m}$。

仍按[取质量测度](mass.md#取质量测度)在 $v\ge e^{-1}$ 上将 $2v^{-1/2}d\nu(v)$ 以 $a=-\log v$ 推前。其 Laplace 积分在 $r\asymp R$ 时至多 $C R A$，因为可先向下取整到最近半整数，用 (6) 和正性。故其 $m$ 阶导数在该环带至多 $C_m R^{1-m}A$。按同一半整数差分插值再除回半径，就得 (3) 的连续形式。对格点形式，不能只用不计质量的 $O(r^{-3-m})$ 绝对误差，因为 $A$ 可能小于 $R^{-3}$。

## 格点基本解的带质量误差

对任意 $P>0$，
$$
       |\nabla^m(J_a(x)-Y_a(x))|
                      \lesssim_{m,P} r^{-3-m}(1+a r)^{-P}
                   \quad(0\le a\le1).
                                                                    \tag{7}
$$
在[两个乘子的比较 (4)](mass.md#换成格点基本解)中，$a r\le1$ 时原证明即可。$a r>1$ 时，原点附近把 $|p|\lesssim a$ 合成一整块，其余二进档从 $t\asymp a$ 开始。低频块上缩放 $p=a q$ 后，差乘子分子是 $O(a^4)$，分母至少 $a^4$，各阶 $q$ 导数同样有界。故该项与其它各档同样按 $t^{3+m}(1+t r)^{-l}$ 计费，取 $l>P+3+m$ 后求和。截断外可付任意负幂，得到 (7)。

对每个 $1\le s\le R$，按 (4) 在 $t\ge c s$ 的同样论证，把 $R$ 换成 $s$、$A$ 换成 $A(R/s)^u$，允许此上界远大于 $f(s)$。上面直至 (6) 的证明只用 (4) 上界和 $A(R/s)^u\gtrsim s^{-u}$。因此 $S(\lfloor s\rfloor)\lesssim s A(R/s)^u$，从而
$$
             \mu([0,1/s])\lesssim s A(R/s)^u .
$$
这也直接给 $a\le1/R$ 的质量至多 $C R A$。对其余档 $a\asymp 2^j/R$，取 $s\asymp R/2^j$，使整档质量至多 $C R A\,2^{j(u-1)}$。在 (7) 中取 $P>u$ 后，积分至多 $C_m A R^{-2-m}$，足够给 (3)。
