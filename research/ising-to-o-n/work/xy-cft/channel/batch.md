# 一色稀疏真号之后再给一批同色真号

**研究推导，待复核。** 沿[稀疏擦除](erasure.md)的 $\beta_\chi$ 自由 XY 和非零全格距假设。先以独立概率 $p_x\le T/X_R$ 在直径 $O(R)$ 的盒中读第一坐标真号，记全表为 $\mathcal H$。另取任意确定的有限点集 $S$，依次读取这些点的第二坐标真号 $\tau_i$。所要检验的两端 $i,j\notin S$ 也是第二坐标号，位置互异。两张表的几何可以重叠。下文允许格距变化以及 $|S|$ 增长。

## 核的扰动

用 $G(x,y)=\mathbb E[s_x^1s_y^1]$。置
$$
 D^2=\sum_{\substack{x,y\in S\\ x\ne y}}G(x,y)^2,\qquad
       v_i^2=\sum_{x\in S}G(i,x)^2,\qquad
       K_{ij}=\mathbb E[\tau_i\tau_j\mid\mathcal H] .
$$
前 $k$ 次追加后，资料为 $\mathcal F_k$，$\mathcal F_0=\mathcal H$，允许按已有资料选择下一枚未读的号，但不更换 $S$。对每个固定 $q\ge1$，存在 $c_q>0,C_q<\infty$，常数可依赖 $T$ 和盒径常数，使 $D\le c_q$ 时
$$
 \boxed{\begin{aligned}
   \left\|\sup_k |\mathbb E[\tau_i\mid\mathcal F_k]|\right\|_q
                       &\le C_q v_i ,\\
   \left\|\sup_k
     |\operatorname{Cov}(\tau_i,\tau_j\mid\mathcal F_k)-K_{ij}|
                      \right\|_q
                       &\le C_q(D\,G(i,j)+v_i v_j).
 \end{aligned}}                                                     \tag{1}
