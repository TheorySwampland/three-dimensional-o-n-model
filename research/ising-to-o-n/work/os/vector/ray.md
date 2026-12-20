# 同点二次插入的唯一三点振幅

在[两条横向腿与同点无迹二次场](vertex.md)的条件下，式 (1) 中的常数 $\gamma$ **与子列无关**。而且只固定中间插入点，另两条腿可独立改变尺度。记
$$
       W_{ik}=\nu(Y_iY_0 Z_0 Z_k),\qquad
       J(f)=\int_{\mathbb R^3} f(x)G(x)\,dx,\qquad
       f_R(i)=R^{-2} f(i/R).
$$
则对于任意实光滑紧支 $f,h$，
$$
       \boxed{\quad
       \lim_{R,S\to\infty}\sum_{i,k} f_R(i) h_S(k) W_{ik}
                    =\gamma J(f)J(h).
       \quad}                                                         \tag{1}
$$
无须对 $R/S$ 作任何控制。该常数满足[严格双边界](vertex.md#结论)。以下证明用到三点形状、六点估计和[两次极限的传递](nested.md)，不要求整个二次场的二点振幅先已收敛。

## 剪切矩阵

由[横向剪切](shear.md#有限图的极值)，在全格有限支撑的实权上
$$
                      M_{ik}=K_{i0}K_{k0}-W_{ik}
$$
是半正定矩阵。取其 Hilbert 空间实现 $v(a)$，线性依赖有限权 $a$，满足
$$
                  (v(a),v(b))=M(a,b)=\sum_{i,k}a(i)b(k)M_{ik}.
$$
由 $0\le W_{ii}\le K_{i0}^2$，有 $\|v(a)\|\le\sum_i |a(i)|K_{i0}$，故 $v(f_R)$ 一致有界。

在三点极限系数为 $\gamma'$ 的任一子列上，
$$
               M(f_R,h_R)\longrightarrow
                       (a_T^2-\gamma')J(f)J(h).                       \tag{2}
$$
事实上，固定中间点的混合和可以先乘一个积分为一的光滑紧支 $g(v)$，把另两点相对它平移，即用三变量测试 $g(v) f(x-v)h(z-v)$。由平移不变性，这只使原和式乘 $R^{-3}\sum_v g(v/R)\to1$。按[三点核的可积支配](vertex.md#三点函数的形状)可直接使用这样的测试。$K$ 的乘积项同理。另有一条有用的稳定性：若 $a_R$ 支在 $Q_{CR}$ 且 $\sup_i|a_R(i)-f_R(i)|=o(R^{-2})$，则 $\|v(a_R)-v(f_R)\|=o(1)$，因 $\sum_{Q_{CR}}K_{i0}=O_C(R^2)$。

## 让一条腿固定

取非负非零、立方对称的光滑紧支函数 $u$，令
$$
      w(x)=\int u(y)u(x+y)\,dy,\qquad
      a_R(i)=R^{-5}\sum_v u(v/R) u((v+i)/R).
$$
则 $J(w)>0$，且 $a_R$ 是上节意义下的 $w_R$ 的一致逼近。考虑 $V_R=v(a_R)$ 所张成的闭子空间。对每个固定 $R$，
$$
 \lim_{S\to\infty} (V_R,V_S)
 =J(w)\left(a_T\sum_i a_R(i)K_{i0}
       - I^{-1}L_Z\left(\sum_i a_R(i)Y_iY_0 Z_0\right)\right).
                                                                         \tag{3}
$$
确实第二条腿可把 $a_S$ 换成 $w_S$。固定局部读数
$F=\sum_i a_R(i)Y_iY_0 Z_0$ 是空间立方不变的。由[单个自由场腿 (1)](nested.md#先让另一测试窗固定)得
$$
     \sum_k w_S(k)\nu(F Z_k)\longrightarrow J(w)L_Z(F)/I .
$$
为说明由双窗到单窗的这一步，给 $F$ 槽另乘总积分一的测试 $g(x)$，用 $g(x)w(z-x)$ 作混合测试并平移，如上节。固定窗与单点之间的最大相关给同样的可积支配。$K$ 项直接用自旋二点极限。

因 $V_S$ 有界，(3) 在生成元上给出极限，故 $V_S$ 弱收敛到该闭子空间中的某个 $V_\infty$。

## 从弱收敛到强收敛

对每个固定 $R$，(3) 内的 $L_Z$ 不随测试整体平移改变。因此
$$
 \begin{aligned}
 L_Z\left(\sum_i a_R(i)Y_iY_0 Z_0\right)
  &=R^{-5}\sum_{i,v}u(v/R)u(i/R)L_Z(Y_iY_v Z_v)\\
  &=L_Z\left(R^{-1/2}W_R(u)Y_R(u)\right).
 \end{aligned}
$$
右侧正是[严格正下界证明](vertex.md#严格正下界)中作过两次极限的量。在系数为 $\gamma'$ 的任一子列上，它趋于 $I\gamma'\langle u,G*u\rangle=I\gamma'J(w)$。同列上 $\sum_i a_R(i)K_{i0}\to a_T J(w)$。故按 (2)–(3)，
$$
           \lim_R(V_R,V_\infty)=(a_T^2-\gamma')J(w)^2
                              =\lim_R\|V_R\|^2 .
$$
而最左边只能是 $\|V_\infty\|^2$。这确定了所有可能的 $\gamma'$，并且 $V_R$ 的范数也沿全尺度收敛到弱极限的范数，故为强收敛。

最后对任意实 $f$，在 (2) 中以 $f-J(f)w/J(w)$ 同取两槽，得到
$$
                v(f_R)\longrightarrow \frac{J(f)}{J(w)}V_\infty
                        \quad\text{在 Hilbert 范数中}.
$$
因此可让两槽的尺度独立变化，恢复 $K$ 乘积项即得 (1)。同一论证还识别了对每个固定非零窗函数的任意二重迭代极限。对于先送一条腿再固定另一条的极限，弱收敛本身已足够。

## 一个四点后果

若 $f,h$ 均非负，则 (1) 与单轴二点的极限一起给出
$$
 \lim_{R,S\to\infty}\sum_{i,k} f_R(i)h_S(k)
   \big[\nu(Y_iY_0 Z_0 Z_k)-\nu(Y_i Y_0)\nu(Z_0 Z_k)\big]
                      =(\gamma-a_T^2)J(f)J(h)\le0 .
$$
这是两条内腿在同一点的通道。并未由此给出 $\gamma<a_T^2$，也未把它作为四个互离点的非高斯性检验。
