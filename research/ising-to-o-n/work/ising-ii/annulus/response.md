# 任意外部记录下的角响应稳定性

## 一阶传递近饱和时的所有谐波

取任意有限零场铁磁 XY 图，指定一个自旋 $x$ 及一组固定端点 $Z$。其余自旋全部积分。在端点角为 $z$ 时，记 $x$ 的归一化角密度为 $T_z$，其 Fourier 系数为 $h_n(z)$，采用 $e^{in\theta}$ 的系数。令 $\kappa_n=h_n(0)$，$a=\kappa_1$。由[二端网络定理](network.md)的实根性，将 $Z$ 合成同一端点时，
$$
0\le \kappa_n\le a^{|n|},\qquad \kappa_n^2\ge \kappa_{n-1}\kappa_{n+1}.
$$

**命题 1。** 若 $a>0$，写 $h_1(z)=a(1-\delta)e^{i\lambda}$，$0\le\delta\le1$，为零时任选相位。则对所有 $n\ge1$，
$$
|h_n(z)-\kappa_n e^{in\lambda}|
\le \frac{\sqrt{2}a}{1-a}\sqrt\delta.\tag{1}
$$

证明。由[双角积分](twist.md)逐点积分掉其他变量，$T_0(\phi-\theta)T_z(\phi+\theta)$ 为半正定核。归一化仅除以正常数。其 Fourier 矩阵在指标奇偶相同时是
$$
K_{ij}=\kappa_{(i+j)/2} h_{(i-j)/2}(z),
$$
奇偶不同时为零。特别地，$|h_n|\le\kappa_n$。以共同平移令 $h_1\ge0$，用指标 $1,-1$ 的差与指标 $2n-1$ 做 Cauchy–Schwarz，
$$
|\kappa_n h_{n-1}-\kappa_{n-1}h_n|^2
\le2a\delta\,\kappa_{2n-1}.
$$
对数凹性给 $\kappa_{2n-1}\le a\kappa_{n-1}^2$ 和 $\kappa_n/\kappa_{n-1}\le a$。于是
$$
|h_n-\kappa_n|\le a|h_{n-1}-\kappa_{n-1}|+\sqrt{2}a\sqrt\delta,
$$
由 $h_0=\kappa_0=1$ 归纳即得 (1)。若某个分母 $\kappa_{n-1}$ 为零，则该阶及更高阶直接为零。这个估计不含额外的 $a^{n-1}$ 因子，实际使用时要利用其他衰减。

## 一个隐平面点、任意多外部端点

**命题 2。** 在[接缝问题](../seam.md)中，一个未观测平面点 $x$ 以边强 $c_j\ge0$ 接若干共同记录 $m_j$，$\sum_jc_j\le1/4$。另有一张有限铁磁 XY 网络，其对外顶点恰为 $x$ 和一组记录 $Z$。网络内部允许任意边和任意非负强度。将 $Z$ 合为一个端点，条件为该二端图的自由关联 $a\le1/32$。则对任意 $Z$ 的两组取值，平方根比较成立。其余区域可有其他铁磁边和隐藏自旋，并可与[多个二端网络](junction.md)的正核背景同时使用。

这里允许任意多个外部记录，不限制它们的实际角度相同。只在计算参考数 $a$ 时做合并。以下仅处理 $a>0$。

### 传递响应与对齐参照

固定 $m$，记 $\sum_j c_j e^{im_j}=r e^{i\gamma}$。在这一点的角积分中令
$$
V_z=\int e^{r\cos(x-\gamma)} T_z(x)\,dx,\quad
P_z=\int e^{2r\cos(x-\gamma)} T_z(x)^2\,dx,\quad
A_z=\sqrt{P_z}.
$$
因 $T_z$ 已归一化，省略了一个仅依赖 $z$ 的正乘子。该乘子在平方根比较两侧以相同次数出现，不影响论证。

选 $\lambda_*$ 使
$$
\cos(\gamma+\lambda_*)=(1-\delta)\cos(\gamma+\lambda)
$$
且两个正弦同号，正弦为零时任取合适的符号。则 $|e^{i\lambda_*}-e^{i\lambda}|\le\sqrt{2\delta}$，且 $|(1-\delta)e^{i\lambda}-e^{i\lambda_*}|\le\sqrt{2\delta}$。前一式由两角差余弦至少 $1-\delta$ 得出，后一式因实投影相同，虚投影之差至多 $\sqrt{1-(1-\delta)^2}$。以 $T_*(x)=T_0(x+\lambda_*)$ 为参照。由 (1) 得

$$
\sup_n |\widehat{T_z-T_*}(n)|\le1.6a\sqrt\delta .
$$