$$
范数对真实输入取。因[异色比较 (3)](erasure.md#异色时不付磁阶代价)，$K_{ij}/G(i,j)$ 及其倒数均有一致固定阶正矩。这里零场符号二点不小于 $G(i,j)$，因为给定振幅后可去掉两个至多一的振幅因子。因此若 $D+v_iv_j/G(i,j)\to0$，则所有前缀的有号条件协方差除以 $K_{ij}$，在任意固定阶均方意义下一致趋于一。未声称每个给定的两色图样下都有正关联。

例如 $i,j$ 与 $S$ 及彼此相距均为 $R$ 量级，$S$ 在三维盒内满足各点距离至少为 $cR/|S|^{1/3}$，则 $D\le C|S|G(0,Re_1)$，$v_i v_j\le C|S|G(0,Re_1)^2$。这是用[严格指数](../endpoint/strict.md)的 $4\Delta<3$ 按距离分壳。因此 $|S|=o(1/G(0,Re_1))$ 时，尽管第一色可在固定磁精度上完全读取，这批第二色真号仍只改变低阶量。

## 在公平答案上展开

以下 $y=(y_i)_{i\in S}$ 按独立公平号律 $\pi$ 取值。对 $A=\varnothing,\{i\},\{i,j\}$ 置
$$
    N_A(\mathcal H,y)
       =\mathbb E\left[
           \prod_{x\in A}\tau_x \prod_{x\in S}(1+y_x\tau_x)
                                   \,\middle|\,\mathcal H\right],
       \qquad N=N_\varnothing .
$$
$N$ 为追加表的条件密度。$\mathcal H$ 按真实边缘 $P$ 抽取，先对 $P\otimes\pi$ 计算。对任意固定 $r\ge2$，只要 $D$ 充分小，
$$
 \|N-1\|_r\le C_r D,\qquad
 \|N_{\{i\}}\|_r\le C_r v_i,\qquad
 \|N_{\{i,j\}}-K_{ij}\|_r
                    \le C_r(D G(i,j)+v_i v_j).                     \tag{2}
$$
确实，对 $B\subset S$，Walsh 系数为 $\mathbb E[\tau_{A\cup B}\mid\mathcal H]$，奇数阶总标签数时为零。偶数时按[异色正矩](erasure.md#异色时不付磁阶代价)和[真号矩上界](../risk/mask.md#混合符号矩)，其 $L^r(P)$ 范数至多为 $C_r C^{|B|}$ 乘以标签 $A\cup B$ 的 $G$ 配对和。

给 $|B|=n$ 的系数取平方和再开方。先换为有序互异的 $n$ 元组，最后除以 $\sqrt{n!}$。以三角不等式逐配对计算。每对表内标签只付 $D$，端点与表内标签配对付相应的 $v$，两端互配付 $G(i,j)$。这是因为可在各对间放开互异限制，表内的一对仍要求位置不同。配对总数除以 $\sqrt{n!}$ 至多 $C^{n+1}$，用 $|A|\le2$ 即可。故三类平方和的平方根分别至多为 $C_r C^{n+1}$ 乘
$$
         D^{n/2},\qquad
         v_i D^{(n-1)/2},\qquad
         G(i,j)D^{n/2}+v_i v_j D^{(n-2)/2}.
$$
第一、第三类已去掉常数项，只计偶数 $n\ge2$，第二类只计奇数 $n\ge1$。公平号的 $n$ 阶齐次式从二范数到 $r$ 范数至多付 $C_r^n$。可取大于等于 $r$ 的固定偶数 $2m$，先用单点二项式比较
$\frac12[(a+b)^{2m}+(a-b)^{2m}]\le(a^2+C_m b^2)^m$，
再按坐标迭代并用 Minkowski 得到此式。最后对系数平方和用 Minkowski，按 $n$ 求几何级数即得 (2)。

## 追加表的负矩

仍令 $D$ 充分小，允许依所需矩阶缩小阈值。对任意固定 $r>0$，
$$
                         \int N^{-r}\,dP\,d\pi\le C_r .              \tag{3}
$$

先忘掉 $\mathcal H$，记 $g(y)=\mathbb E_P N(\mathcal H,y)$。对任意固定 $\lambda>1$，$D$ 足够小时，$g$ 的每个 $n$ 阶 Walsh 系数乘以 $\lambda^n$ 后仍是非负密度 $g_\lambda$。为证，$D$ 小使 $S$ 的最小点距充分大，因为每个固定半径内的 $G$ 有正下界。在每点四周挖互不相邻的同大微盒。给定全部微盒外的自旋，中心符号条件独立，均值 $m_x$ 的绝对值可统一压到 $1/\lambda$ 以下。事实上[任意外角的双角比较](../../ising-ii/chirality.md#双角展开)将中心任一阶角谐波的条件均值模上盖于正钉边界的同阶矩。可先共同旋转外角使待估计均值为实非负，再应用比较。正钉边界的 $n$ 阶矩至多为中心一阶磁化的 $n$ 次幂，见[同号矩比较](../../large-charge/ghost.md)。一阶磁化随微盒半径增大趋零，见[零磁化](../../continuity/onset.md#定理)。所以单点条件角密度一致趋于 Haar 密度。由此
$$
             g_\lambda(y)=\mathbb E\prod_{x\in S}(1+\lambda m_x y_x)
$$
给出所求放大。上节的平方和估计也给 $\int g_\lambda^2\,d\pi\le C$。

取 $\lambda$ 依赖 $r$ 充分大。将每一位以相关系数 $1/\lambda$ 作独立二值噪声，$g_\lambda$ 变为 $g$，且 $M_{-r}(g)\ge M_{1/2}(g_\lambda)$，$M$ 是[幂均值](erasure.md#逐点比较)。单点版将两值写为 $a(1\pm u)$，$|u|\le1$，左侧除以 $a$ 后至少为 $1-C_r u^2/\lambda^2$，右侧至多为 $1-c u^2$。多坐标版用同页的混合均值比较，也可归纳，先对第一组变量逐个固定后一组的输出用归纳假设，将所得的 $1/2$ 阶内均值与 $-r$ 阶外均值交换，再对后一组使用单点版。于是 $\int g^{-r}\,d\pi\le C_r$。这一步只对**未给 $\mathcal H$** 的剩余表放大，微盒内允许实际另有第一色记录。

再将第一色表对其擦除参考 $\nu_p$ 的密度记为 $f$，令 $M(\mathcal H,y)=f(\mathcal H)N(\mathcal H,y)$。作为函数，$M$ 与各点保留概率无关。固定 $y$，$M/g(y)$ 是已知第二色该图样后再读第一色的报告密度。即使某处第二色号已经给定，第一色两种符号的单点条件概率仍有固定正下界。给定其余真自旋后，单点角密度上下有界，限制到任一半圆仍给出该结论。因此[擦除幂均值比较 (1)](erasure.md#逐点比较)给
$$
       \int M^{-r}\,d\nu_p
          \le \left(\frac{\int M^2\,d\nu_{Cp}}{g(y)^3}\right)^r .
$$
选择 $D$ 充分小，对任意预先指定的 $r'\ge2$，有
$\int M^{r'}d\nu_{Cp}\,d\pi\le C_{r'}$。这是由 (2) 在固定增剂后的第一色表上使用，再用 $f$ 的正矩。对上式在 $y$ 上积分，使用 Hölder 和 $g$ 的负矩，再由 $N=M/f$ 及 $dP=f\,d\nu_p$，即得 (3)。

## 回到真实顺序

真实联合律相对 $P\otimes\pi$ 的密度是 $N$。两端的单点预测和双点预测分别为 $N_{\{i\}}/N$ 和 $N_{\{i,j\}}/N$。所以 (2)、(3) 和 $K_{ij}/G(i,j)$ 的正矩给真实律下的单点及双点预测改变量，与 (1) 右侧同阶。对双点只需写
$$
    N_{\{i,j\}}-NK_{ij}
        =(N_{\{i,j\}}-K_{ij})-(N-1)K_{ij}.
$$
条件均值沿读取顺序为鞅。对单点和双点的改变量分别使用 Doob 最大不等式，取充分高的固定阶，最后扣除两个单点均值的乘积，用 Hölder 即得 (1)。
