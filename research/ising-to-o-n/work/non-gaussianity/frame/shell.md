# 内极限的普通磁核只需总积分无穷

**研究推导，待复核。** 用[弱远腿的常数形状](../blocktilt/horizon.md#结论)的三维零场最近邻单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、宽二荷纪录 $r\ll s$ 和共同子列。在内尺度的分离磁极限 $\mathcal G$ 上将该页的向外正则半径条件减弱为
$$
           \boxed{\qquad \int_{\mathbb R^3}\mathcal G(x)\,dx=\infty .
                      \qquad}                                      \tag{1}
$$
仍可得到[两窗实场的磁谱限制](escape.md#结论)。原条件使大盒积分有正幂下界，(1) 允许比任意正幂还慢的发散。这里不处理总积分有限的内极限。

## 用每一层的相对增量作权

写 $a(z)=\mathcal G(z)$，径向自变量也用 $a$。这是正 Yukawa 混合，$a(v)\le C v^{-\rho}$ 于 $0<v\le1$，$\rho<2$，并且 $v a(v)$ 不增。对 $l\ge1$ 写
$$
      A_l=2^{3l} a(2^l),\qquad
      X_l=1+\sum_{j=1}^l A_j,\qquad h_l=A_l/X_l .
$$
此处 $X_l$ 只用连续核。按 (1)，$X_l\to\infty$，且 $X_l/X_{l-1}$ 有界，故 $\sum h_l=\infty$。只留 $a(2^{l-1})\le32 a(2^l)$ 的层，所留权仍有无穷和，因为删去层满足 $h_l\le h_{l-1}/4$（略去首层）。进一步只取同一模四剩余类使权和仍无穷。

任取大整数 $m$。从 $2^l\ge m^5$ 起取有限多个所留层使 $M=\sum h_l\in[m,m+1]$。以 $B_l$ 表中心 $2^l e_1$、半径 $2^l/16$ 的球，每个球内用任一概率密度 $\psi_l$，高度 $O(2^{-3l})$。可取半径减半的均匀概率再同一份固定紧支概率密度卷积。令
$$
     \eta=\sum_l h_l\psi_l,\qquad
     C(z,z')=\frac{a(z-z')}{2}
                 \left(\frac1{a(z)}+\frac1{a(z')}\right).
$$
在 $L^2(\eta\,dz)$ 上，
$$
 \boxed{\qquad
       C=\tfrac12\mathbf1\otimes\mathbf1+E,\qquad
       \sup_z\int |E(z,z')|\eta(z')\,dz'\lesssim1
                \quad(z\text{ 在所选球内}).
             \qquad}                                               \tag{2}
$$
为证，在每个所取层的 $[3\cdot2^l/4,5\cdot2^l/4]$ 上，$\log a$ 的导数绝对值至多 $C_0 2^{-l}$。由正 Yukawa 混合的对数凸性及向内一倍的比较直接得到，故此段上 $a\asymp a(2^l)$。两点分别在 $B_l,B_j$、$l>j$ 时，
$$
      |a(z-z')/a(z)-1|\lesssim 2^{j-l},\qquad
      a(z-z')/a(z')\lesssim 2^{j-l}.
$$
第一式用刚才的导数，第二式用 $v a(v)$ 不增。不同球对 (2) 的费用按几何级数求和。同一球的费用至多
$$
   C h_l\left(1+\frac{\int_{|x|\le 2^l}a(x)\,dx}
                             {2^{3l} a(2^l)}\right)\lesssim1,
$$
正是 $h_l$ 的选择。无需同一球的单位质量行和有界。

## 同时作用于固定批窗

按[向外取球](../blocktilt/horizon.md#向外取许多互离的球)设
$$
     \gamma=M^{-3/4},\qquad
     c^+=\sqrt{\gamma\eta},\qquad c^-=\sqrt{\gamma\eta}/a .
$$
$\Gamma$ 在支撑上等距变换成 $I+\gamma C$，由 (2) 及对称性有下界 $1-O(\gamma)$。对任意固定紧支概率密度 $f$，有
$$
    \mathcal G f/a=1+O_f(m^{-5}),\qquad
    T f=f-\mu_f,\qquad
    d\mu_f=\frac\gamma2 (I+\gamma C)^{-1}(\mathcal G f/a)\,\eta\,dz .
$$
取比值只在所选球内，首式用同一个导数估计。常数核部分加单位的逆在最大模范数至多二。先在常数函数上取该逆，再以 $\gamma E$ 作 Neumann 展开，得
$$
   (I+\gamma C)^{-1}(\mathcal G f/a)
         =(1+M\gamma/2)^{-1}(1+O(\gamma))+O_f(m^{-5}).
$$
所以 $\mu_f\ge0$，总质量 $\tau_f$ 满足 $1-\tau_f\asymp(M\gamma)^{-1}$，而 $\mu_f/\tau_f\ge(1-o(1))\eta\,dz/M$。对任一固定有限组紧支概率密度，可共用一份报告，任两份 $\mu_f$ 的全变差差距至多 $O(M\gamma m^{-5})$。所有报告都先定球表再取格距极限，不需在 $m$ 上统一报告权的最大值。

## 恢复双弱系数

在[外腿二次型](../blocktilt/horizon.md#极限二次型)的证明中，取 $\psi_l=f*\psi_l^0$，$\psi_l^0$ 为半径 $2^l/32$ 的均匀球密度。用上一节的报告，所引文[消去其余频率](../blocktilt/horizon.md#用零积分方向消去其余频率)的最后一个平均改为
$$
        \frac1M\sum_l h_l\int[D(f,f_y)-D(f,f)]\psi_l^0(y)\,dy
                      \longrightarrow0 .
$$
每项非负，仍可取最小的一项，半径趋于无穷。其余证明不变，得到常数形状及一根真点的版本。对[变动窗](../blocktilt/crown.md#没有指定内点)，所扣部分仍对固定球表强收敛且 $\tau_f\to1$。因而[双弱系数](../blocktilt/residue.md#分离的两枚外点)也成立。

另一路直接用[常数行的纯荷回归](../duplicate/cloud.md#消去二阶核中的零势方向)，给两份紧支概率窗用同一报告。$\int T f\to0$ 且 $\|\mu_f-\mu_g\|_1\to0$，正是该证明所需。随后的[微观荷与远窗](../blocktilt/pairwise.md#结论)只要向内切断和这里已得的常数行回归。[可细分时的系数](../duplicate/interpolate.md#细分条件)用到的各个严格中间尺度仍可内缩，最内端仅须本文的比较。故[大窗磁根 (1)](escape.md#结论)也只用 (1)。
