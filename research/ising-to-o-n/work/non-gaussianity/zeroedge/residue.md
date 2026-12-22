# 以单点插入作分母时，全部留数同号的加强失效

**研究推导，待复核。** 沿用[边比较的记号](equivalence.md)。记 $G_{ij}=\langle s_i\cdot s_j\rangle$。试图证明首根处 $H_{ij}\le0$ 时，一种加强是令
$$
                 R_{ij}(t)=\frac{H_{ij}(t)-G_{ij}F(t)}{A_i(t)}
$$
在上半平面取非正虚部。若成立，则 $R_{ij}$ 在无极点的实区间不增，且在 $0$ 处可去、值为零。从零到 $\lambda$ 没有极点，由[同号插入交错](../../large-charge/uniformtilt.md#保留两侧的交错)及首根单性给出，因而这个加强足以推出所需结论。它要求 $R_{ij}$ 的实简单极点留数均非负。

以下给出严格正窗、正耦合连通有限图，其中 $A_i$ 在某个正实数 $\tau$ 有单零点、$F(\tau)\ne0$，并且
$$
       H_{ij}(\tau)/F(\tau) <G_{ij},\qquad
       (A_i/F)'(\tau)>0 .                                           \tag{1}
$$
所以 $R_{ij}$ 在此处留数为负。这里 $\tau$ 在首根以后，未否定[首根单调性](equivalence.md)。

## 一份有符号的零响应窗

用[十二点环反例](../../dimer-hit/cubic/xy-cycle.md)的环、耦合 $7$ 和整数列
$v=(-9,-9,4,4,2,0,0,0,0,2,4,4)$。取 $i=0,j=1$。令
$$
 a=\sum_k G_{0k}v_k,\quad C_{kl}=\operatorname{Cov}(s_k\cdot s_l,s_0\cdot s_1),
 \qquad w=v-a e_0 .
$$
有
$$
        \sum_k G_{0k}w_k=0,\qquad w^\mathsf T Cw>0.0075.              \tag{2}
$$
为核对第二项，在该文整数证书中沿用 $z,p,g,f$ 和 $a$ 的整数变量（代码中的 $a$ 等于此处 $a$ 的近似值乘 $z$），置
$b=\sum_k v_k\,\mathrm{mixed}(0,k)$，则
$$
   v^\mathsf T Cv \simeq \frac{zf-2gp_1}{2z^2},\qquad
   e_0^\mathsf T Cv \simeq\frac{zb-2ap_1}{2z^2}.
$$
整数截断后的三数 $a/z$ 及这两个商，各乘 $10^8$ 再向下取整，依次为
$5437466,\ 535348,\ -2027263$。可在原整数证书后追加
```python
b = sum(x*mixed(0,k) for k,x in enumerate(v))
print([10**8*q//(2*z*z) for q in (2*z*a,z*f-2*g*p[1],z*b-2*a*p[1])])
```
各原始矩比值的尾误差小于 $2\cdot10^{-42}$，$\sum |v_k|=38$，故三个数在取整前未乘 $10^8$ 时的误差均小于 $10^{-36}$。用 $C_{00}=0$ 即得 (2)。

## 用两枚叶子实现

记 $b_k=(w_k)_+$、$d_k=(-w_k)_+$。取 $h$ 略大于 $J_0$ 的首正根，使 $r=J_1(h)/J_0(h)<0$。在 $k=0,1$ 各添一个独立的新叶点，磁窗系数为 $h$，与 $k$ 的边强取 $\epsilon d_k/(-r)$。原环上磁窗取 $\epsilon b_k$。令 $\epsilon>0$ 趋零，考察 $t$ 在 $1$ 的邻域内。此处 $J_0(ht)\ne0$，把两片叶子积分掉并各除以 $J_0(ht)$，再乘原环的磁场因子。对原环构型所得权重为
$$
       1+\mathrm i\epsilon\sum_k c_k(t)X_k+O(\epsilon^2),\qquad
       c_k(t)=t b_k+\frac{J_1(ht)}{J_0(ht)}\frac{d_k}{-r}.
$$
系数逐点解析，$c(1)=w$。二阶项中异点部分恰为
$-\epsilon^2\sum_{k<l} c_k(t)c_l(t) X_k X_l$，因为叶子分别积分。其余二阶项是各单点函数之和，与 $s_0\cdot s_1$ 协方差为零，由原环的共同转动不变性即知。加叶后的零场 $G_{01}$ 仍为原环的值。故
$$
 \begin{aligned}
  \frac{A_0(t)}{F(t)}&=\frac\epsilon2\sum_kG_{0k}c_k(t)+O(\epsilon^2),\\
  \frac{H_{01}(t)}{F(t)}-G_{01}
       &=-\frac{\epsilon^2}4 c(t)^\mathsf T Cc(t)+O(\epsilon^3).
 \end{aligned}
$$
第二式用了 $\operatorname{Cov}(s_0\cdot s_1,X_kX_l)=C_{kl}/2$。第一式除以 $\epsilon$ 后的极限在 $1$ 为零、导数严格正，因为 $[J_1(x)/J_0(x)]'=1+(J_1/J_0)^2-(J_1/J_0)/x$ 在 $h$ 为正。由隐函数定理，有 $\tau=1+O(\epsilon)$ 满足 (1)，且 $A_0(\tau)=0$。固定充分小的 $\epsilon$ 后给原环各零窗系数加充分小的正数，仍保持 (1) 和相应单根。扩图首根趋于 $j_{0,1}/h<1$，这是从 $\epsilon=0$ 的双根用实根性和连续性得到的。
