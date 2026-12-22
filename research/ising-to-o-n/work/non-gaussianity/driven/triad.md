# 三次单位根的正展开与近对所见的纯三圈

**研究推导，待复核。** 取 W，$N\ge3$ 和[可积纪录](../polar/uniform.md) $1<\rho<3/2$，共同使用[混色磁链](../polar/all.md#恢复全部含磁腿的词)的定标极限。本页不要求牛顿平台。下文只用未加场的普通桥。取固定非负光滑紧支端窗 $f,g$，记 $L$ 为桥上按 $m_R$ 定标的全程空间占用，$M_n$ 为
$$
        \int L^{\otimes n}d\mu_{fg}
$$
的任一极限测度。$M_0=\langle f,Gg\rangle$。记 $B_n$ 为对应的磁链测度，$B_0=M_0$，$n>0$ 时其密度为
$$
       \alpha^n\sum_{\pi\in S_n}
          (G*f)(x_{\pi(1)})(G*g)(x_{\pi(n)})
                     \prod_{j=1}^{n-1}G(x_{\pi(j)}-x_{\pi(j+1)}).
$$
只在紧集内部作局部弱极限。紧性与时间矩没有格点对角质量由[分格界](../offdiagonal/separate.md#用途和近对)给出，用公共非负窗放大两端即可。

## 没有两枚标记的被动圈

把未乘半径的单位自旋记作 $\sigma_i$，取
$$
  \omega=e^{2\pi\mathrm i/3},\quad
  T=\operatorname{diag}(1,\omega,\omega^2,0,\ldots),\quad
  D(\phi)=\frac1{m_R}\sum_i\phi(i/R)\,\sigma_i^{\mathsf T}T\sigma_i .
$$
记 $P_S$ 为 $\langle\prod_{j\in S}D(\phi_j)\rangle$ 的极限测度，不取复共轭，$P_\varnothing=1$。对非负实测试，每项 $P_S$ 非负；非空时只有 $|S|$ 为三的倍数才可能非零。事实上在[矩阵切口](../tensor/cut.md#原格点恒等式)里每个有 $d\ge1$ 枚标记的圈给
$$
            \operatorname{tr}(T^d)=3\mathbf1_{\{3\mid d\}} .
$$
这也是在任意扣量后的余图上的结论。对每端取第一实色，开放路的每个矩阵元都是一。故对所有 $n$，
$$
       \boxed{\qquad
               M_n\le
                   \sum_{S\subseteq\{1,\ldots,n\}}P_S\,B_{S^c}.
               \qquad}                                              \tag{1}
$$
这里 $B_{S^c}$ 在补指标上取相应阶的磁链。确实有限图的全部时间位置都在开放路上的项是所需实际时间矩，其余项非负。物理全矩按混色磁链和复线性取极限，只有带两普通端的块和余下的纯张量矩，得到右边。各项可先在非负乘积窗上比较，再按非负矩形逼近作测度比较。特别地，
$$
                  M_4\le B_4+\sum_{j=1}^4 B_{\{j\}}
                                      P_{\{1,2,3,4\}\setminus\{j\}} .
                                                                    \tag{2}
$$
此式只有一访乘一枚纯三圈的代价。$P_3$ 的定义已含迹三。没有按模把复张量换成普通实对角张量后再丢掉两枚标记的圈。

## 可用的小尺度

置 $J_r=\int_{|z|_\infty\le r}G(z)\,dz$。取 $\rho<\sigma<\sigma'<3/2$。有一列二进 $r\downarrow0$ 满足
$$
        G(u e_1)\le C (r/u)^\sigma G(r e_1)
                  \quad(0<u\le r),\qquad J_r\asymp r^3G(r e_1) .
                                                                    \tag{3}
$$
确实二荷向内界与[二荷夹逼 (2)](../tensor/close.md#结论)给 $G(u e_1)\lesssim u^{-\rho}$，故 $u^\sigma G(u e_1)\to0$。在逐次缩小的二进尾中取该量的最大值，再用径向单调性补全尺度。对 $J_r$ 的下界只积内球即可。牛顿平台时可用所有二进长度。

对任一固定整数 $j\ge2$ 和边长 $O(r)$ 的胞 $C$，
$$
        \limsup_R\|D(\mathbf1_C)\|_j\le C_j J_r                       \tag{4}
$$
在这些 $r$ 上一致。这里 $L^j$ 对复数取模。为证，改用 $S=rR$ 定标，此时 $b_S/b_R\to \sqrt{K(r e_1)}\asymp G(r e_1)$。在 $S$ 上用 $\sigma'$ 取得统一纪录常数。对 $d/S$ 足够小的部分，用原始估计
$$
       (d/S)^{\sigma'}\, b_d/b_S
             \lesssim (d/S)^{\sigma'-\rho}\,
                                   r^{-\rho}/G(r e_1) .
$$
固定 $r$ 后右边在足够小的比例上已小于一，其余只有有限个二进比例，先送格距再用 (3) 及 $K\asymp G^2$，非二进由轴值单调补齐。因此[平滑张量矩](../polar/uniform.md#平滑张量的矩)在 $S$ 单位有统一常数。对指标窗可用实对角差的偶次正展开及光滑包络，再将 $T$ 写成两个实对角差的复线性组合。换回原单位要乘 $m_S/m_R\asymp J_r$，给出 (4)。平移胞时可用稍大的格点中心胞包络。上界并未要求格距阈值对 $r$ 一致。

## 一对靠近时的三圈费用

对任意固定紧盒 $V$，沿 (3) 的长度，
$$
  \boxed{\quad
        P_3\{x,y,z\in V,\ |x-y|_\infty\le r\}
                               \ \lesssim_V\ J_r^2 r^{-5/2}
                               =o(r^{-3}J_r^2) .
        \quad}                                                       \tag{5}
$$
将 $V$ 分为边长 $r$ 的胞。若 $x$ 在一胞，则 $x,y$ 同在该胞三倍的放大胞 $C$ 中。因 $P_3$ 非负，只须分别估 $D(\mathbf1_C)^2$ 与第三枚张量的物理乘积。第三点距胞心 $O(r)$ 的部分由 Hölder、(4) 至多 $C J_r^3$。

对距胞心 $\asymp d$ 的二进环，$d$ 至少是 $r$ 的充分大倍数，分成固定数量的小盒 $B$，每盒直径至多 $d/20$。可稍放大以覆盖，保持距离。第三枚 $D(\mathbf1_B)$ 均值为零，二阶范数的格距上极限至多 $C_V d^{3-\rho}$，由局部 $K\lesssim |x|^{-2\rho}$ 的积分给出。用[任意块最大相关](../../continuity/maximal.md#反射正性的任意块最大相关界)，对复数拆实虚部，
$$
  \limsup_R\left|\left\langle D(\mathbf1_C)^2 D(\mathbf1_B)
                                                     \right\rangle\right|
                  \lesssim_V \sqrt{r/d}\ J_r^2 d^{3-\rho}.
$$
确实第一块的二阶范数用 (4) 的四阶。反射界用于零场热力学极限，先对固定 $R$ 的局部读数取此极限。求二进和每胞至多 $C_V\sqrt r\, J_r^2$，近胞的 $J_r^3$ 也被它控制。胞数为 $O_V(r^{-3})$，即得 (5)。后文在第四枚点的积分再取得 $O(r^3)$，两项合计 $O(\sqrt r\,J_r^2)$。
