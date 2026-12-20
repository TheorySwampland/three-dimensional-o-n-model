# 同时保留两个端点的均值

保持[端点均值支配](chord.md)的有限图、$N\ge3$ 和 $D,B,K_{ij}$ 的记号。定义 $[0,1]$ 上的函数
$$
     F(r)=\frac{(1+r)(1-r^2)}{1+r+r^2}
          =1-r^2 g(r),\qquad
     g(r)=\frac{2+r}{1+r+r^2}.
$$
$F$ 从一严格递减到零，记其反函数为 $f$。那么
$$
 \boxed{\quad
       \langle DB\rangle\le z^2+K_{ij} f(z^2),
       \qquad z=\tfrac12\langle D+B\rangle .
 \quad}                                                               \tag{1}
$$
特别当两均值相同且等于 $m$，有 $\operatorname{Cov}(D,B)\le K_{ij}f(m^2)$。对 $0<|m|<1$，$g(r)>1$ 于 $0\le r<1$，故 $f(m^2)<\sqrt{1-m^2}$。这是上侧的加强，对下侧仍可用[单端点界](chord.md#有限图)。

对有序平移遍历态 $m e_X$，用[正场周期逼近](../continuity/face.md)，再对同一非负窗的两个端点求和，得到
$$
 \boxed{\qquad
       \rho=\frac{a_L}{a_T}\ \le\ f(m^2),
       \qquad
       \rho^2\frac{2+\rho}{1+\rho+\rho^2}\le 1-m^2 .
 \qquad}                                                             \tag{2}
$$
在 $u\downarrow0$ 时，$f(u)=1-3u/4+O(u^2)$。在 $u\uparrow1$ 时，$f(u)\sim\sqrt{(1-u)/2}$。

## 三分量的两个二态均值

在[三分量易面模型](../ising-ii/lorentz.md#三分量易面定理)记 $t_1,t_2$ 为两个点的受场坐标，$b_l=\langle t_l\rangle$，$c=\langle t_1t_2\rangle$，$k$ 为一个横向二点。两点可以相同。若 $k>0$，置 $r=|c-b_1 b_2|/k$。

在[二态矩阵](chord.md#二态矩阵)中，按迹归一后的四个对角元是均值为 $b_1,b_2$、乘积均值为 $c$ 的两枚符号的联合概率，暂时对这三个量用量子位的数值。故两个正平方根之和给
$$
 r\le \tfrac12\left(
     \sqrt{(1+c)^2-(b_1+b_2)^2}
     +\sqrt{(1-c)^2-(b_1-b_2)^2}\right) .
$$
准确地先将分母 $k$ 乘回去，再传经典极限。两个不同点上的位对各有相同的联合均值，同点时所有异位对相同，同位对只占趋零的比例。故该式对经典的 $b_1,b_2,c,k$ 成立。

用权 $(1+c)/2,(1-c)/2$ 作 Cauchy 得
$$
       r^2\le 1-\frac{b_1^2+b_2^2-2c b_1 b_2}{1-c^2},
       \qquad b_1^2+b_2^2\le(1+|c|)(1-r^2).
$$
这里 $2k$ 是两个垂于受场轴的分量的内积期望，所以
$$
 2k\le1-\tfrac12\langle t_1^2+t_2^2\rangle\le1-|c| .
$$
这也说明 $k>0$ 时分母非零。由 $|c|\le|b_1 b_2|+rk$ 可得
$$
    2|c|\le (1+|c|)(1-r^2)+r(1-|c|),\qquad
    |c|\le\frac{1+r-r^2}{1+r+r^2}.
$$
所以
$$
            \tfrac12(b_1^2+b_2^2)\le F(r).                            \tag{3}
$$
此外逐端仍有 $1-b_l^2\ge r^2$。

## 弦投影的损失

在[逐点定位后的弦](chord.md#逐点弦定位)上，写 $\alpha_1=|d\cdot q_i|$、$\alpha_2=|e\cdot q_j|$、$v=\alpha_1\alpha_2$。由该处几何界，
$$
        1-z^2\ge\tfrac12\sum_l \alpha_l^2(1-b_l^2).
$$
若 $K_{ij}>0$ 且 $vr>0$，两端协方差绝对值除以 $K_{ij}$ 恰为 $vr$。因为 $\alpha_l^2\ge v^2$，先对 $v^2$ 部分用 (3)，再对余量用逐端界，得
$$
 1-z^2\ge v^2r^2g(r)+(v-v^2)r^2
        \ge (vr)^2 g(vr).
$$
最后一步只用 $-u g'(u)\le1$，从而
$g(vr)-g(r)\le-\log v\le v^{-1}-1$。该导数界由
$(1+u+u^2)^2-u(1+4u+u^2)=1+u-u^2+u^3+u^4>0$。这证明了弦上 $|\operatorname{Cov}(D,B)|\le K_{ij} f(z^2)$。若 $K_{ij}=0$ 或 $vr=0$，协方差为零。因 $\langle D\rangle\langle B\rangle\le z^2$，(1) 在弦上成立。

## 定位只固定一个均值

在原图有严格反例时，可逐点定位，同时保留 (1) 的严格反向。具体地令 $T=(D+B)/2$，当前 $z=\langle T\rangle$。有 $|z|<1$，否则两变量都固定在同一端点，不能有严格反例。因 $t\mapsto f(t^2)$ 在 $(-1,1)$ 内光滑，在闭区间上连续，所以存在 $C_z<\infty$ 使
$$
     |t^2-z^2|+|f(t^2)-f(z^2)|\le C_z|t-z|\quad(-1\le t\le1).
$$
对两个函数
$$
                 DB-z^2-f(z^2) Z_i Z_j\ \pm\ C_z(T-z)
$$
使用[逐点弦定位](chord.md#逐点弦定位)，所得新均值下仍有严格反例。如此到三分量模型即与上面的弦上结论矛盾。只保留这个合并均值，是在 (1) 中保留 $z^2$ 而未直接减去两个均值乘积的原因。

若两均值 $p=\langle D\rangle,q=\langle B\rangle$ 同号且非零，还可以得到
$$
 \operatorname{Cov}(D,B)
      \le K_{ij}\,f\left(\frac{2p^2 q^2}{p^2+q^2}\right).
$$
事实上在上述论证中把 $T$ 换成 $(wD+B/w)/2$，取固定 $w=\sqrt{q/p}$，令 $c_w=(w^2+w^{-2})/2$。任意中间分布下，以 $z=\langle T\rangle$ 记新均值，有
$z^2/c_w\le(\langle D\rangle^2+\langle B\rangle^2)/2$，弦投影证明适用于左侧，且两均值乘积至多 $z^2$。故可定位的上界是 $z^2+K_{ij}f(z^2/c_w)$，初始 $z^2=pq$。若 $z^2/c_w=1$，则两变量都取端点，不会有严格反例。此处固定 $w$ 以后不在中间步骤改变它。

## 双窗上的二阶系数

[双窗比较 (6)](response.md#保留端点均值)中的 $v=m^2/2$ 可换成 $v=3m^2/4$。更明确地，只用 (1) 而不需两均值同号，仍有
$$
      2mQ_i(b)\ge \frac{m^2}a\|B_i(b)\|^2+
              vK_{ib}^2+\frac{(D_{ib}-p_i(b)-v K_{ib})^2}{1-\rho-v},
              \qquad v=\frac{3m^2}{4}.                              \tag{4}
$$
确实，取[双窗证明](response.md#两个相同的微观改动)中的 $U=Y_i+t u X_i$。把两个端点的 $U$ 除以 $\sqrt{1+t^2u^2}$，按 (1) 计算协方差上界时，额外的均值误差等于两均值之差平方的四分之一。两端共同倾斜后，它们都只比单窗均值相差 $O_{t,u,i,b}(1/(1+|r-s|))$，故误差在长波极限消失。系数 $f$ 内的合并均值可同样换成单窗均值，因为其误差还乘了一个衰减的横向二点。于是
$$
 \|[F_{\rm 窗}]\|^2\le
    (1+t^2u^2) f\left(\frac{(\nu_t U)^2}{1+t^2 u^2}\right)\|[J]\|^2
$$
其中 $F_{\rm 窗}$ 是所引文中记为 $F$ 的中心化带权读数。用 $f(s)=1-3s/4+O(s^2)$ 及 $\nu_t U=t(K_{ib}+um)+o(t)$，按该文优化即得 (4)。分母严格为正可直接由 (2) 验证。事实上 $F(r)<4(1-r)/3$ 于 $0\le r<1$，化简为 $(1-r)^2>0$。

(2) 与 (4) 仍容许正纵向振幅。它们均不涉及温度平均。
