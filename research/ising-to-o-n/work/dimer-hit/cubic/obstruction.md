# 两条独立交替路相交的代价

本页考察[匹配表示](../../sector/matching.md)的独立试验 $\mathcal H(ab,cd)$。有一个无条件障碍。即使限制到无外场、同一铁磁耦合、度数至多三的 XY 自由有限图，并让所有六个二点函数彼此可比，仍不存在普适常数 $C$ 使

$$
\min_{ij|kl}\mathcal H(ij,kl)\le C\,[-\kappa_4(X_a,X_b,X_c,X_d)],\qquad X_v=\cos\theta_v .
\tag{1}
$$

因此不能只靠点态选配对来完成一泡下界。这里不排除在一个正窗上混合全部四条腿后证明比较，也不排除在相遇事件内进一步筛选，或利用三维临界态的尺度条件。

## 路与二点函数

记 $g_{xy}=\langle s_x\cdot s_y\rangle$。独立试验分别叠加一份缺 $a^+,b^-$ 两条腿的匹配与一份完美匹配、另一份缺 $c^+,d^-$ 两条腿的匹配与一份完美匹配。所有腿对克隆求和。第一条交替路总质量为 $g_{ab}$，第二条为 $g_{cd}$，总质量为两者之积。$\mathcal H$ 是两路至少共同访问一个格点的第一克隆默认边的质量。[匹配表示的式 (7)、(9)、(10)](../../sector/matching.md)保证单路的一访质量 $L_{ij}(x)$ 满足

$$
 c_0 g_{ix}g_{jx}\le L_{ij}(x)\le C_0 g_{ix}g_{jx}.
\tag{2}
$$

常数只依赖最大度数和固定耦合。下面只用 (2)，不要求两次访问间有额外的独立性。无限克隆极限可在每个有限图上按访问向量的任意收敛子列取。独立性来自两份试验的乘积，估计对所有这样的子列成立。

设 $x_0,\ldots,x_n$ 是一列可标记的点，$0<t<1$ 与 $u,v>0$ 满足

$$
 g_{a x_s},g_{b x_s}\asymp u t^s,
 \qquad g_{c x_s},g_{d x_s}\asymp v t^{n-s}.
\tag{3}
$$

令 $E_s$ 为两路都访问 $x_s$ 的第一克隆默认边，$\nu$ 为上述有限乘积测度。写 $D=u^2v^2t^{2n}$。由 (2) 得 $\nu(E_s)\asymp D$。若 $s<r$，只保留左路到 $x_r$ 及右路到 $x_s$ 两项，得到

$$
 \nu(E_s\cap E_r)\le L_{ab}(x_r)L_{cd}(x_s)\le C D t^{2(r-s)} .
$$

因此 $Y=\sum_s1_{E_s}$ 满足 $\int Y\,d\nu\gtrsim(n+1)D$、$\int Y^2\,d\nu\lesssim(n+1)D$。Cauchy–Schwarz 给出

$$
 \mathcal H(ab,cd)\ge c(n+1)D.
\tag{4}
$$

只用中间三分之一的标记也有同阶下界。

## 单链的例子

固定 $\beta=1$，也可用其他固定正耦合。设 $t=I_1(\beta)/I_0(\beta)$、$h=I_2(\beta)/I_0(\beta)$。自由链两点相距 $s$ 时，独立角增量给出一阶 Fourier 矩 $t^s$、二阶 Fourier 矩 $h^s$。取 $n+3$ 个点的链，从左至右依次是 $a,b=x_0,x_1,\ldots,x_n=c,d$。由 (3)、(4) 得 $\mathcal H(ab,cd)\gtrsim n t^{2n}$。另一方面四腿的三个中性荷矩分别为 $t^2,t^2,t^2 h^n$。实分量的 Wick 三项和为 $(t^2+2t^{2n+2})/4$，四点矩为 $(2t^2+t^2h^n)/8$，故

$$
 0\le-\kappa_4(X_a,X_b,X_c,X_d)
 =t^2(4t^{2n}-h^n)/8\le t^{2n+2}/2.
$$

这已否定指定配对的比较。该例中 $g_{ab}g_{cd}$ 很大，因此还要处理允许更换配对的情形。

## 三条独立桥的例子

