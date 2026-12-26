# 截去端点后的梯度速度及其三个积分

**研究推导，待复核。** 沿用[加性高斯下的损失](heat.md)，包括 $n,D,d_i,p,q,m,X,Y,T,h,c,\delta,V,W_s$ 等记号。记给定 $D$ 的 $W_s$ 密度为 $p_s$。将 $W_s$ 与共同资料合在一起的律记为 $\rho_s$，联合零偏移律记为 $\mu$。本页取
$$
                          b=t^{0.015},\qquad h=t^{0.0155}.
$$

## 直段上的速度

每个 $0<s<1$ 有 $C^{1,1}$ 函数 $f_s$，使
$$
       \nabla f_s(W_s)=V,\qquad
       |\partial_i f_s|\le 2h,\qquad
        -s^{-1}I\preceq D^2f_s\preceq (1-s)^{-1}I .
$$
事实上给最优运输用势 $\phi(x)+\psi(y)\le C(x-y)$，其中 $C(z)=\sum_i c(z_i)$，等号在最优图上成立。定义
$$
   f_-(w)=\sup_{x\in K}
       [\phi(x)-s C((x-w)/s)],\qquad
   f_+(w)=\inf_{y\in K}
       [(1-s) C((w-y)/(1-s))-\psi(y)] .
$$
由凸性，$f_-\le f_+$，在 $W_s$ 取等。两侧各用相应的接触点时斜率都是 $V$。把 $f_+(w)+|w|^2/(2s)$ 的下凸包减去 $|w|^2/(2s)$ 得 $f_s$。因为 $f_-+|w|^2/(2s)$ 凸，故 $f_s$ 仍在两者之间。下凸包保留原函数的二阶差分上界，只要将逼近取值的所有凸组合中的点同时向两个方向平移。由此得到所列二阶上下界。逐坐标斜率界同样用组合的共同平移，减去二次项后组合中的线性增量准确相消。这些选择可按资料可测地作出，例如先把盒仿射变换至固定立方体，最优势取互为代价变换并在一点归一的版本，按紧性作可测选择。

有
$$
 \boxed{\qquad
     \frac1n\int_0^1\mathbb E\|D^2 f_s(W_s)\|_{\rm HS}^2\,ds
                       \le C t^{0.410},\qquad
     n^{-1}D(\rho_s\Vert\mu)
               \le C[t^2+s(1-s)t^{0.4028}].
      \qquad}                                                     \tag{1}