确实 $n\ge2$ 时相位移动项至多 $\sqrt{2}\, n a^n\sqrt\delta$，而 $\sqrt2/(1-a)+2\sqrt2 a<1.6$。首谐波在实方向上已经精确匹配。在相同的角积分中用 $T_*$ 得到 $V_*,P_*,A_*$。则

$$
|V_z-V_*|\le0.03 a\sqrt\delta,\qquad |A_z-A_*|\le0.31 a\sqrt\delta .\tag{2}
$$

第一式用 $\sum_{n\ge2}I_n(1/4)<0.0083$，常数与首谐波的差积分为零。第二式先写
$$
T_z^2-T_*^2=2(T_z-T_*)+(T_z-T_*)(T_z+T_*-2).
$$
线性项同理用 $\sum_{n\ge2}I_n(1/2)<0.035$ 控制。第二项的每个 Fourier 系数绝对值至多 $1.6a\sqrt\delta\cdot4a/(1-a)$，由卷积和绝对可和性即得。故
$$
|P_z-P_*|\le a\sqrt\delta
\left(6.4\cdot0.035+\frac{6.4a e^{1/2}}{1-a}\right).
$$
再除以 $A_z+A_*\ge2(1-2a/(1-a))$ 得 (2)。两个 Bessel 级数估计可用相邻比 $I_{n+1}(v)/I_n(v)\le v/(2n+2)$ 和
$I_2(v)\le v^2 e^{v^2/12}/8$ 得到。

### 用零次项支付误差

对第二个记录 $z'$ 同作上述选择，缺损参数记 $\delta'$。以 $\Delta A=A_z-A_{z'}$ 和 $\Delta V=V_z-V_{z'}$ 表示差。参照量仅为同一函数在不同角自变量上的值。[二端网络证明](network.md)中 $A'$ 与 $V'$ 关于相对角余弦的界给出
$$
|A_*-A_{*'}|\ge1.7 |V_*-V_{*'}| .
$$
因此
$$
|\Delta V|\le |\Delta A|/1.7+0.22 a(\sqrt\delta+\sqrt{\delta'}).
$$
令 $C=9/8$，对 $|\Delta A|$ 作二次函数极大化，
$$
\tfrac12\left[C(\Delta V)^2-(\Delta A)^2\right]
\le \frac{C\cdot0.22^2}{1-C/1.7^2}a^2(\delta+\delta')
\le0.09 a^2(\delta+\delta').\tag{3}
$$

令 $R_z=P_z-CV_z^2$。沿用[多邻点公式](junction.md)中的 $N=\sum_j\nu_j$、$p_l=\Pr(\sum_j Y_j=l)$，对 $m$ 的多指标 $\nu$ 有
$$
\widehat R_z(\nu)=\left(\prod_j I_{\nu_j}(2c_j)\right)
 \sum_l (1-Cp_l) h_l(z) h_{N-l}(z).
$$
$\nu\ne0$ 时 $p_l\le1/2$，故 $|\widehat R_z(\nu)|\le\widehat R_0(\nu)$。$\nu=0$ 时，$l=0$ 项与 $z$ 无关。其他项均有 $p_l\le1/2$，因为此时分布对称。只取 $l=\pm1$ 两项可得
$$
\widehat R_0(0)-\widehat R_z(0)\ge
2(1-C/2)(a^2-|h_1(z)|^2)\ge(7/8)a^2\delta.\tag{4}
$$
在其他部分给出的双角背景中，记归一化边缘为 $\mu$，相应全对齐边缘为 $\mu_0$。由 (4) 与逐谐波比较，
$$
\mu(R_z)\le\mu_0(R_0)-(7/8)a^2\delta,\qquad
\mu(V_z V_{z'})\le\mu_0(V_0^2).
$$
第二个不等式只需 $|h_n(z)|\le\kappa_n$。现在用恒等式
$$
A_zA_{z'}= C V_zV_{z'}+\tfrac12(R_z+R_{z'})
+\tfrac12[C(\Delta V)^2-(\Delta A)^2].
$$
式 (4) 的两份余量足以支付 (3)，得到
$$
\mu(A_z A_{z'})\le C\mu(V_z V_{z'})+\mu_0(R_0).
$$
由[二端网络的数值界](network.md)，$\mu_0(P_0)\le1.11$，同时 $\mu_0(V_0^2)\ge1$，故 $\mu_0(R_0)\le0$。因此
$$
\frac{\mu(A_z A_{z'})}{\mu(V_z V_{z'})}
\le \frac{\mu_0(P_0)}{\mu_0(V_0^2)}.
$$
这就是本步所需的归一化比较。

## 保留的障碍

上面的单网络步骤给的是背景平均之后的不等式。它还没有构造一个既支配 $A_z A_{z'}$、又能反复插入的正核。若多个隐平面点共用未观测的网络内部变量，第一谐波不再只是一个标量，本页尚未把 (1) 的稳定性延伸到这一情形。