取四个外点 $a,b,c,d$，每个无序对 $ij$ 取一个新点 $p_{ij}$。从 $i,j$ 各向 $p_{ij}$ 接一条长 $R=3n$ 的腿。每个互补配对 $ij|kl$ 在 $p_{ij},p_{kl}$ 之间接一条长 $n$ 的桥。所有腿与桥的内部点互不相同。所有边耦合为 $1$。该图最大度数为三，取偶数 $n$ 可令它是二分图。

将十二条长腿的内部积分掉。相对于四个独立均匀外自旋与三条独立自由桥的乘积律 $\mu_0$，所得未归一化密度为

$$
 \prod_{i\in ij}\bigl(1+D_R(\theta_i-\theta_{p_{ij}})\bigr),\qquad
 D_R(\theta)=\sum_{k\ne0}\left(\frac{I_{|k|}(1)}{I_0(1)}\right)^R e^{ik\theta}.
$$

乘积遍历十二条入射腿。记 $\alpha=t^R$、$b_0=t^n$。有 $\|D_R\|_\infty\le C\alpha$，因为 $I_{k+1}(1)\le I_k(1)/(2k+2)$ 由幂级数逐项成立，且 $\sum_{k\ge1}I_k(1)<\infty$。零频为零，一阶 Fourier 系数恰为 $\alpha$。

令 $T_i=\sum_{j\ne i}X_{p_{ij}}$。对四外点中任意 $m$ 个互异点的集合 $S$，按十二条腿有限展开，得到

$$
 \left\langle\prod_{i\in S} X_i\right\rangle
  =\alpha^m\,\mathbb E_0\prod_{i\in S}T_i+O(\alpha^{m+1}).
\tag{5}
$$

确实，$S$ 内每个外点至少需要一条入射腿取 $D_R$，否则单点均值为零。恰取 $m$ 条时，各点只有一条，积分给出 $\alpha X_{p_{ij}}$。余项的绝对值由统一上界求和，分母为 $1+O(\alpha)$。同一证明允许乘一个仅依赖桥的有界观测，若其模不超过一，误差常数一致。实分量可换成正负一次复分量。

据此，六个二点函数都为

$$
 g_{ij}=\alpha^2(1+2b_0)+O(\alpha^3).
$$

一项来自两腿选择同一点 $p_{ij}$，两项来自选中同一桥的两个不同端点。对桥 $p_{ab}\to p_{cd}$ 上距 $p_{ab}$ 为 $s$ 的点 $x_s$，有

$$
 g_{a x_s},g_{b x_s}=\alpha t^s+O(\alpha^2),\qquad
 g_{c x_s},g_{d x_s}=\alpha t^{n-s}+O(\alpha^2).
$$

因 $\alpha=b_0^3$，误差相对主项一致趋零。故 (3)、(4) 在每种配对各自的桥上给出

$$
 \min_{ij|kl}\mathcal H(ij,kl)\ge c n\alpha^4 b_0^2 .
\tag{6}
$$

现在将 (5) 的二阶和四阶项组合。桥之间独立，因此

$$
 \kappa_4(X_a,X_b,X_c,X_d)
  =\alpha^4\kappa_{4,0}(T_a,T_b,T_c,T_d)+O(\alpha^5)
  =3\alpha^4\left(\frac{h^n}8-\frac{b_0^2}2\right)+O(\alpha^5).
$$

最后等式中，只有四条腿都选择同一桥才保留，且只能在每端各选两次。对于桥两端 $p,q$，$\langle X_p^2X_q^2\rangle=1/4+h^n/8$，两个交叉 Wick 项之和为 $b_0^2/2$。因 $h\ge0$ 及 $\alpha^5=o(\alpha^4 b_0^2)$，负四阶累积量至多 $C\alpha^4 b_0^2$。与 (6) 对照即证 (1) 不可能。

把亏损改成所有荷扇区 $J(ij;kl)$ 的和也无效。按[匹配表示](../../sector/matching.md)的归一化，$J$ 非负且三者之和恰为 $4[-\kappa_4(X_a,X_b,X_c,X_d)]$。构造没有对同一非负探针混合，重复外点会引入其他正项。三条桥的证明也不反驳一泡形式本身，尤其允许依标记改变选中的事件时，式 (6) 没有给任何一个受保护命中事件的下界。