$$
为证第一式，取 $A=\operatorname{diag}(c''(\delta_i))$，$L=A^{1/2}DT A^{-1/2}$。如[保序证明](order.md#最优输运的一条格条件)，$L$ 对称正定。内插映射单射于最优图，因在内部位置相同的两对接触点可交换终点，若位移不同会由严格凸性使总费用严格下降。其导数在 Lipschitz 片上为 $(1-s)I+sDT$，行列式严格正，故 $p_s$ 为密度。由 $\nabla f_s(W_s)=V$ 得
$$
      D^2f_s(W_s)=A^{1/2}(I-L)((1-s)I+sL)^{-1}A^{1/2}.
$$
平方迹上界中可去掉一份 $A\preceq I$。对 $\lambda>0$ 有
$\int_0^1 (1-\lambda)^2/(1-s+s\lambda)^2\,ds=\lambda+\lambda^{-1}-2$，所以积分后至多为
$\operatorname{tr} A(DT+(DT)^{-1}-2I)$ 的期望。应用[加权的微分预算 (7)](heat.md#去掉过大的比值)即得。

内插对均匀测度的熵不大于两端熵的对应加权和，由行列式的本征值逐项取对数。改成 $\mu$，要付基准对数密度 $G(w)=F(w)+F(d-w)$ 沿直段的凸性余项。在任意两个段内位置之间，沿线的一阶导数差至多
$$
       \sum_i\delta_i\big[
          |\partial_i F(X)-\partial_i F(Y)|
          +|\partial_i F(d-X)-\partial_i F(d-Y)|+C\delta_i\big].
$$
这是因为各个异点混合导数非负，同点二阶导数有界。乘以 $s(1-s)$ 即控制两端插值减去本点的值。按[斜率](heat.md#原密度的斜率)证明中普通部分的 $1.99$ 次矩界及 $\delta_i\le1$，用 Hölder 后的幂次至少为
$(0.4201+0.99\cdot0.3862)/1.99>0.4028$。原两端联合熵至多 $C n t^2$，即证第二式。

## 端点的坐标

取光滑的 $\chi$ 于 $[0,\infty)$，满足 $\chi(0)=0$，在正半轴 $0<\chi\le1$，靠近零时 $\chi(r)=r$，在 $r\ge1$ 时 $\chi=1$。取
$$
     \varphi_i(w_i)=\chi(w_i/b)\chi((d_i-w_i)/b),\qquad
     z_i=\int_{d_i/2}^{w_i}\frac{da}{\varphi_i(a)} .
$$
记反函数为 $w=w(z)$。这是从开盒到全空间的逐坐标变换，$\partial_{z_i}w_i=\varphi_i$，$\|\varphi'_i\|_\infty\le C/b$，$\|\varphi''_i\|_\infty\le C/b^2$。还有 $|\partial_{z_i}\log w_i|\le C/b$，$|\partial_{z_i}^2\log w_i|\le C/b^2$，换成 $\log(d_i-w_i)$ 同样成立。$\log\varphi_i(w_i)$ 的前两阶也分别有这两个界。

令
$$
       v_s(w)=\operatorname{diag}(\varphi_i(w_i))\nabla f_s(w),\qquad
          J_s(w)=D_z[v_s(w(z))].
$$
速度在 $z$ 坐标中仍是一个梯度，$J_s$ 对称。
$$
 \boxed{\begin{aligned}
          |v_{s,i}|&\le2h,\qquad
       -C s^{-1} I\preceq J_s\preceq C (1-s)^{-1} I,\\
       n^{-1}\int_0^1 \mathbb E\|J_s(W_s)\|_{\rm HS}^2\,ds
                    &\le C t^{0.4055},\\
       n^{-1}\int_0^1
          \mathbb E|v_s(W_s)-\mathbb E[v_s(W_s)\mid W_s+\sigma G,D]|^2\,ds
                    &\le C \sigma^2 t^{0.4054}
                               \qquad(0<\sigma\le1).
 \end{aligned}}                                                     \tag{2}
$$
此处 $G$ 是独立标准高斯。前两行由 (1) 及 $\mathbb E_\circ V_i^2\le C t^{0.4356}$，因为多出的对角项逐个至多 $C|V_i|/b$。末行取给定观测的两份独立后验。速度差中 $\nabla f_s$ 的部分由[热流损失 (1)](heat.md#结论)控制。对 $\varphi_i$ 的差，用两份读数各自至共同观测的距离除以 $b$。每份距离的任意固定阶范数至多 $C_l\sigma$，故 Hölder 及 $|V_i|\le1$ 给出 $C\sigma^2 b^{-2}t^{0.4356(1-1/l)}$，取 $l$ 充分大。

最后记
$$
            B=\{i:\delta_i\ge h\ \text{或}\ X_i>2Y_i\}.
$$
由[例外频率](heat.md#结论)和二值熵的凹性，
$$
        \mathbb E |B|+ H(B)\le C n t^{0.4034},\qquad
        \mathbb E_\circ\delta_i(1-\varphi_i(W_{s,i})^2)
                              \mathbf1_{\{i\notin B\}}\le C t^{0.4011}.
                                                                    \tag{3}
$$
第二式中只须在 $X_i\le2b$ 或 $d_i-Y_i\le2b$ 计费。用[小半径 (3)](slope.md#访问数和小半径)的 $\mathbb E_\circ\delta_i X_i^{-3/2}$ 界，另一端也可用 $d_i-Y_i$ 替换 $X_i$。甚至有 $C_\epsilon b^{3/2}t^{124/321-\epsilon}$ 的上界。这里不需要位置参数 $s$ 离开两端。
